# flintglass/PrismAgent-35B-A3B

## Resumen

PrismAgent-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Flintglass Labs, derivado mediante ajuste fino del modelo base Qwen/Qwen3.6-35B-A3B. Con 35.951 millones de parametros totales y aproximadamente 3.000 millones activos por token, esta especializado en ejecucion de agentes locales: tool calling de alta velocidad, cumplimiento estricto de JSON Schema, abstención controlada, generacion de SQL para SQLite y sintesis de codigo Python. El entrenamiento se realizo mediante GRPO on-policy con cuatro verificadores (PPO-clipped RLVR) sobre el dataset propio flintglass/PrismAgent-RLVR-Dataset.

El modelo destaca por su relacion entre latencia y rendimiento: al activar solo 3B parametros por token, alcanza velocidades de aproximadamente 80+ tokens por segundo en GPUs de consumo y Apple Silicon, manteniendo una puntuacion media de 83,72% en un conjunto de cinco benchmarks de ejecucion (4.775 tareas held-out). Frente a su base Qwen3.6-35B-A3B, mejora +1,78 puntos en la media, +4,74 puntos en BFCL v3 Live y +2,65 puntos en MBPP+, a costa de una ligera perdida de 0,61 puntos en HumanEval+.

Es relevante ahora porque combina licencia Apache-2.0, soporte multimodal image-text-to-text (heredado del pipeline declarado), ventana de contexto amplia y despliegue sencillo en vLLM, llama.cpp y Ollama, lo que lo posiciona como una opcion practica para pipelines de agentes en produccion que requieren tool calling fiable y formato estructurado sin depender de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia qwen3_5_moe, transformer decoder-only |
| Parametros totales | 35.951.822.704 (~35,95B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K publicados en repo separado; bfloat16 en pesos originales |
| Idiomas soportados | en, zh, ko, es, fr, de, ja (multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en flintglass/PrismAgent-35B-A3B-GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 35,95B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token a niveles de un modelo denso de 3B. Hereda la base Qwen/Qwen3.6-35B-A3B, incluyendo su pipeline image-text-to-text, aunque la model card se centra en las capacidades de agente y tool calling en modo no-thinking (enable_thinking=False).

El ajuste fino se realizo mediante GRPO on-policy con cuatro verificadores y recorte tipo PPO (PPO-clipped RLVR), una variante de aprendizaje por refuerzo con recompensas verificables. El dataset de entrenamiento es flintglass/PrismAgent-RLVR-Dataset. La evaluacion se realizo con decodificacion greedy (temperature=0) sobre 4.775 tareas estrictamente held-out, con 832 fugas de evaluacion eliminadas de los splits de entrenamiento, lo que refuerza la validez de las cifras reportadas. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del corpus.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking de alta velocidad.
- Tool calling y function calling con parser qwen3_xml en vLLM (--enable-auto-tool-choice).
- Cumplimiento estricto de JSON Schema y salida estructurada (92,10% en JSONSchemaBench).
- Generacion de SQL para SQLite (81,70% en el benchmark correspondiente).
- Sintesis de codigo Python (88,41% en HumanEval+, 80,69% en MBPP+).
- Abstención controlada ante peticiones irrelevantes (86,39% en live_irrelevance de BFCL v3).
- Llamadas paralelas a funciones (93,75% en live_parallel).
- Capacidades multimodales image-text-to-text segun el pipeline declarado.
- Soporte multilingue en en, zh, ko, es, fr, de, ja.
- Compatible con endpoints y despliegue en vLLM, llama.cpp y Ollama.

## Casos de uso

- Agentes de automatizacion con tool calling: el modelo puede orquestar llamadas a funciones con esquemas JSON estrictos y un 86,39% de abstención ante peticiones irrelevantes, lo que reduce llamadas erroneas en produccion.
- Generacion de SQL sobre SQLite: con 81,70% en el benchmark de SQLite, es adecuado para asistentes de consulta sobre bases de datos embebidas en aplicaciones de escritorio o moviles.
- Pipelines de CI/CD con sintesis de codigo: el 80,69% en MBPP+ y 88,41% en HumanEval+ permiten integrarlo en tareas de generacion de tests, parches o scripts de automatizacion.
- Backend de asistentes conversacionales multilingues: cubre siete idiomas (en, zh, ko, es, fr, de, ja) con una latencia de clase 3B (~80+ tok/s), adecuada para respuestas interactivas.
- Extraccion de datos estructurados: la adherencia a JSON Schema (92,10%) lo hace util para convertir texto libre en objetos validados en flujos ETL.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF Q4_K_M y Q6_K caben en GPUs de 24-32 GB o MacBooks de 32 GB, lo que permite agentes privados sin conexion a la nube.
- Servidores de agentes de alto throughput: con vLLM y el parser qwen3_xml se puede servir como backend de tool calling concurrente con coste por token bajo gracias a los 3B activos.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (temperature=0, enable_thinking=False) sobre 4.775 tareas held-out:

| Modelo | Parametros activos | Avg 5-Bench | BFCL v3 Live (2.233) | JSONSchema (1.000) | SQLite SQL (1.000) | HumanEval+ (164) | MBPP+ (378) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-8B (base) | 8B | 78,59% | 75,77% | 86,20% | 80,40% | 76,22% | 74,34% |
| flintglass/PrismAgent-8B | 8B | 80,11% | 77,43% | 91,70% | 82,10% | 76,83% | 72,49% |
| Qwen/Qwen3.6-35B-A3B (base) | 3B | 81,94% | 70,94% | 90,60% | 81,10% | 89,02% | 78,04% |
| flintglass/PrismAgent-35B-A3B | 3B | 83,72% | 75,68% | 92,10% | 81,70% | 88,41% | 80,69% |
| flintglass/PrismAgent-27B (denso) | 27B | 84,37% | 78,46% | 96,40% | 80,20% | 89,02% | 77,78% |

Desglose de BFCL v3 Live (2.233 tareas):

| Modelo | Micro avg | Macro avg | live_simple (258) | live_multiple (1.053) | live_parallel (16) | live_par_mult (24) | live_irrelevance (882) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 70,94% | 72,73% | 71,32% | 67,52% | 87,50% | 62,50% | 74,83% |
| flintglass/PrismAgent-35B-A3B | 75,68% | 75,49% | 76,36% | 66,86% | 93,75% | 54,17% | 86,39% |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 72 GB de pesos, mas overhead de activaciones y cache KV; requiere multiples GPUs o una GPU de 80 GB con margen limitado.
- Cuantizacion GGUF Q4_K_M: apta para GPUs de 24-32 GB (por ejemplo RTX 3090, RTX 4090, A6000) y MacBooks de 32 GB.
- Cuantizacion GGUF Q6_K: mayor calidad con requisitos cercanos a los 32 GB de VRAM.
- GPUs recomendadas para produccion: A100 80 GB, H100, o configuraciones multi-GPU para bfloat16; RTX 4090 y A6000 para cuantizaciones GGUF.
- Despliegue: vLLM (recomendado para servidor de agentes con --enable-auto-tool-choice y --tool-call-parser qwen3_xml), llama.cpp, Ollama (ollama run hf.co/flintglass/PrismAgent-35B-A3B-GGUF:Q4_K_M), transformers.
- Throughput estimado: ~80+ tokens por segundo en GPUs de consumo y Apple Silicon segun la model card.
- Latencia: clase 3B por los 3B parametros activos, aunque el peso total exige memoria suficiente para cargar los 35,95B parametros.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Avg 5-Bench | BFCL v3 Live | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| flintglass/PrismAgent-35B-A3B | 35,95B / 3B | no disponible | 83,72% | 75,68% | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B / 3B | no disponible | 81,94% | 70,94% | no disponible | Hugging Face |
| flintglass/PrismAgent-27B (denso) | 27B | no disponible | 84,37% | 78,46% | Apache-2.0 | Hugging Face, GGUF |
| flintglass/PrismAgent-8B | 8B | no disponible | 80,11% | 77,43% | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-8B (base) | 8B | no disponible | 78,59% | 75,77% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Ligera regresion de 0,61 puntos en HumanEval+ respecto al modelo base Qwen3.6-35B-A3B (88,41% frente a 89,02%).
- Caida de 8,33 puntos en live_par_mult (54,17% frente a 62,50% del base), lo que sugiere menor fiabilidad en llamadas paralelas multiples complejas.
- El modelo esta optimizado para modo no-thinking (enable_thinking=False); no se documenta el comportamiento en modo razonamiento extendido.
- No se especifica la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas sin validacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, aunque la abstención medida en BFCL (86,39%) mitiga llamadas erroneas en tool calling.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Los benchmarks son autoinformados por el autor; no se dispone de verificacion independiente.
- El rendimiento reportado se obtuvo con decodificacion greedy; variaciones de temperatura pueden alterar la adherencia a JSON Schema.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismAgent-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismAgent-35B-A3B-GGUF
- Modelo denso 27B: https://huggingface.co/flintglass/PrismAgent-27B
- GGUF del 27B: https://huggingface.co/flintglass/PrismAgent-27B-GGUF
- Modelo compacto 8B: https://huggingface.co/flintglass/PrismAgent-8B
- GGUF del 8B: https://huggingface.co/flintglass/PrismAgent-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: flintglass/PrismAgent-RLVR-Dataset (referenciado en la model card)
