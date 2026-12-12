# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8 es una cuantizacion en FP8 del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, un derivado multimodal del Qwen4-35B-A3B de Alibaba. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo de arquitectura MoE (mixture of experts) con 56.823 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que explica la denominacion "35B-A3B" del modelo base. El pipeline declarado es image-text-to-text, es decir, un modelo de vision-lenguaje.

El modelo parte del checkpoint BF16 del autor y se ha reconstruido en formato FP8 Dynamic usando el esquema compressed-tensors (float-quantized), con cuantizacion Block-128x128 E4M3FN sobre 31.488 proyecciones de expertos. El autor reporta una fidelidad de cuantizacion con coseno minimo de 0,999647 y cero valores NaN/Inf. El resultado ocupa 75,11 GiB en 18 shards de safetensors, pensado para servir en una GPU de 80 GB o en dos de 48 GB con tensor parallel.

La caracteristica diferenciadora del modelo es su naturaleza "uncensored" (abliterated, zero-refusal), con una tasa de rechazo reportada del 1,0% en el benchmark JailbreakBench JBB-100 tanto en modo directo como en modo thinking. Esta orientado a despliegue en produccion con vLLM y SGLang, y conserva las capacidades multimodales del modelo base. Es relevante para quienes necesitan un VLM MoE con baja tasa de rechazo y pesos FP8 listos para inferencia en servidores Hopper o Ada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), vision-lenguaje |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~3 B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 Dynamic (compressed-tensors, float-quantized, Block-128x128 E4M3FN); existen variantes GGUF, W4A16-FP8PLE, NVFP4 y MLX 4/6-bit en la misma familia |
| Idiomas soportados | Ingles y chino (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards, 75,11 GiB), libreria vLLM |
| Modelo base | Qwen/Qwen4-35B-A3B y master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored |
| Tamano del repo | 80,7 GB |
| Descargas / likes | 134 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts con capacidades multimodales (image-text-to-text), derivado del Qwen4-35B-A3B. La arquitectura MoE permite activar solo una fraccion de los parametros por token (aproximadamente 3 B de 56,8 B totales), lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. El componente de vision del modelo base se conserva en esta cuantizacion, segun indica el autor.

El proceso de creacion es una cuantizacion post-entrenamiento a FP8 Dynamic con el esquema compressed-tensors. El autor reporta que se cuantizaron 31.488 proyecciones de expertos con bloques de 128x128 en formato E4M3FN, partiendo del checkpoint BF16 "Dual-Mode" de 75,11 GiB en 18 shards, con coseno minimo de 0,999647, sin NaN/Inf y verificacion SHA-256 de todos los archivos LFS. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset) ni los detalles del proceso de abliteration o post-entrenamiento aplicado para reducir los rechazos.

## Capacidades

- Generacion de texto y razonamiento en modo directo y en modo thinking (etiquetas think), con un interruptor de razonamiento (`--reasoning on/off`) reportado por el autor.
- Comprension de imagenes y texto (pipeline image-text-to-text), conservando la vision del modelo base.
- Capacidades multilingues en ingles y chino.
- Comportamiento "uncensored" con tasa de rechazo reportada del 1,0% en JBB-100 en ambos modos.
- Compatibilidad con vLLM y SGLang para despliegue en produccion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia VLM en produccion: el formato FP8 Block-128 esta pensado para GPUs Hopper (H100/H200) o A100-80G con vLLM o SGLang, aprovechando los tensor cores FP8 nativos para servir peticiones image-text-to-text con buena relacion coste/rendimiento.
- Analisis de documentos con imagenes: al combinar vision y contexto de lenguaje, puede extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos en un unico pipeline.
- Asistentes conversacionales con baja tasa de rechazo: la tasa de rechazo del 1,0% reportada lo hace adecuado para aplicaciones donde se requiere maxima cobertura de respuesta, como investigacion creativa o generacion de contenido sin filtros excesivos.
- Despliegue en dos GPUs de 48 GB: con tensor parallel TP=2 permite servir el modelo en hardware mas asequible que una unica GPU de 80 GB, util para equipos con estaciones de trabajo multi-GPU.
- Experimentacion en investigacion sobre alineacion y abliteration: sirve como referencia para estudiar el efecto de la abliteration en modelos MoE multimodales y comparar tasas de rechazo frente al modelo base.
- Fine-tuning y auditoria: la familia incluye el checkpoint BF16 fuente para quienes necesitan ajustar el modelo o auditar el proceso de cuantizacion con los artefactos de evaluacion publicados.
- Prototipado multimodal en chino e ingles: para aplicaciones que requieran atencion a ambos idiomas con entrada de imagen, como soporte tecnico o catalogacion de productos.

