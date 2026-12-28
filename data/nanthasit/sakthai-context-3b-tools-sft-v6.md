# Nanthasit/sakthai-context-3b-tools-sft-v6

## Resumen

SakThai Context 3B Tools SFT v6 es un adaptador LoRA (QLoRA, 4-bit NF4, r16) entrenado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su proposito es especializar un modelo de 3B parametros en tool calling y seleccion de funciones en ingles, reduciendo el coste de inferencia frente a alternativas de mayor tamano. El repositorio ocupa 0.1 GB porque contiene solo los pesos del adaptador en safetensors, no el modelo completo.

El adaptador se entreno con la libreria PEFT y TRL (SFT) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.8.0, que incluye el track parallel_complete (400 filas de peticiones multiparte). El autor declara resultados en SakThai Bench v2 y el Berkeley Function-Calling Leaderboard (BFCL) v3, aunque la propia model card advierte de que la puntuacion de irrelevancia esta probablemente inflada por contaminacion de datos y de que el modelo no supera a su base en BFCL v3 usando la plantilla de chat nativa de Qwen.

Es relevante para desarrolladores que necesitan un adaptador ligero de bajo coste para pipelines de function calling en ingles, pero debe evaluarse con cautela: la licencia Qwen Research es solo para uso no comercial y las cifras publicadas son no verificadas (verified: false).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA / QLoRA (adaptador PEFT) sobre transformer Qwen2.5-3B-Instruct |
| Parametros totales | 3B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | safetensors (adaptador LoRA) |
| Libreria | PEFT (TRL) |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Dataset de entrenamiento | Nanthasit/sakthai-cycle-suite-v1 v1.8.0 |
| Tamano del repositorio | 0.1 GB |
| Descargas / likes | 242 / 0 |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parametros. El ajuste se realizo con QLoRA en precision 4-bit NF4 sobre una unica GPU Kaggle T4, en fp16, con batch size 1x16, longitud de secuencia 1024, 2 epocas, paralelismo x2 y learning rate 2e-4. El entrenamiento se hizo con TRL en modo SFT sobre el dataset sakthai-cycle-suite-v1 v1.8.0, que anade a los tracks de v1.7.0 el track parallel_complete (400 filas) orientado a peticiones multiparte con valores explicitos por parte, y a corregir errores de missing_call, extra_call y value_drift.

El autor reporta una mejora frente a la version 3b-v4 en BFCL non-live AST (77.3 frente a 73.8, +3.5 puntos) y en seleccion de llamadas paralelas de bench-v2 (85.3% frente a 69.3%), con un ligero descenso en seleccion global de bench-v2 (89.4 frente a 90.6) y en held-out tools (90.2 frente a 92.7). No se especifica si se aplico RLHF o DPO; el pipeline es exclusivamente SFT. La model card advierte de que el track irrelevance_near_miss del dataset contiene nombres de funciones coincidentes con 19 de las 33 funciones de BFCL v3 (15 solo presentes en tests de irrelevancia) y 92 preguntas muy parecidas a prompts de BFCL.

## Capacidades

- Generacion de texto en ingles orientada a tool calling y function calling.
- Seleccion de funciones (selection) con puntuaciones declaradas de 93.12% (macro) en BFCL v3 Non-Live.
- Generacion de llamadas en formato AST, con 77.31% de AST macro en BFCL v3 Non-Live.
- Llamadas paralelas (parallel tool calls) con valores explicitos por parte, objetivo del track parallel_complete.
- Manejo de irrelevancia (no llamar a ninguna funcion cuando la pregunta no aplica), puntuado en 75.4%, aunque el autor considera la cifra probablemente inflada.
- Conversacion multiturno (tag conversational en el repositorio).
- No se reporta soporte de vision, audio, agentes multi-step autonomos ni modo de razonamiento think.

## Casos de uso

