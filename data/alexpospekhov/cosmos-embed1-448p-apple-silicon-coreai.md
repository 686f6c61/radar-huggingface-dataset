# alexpospekhov/Cosmos-Embed1-448p-Apple-Silicon-CoreAI

## Resumen

Cosmos-Embed1-448p-Apple-Silicon-CoreAI es una conversión híbrida para Apple Silicon del modelo nvidia/Cosmos-Embed1-448p-anomaly-detection, publicado por el usuario alexpospekhov. Se trata de un encoder multimodal de 1,20B de parámetros (EvaViTG a 448p con QFormer y torre de texto) orientado a recuperación visual de anomalías industriales, es decir, generar embeddings de imagen y de texto en un mismo espacio de 768 dimensiones para tareas de feature extraction y detección de anomalías.

La relevancia de esta conversión radica en que separa las dos ramas en grafos estáticos de Core AI: la torre de texto se ejecuta íntegramente en la Apple Neural Engine (ANE) de 16 núcleos con una latencia mediana de 3,01 ms y 0 % de uso de GPU, mientras que la rama de visión de 1,0B se ejecuta en la GPU Metal de Apple Silicon. El paquete ocupa 2,4 GB e incluye bundles compilados .h15c.aimodelc, tokenizer JSON y vocab.txt con verificación SHA256SUMS.

El modelo está pensado para despliegue on-device en equipos Apple Silicon (probado en M3 Max con 48 GB de memoria unificada, macOS 27.3 y coreai-core 1.0.0), lo que permite realizar búsqueda y clasificación de anomalías visuales sin conexión a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EvaViTG (vision encoder) + QFormer + text encoder, multimodal embedding |
| Parametros totales | 1,20B (1,0B rama de vision + torre de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto fija [1, 64, 768] inputs_embeds; imagen fija 448x448) |
| Tipos de cuantizacion | FP16 (ANE y GPU), grafos estaticos Core AI |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | .h15c.aimodelc (Core AI), tokenizer JSON, vocab.txt |
| Dimension de embedding | 768 |
| Tamano del repo | 2,4 GB |
| Libreria | coreai |

## Arquitectura y entrenamiento

El modelo base es un encoder de visión EvaViTG a resolución 448p con un módulo QFormer y una torre de texto, que proyecta imagen y texto a un espacio común de embeddings de 768 dimensiones. La conversión mantiene las dos ramas como grafos estáticos independientes de Core AI: la torre de texto (171,8 MB en FP16) se compila para ANE y la rama de visión con QFormer (2.186,1 MB en FP16) se compila para GPU Metal. La entrada de texto son `inputs_embeds` de forma [1, 64, 768] con `attention_mask` [1, 64]; la entrada de imagen es `frame_rgb` de forma [1, 3, 448, 448] en FP16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. Durante el porting se corrigió un bug silencioso de NaN provocado por la meta-inicialización de transformers 5.27.0 sobre buffers `persistent=False`, que ponía a cero `normalization_mean` y `normalization_std`; restaurar las constantes estándar de normalización ImageNet recuperó una paridad coseno de 0,999975. También se sustituyeron llamadas a einops y se eliminaron imports obsoletos de pruning de transformers antes de exportar con coreai-torch 0.4.4.

## Capacidades

- Generación de embeddings multimodales de imagen y texto en un espacio común de 768 dimensiones.
- Feature extraction para recuperación visual (image-text retrieval) y detección de anomalías industriales.
- Procesamiento de imagen a resolución fija 448x448 y texto con longitud fija de 64 tokens de embedding.
- Ejecución híbrida on-device: torre de texto en ANE (3,01 ms mediana) y rama de visión en GPU Metal (376,00 ms mediana en M3 Max).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings, no generativo).
- Capacidades multilingües: limitado a inglés (`en`).
- Capacidad especial: verificación de paridad numérica frente a un oráculo FP64 (coseno 0,999994 en texto y 0,999975 en visión).

## Casos de uso

- Detección de anomalías en líneas de fabricación: el modelo genera embeddings de imágenes de producto y los compara contra embeddings de referencia para identificar desviaciones; su ejecución on-device en Apple Silicon permite inspección en planta sin enviar imágenes a la nube.
- Recuperación visual por consulta textual: dado un texto descriptivo en inglés, se codifica con la torre ANE (3,01 ms) y se busca la imagen más cercana en un índice de embeddings de 768 dimensiones, útil para catálogos industriales o archivos de inspección.
- Clasificación zero-shot de defectos: comparando el embedding de una imagen 448p con embeddings de texto de clases de defecto, se obtiene una clasificación sin entrenamiento adicional.
- Indexación y búsqueda de vídeo/fotograma en archivos de vigilancia industrial: la rama de visión a 376 ms por fotograma en M3 Max permite procesar lotes de imágenes en local para construir índices de recuperación.
- Control de calidad en dispositivos móviles o portátiles Apple: al ejecutarse con Core AI y la ANE, se puede integrar en aplicaciones macOS/iOS para inspección asistida en campo sin conectividad.
- Filtrado previo en pipelines de visión por computador: usar los embeddings como representación compacta de 768 dimensiones para alimentar clasificadores ligeros o sistemas de clustering de anomalías en producción.

