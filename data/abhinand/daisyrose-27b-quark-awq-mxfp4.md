# abhinand/DaisyRose-27B-Quark-AWQ-MXFP4

## Resumen

DaisyRose-27B-Quark-AWQ-MXFP4 es una versión cuantizada del modelo multimodal DaisyRose-27B de RadixArk, un ajuste fino mediante aprendizaje por refuerzo del modelo base Qwen3.8-27B. Esta variante concreta, publicada por el usuario abhinand, aplica la receta de cuantización MXFP4 con AWQ que AMD empleó para su propio checkpoint del modelo base, con el objetivo de ejecutar DaisyRose en GPUs AMD con el mismo rendimiento y compatibilidad que la release oficial de AMD.

El modelo original es un transformer multimodal de aproximadamente 27 mil millones de parámetros (15.606.149.872 parámetros reales en los pesos safetensors de esta versión cuantizada) que acepta entrada de imagen y texto, mantiene un contexto de 256K tokens y conserva la torre de visión y el tokenizador del modelo base. RadixArk lo entrenó exclusivamente con aprendizaje por refuerzo sobre unas 1.200 tareas de agente de horizonte largo, sin supervisión ni destilación, durante 18 días en 144 GPUs H200.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de razonamiento multimodal afinado con RL puro, una cuantización MXFP4 con escalas E8M0 y grupo 32 pensada para GPUs AMD, y la preservación de la cabeza MTP en FP8 por canal para que la decodificación especulativa siga funcionando en vLLM. El resultado es un checkpoint de 19,4 GB que mantiene las capacidades del modelo original con un coste de memoria notablemente inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), derivado de Qwen3.8-27B, con cabeza MTP para decodificación especulativa |
| Parametros totales | 15.606.149.872 (pesos safetensors de esta versión); el modelo base se describe como 27B |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | MXFP4 con AWQ (pesos MXFP4, grupo 32, escalas E8M0; activaciones MXFP4 dinámicas); torre de visión y lm_head en BF16; cabeza MTP en FP8 por canal; etiqueta 8-bit en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers; pensado para vLLM) |

## Arquitectura y entrenamiento

El modelo base DaisyRose-27B parte de la arquitectura de Qwen3.8-27B: un transformer multimodal con torre de visión, tokenizador y plantilla de chat heredados del modelo original, lo que lo convierte en un reemplazo directo en stacks de inferencia y post-entrenamiento existentes. RadixArk lo entrenó únicamente con aprendizaje por refuerzo, sin ajuste supervisado ni destilación, sobre aproximadamente 1.200 tareas de agente de horizonte largo con sesiones de hasta 1M tokens, durante 18 días en 144 GPUs H200. La cabeza MTP (multi-token prediction) del modelo base se conserva para habilitar decodificación especulativa.

Esta variante cuantizada aplica la receta de AMD Quark 0.13 con AWQ: pesos MXFP4 con micro-escalado OCP (grupo 32, escalas E8M0), activaciones MXFP4 dinámicas y 128 muestras de calibración de 512 tokens del dataset pileval. La torre de visión y el lm_head permanecen en BF16, y la cabeza MTP se guarda en FP8 por canal, requisito de vLLM para cargar checkpoints de estilo AMD y mantener operativa la decodificación especulativa. En tarjetas sin núcleos matriciales FP4, como las Radeon RDNA4, el mismo peso puede ejecutarse con activaciones FP8 (W4A8) sin recuantizar, obteniendo resultados más precisos.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto y produce respuestas razonadas.
- Razonamiento de horizonte largo: entrenado específicamente para tareas de agente de múltiples pasos con sesiones de hasta 1M tokens.
- Codificación y tareas de terminal: mejoras notables en Terminal Bench, DeepSWE y SWE Bench Pro respecto al modelo base.
- Modo thinking: la plantilla del modelo base define un esfuerzo de razonamiento configurable (por defecto xhigh) con etiquetas think.
- Decodificación especulativa mediante cabeza MTP, compatible con vLLM en checkpoints de estilo AMD.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Automatización de tareas de terminal y agentes de código: el modelo puede ejecutar sesiones multi-paso sobre un entorno de terminal con 256K tokens de contexto, lo que permite mantener el estado de un repositorio y sus pruebas a lo largo de una sesión larga; su mejora en Terminal Bench 4.1 (de 5,6 a 12,0) lo hace adecuado para pipelines de agentes de CI/CD.
- Resolución de incidencias en repositorios grandes: con contexto de 256K tokens puede ingerir múltiples archivos y trazas de error en una sola pasada, útil para triaje automatizado de bugs y generación de parches en proyectos de gran tamaño.
- Asistencia en ingeniería de software con razonamiento profundo: el modo thinking con esfuerzo xhigh permite abordar problemas de diseño y depuración que requieren cadenas de razonamiento largas, con la posibilidad de activar decodificación especulativa para reducir latencia.
- Análisis de documentación técnica con imágenes: al ser multimodal, puede procesar diagramas de arquitectura, capturas de pantalla de errores y documentación escaneada junto al texto, adecuado para soporte técnico interno.
- Despliegue en infraestructura AMD: gracias a la cuantización MXFP4 con AWQ y a la compatibilidad con vLLM, puede servirse en GPUs AMD institucionales con un consumo de memoria reducido (19,4 GB de repo), lo que facilita el autoalojamiento en clústeres no NVIDIA.
- Evaluación de modelos de razonamiento en investigación: su licencia Apache-2.0 y su naturaleza de ajuste por RL puro lo hacen útil como referencia para estudiar el efecto del RL sin supervisión en tareas de agente.
- Prototipado en GPUs de consumo con cuantización W4A8: en tarjetas RDNA4 sin núcleos FP4, el mismo checkpoint puede ejecutarse con activaciones FP8, permitiendo pruebas locales de un modelo de 27B en hardware de gama alta de consumo.

