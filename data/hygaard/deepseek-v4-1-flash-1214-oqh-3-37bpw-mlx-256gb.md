# Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB

## Resumen

DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB es una cuantización comunitaria del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Hygaard en Hugging Face. No se trata de un modelo nuevo, sino de una conversión a formato MLX con cuantización mixta oQh v2 (formato trellis) diseñada específicamente para ejecutarse en Macs con Apple Silicon y 256 GB de memoria unificada.

El objetivo declarado por el autor es mantener la mayor precisión posible en un presupuesto de memoria de 256 GB, dejando espacio suficiente para cuatro peticiones simultáneas de 1M de tokens en el runtime oMLX. El resultado es una cuantización de 3,37 bits por peso (excluyendo las tablas Engram, que se mantienen en FP8/MXFP8), con 26 archivos de pesos que suman 411,10 GiB, de los cuales 188,83 GiB corresponden a las tablas Engram en FP8.

El modelo base es un modelo MoE (Mixture of Experts) multimodal con capacidad image-text-to-text, arquitectura `deepseek_v41` y soporte de MTP (Multi-Token Prediction). Los metadatos del Hub reportan 258.314.847.266 parámetros totales, mientras que la model card menciona 566.591.466.194 parámetros para el conjunto cuantizado (la discrepancia probablemente refleja diferencias entre el conteo de parámetros del checkpoint original y el del modelo convertido, pero no se aclara en la información disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer MoE con MTP y tablas Engram) |
| Parametros totales | 258.314.847.266 (metadatos Hub); 566.591.466.194 citados en la model card para el conjunto cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (soportado en pruebas del autor con oMLX) |
| Tipos de cuantizacion | oQh v2 trellis (T3, T3.5, T6), MXFP8, MXFP4, 8-bit affine, BF16, F32; media de 3,37 bits por peso excluyendo Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 26 archivos, 411,10 GiB totales |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Runtime requerido | oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 40 capas de lenguaje, expertos enrutados (routed experts), expertos compartidos (shared experts), router, tablas Engram y un encoder de visión con proyector. Incorpora MTP (Multi-Token Prediction), una técnica de decodificación especulativa que permite generar varios tokens por paso y que el autor aprovecha para alcanzar picos de throughput. Las tablas Engram son un componente específico de la arquitectura DeepSeek V4.1 que se mantienen en FP8/MXFP8 en esta cuantización por su sensibilidad.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La cuantización sí documenta su proceso: el checkpoint original usa FP4 para los expertos enrutados; el autor midió sensibilidad en las 40 capas y convirtió los expertos enrutados a T3 o T3.5 con oQh v2. Para calibración usó las 128 muestras estándar de oMLX más 56 adicionales (28.672 tokens) que incluyen código Rust, Lean, TypeScript y C++, logs de CI, tracebacks de Python, esquemas JSON y salidas estructuradas.

La asignación de precisión es mixta por componente: expertos enrutados en T3/T3.5 (204,660 GiB), tablas Engram en MXFP8 (188,833 GiB), MTP en MXFP4/BF16/F32/MXFP8 (7,495 GiB), atención en 8-bit affine/BF16/F32/T6 (5,155 GiB), embeddings y salida en BF16 (2,466 GiB), expertos compartidos en T6 (0,990 GiB), encoder de visión en BF16 (0,767 GiB), y proyecciones/norms de Engram, router y otros tensores en BF16/F32/MXFP8.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento multimodal image-text-to-text (entrada de imágenes y texto).
- Generación de código, con énfasis en Python, Rust, Lean, TypeScript y C++ según las muestras de calibración.
- Decodificación especulativa mediante MTP, con picos de hasta 187,09 tokens/s en un prompt Python de 1K con 8K de salida.
- Soporte de contextos largos de hasta 1M de tokens, con pruebas de cuatro peticiones simultáneas de 1M en oMLX.
- Capacidad de agentes y razonamiento multi-paso: no confirmada explícitamente en la información disponible, pero plausible dado el tipo de modelo; se indica como no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de repositorios completos en local: con 1M de tokens de contexto, el modelo puede ingerir un repositorio mediano y responder preguntas sobre arquitectura, dependencias o bugs sin fragmentar el código. Es adecuado porque el contexto largo evita técnicas de retrieval complejas en fases exploratorias.
- Asistencia de programación en Mac de 256 GB: el modelo cabe en memoria unificada y permite autocompletado y generación de código con MTP para reducir latencia. Los picos de 187 tokens/s en prompts Python lo hacen viable para tareas interactivas.
- Procesamiento de documentación técnica con imágenes: al ser image-text-to-text, puede analizar diagramas de arquitectura, capturas de errores o esquemas junto con texto explicativo, útil en soporte técnico y revisión de documentación.
- Análisis de logs de CI y tracebacks: las muestras de calibración incluyen logs de CI y tracebacks de Python, lo que sugiere buen rendimiento en tareas de diagnóstico de fallos en pipelines.
- Generación de salidas estructuradas: la calibración incluye esquemas JSON y salidas estructuradas, por lo que es adecuado para extracción de información y generación de JSON validable en pipelines de datos.
- Investigación y experimentación local sin nube: al ser una cuantización MLX con licencia MIT, permite a investigadores con Apple Silicon probar un modelo de gran escala sin depender de APIs externas ni de GPUs dedicadas.
- Evaluación de cuantizaciones: el propio repositorio documenta el proceso de cuantización mixta, por lo que sirve como referencia para estudiar el impacto de T3/T3.5/T6 en expertos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento de inferencia en su M5 Ultra con oMLX:

