# Genrator/verisql-qwen3-8b-dpo

## Resumen

VeriSQL es un adaptador LoRA para el modelo base Qwen/Qwen3-8B, especializado en generacion de SQL a partir de lenguaje natural (text-to-SQL / nl2sql). Lo desarrolla el usuario Genrator (repositorio GitHub asociado: MohanishBaviskar/VeriSQL) y se ha entrenado en dos etapas sobre 69 bases de datos disjuntas del conjunto de entrenamiento de BIRD (`birdsql/bird23-train-filtered`): primero un adaptador SFT y despues un adaptador DPO entrenado con 944 pares verificados por ejecucion en SQLite.

El modelo resuelve el problema de traducir preguntas en lenguaje natural a consultas SQL correctas sobre esquemas de bases de datos reales, un caso critico en analitica de datos y agentes de bases de datos. Su relevancia radica en que incorpora retroalimentacion de ejecucion (execution-feedback DPO) y tecnicas de grounding de literales (BM25 + FAISS), mejorando la exactitud de ejecucion (EX) en BIRD Mini-Dev desde un 37,0% en zero-shot hasta un 50,4% combinando el adaptador DPO con reparacion de errores y votacion por ejecucion. El repositorio ocupa 0,4 GB y contiene los adaptadores LoRA en formato safetensors, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptadores LoRA (PEFT) |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B); adaptadores LoRA adicionales de tamano no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA via PEFT); requiere cargar el modelo base Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. Sobre el se entrenan dos adaptadores LoRA en secuencia: un adaptador SFT (Stage 2A) y un adaptador DPO (Stage 2B) entrenado con 944 pares de consultas verificadas por ejecucion en SQLite. El entrenamiento se realiza sobre 69 bases de datos disjuntas de BIRD (`birdsql/bird23-train-filtered`), lo que evita fuga de datos respecto al conjunto de evaluacion BIRD Mini-Dev.

La innovacion tecnica principal es el uso de retroalimentacion de ejecucion en la etapa DPO: las preferencias se construyen a partir de consultas que efectivamente se ejecutan correctamente frente a las que fallan, en lugar de basarse solo en coincidencia textual con el SQL de referencia. Adicionalmente, el pipeline completo incorpora una etapa de grounding de literales mediante recuperacion BM25 + FAISS (Stage 1.5) y tecnicas de inferencia como reparacion de errores en un paso (Stage 3A) y votacion por ejecucion con K=5 (Stage 3B).

## Capacidades

- Generacion de SQL (text-to-SQL / nl2sql) a partir de preguntas en lenguaje natural y esquemas DDL.
- Razonamiento sobre esquemas de bases de datos y grounding de literales mediante recuperacion BM25 + FAISS.
- Reparacion de errores en un paso (1-step error repair) sobre consultas fallidas.
- Votacion por ejecucion con K=5 para seleccionar la consulta mas consistente y reducir errores de ejecucion.
- Capacidades heredadas del modelo base Qwen3-8B (generacion de texto, razonamiento, codigo, matematicas), aunque el adaptador esta especializado en SQL.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analitica de datos en produccion: un asistente que recibe una pregunta de negocio y devuelve una consulta SQL ejecutable sobre el esquema de la base de datos, usando el adaptador DPO (46,6% EX) o el pipeline completo con reparacion y votacion (50,4% EX).
- Agentes de bases de datos: integracion del adaptador en un agente que planifica consultas, ejecuta SQL y corrige errores en un paso (Stage 3A) antes de responder al usuario.
- Generacion de SQL en entornos con esquemas complejos: el grounding de literales (BM25 + FAISS) ayuda a mapear nombres de columnas y valores reales del esquema, reduciendo alucinaciones de identificadores.
- Evaluacion y benchmarking de text-to-SQL: el modelo sirve como referencia reproducible sobre BIRD Mini-Dev con las metricas EX y latencia p50 documentadas.
- Automatizacion de informes: traduccion de preguntas en lenguaje natural a consultas SQL para generar informes periodicos sobre bases de datos SQLite/relacionales.
- Redaccion asistida de consultas SQL para desarrolladores: el modelo propone consultas que el desarrollador revisa y ejecuta, con la opcion de votacion K=5 para mayor fiabilidad.
- Reparacion automatica de consultas fallidas: dada una consulta SQL que falla al ejecutarse, el pipeline de reparacion en un paso intenta corregirla usando el feedback de ejecucion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 consultas held-out de BIRD Mini-Dev (metrica EX = exactitud de ejecucion):

