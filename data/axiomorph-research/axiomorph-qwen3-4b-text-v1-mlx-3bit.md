# axiomorph-research/Axiomorph-Qwen3-4B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Qwen3-4B-Text-v1-MLX-3bit es una edicion cuantizada a 3 bits del modelo Qwen/Qwen3-4B, empaquetada por Axiomorph Research para su ejecucion en Apple Silicon mediante la libreria MLX y mlx-lm. El modelo resuelve el problema de desplegar un modelo de 4.000 millones de parametros en equipos Mac con memoria unificada limitada, reduciendo el peso a un unico archivo model.safetensors de 1,80 GiB.

Se trata de un transformer decoder-only de la familia Qwen3, orientado a generacion de texto, codigo, matematicas y conversacion, con soporte multilingue (ingles y chino como idiomas principales). Su relevancia radica en que permite inferencia local en hardware de consumo de Apple sin depender de GPUs dedicadas, a cambio de una perdida medida de calidad frente al modelo base en bfloat16.

La evaluacion publicada por el autor sobre seis benchmarks estandar muestra una media macro del 62,48 %, frente al 67,65 % del modelo base sin cuantizar, lo que supone una degradacion de aproximadamente 5,2 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.000 millones en el modelo base Qwen/Qwen3-4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (pesos), KV cache configurable a 4 bits via --kv-bits |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), unico archivo model.safetensors de 1,80 GiB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el entrenamiento de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros propiedad de Qwen y distribuido bajo licencia Apache-2.0. Sobre ese modelo base, Axiomorph Research aplica una cuantizacion a 3 bits de los pesos para su ejecucion en Apple Silicon a traves de MLX y mlx-lm, que requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni las innovaciones tecnicas del modelo base en terminos de decodificacion especulativa o atencion lineal. La model card si indica que el paquete incluye chat_template.jinja y soporta la opcion enable_thinking en la aplicacion del template, lo que sugiere la disponibilidad del modo de razonamiento de Qwen3 mediante etiquetas think. El repositorio incluye ademas config.json, generation_config.json, tokenizer.json, tokenizer_config.json, model.safetensors.index.json y SHA256SUMS.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Generacion de codigo, con evaluacion especifica en HumanEval y MBPP.
- Razonamiento matematico, con evaluacion especifica en GSM8K.
- Modo de razonamiento activable mediante la plantilla de chat (parametro enable_thinking).
- Soporte multilingue, con cobertura principal de ingles y chino.
- Integracion con mlx-lm mediante API de Python (generate y load) y servidor local compatible con la API de OpenAI (mlx_lm.server).
- Ejecucion local en Apple Silicon con cuantizacion de KV cache configurable (por ejemplo, --kv-bits 4).

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar funciones y tests unitarios desde la linea de comandos con mlx_lm.generate, por ejemplo para escribir una funcion Python que fusione intervalos solapados, aprovechando el tamano de 1,80 GiB para ejecutarse en portatiles con memoria unificada de 16 GiB sin depender de servicios en la nube.
- Servidor local compatible con OpenAI: mediante mlx_lm.server en un puerto local, aquello permite sustituir una API de terceros en prototipos y herramientas internas que hablan el protocolo de chat completions, manteniendo los datos en el dispositivo.
- Chatbot multilingue de bajo coste para equipos Apple: el soporte de ingles y chino lo hace adecuado para asistentes conversacionales desplegados en entornos corporativos con equipos de la misma familia de hardware, recomendando activar el modo de razonamiento para preguntas complejas.
- Automatizacion de scripts y tareas de codificacion en pipelines de desarrollo: el modelo puede integrarse en flujos donde los pasos cortos de generacion de codigo y explicaciones se ejecutan localmente sobre un Mac concreto, con inferencia directa desde Python.
- Prototipado de aplicaciones de razonamiento aritmetico con cadena de pensamiento: aunque la aritmetica directa puede fallar a 3 bits, activar razonamiento paso a paso lo hace viable para ejercicios matematicos de varios pasos en entornos docentes o de investigacion.
- Evaluacion comparativa de calidad bajo cuantizacion: el autor publica un hub de benchmarks que permite a investigadores medir la degradacion de la cuantizacion a 3 bits frente al modelo base en tareas concretas antes de decidir un despliegue.
- Uso educativo y de exploracion de MLX: sirve como caso de estudio para entender como empaquetar un modelo Qwen3 en formato MLX con archivos de configuracion, tokenizador y sumas de verificacion SHA256.

## Benchmarks y rendimiento

Evaluacion sobre particiones de test publicas segun la model card:

