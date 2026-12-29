# Nanthasit/sakthai-context-1.5b-tools-sft-v5

## Resumen

SakThai Context 1.5B Tools SFT v5 es un adaptador LoRA (no un modelo completo) para llamadas a herramientas, desarrollado por Nanthasit dentro de la familia SakThai (House of Sak) sobre la base Qwen/Qwen2.5-1.5B-Instruct. Resuelve el problema de la seleccion y generacion de llamadas a funciones en un modelo pequeno de 1.5B parametros, orientado a despliegues con recursos limitados donde no es viable un modelo de mayor tamano.

Se trata de un ajuste QLoRA de 4 bits (NF4, rango 16) entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su version v1.5.0, que incorpora una pista de "irrelevance_no_tool" (900 filas sin herramienta, sobremuestreadas x3). El autor declara que este v5 queda superado por sakthai-context-1.5b-tools-sft-v7 y que la hipotesis de mejora fue rechazada: el sobremuestreo de irrelevancia diluye la capacidad de llamada a herramientas en 1.5B.

Es relevante ahora como referencia negativa documentada (con metricas antes/despues publicadas) y como caso practico de ajuste PEFT con licencia Apache 2.0 y pesos en safetensors sobre un modelo base de contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA/QLoRA (r=16, 4-bit NF4) |
| Parametros totales | 1,5B en el modelo base (adaptador LoRA adicional, tamano no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con secuencia de 1024 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se publica en safetensors (compatible con carga PEFT); no se publican GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros. El ajuste se realizo con QLoRA (cuantizacion 4-bit NF4) usando TRL y SFT, invirtiendo las tecnicas de LoRA, rsLoRA y QLoRA segun las etiquetas del repositorio.

El entrenamiento se ejecuto en una unica GPU Kaggle T4 en fp16, batch 1x16, secuencia de 1024 tokens, 2 epocas y tasa de aprendizaje 2e-4, con llamadas paralelas x2. La unica variable respecto a la version 1.5b-v3 fue el dataset: sakthai-cycle-suite-v1 v1.5.0 anade la pista irrelevance_no_tool con 900 filas sin herramienta sobremuestreadas x3. El entrenamiento consta de 729 pasos en 4 h 03 min, con train_loss final de 0,774, exactitud de token en evaluacion de 0,881, 0 valores NaN y 0 fugas detectadas. El autor documenta que la hipotesis no se cumplio: la seleccion en bench-v2 bajo de 90,2 a 88,4 y las herramientas held-out de 85,4 a 78,0.

## Capacidades

- Generacion de texto conversacional en ingles.
- Llamadas a herramientas y function calling con seleccion de funcion y generacion de argumentos.
- Llamadas paralelas a herramientas (configuracion paralela x2).
- Gestion de preguntas sin herramienta (pista de irrelevancia), con resultado limitado segun el autor.
- Razonamiento en formato de traza segun el protocolo de la familia SakThai (etiquetas think).
- Capacidad multilingue: limitada al ingles declarado.
- No se documentan capacidades de vision, audio ni modo de pensamiento autonomo adicional.

## Casos de uso

- Asistentes conversacionales con integracion de API: el adaptador selecciona la funcion correcta y genera argumentos; su BFCL v3 Non-Live Selection de 89,62% lo hace viable en escenarios donde la eleccion de herramienta es prioritaria sobre la exactitud de los argumentos.
- Agentes de automatizacion de tareas sencillas sobre Qwen2.5-1.5B: por su tamano (1,5B) puede ejecutarse en hardware modesto para clasificar intenciones y despachar llamadas a servicios.
- Enrutamiento de consultas a herramientas internas: usar la seleccion de herramientas held-out (78,0% en 41 herramientas nuevas) para decidir que servicio invocar en un backend de microservicios.
- Entorno de pruebas y regresion de pipelines de function calling: establece una linea base medida frente a BFCL v3 (1.240 filas) para comparar futuras versiones Kar.
- Prototipado de asistentes en ingles sobre GPU consumer: cabe en una T4 o RTX con cuantizacion, util para iterar en desarrollo antes de migrar a un modelo mayor.
- Chat conversacional multi-turno con contexto largo: el modelo base soporta 32.768 tokens, adecuado para conversaciones con historial extenso aunque el adaptador se entreno con secuencia de 1024.
- Evaluacion critica de tecnicas de sobremuestreo de datos: sirve como caso documentado de como la pista de irrelevancia degrada el rendimiento en modelos de 1,5B.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor | Contexto |
|---|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,4% | 500 filas; frente a 90,2% en v3 |
| SakThai Bench v2 | Overall Strict | 31,3% | 500 filas |
| SakThai Bench v2 | Partial | 47,8% | 500 filas |
| SakThai Bench v2 | Held-Out Tools | 78,0% | n=41; frente a 85,4% en v3 |
| BFCL v3 (n=1240) | Non-Live Selection | 89,62% | macro |
| BFCL v3 (n=1240) | Non-Live AST | 59,56% | macro; frente a 61,4% en v3 |
| BFCL v3 (n=1240) | Overall AST | 61,21% | micro |

Comparativa interna de la familia (según la model card):

| Modelo | Tamano · tipo | BFCL v3 AST | bench-v2 selection |
|---|---|---|---|
| sakthai-context-3b-merged-v8.1 | 3B · pesos completos | 86,5% | 86,0% |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B · LoRA | 65,6% | 90,6% |
| sakthai-context-0.5b-merged-v8 | 0,5B · pesos completos | 47,6% | 84,4% |
| sakthai-context-1.5b-tools-sft-v5 (este) | 1,5B · LoRA | 59,56% | 88,4% |

## Requisitos de hardware

- VRAM estimada: ~3-3,5 GB en fp16 para el modelo base de 1,5B; ~1,2-1,6 GB con cuantizacion de 4 bits (Q4_K_M), mas el sobrecoste del adaptador (muy pequeno).
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM (T4, RTX 3060, RTX 4060); A100/H100 sobredimensionadas salvo por concurrencia.
- Cabe en GPU consumer: si, en RTX 3060/4060/4090 y en T4 de Kaggle (GPU usada por el autor).
- Opciones de despliegue: PEFT + transformers con carga del adaptador sobre Qwen2.5-1.5B-Instruct; vLLM y TGI con soporte de LoRA; conversion del modelo fusionado a GGUF para llama.cpp u Ollama (no publicada en el repo).
- Latencia y throughput: no disponible; no se publlican mediciones. El entrenamiento de 729 pasos en T4 tardo 4 h 03 min.
- Formato de pesos: safetensors del adaptador (repo de 0,1 GB), no GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tool calling) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai 1.5B tools sft v5 (este) | 1,5B | 32.768 (base) | BFCL v3 AST 59,56%; bench-v2 sel 88,4% | Apache 2.0 | Adaptador PEFT en safetensors |
| SakThai 1.5B tools sft v7 | 1,5B | 32.768 (base) | BFCL v3 AST 65,6%; bench-v2 sel 90,6% | Apache 2.0 | Adaptador PEFT; recomendado por el autor |
| SakThai 0.5B merged v8 | 0,5B | 32.768 (base) | BFCL v3 AST 47,6%; bench-v2 sel 84,4% | Apache 2.0 | Pesos completos, corre en ~1 GB |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | No comparado en la model card | Apache 2.0 | Pesos completos en Hugging Face |
| SakThai 3B merged v8.1, el mejor | 3B | 32.768 (base) | BFCL v3 AST 86,5%; bench-v2 sel 86,0% | Apache 2.0 | Pesos completos + GGUF |

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: sustituido por sakthai-context-1.5b-tools-sft-v7. No usarlo en produccion nueva.
- Sesgo de idioma: entrenado solo en ingles.
- Alucinacion: no se publican estudios de alucinacion; el Overall Strict de 31,3% indica que la generacion exacta de argumentos es debil.
- Irrelevancia: el rendimiento en preguntas sin herramienta permanece en 59,56% de AST, aunque mejora desde 55,8%.
- Entrenamiento con secuencia de 1024, aunque el modelo base soporta 32.768; el comportamiento en contextos largos no esta evaluado.
- Requiere cargar el adaptador sobre Qwen2.5-1.5B-Instruct; no es un modelo autonimo ni tiene pesos fusionados publicados en este repositorio.
- Dirty data: el autor declara leakage checked y 0 fugas, pero los resultados son declarados y no verificados oficialmente.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones de atribucion correspondientes; consultar los terminos del modelo base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Reemplazo recomendado (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Flagship 3B v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Edge 0.5B v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