- Agentes de function calling en ingles: el adaptador puede integrarse sobre Qwen2.5-3B-Instruct para decidir que funcion invocar y con que argumentos en flujos de herramientas tipo API, con huella de memoria reducida (repositorio de 0.1 GB mas el modelo base).
- Enrutamiento de peticiones multiparte: el track parallel_complete permite descomponer solicitudes con varios subobjetivos en llamadas paralelas con valores por parte, util en asistentes de calendario o gestion de tareas.
- Deteccion de llamadas innecesarias: la puntuacion de irrelevancia (75.4%, posiblemente inflada) apunta a capacidad de abstenerse cuando la pregunta no requiere herramienta, relevante en asistentes que no deben invocar APIs por error.
- Prototipado en Kaggle o entornos con una sola T4: el entrenamiento y la inferencia caben en una GPU T4 de 16 GB gracias a la carga en 4-bit/adaptador LoRA, adecuado para experimentacion academica.
- Evaluacion comparativa de adaptadores: el modelo forma parte de una familia (0.5B, 1.5B, 3B merged) con leaderboard publico, por lo que sirve como punto de comparacion en estudios de eficiencia de adaptadores.
- Clasificacion y extraccion de argumentos en pipelines de datos: la puntuacion de seleccion (93.12% en BFCL Non-Live) indica utilidad para mapear texto a llamadas estructuradas en procesos internos de investigacion.
- Educacion y experimentacion con PEFT/QLoRA: el repositorio documenta hiperparametros completos (r16, NF4, 2 epocas, lr 2e-4), util como referencia reproducible en cursos de ajuste fino.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 89.4% |
| SakThai Bench v2 | Overall Strict | 34.0% |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90.2% |
| SakThai Bench v2 | Partial | 47.8% |
| SakThai Bench v2 | Degeneraciones | 0 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 93.12% |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 77.31% |
| BFCL v3 (n=1240) | Overall AST (micro) | 78.15% |
| BFCL v3 (n=1240) | Irrelevance | 75.42% |

Advertencia del autor: el modelo no supera a Qwen2.5-3B-Instruct en BFCL v3 cuando el base usa su propia plantilla de chat (84.1% AST frente a 77.3% de este adaptador); con la misma plantilla SakThai, el adaptador obtiene 78.1%. La puntuacion de irrelevancia esta marcada como probablemente inflada por contaminacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador LoRA sobre Qwen2.5-3B-Instruct, el requisito corresponde al modelo base mas el adaptador. El entrenamiento se realizo en una T4 de 16 GB con carga en 4-bit.
- GPU recomendadas: no disponibles en la informacion. El autor cita Kaggle T4 (una sola GPU) como entorno de entrenamiento y evaluacion.
- GPU consumer: cabe previsiblemente en GPUs de 16-24 GB en cuantizacion 4-bit, aunque no se publican mediciones concretas.
- Opciones de despliegue: PEFT (cargar el adaptador con Transformers + PEFT) es el flujo previsto segun la libreria del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI; no hay GGUF publicado para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano y tipo | BFCL v3 AST | Bench-v2 selection | Licencia | Notas |
|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v6 (este) | 3B, adaptador LoRA | 77.31% | 89.4% | Qwen Research (no comercial) | qlora r16, v1.8.0 |
| sakthai-context-3b-merged-v8.1 | 3B, pesos completos | 86.5% | 86.0% | Qwen Research | Flagship de la familia, incluye GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B, adaptador LoRA | 65.6% | 90.6% | Qwen Research | Mejor 1.5B de la familia, fuertes llamadas paralelas |
| sakthai-context-0.5b-merged-v8 | 0.5B, pesos completos | 47.6% | 84.4% | Qwen Research | Edge, cabe en aproximadamente 1 GB |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | 84.1% (plantilla nativa Qwen) | no disponible | Qwen Research | Supera al adaptador con su propia plantilla |

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial; la model card corrige una mencion previa erronea a Apache 2.0.
- El adaptador no supera al modelo base en BFCL v3 cuando el base usa su plantilla de chat nativa (84.1% frente a 77.3%); solo es competitivo con la plantilla SakThai.
- La puntuacion de irrelevancia (75.4%) esta probablemente inflada por contaminacion del track irrelevance_near_miss con funciones de BFCL v3; debe tratarse como cota superior.
- Solo ingles; no se declara soporte multilingue.
- Puntuacion Overall Strict baja en SakThai Bench v2 (34.0%), lo que indica llamadas exactas con formato y valores perfectos en solo un tercio de los casos, pese al 89.4% de seleccion.
- Todos los resultados del model-index estan marcados como no verificados (verified: false).
- Riesgo de alucinacion no evaluado en la informacion disponible; sesgos no documentados.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-3B-Instruct junto al adaptador; no es un checkpoint autonomo ni dispone de GGUF.
- Repositorio con 0 likes y 242 descargas; proyecto de autor individual sin proceso de revision externo.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo flagship 3B merged: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo 1.5B tools: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 0.5B edge: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Resultados de calibracion BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