## Benchmarks y rendimiento

Datos medidos en Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) con coreai-build 3610.5.4 y verificados contra un oráculo FP64 independiente:

| Rama | Destino | Tamano (MB) | Mediana (ms) | Coseno FP64 |
|---|---|---|---|---|
| Text encoder | ANE FP16 | 171,8 | 3,01 | 0,999994 |
| Vision 448p + QFormer | GPU FP16 | 2.186,1 | 376,00 | 0,999975 |

Latencia p10 en el mejor caso: 2,62 ms para Text ANE (1 región ANE fusionada, 49,04 dB SNR) y 345,51 ms para Vision 448p GPU (43,01 dB SNR, 46 MB IOAccelerator, 0 B swap).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 2,4 GB; la rama de visión en FP16 pesa 2.186,1 MB y la de texto 171,8 MB, por lo que se recomienda al menos 8 GB de memoria unificada para cargar ambos grafos con margen.
- GPU recomendadas: Apple Silicon con GPU Metal y ANE de 16 núcleos; probado en Apple M3 Max (48 GB). No hay soporte para GPU NVIDIA/AMD en esta conversión (depende de Core AI y Metal).
- Cabe en GPU consumer: sí, en equipos Apple Silicon (M-series); no está pensado para GPUs consumer NVIDIA.
- Opciones de despliegue: runtime Core AI (`coreai.runtime.AIModel`, `coreai-core 1.0.0`), con `USE_OS_COREAI=1` en M3 Max h15c y macOS 27.3+. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: texto 3,01 ms mediana (ANE), visión 376,00 ms mediana por imagen 448p (GPU Metal) en M3 Max; throughput de visión aproximado de 2,6 imágenes/s en ese equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos-Embed1-448p-Apple-Silicon-CoreAI | 1,20B | Texto 64 tokens, imagen 448x448 | Texto 3,01 ms ANE, visión 376 ms GPU (M3 Max) | nvidia-open-model-license | Hugging Face (coreai) |
| nvidia/Cosmos-Embed1-448p-anomaly-detection | 1,20B | Texto e imagen 448p | no disponible en esta ficha | nvidia-open-model-license | Hugging Face (modelo base) |
| Otros encoders multimodales (p. ej. CLIP/SigLIP) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (encoders multimodales para recuperación y anomalías) no está disponible en la información proporcionada más allá del modelo base NVIDIA.

## Limitaciones y advertencias

- La compilación de la torre de visión EvaViTG de 1,0B para la Apple Neural Engine falló en compilación offline (ANECCompileOffline superó los límites del compilador); por eso la visión se ejecuta en GPU Metal y no en ANE.
- La resolución de entrada es estática en 448x448; no admite otras resoluciones sin recompilar.
- `text_fp16_ane.h15c.aimodelc` espera `inputs_embeds` FP16 de forma [1, 64, 768] generados en host; para codificar texto crudo hay que aportar la tabla de embeddings del tokenizer del modelo base NVIDIA.
- El modelo está orientado a feature extraction y recuperación, no a generación de texto; no soporta tool calling ni razonamiento multi-paso.
- Idioma limitado a inglés (`en`); el rendimiento en otros idiomas no está documentado.
- Licencia NVIDIA Open Model License: revisar las condiciones de uso comercial y redistribución antes de desplegar en producción.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada (es un modelo de embeddings, no generativo).
- Dependencia de versiones concretas: coreai-core 1.0.0, macOS 27.3+, coreai-build 3610.5.4 y M3 Max h15c; otras configuraciones pueden requerir fallback a GPU.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/Cosmos-Embed1-448p-Apple-Silicon-CoreAI
- Modelo base: https://huggingface.co/nvidia/Cosmos-Embed1-448p-anomaly-detection
- Repositorio GitHub: https://github.com/alexpospekhov/cosmos-egm-apple-silicon
- Colección NVIDIA Cosmos y EGM en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-cosmos-and-egm-on-apple-silicon-6b1e414471bfb89b06eb88f0
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- DOI: doi:10.57967/hf/12401