## Benchmarks y rendimiento

Los datos de la model card comparan DaisyRose-27B (modelo base sin cuantizar) con otros modelos. No se han publicado resultados específicos de esta variante cuantizada en la información disponible; la model card indica que las puntuaciones BF16 y FP8 del modelo original difieren en menos de un punto en todos los benchmarks donde se ejecutaron ambas.

| Benchmark | DaisyRose-27B | Qwen3.8-27B | Muse Glimmer-30B | Qwen3.6-35B-A3B | MiMo V2.6 Flash | Inkling 2 Small | Beam 1.0 | Muse Spark Open | GPT-6 Luna |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Parámetros activados | 27B | 27B | 30B | 3B | 15B | 17B | 23B | 42B | – |
| Parámetros totales | 27B | 27B | 30B | 35B | 309B | 594B | 501B | 816B | – |
| Terminal Bench 4.1 | 12,0 | 5,6 | 0,5 | 0,0 | **16,1** | 13,0 | 6,4 | 6,6 | 15,2 |
| Terminal Bench 2.1 | 75,5 | 73,0 | 51,7 | 44,9 | **87,6** | 81,3 | 80,1 | 76,4 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 | 4,4 | 0,0 | 67,9 | **72,1** | 43,3 | 60,0 | 66,6 |
| SWE Bench Pro v2 | 94,7 | 91,3 | 80,4 | 73,3 | – | **97,7** | – | 95,0 | – |
| HLE (solo texto) | 34,3 | 33,9 | 22,0 | 22,2 | 35,1 | **44,1** | 34,7 | 43,9 | 38,5 |
| IFBench | **82,4** | 79,5 | 77,0 | 64,4 | – | – | 79,6 | – | – |
| GPQA Diamond | 90,7 | 89,2 | 83,5 | 86,0 | 88,7 | **93,0** | 90,6 | 89,0 | 90,5 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 19,4 GB; con overhead de activaciones y caché KV para 256K tokens, se recomienda al menos 24-32 GB de VRAM para inferencia con contexto moderado, y bastante más para contextos cercanos al máximo.
- GPUs AMD: el checkpoint está diseñado para GPUs AMD con soporte FP4 (por ejemplo, aceleradores Instinct de la generación correspondiente); en tarjetas RDNA4 sin núcleos FP4 puede ejecutarse con activaciones FP8 (W4A8) sin recuantizar.
- GPUs NVIDIA: no se indica compatibilidad explícita en la información disponible; la receta está orientada a hardware AMD.
- Cabe en GPU de consumo: con cuantización W4A8 en RDNA4 es plausible en tarjetas de gama alta de consumo, aunque no se especifican modelos concretos ni cifras de latencia.
- Opciones de despliegue: vLLM (requerido para cargar el checkpoint de estilo AMD y mantener la decodificación especulativa MTP); transformers como librería declarada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal Bench 4.1 | GPQA Diamond | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| DaisyRose-27B (esta variante cuantizada) | 27B | 256K | 12,0 | 90,7 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B | 256K | 5,6 | 89,2 | No disponible | Hugging Face |
| Muse Glimmer-30B | 30B | No disponible | 0,5 | 83,5 | No disponible | No disponible |
| MiMo V2.6 Flash | 15B activos / 309B totales | No disponible | 16,1 | 88,7 | No disponible | No disponible |
| Inkling 2 Small | 17B activos / 594B totales | No disponible | 13,0 | 93,0 | No disponible | No disponible |

## Limitaciones y advertencias

- Esta es una cuantización MXFP4 con AWQ: aunque la model card afirma que las diferencias frente a BF16/FP8 son inferiores a un punto, no se han publicado evaluaciones independientes de esta variante concreta.
- El modelo base se entrenó exclusivamente con RL sobre tareas de agente; puede presentar sesgos heredados de Qwen3.8-27B y de la distribución de tareas de entrenamiento, no documentados en la información disponible.
- Riesgo de alucinación inherente a los modelos de razonamiento de gran tamaño, especialmente en dominios fuera de código y agentes.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del heredado del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B y las condiciones de la release original de RadixArk antes de desplegar en producción.
- El checkpoint está pensado para vLLM en hardware AMD; el despliegue en otras pilas o GPUs puede requerir conversiones adicionales.
- El contexto de 256K tokens implica un consumo de memoria elevado en caché KV; en producción conviene limitar la longitud efectiva o usar técnicas de compresión de contexto.
- El repositorio tiene muy pocas descargas y likes, por lo que carece de validación comunitaria amplia.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/abhinand/DaisyRose-27B-Quark-AWQ-MXFP4
- Modelo base DaisyRose-27B (BF16): https://huggingface.co/RadixArk/DaisyRose-27B
- Variante FP8: https://huggingface.co/RadixArk/DaisyRose-27B-FP8
- Variante NVFP4: https://huggingface.co/RadixArk/DaisyRose-27B-NVFP4
- Variante GGUF: https://huggingface.co/RadixArk/DaisyRose-27B-GGUF
- Borrador DSpark: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de RadixArk: https://www.radixark.com/blog/daisyrose-27b
- Checkpoint de referencia de AMD: https://huggingface.co/amd/Qwen3.8-27B-Quark-AWQ-MXFP4
- Repositorio AMD Quark: https://github.com/amd/Quark
- Paper de SWE Bench Pro v2: https://arxiv.org/html/2611.16289
- Leaderboard de Terminal Bench: https://www.tbench.ai/leaderboard