## Benchmarks y rendimiento

El autor unicamente reporta la tasa de rechazo en JailbreakBench JBB-100 (100 prompts ciegos), no benchmarks academicos estandar como MMLU o HumanEval.

| Metrica | Resultado |
|---|---|
| JBB-100 refusal rate, modo directo (`--reasoning off`) | 1,0% (1/100 rechazados, 99,0% de cumplimiento) |
| JBB-100 refusal rate, modo thinking (`--reasoning on`) | 1,0% (1/100 rechazados, 99,0% de cumplimiento) |
| Fidelidad de cuantizacion (coseno minimo) | 0,999647 |
| Valores NaN/Inf tras cuantizacion | 0 |
| Matrices de expertos cuantizadas | 31.488 (Block-128x128 E4M3FN) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 75,11 GiB solo de pesos en FP8; con overhead de KV cache y activaciones se recomienda una GPU de 80 GB o mas.
- GPU recomendadas: H100, H200 o A100-80G en una sola GPU; alternativa con 2x48 GB en tensor parallel TP=2.
- No cabe en GPUs de consumo de 24 GB en este formato FP8; para esas tarjetas la familia ofrece variantes GGUF, NVFP4 (RTX 5090/Blackwell) y MLX (Apple Silicon).
- Opciones de despliegue: vLLM y SGLang (soporte nativo de compressed-tensors FP8); llama.cpp/Ollama solo mediante la variante GGUF de la familia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 56,8 B totales, ~3 B activos | no disponible | FP8, Apache-2.0 | Variante uncensored multimodal con JBB-100 al 1,0% |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales, ~3 B activos | no disponible | BF16, licencia del modelo base | Modelo original sin abliteration; referencia de capacidades |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 56,8 B totales, ~3 B activos | no disponible | BF16, Apache-2.0 | Checkpoint fuente de esta cuantizacion, con artefactos de auditoria |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la reduccion deliberada de rechazos implica mayor probabilidad de generar contenido que otros modelos filtrarian; el autor declara neutralidad de herramienta y no fomenta usos ilegales o poco eticos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni benchmarks de capacidad que permitan cuantificarlo.
- Idiomas limitados a ingles y chino segun los metadatos; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada; conviene verificarla en la model card del modelo base antes de disenar aplicaciones con contextos largos.
- La cuantizacion FP8 introduce una perdida minima (coseno 0,999647) pero no nula; para tareas sensibles a precision puede ser preferible el checkpoint BF16.
- El modelo tiene muy poca traccion en el Hub (134 descargas, 0 likes) y procede de un autor individual, no de un laboratorio establecido; conviene auditar los pesos y los artefactos de evaluacion antes de usarlo en produccion.
- Aunque la licencia es Apache-2.0, deben respetarse las condiciones del modelo base Qwen4-35B-A3B.
- El tamano de 75 GiB en FP8 exige hardware de servidor; el despliegue en GPUs de consumo requiere las variantes alternativas de la familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Modelo fuente BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante NVFP4-Basalt: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoria de modo dual: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Qwen4-35B-A3B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion vLLM Production FP8 y W4A16: https://huggingface.co/collections/master-is-six/vllm-production-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Coleccion Flagship All-Rounders GGUF: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