| Benchmark | Metrica | Qwen/Qwen3-4B (bfloat16) | Axiomorph-Qwen3-4B-Text-v1-MLX-3bit (1,80 GiB) |
|---|---:|---:|---:|
| ARC-Challenge (1.172) | Accuracy | 53,75 % | 46,59 % |
| MMLU (14.042) | Accuracy | 68,11 % | 62,52 % |
| HellaSwag (10.042) | Accuracy | 67,57 % | 62,65 % |
| HumanEval (164) | pass@1 | 75,61 % | 70,73 % |
| MBPP (257) | pass@1 | 64,59 % | 53,31 % |
| GSM8K (1.319) | Exact Match | 76,27 % | 79,08 % |
| Media macro 6 benchmarks | Mean | 67,65 % | 62,48 % |

La degradacion media es de unos 5,2 puntos porcentuales, con la mayor caida en MBPP (11,28 puntos). En GSM8K la version cuantizada supera puntualmente al modelo base (79,08 % frente a 76,27 %); el autor no explica las causas de esta mejora en el texto proporcionado.

## Requisitos de hardware

- Huella de pesos: 1,80 GiB en un unico archivo safetensors en formato MLX a 3 bits; el repositorio completo ocupa 1,9 GB.
- Hardware: orientado exclusivamente a Apple Silicon (MLX); no hay artefactos GGUF ni versiones para CUDA en la informacion proporcionada.
- Memoria: con 1,80 GiB de pesos, el modelo cabe en Macs con memoria unificada de 16 GiB o superior junto con el overhead de KV cache y el sistema; no se especifica el minimo exacto recomendado.
- Modelo base: Qwen/Qwen3-4B en bfloat16 se indica en la model card con 1,80 GiB, lo que resulta menor de lo esperable para 4.000 millones de parametros en bf16; la informacion proporcionada no detalla el motivo.
- Despliegue: mlx-lm (requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2), con soporte para mlx_lm.generate, mlx_lm.load y mlx_lm.server.
- Opcion de KV cache: --kv-bits 4 en mlx_lm.generate para reducir memoria de contexto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato o plataforma |
|---|---|---|---|---|---|
| Axiomorph-Qwen3-4B-Text-v1-MLX-3bit | 4.000 millones (base) | no disponible | Media macro 62,48 % en 6 benchmarks | Apache-2.0 | Safetensors MLX, 3 bits, Apple Silicon |
| Qwen/Qwen3-4B | 4.000 millones | no disponible | Media macro 67,65 % en 6 benchmarks | Apache-2.0 | Safetensors bfloat16, multiplataforma |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es con su propio modelo base, del que pierde 5,2 puntos de media a cambio de un empaquetado especifico para Apple Silicon; no se han proporcionado datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 3 bits reduce aproximadamente 5,2 puntos porcentuales la media macro de seis benchmarks respecto a bfloat16, con una caida de 11,28 puntos en MBPP y 7,16 en ARC-Challenge.
- La aritmetica directa sin cadena de pensamiento puede fallar a esta profundidad de bits; la model card recomienda activar razonamiento paso a paso para matematicas de varios pasos.
- Hereda las limitaciones del modelo base Qwen/Qwen3-4B en cobertura de idiomas, fecha de corte de conocimiento y sesgos; la model card no detalla cuales son.
- No se documenta el numero de descargas ni un historial de evaluaciones independientes: el repositorio figura con cero descargas y cero likes en el momento de la consulta.
- No se proporciona longitud de contexto ni datos de entrenamiento, lo que dificulta evaluar desplegamientos con ventanas largas.
- Compatibilidad limitada a Apple Silicon y MLX: no se distribuyen pesos GGUF, no hay soporte CUDA y no se documenta integracion con vLLM o TGI.
- El modelo esta pensado para texto; no se declaran capacidades de vision ni audio.
- Para uso comercial, la licencia Apache-2.0 del modelo base se mantiene, pero deben tenerse en cuenta las condiciones de Qwen/Qwen3-4B; la model card no anade restricciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-4B-Text-v1-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Benchmark hub: https://github.com/axiomorph-research/benchmarks
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- Contacto: evals@axiomorph-research.org y feedback@axiomorph-research.org
- X: https://x.com/Axiomorph_AI
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
- Datasets de evaluacion citados: https://huggingface.co/datasets/allenai/ai2_arc, https://huggingface.co/datasets/cais/mmlu, https://huggingface.co/datasets/Rowan/hellaswag, https://huggingface.co/datasets/openai/openai_humaneval, https://huggingface.co/datasets/google-research-datasets/mbpp, https://huggingface.co/datasets/openai/gsm8k