| Metrica | Valor |
|---|---|
| Decodificacion single-stream maxima (MTP, prompt Python 1K, salida 8K) | 187,09 tokens/s |
| Throughput combinado, 2 streams de 1M (overlap 165 s) | 96,84 tokens/s |
| Throughput combinado, 4 streams de 1M (overlap 304 s) | 94,35 tokens/s |
| Throughput single-stream en prueba de 1M | 108,72 tokens/s |
| Tokens de entrada por peticion de 1M | 1.040.384 (1.032.192 en cache) |
| Tokens generados por peticion de 1M | 8.192 |
| Uso pico de memoria unificada | 95-96 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 411,10 GiB de pesos en disco; en ejecución requiere una Mac con al menos 256 GB de memoria unificada para dejar margen a cuatro peticiones simultáneas de 1M de tokens (el autor reporta picos del 95-96 % de uso).
- GPU recomendadas: Apple Silicon de gama alta con 256 GB de memoria unificada (el autor usó un M5 Ultra). No es viable en GPUs consumer con VRAM dedicada (RTX 4090 con 24 GB, etc.) por el tamaño del modelo.
- Cabe en consumer GPU: no. Requiere hardware Apple Silicon con 256 GB de memoria unificada.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (requerido por el formato oQh v2 trellis). No se mencionan otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la información disponible; al ser formato MLX, no es directamente compatible con ellas.
- Latencia y throughput estimados: ver tabla de benchmarks. El autor advierte que los 187 tokens/s son un pico y no deben esperarse en todas las peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB | 258.314.847.266 (Hub) / 566.591.466.194 (model card) | 1M | MIT | MLX safetensors | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada. El único punto de comparación explícito es el modelo base sin cuantizar, del que no se detallan especificaciones en este material.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada. Al ser una cuantización de un modelo base, hereda los sesgos del original, que no se documentan aquí.
- Riesgo de alucinación: no cuantificado en la información disponible. La cuantización a 3,37 bits por peso en expertos enrutados puede degradar la calidad respecto al checkpoint original, aunque el autor midió sensibilidad por capa para mitigarlo.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados. El contexto de 1M está validado en pruebas del autor con oMLX, pero el rendimiento a 1M con cuatro streams simultáneos depende de la memoria disponible y de la caché de prefijo.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. No obstante, al ser una cuantización derivada, conviene verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, que no se detalla en la información proporcionada.
- Caveats para producción: requiere oMLX 0.8.6rc2 o superior por el formato oQh v2 trellis; no es compatible con runtimes MLX anteriores ni con vLLM/llama.cpp. El uso de memoria alcanza el 95-96 % en configuraciones de cuatro peticiones de 1M, lo que deja poco margen para picos. El rendimiento de 187 tokens/s es un pico medido en un caso concreto y no una garantía. La discrepancia entre el conteo de parámetros del Hub (258.314.847.266) y el de la model card (566.591.466.194) no se aclara y debe verificarse antes de planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Runtime oMLX 0.8.6rc2: https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
- Grafica de throughput por longitud de contexto: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB/resolve/main/charts/1214-lines-8k.png
- Grafica de tasas por peticion y combinadas: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB/resolve/main/charts/1214-bars-8k.png