| Configuracion | EX | Latencia p50 |
|---|---|---|
| Baseline 0 (zero-shot, DDL completo) | 37,0% | no disponible |
| + Stage 1.5 (BM25 + FAISS + Literal Grounding) | 42,2% | no disponible |
| + Stage 2A (LoRA SFT) | 41,4% | no disponible |
| + Stage 2B (Execution-Feedback DPO) | 46,6% | no disponible |
| + Stage 3A (1-Step Error Repair) | 48,6% | 3,22 s |
| + Stage 3B (K=5 Execution Voting) | 50,4% | 6,60 s |

La model card indica que la configuracion Stage 3B reduce los errores de ejecucion en un 78,8% respecto a la linea base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base Qwen3-8B en precision completa requiere aproximadamente 16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB, pero no se han publicado cifras especificas para este adaptador.
- GPU recomendadas: no disponible. Por el tamano del modelo base (8B), cabria esperar ejecucion en GPUs consumer como RTX 3090/4090 (24 GB) en precision completa o en GPUs de menor VRAM con cuantizacion, pero no hay datos confirmados.
- Opciones de despliegue: no disponible. El adaptador es PEFT/LoRA, por lo que requiere cargar el modelo base Qwen/Qwen3-8B y aplicar el adaptador; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia p50 documentada de 3,22 s para Stage 3A y 6,60 s para Stage 3B (K=5). El throughput no esta disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se puede realizar una comparativa cuantitativa fiable. Como referencia estructural, el modelo se apoya en Qwen/Qwen3-8B (8B parametros, licencia no disponible en esta ficha) y se especializa en text-to-SQL mediante adaptadores LoRA, categoria en la que existen otros modelos y pipelines evaluados sobre BIRD, pero no se han aportado resultados comparativos.

| Modelo | Parametros | Contexto | EX en BIRD Mini-Dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriSQL (Qwen3-8B DPO) | 8B base + LoRA | no disponible | 50,4% (Stage 3B) | no disponible | Hugging Face (adaptador) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede generar identificadores de columnas o tablas inexistentes; el grounding de literales (BM25 + FAISS) y la votacion por ejecucion mitigan parcialmente este riesgo, pero no lo eliminan.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el entrenamiento se ha realizado sobre BIRD, principalmente en ingles y esquemas SQLite.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor y la licencia del modelo base Qwen/Qwen3-8B.
- El modelo es un adaptador LoRA, no un modelo completo: requiere descargar y cargar Qwen/Qwen3-8B y aplicar los adaptadores; el repositorio de 0,4 GB no contiene los pesos base.
- Los resultados publicados corresponden a BIRD Mini-Dev (500 consultas) y a un pipeline especifico; el rendimiento fuera de ese dominio y sin las etapas de grounding/reparacion/votacion puede ser inferior (41,4% EX solo con SFT, 46,6% con DPO).
- El pipeline completo con votacion K=5 duplica aproximadamente la latencia (6,60 s frente a 3,22 s) y multiplica el coste de inferencia.
- No hay informacion sobre cuantizacion, despliegue en produccion, tool calling ni soporte multilingue, lo que limita la evaluacion para entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/Genrator/verisql-qwen3-8b-dpo
- GitHub: https://github.com/MohanishBaviskar/VeriSQL
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: `birdsql/bird23-train-filtered` (referenciado en la model card; no se proporciona URL directa)
- Benchmark BIRD Mini-Dev: referenciado en la model card (no se proporciona URL directa)
