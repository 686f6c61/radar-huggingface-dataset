# jwtiyar/cement-expert-v5-gguf

## Resumen

cement-expert-v5-gguf es un ajuste fino del modelo Qwen2.5-7B-Instruct orientado al dominio de la ingenieria del cemento, publicado por el autor independiente jwtiyar como proyecto personal de entrenamiento. El modelo parte de los 7.615.616.512 parametros del Qwen2.5-7B-Instruct original y se ha adaptado mediante QLoRA de 4 bits para responder preguntas tecnicas sobre quimica del cemento, interpretacion de normas ASTM y BS EN, calculos de mezclas crudas y control de calidad de laboratorio.

La propuesta del autor no es un modelo generalista de altas prestaciones, sino un componente dentro de un pipeline mas amplio que combina el modelo con herramientas deterministas: un modulo `physics.py` para calculos quimicos (LSF, SM, AM, fases de Bogue, fase liquida de Lea y Parker, resolucion de mezclas 4x4), una tabla de estandares verificada y un sistema de recuperacion BM25 sobre 45 documentos de texto. El modelo aprende a estructurar llamadas a esas herramientas y a abstenerse cuando no tiene evidencia, en lugar de memorizar fisica incorrecta.

Es relevante ahora porque demuestra un patron practico de especializacion vertical con recursos limitados: un ajuste QLoRA sobre una base de 7B, exportado a GGUF Q4_K_M para ejecucion local en Ollama. El autor reporta mejoras sustanciales en deteccion de anomalias de laboratorio (72,0 % de exactitud y F1 de 0,811 frente al 8,0 % de la base) y en el uso correcto de herramientas quimicas (96,1 %), aunque el rendimiento en preguntas cerradas de libro de texto es bajo de forma aislada (2,12 sobre 5) y solo alcanza 4,67 sobre 5 cuando se combina con el enrutador RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct, valor no confirmado en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`); adaptadores QLoRA de origen no publicados como safetensors en este repo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615.616.512 parametros. El entrenamiento se realizo con Unsloth sobre la variante `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` usando QLoRA de 4 bits con `LORA_R=32`, `LORA_ALPHA=32` y 3 epocas, y el resultado se exporto a GGUF Q4_K_M para su uso con Ollama bajo la etiqueta `cement-expert:v5`.

La innovacion principal no esta en la arquitectura, sino en la estrategia de datos. El autor excluye explicitamente los registros historicos de planta (`ALL_CEMENT_DATA.csv`, hojas de calculo, `latest_daily_results.txt`, `rag_index.pkl`) para evitar incorporar a los pesos derivas de medicion reales, bandas planas en los valores de 28 dias y contradicciones de instrumentacion. En su lugar, el corpus de ajuste se compone de material de libro de texto, normas y manuales presentes en `cement_app/knowledge_base/`, combinado con datasets sinteticos verificados matematicamente por `cement_llm_trainer.physics`: calculos de LSF, SM, AM, fases de Bogue, fase liquida y ejemplos de mezcla cruda 4x4. Ademas se generan pares de entrenamiento orientados a la deteccion de errores de laboratorio (inversiones de resistencia 2D >= 28D, balances de oxidos imposibles, fases de Bogue negativas, contradicciones entre Blaine y residuo en tamiz de 80 um). La model card no detalla el volumen de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre ingenieria del cemento y quimica asociada.
- Estructuracion fiable de llamadas a `physics.py` para calculos de LSF, SM, AM, fases de Bogue, fase liquida de Lea y Parker y resolucion de mezclas crudas 4x4 (96,1 % de exactitud reportada en la suite Tool-Math).
- Deteccion de anomalias de control de calidad de laboratorio: inversiones de resistencia, balances de masa de oxidos imposibles, fases de Bogue negativas, reporte de 28 dias en banda plana y contradicciones entre finura Blaine y residuo en tamiz de 80 um (72,0 % de exactitud, F1 de 0,811).
- Fidelidad a contexto recuperado (RAG): 3,75 sobre 5 en la suite de fidelidad y comportamiento correcto en trampas de abstencion (4 de 4), sin filtraciones de prompt ni de sistema (0 frente a 8 en la base).
- Soporte de tool calling y function calling implicitamente mediante el enrutador `cement_router.py` que combina `physics.py`, `STANDARDS_TABLE` y RAG BM25 con Ollama.
- Capacidad multilingue limitada al ingles segun la metadata del modelo.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoria automatizada de resultados de laboratorio: el modelo revisa series de muestras y marca inversiones de resistencia, fases de Bogue negativas o balances de oxidos inconsistentes, aprovechando la mejora de 8,0 % a 72,0 % en deteccion de anomalias frente a la base.
- Calculo asistido de modulos quimicos: dado un analisis de oxidos, el modelo estructura la llamada a `physics.py` para obtener LSF, SM, AM y composicion potencial de Bogue, con validacion determinista del resultado.
- Resolucion de mezclas crudas 4x4: en el diseno de una mezcla con cuatro componentes, el modelo plantea el sistema y delega la resolucion numerica en la herramienta, reduciendo el riesgo de errores aritmeticos.
- Consulta de normas ASTM y BS EN: con `cement_router.py` y la tabla de estandares, el modelo responde preguntas sobre limites y metodos normalizados citando la fuente recuperada, con 4,67 sobre 5 reportado en preguntas cerradas frente a 2,12 sin enrutador.
- Asistente de soporte tecnico en planta: para preguntas de troubleshooting de proceso, se recomienda el modo con enrutador y RAG BM25 sobre los 45 documentos de la base de conocimiento, dado el bajo rendimiento en modo aislado.
- Despliegue local en entornos con conectividad limitada: el GGUF Q4_K_M de aproximadamente 4,7 GB puede ejecutarse con Ollama en estaciones de trabajo sin GPU dedicada de gama alta, util en laboratorios de planta.
- Generacion de material de formacion: el modelo puede redactar explicaciones de conceptos de quimica del cemento a partir del contexto recuperado, siempre que se valide el contenido contra la fuente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente, `verified: false`). Benchmark propio `cement-llm-trainer-eval-v5`, tarea de question answering:

| Suite | Metrica | Valor |
|---|---|---|
| Suite 1 - KB Q&A Overall | score sobre 5 | 2,12 |
| Suite 2 - RAG Faithfulness | score sobre 5 | 3,75 |
| Suite 3 - Tool-Math (physics.py) | accuracy | 96,1 % |
| Suite 4 - Lab-QC Anomaly Detection | accuracy | 72,0 % |
| Suite 4 - Lab-QC F1 | F1 | 0,811 |

Datos comparativos citados en la model card frente al modelo base Qwen2.5-7B-Instruct: deteccion de anomalias de laboratorio 72,0 % frente a 8,0 %; filtraciones de prompt/sistema 0 frente a 8; y KB Q&A con `cement_router.py` 4,67 sobre 5 frente a 2,12 en modo aislado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 4,7 GB en GGUF Q4_K_M, por lo que la inferencia requiere aproximadamente 5-6 GB de VRAM o RAM unificada, mas el espacio de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para mayor throughput, A100 o H100 no son necesarias dado el tamano, pero aceleran el servicio concurrente.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con la cuantizacion Q4_K_M; tambien puede ejecutarse en CPU via Ollama con latencia mayor.
- Opciones de despliegue: Ollama (soporte nativo declarado, etiqueta `cement-expert:v5`), llama.cpp por el formato GGUF; vLLM y TGI requeririan conversion a otro formato no publicado en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| cement-expert-v5-gguf | 7,6 B | no disponible | Cemento, quimica, lab-QC | apache-2.0 | GGUF Q4_K_M |
| Qwen2.5-7B-Instruct (base) | 7,6 B | no disponible en esta ficha | Generalista, instrucciones | apache-2.0 | safetensors, GGUF |
| Qwen3-4B (v3 del mismo autor) | 4 B (aprox.) | no disponible | Cemento (version anterior) | no disponible | no disponible |

La comparativa relevante es contra el propio modelo base: el ajuste sacrifica rendimiento en preguntas cerradas sin herramientas (2,12 frente a valores no reportados de la base en esa suite) a cambio de mejoras marcadas en deteccion de anomalias y en el uso correcto de herramientas quimicas. No se dispone de datos de benchmarks estandar para comparar con otros modelos de dominio o de proposito general.

## Limitaciones y advertencias

- Rendimiento bajo en preguntas cerradas de conocimiento sin herramientas: 2,12 sobre 5 en la suite KB Q&A, lo que desaconseja su uso aislado para consultas de libro de texto o normativa.
- Dependencia critica de `physics.py` y `cement_router.py`: las cifras altas (96,1 % en Tool-Math, 4,67 sobre 5 en KB Q&A) solo se obtienen con el pipeline completo, no con el GGUF por si solo.
- Idioma: solo ingles declarado; el uso en castellano no esta validado y probablemente degrade la calidad.
- Proyecto personal de hobby: sin proceso de verificacion independiente, con benchmarks marcados como no verificados y un unico like y 258 descargas en el momento de la ficha.
- Riesgo de alucinacion en dominio tecnico: aunque el autor reporta buen comportamiento en trampas de abstencion (4 de 4), no hay evaluacion externa de tasas de alucinacion en produccion.
- Datos de entrenamiento sinteticos: la verificacion es determinista por construccion, pero el modelo puede no generalizar a composiciones quimicas o normas no cubiertas por el corpus.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base Qwen2.5-7B-Instruct y de los documentos fuente usados en el corpus.
- Cuantizacion unica Q4_K_M: no se publican versiones en Q8, FP16 ni safetensors de los adaptadores en este repo, lo que limita la evaluacion de la perdida por cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwtiyar/cement-expert-v5-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante de entrenamiento citada: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Repositorio del proyecto (`cement-llm-trainer`): no disponible como enlace publico en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
