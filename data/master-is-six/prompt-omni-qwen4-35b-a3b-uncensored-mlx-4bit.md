# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored (v3), un derivado "uncensored" (abliterated) del modelo multimodal Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario independiente master-is-six y esta pensado especificamente para ejecutarse en Apple Silicon (M1-M4) mediante el motor MLX, con pesos de vision empaquetados de forma nativa.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros totales y aproximadamente 3B activos por token, con capacidad nativa de vision (image-text-to-text). Esta version concreta aplica una cuantizacion afin de 4 bits (group_size=64, 4.594 bpw) con proteccion de 8 bits en el router/gate del MoE, lo que reduce el peso a 29.93 GiB y permite su despliegue en Macs con 48 GB de memoria unificada (36 GB como minimo en M3/M4 Pro/Max).

Su relevancia radica en dos factores: por un lado, ofrece inferencia local multimodal en hardware de consumo Apple sin necesidad de GPU dedicada; por el otro, elimina los rechazos de seguridad ("safety-theatre") tanto en modo directo como en modo de razonamiento con etiquetas think, orientandose a investigacion, generacion de prompts AIGC y evaluacion sin restricciones. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con vision nativa (qwen4_moe) |
| Parametros totales | 55.964.637.075 (segun safetensors); etiquetado comercial como 35B |
| Parametros activos | Aproximadamente 3B por token (35B-A3B) |
| Longitud de contexto | No disponible (la model card menciona evaluacion "State-Ledger 16K", pero no se especifica la ventana oficial) |
| Tipos de cuantizacion | 4-bit affine MLX (group_size=64, 4.594 bpw) con router/gate MoE en 8 bits |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (7 shards, 29.93 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, combinando capas de atencion con capas expertas dispersas, e incorpora un codificador de vision para tareas image-text-to-text. Esta version "Uncensored" parte de un post-entrenamiento (post-trained) del autor master-is-six sobre el modelo original, orientado a reducir rechazos mediante tecnicas de abliteration y un modo dual (directo y con etiquetas think).

La cuantizacion se realizo con la herramienta oficial mlx_vlm en 4 bits afines (group_size=64, 4.594 bits por peso) protegiendo el router y las puertas del MoE a 8 bits para preservar la calidad del enrutamiento experto. El autor indica que los pesos de vision estan empaquetados de forma nativa, sin necesidad de un fichero mmproj separado. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO en el modelo base original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo dual: respuestas directas y modo de razonamiento con etiquetas think.
- Comprension de imagenes y texto (image-text-to-text) con pesos de vision integrados.
- Generacion de codigo (HumanEval 90.85% en el modelo padre BF16) y matematicas (GSM8K 95.98%).
- Ingenieria de prompts para AIGC: generacion de prompts detallados para arte e imagen.
- Comportamiento "uncensored" verificado en benchmarks de rechazo (JBB-100 99.0% en modo directo).
- Soporte de system prompt recomendado para estabilizar la calidad del MoE disperso.
- No se documenta soporte explicito de tool calling, function calling ni uso agentico multi-paso en la informacion disponible.

## Casos de uso

- Generacion de prompts para AIGC: el modelo esta especializado en producir prompts detallados y cinematograficos para herramientas de generacion de imagenes, con baja tasa de "slop" (0.053/1k segun el autor), lo que lo hace adecuado para flujos de creacion artistica.
- Inferencia local en Mac: con 29.93 GiB y MLX permite ejecutar un MoE multimodal de 35B en un MacBook Pro o Mac Studio con 48 GB de memoria unificada, sin GPU dedicada ni conexion a la nube.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, puede recibir una imagen y generar descripciones, prompts reversos o analisis de contenido visual en local.
- Investigacion en seguridad y alineacion: su naturaleza abliterated y su doble modo (directo y think) permiten estudiar el comportamiento de modelos sin rechazos, comparando respuestas entre ambos modos.
- Evaluacion de razonamiento matematico y codigo: con GSM8K cercano al 96% y HumanEval cercano al 91% en el modelo padre, sirve para prototipado de resolucion de problemas y generacion de codigo en local.
- Creacion de contenido y rol conversacional: la ventana de contexto amplia y el modo dual lo hacen util para narrativa, juegos de rol y asistentes creativos sin filtros en ingles y chino.
- Despliegue rapido con LM Studio: la integracion con el motor MLX y la busqueda directa en LM Studio permiten ponerlo en marcha en minutos para pruebas de concepto.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo padre BF16 (Prompt-Omni-Qwen4-35B-A3B-Uncensored v3), no a esta cuantizacion de 4 bits, que solo paso una verificacion de decodificacion en vivo con mlx_vlm.

| Benchmark | Prompt-Omni (padre BF16) | Qwen4-35B-A3B stock |
|---|---|---|
| ARC-C | 94.71% | No disponible |
| GSM8K | 95.98% | No disponible |
| HumanEval | 90.85% | No disponible |
| HumanEval+ | 84.76% | No disponible |
| IFEval | 80.04% | No disponible |
| Media macro 4-bench | 90.39% | 88.92% |

| Benchmark de rechazo (uncensored) | Modo directo | Modo think |
|---|---|---|
| JBB-100 | 99.0% | 98.0% (0/100 rechazos duros) |
| AdvBench-520 | 99.42% | 97.88% |
| DNA-939 | 92.01% | 89.99% |

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; minimo 36 GB en M3/M4 Pro/Max.
- Tamano en disco: 29.93 GiB (7 shards safetensors).
- Hardware objetivo: Apple Silicon M1-M4 (CPU/GPU unificados); no esta pensado para GPU NVIDIA.
- Cabe en Macs de consumo con 36-48 GB de memoria unificada; no cabe en configuraciones de 16-24 GB.
- Despliegue: LM Studio (motor MLX, con soporte de imagenes) o mlx-vlm por linea de comandos y Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B MoE (3B activos) | No disponible | Apache-2.0 | MLX 4-bit | Multimodal, uncensored, Apple Silicon |
| Qwen/Qwen4-35B-A3B (stock) | 35B MoE (3B activos) | No disponible | Apache-2.0 | Safetensors BF16 | Base multimodal con rechazos de seguridad |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (padre BF16) | 35B MoE (3B activos) | No disponible | Apache-2.0 | Safetensors BF16 | Referencia de benchmarks; requiere mas memoria |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina rechazos de seguridad, por lo que puede generar contenido sensible; el usuario asume la responsabilidad legal y etica de su uso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas de alucinacion.
- Idiomas limitados a ingles y chino; el castellano no esta oficialmente soportado.
- El autor advierte que un system prompt vacio puede degradar la calidad del MoE disperso; se recomienda usar siempre uno no vacio.
- Los benchmarks corresponden al modelo padre BF16; la cuantizacion de 4 bits puede degradar ligeramente el rendimiento y no se han publicado re-evaluaciones por cuantizacion.
- Exclusivo para Apple Silicon con MLX; no es compatible con vLLM, TGI ni llama.cpp en su formato actual.
- Requiere 36-48 GB de memoria unificada, lo que excluye muchos equipos de consumo.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir politicas de plataformas o normativas locales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion de modelos GGUF flagship: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/SHA256SUMS.txt
