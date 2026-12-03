# Mannyking/embeddinggemma-2-coreml

## Resumen

EmbeddingGemma 2 Core ML es una conversión a Core ML del checkpoint multimodal oficial `google/embeddinggemma-2` (744 M de parámetros), publicada por el usuario Mannyking. Su propósito es ejecutar la generación de embeddings de texto, imagen, vídeo y audio íntegramente en dispositivo sobre Apple Silicon (iPhone, iPad y Mac), sin depender de servicios en la nube ni de frameworks de Python en tiempo de inferencia. Se distribuye como tres `.mlpackage` FP16 multifunción que comparten pesos: un backbone de texto, un codificador visual y un codificador de audio.

La relevancia de esta conversión reside en que el backbone funciona de forma autónoma como embedder de texto de hasta 8.192 tokens, por lo que un desarrollador puede integrar búsqueda semántica o recuperación de información en una app iOS/macOS sin cargar los paquetes de visión ni de audio. Los tres paquetes comparten un único fichero de pesos deduplicado, lo que reduce el espacio en disco y permite seleccionar solo las modalidades necesarias.

El modelo base es un encoder de la familia Gemma orientado a embeddings (no un modelo generativo), con salida de 768 dimensiones L2-normalizada y truncamiento Matryoshka opcional a 512, 256 y 128 dimensiones. La conversión mantiene una fidelidad prácticamente exacta frente a PyTorch en FP32 (coseno de 1.000000 en el backbone y ≥ 0.999867 en los codificadores de medios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Gemma 2) multimodal con backbone compartido y encoders de visión y audio; empaquetado Core ML multifunción |
| Parametros totales | 744 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens de texto (tiers `s128`, `s512`, `s2048`, `s4096`, `s8192`) |
| Tipos de cuantizacion | FP16 en pesos con FP32 en RMSNorm, RoPE, pooling y reducciones; variante INT4 (175,9 MB) disponible en el repo `Mannyking/embeddinggemma-2-text-270m-coreml` |
| Idiomas soportados | No disponible (la model card no detalla cobertura lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlpackage` (Core ML multifunción), compilable a `.mlmodelc`; tokenizer y processor en ficheros de configuración aparte |

## Arquitectura y entrenamiento

El modelo base `google/embeddinggemma-2` es un encoder derivado de la familia Gemma 2, adaptado para producir embeddings densos en lugar de texto generativo. La salida del backbone es un vector de 768 dimensiones L2-normalizado, con soporte de truncamiento Matryoshka (512, 256, 128) que corta las dimensiones iniciales y renormaliza, lo que permite ajustar el coste de almacenamiento y búsqueda a costa de granularidad. Los codificadores de medios proyectan imagen y audio a 512 dimensiones de "soft tokens" que el backbone consume junto con los tokens de texto, habilitando embeddings multimodales en un espacio compartido.

La conversión a Core ML no reentrena el modelo: transforma los pesos a FP16 y mantiene en FP32 las operaciones sensibles (RMSNorm, RoPE, pooling y reducciones) para preservar la fidelidad numérica. Cada paquete se publica como bundle multifunción con varios "tiers" estáticos (longitudes de secuencia fijas para texto, número de parches para visión y número de tramas mel para audio), lo que permite a Core ML compilar grafos especializados por longitud y evitar recompilaciones en tiempo de ejecución. El preprocesado (tokenización, parcheado de imagen, muestreo de fotogramas de vídeo y extracción de log-mel a 16 kHz) queda fuera de los paquetes y debe implementarse en la app.

## Capacidades

- Generación de embeddings de texto con ventana de hasta 8.192 tokens mediante el backbone autónomo.
- Embeddings de imagen a partir de parches (`v70`, `v140`, `v280`, con 630, 1.260 y 2.520 parches respectivamente).
- Embeddings de vídeo mediante muestreo de fotogramas y el codificador visual.
- Embeddings de audio a partir de espectrogramas log-mel de 16 kHz (`a8`, `a16`, `a30`, con 816, 1.632 y 3.024 tramas mel).
- Embeddings multimodales en un espacio compartido (texto, imagen, vídeo y audio), aptos para búsqueda cruzada entre modalidades.
- Truncamiento Matryoshka a 512, 256 y 128 dimensiones con renormalización.
- Ejecución en dispositivo sobre Metal GPU con compute units `ALL` en Apple Silicon.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica local en apps iOS/macOS: el backbone `s512` (15,2 ms, 494 MB) indexa y consulta documentos en el dispositivo sin enviar datos a un servidor, adecuado para notas, correo o bases de conocimiento personales.
- Recuperación aumentada (RAG) offline: con `s2048` o `s4096` se embeben fragmentos largos de documentación y se recuperan por similitud coseno, manteniendo la privacidad del corpus.
- Búsqueda visual en la fototeca: el codificador `v140` (24,4 ms, 448 MB) genera embeddings de imágenes que se comparan con consultas de texto en el mismo espacio vectorial.
- Clasificación y deduplicación de audio: el codificador `a8` (15,4 ms, 424 MB) embebe clips cortos para agrupar grabaciones similares o detectar duplicados en una biblioteca musical o de podcasts.
- Moderación y filtrado de contenido multimodal: combinando visión y backbone (`v280` + `s512`, 647 MB) se detectan imágenes similares a material ya marcado, sin salir del dispositivo.
- Indexación de vídeo para resúmenes o capítulos: muestreando fotogramas y usando el codificador visual se construye un índice temporal que permite saltar a escenas relevantes por consulta textual.
- Recomendación de contenido en el borde: los embeddings de 768 dimensiones (o truncados a 128) se almacenan en un índice vectorial local y se comparan con el perfil del usuario en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, MTEB, etc.) en la información disponible. La model card sí aporta métricas de latencia, huella de memoria y fidelidad frente a PyTorch:

| Modelo / combinacion | Tier(s) | Latencia (GPU) | Huella fisica pico | Coseno vs. PyTorch F32 |
|---|---|---:|---:|---:|
| Backbone | `s128` | 9,6 ms | 452 MB | 1,000000 |
| Backbone | `s512` | 15,2 ms | 494 MB | 1,000000 |
| Backbone | `s2048` | 57,3 ms | 934 MB | 1,000000 |
| Backbone | `s4096` | 158,0 ms | 1,9 GB | 1,000000 |
| Backbone | `s8192` | 512,4 ms | 5,6 GB | 1,000000 |
| Vision | `v70` / `v140` / `v280` | 12,0 / 24,4 / 53,5 ms | 404 / 448 / 536 MB | 0,999987–0,999993 |
| Audio | `a8` / `a16` / `a30` | 15,4 / 19,4 / 25,5 ms | 424 / 459 / 510 MB | 0,999867–0,999989 |
| Vision + Backbone (E2E) | `v280` + `s512` | — | 647 MB | 0,999984 |
| Audio + Backbone (E2E) | `a8` + `s512` | — | 552 MB | 0,999999 |
| Audio + Backbone (E2E) | `a30` + `s2048` | — | 1,0 GB | 0,999990 |

## Requisitos de hardware

- Plataforma: iOS/iPadOS 18 o macOS 15 y superiores (requisito de los bundles Core ML multifunción); ejecución en Metal GPU con compute units `ALL` sobre Apple Silicon.
- Tamaño en disco: backbone 521 MB, visión 329 MB, audio 561 MB; total del repo 1,5 GB.
- Memoria: el backbone `s128` y `s512` caben holgadamente en iPhone; `s2048` (934 MB) también es viable en móvil; `s4096` (1,9 GB) y `s8192` (5,6 GB) se recomiendan para iPad Pro o Mac.
- GPU: no se especifican modelos concretos de GPU de escritorio; el destino son los chips Apple Silicon (M-series y A-series). No hay soporte para CUDA, ROCm ni consumer GPU de NVIDIA o AMD.
- Despliegue: Core ML (`coremltools`, `xcrun coremlcompiler`); no aplican vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.mlpackage` es exclusivo del ecosistema Apple.
- Latencia: entre 9,6 ms (`s128`) y 512,4 ms (`s8192`) para el backbone en GPU; los codificadores de medios oscilan entre 12,0 y 53,5 ms según tier. El throughput no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| EmbeddingGemma 2 Core ML (este) | 744 M | 8.192 tokens | Texto, imagen, vídeo, audio | Apache 2.0 | Core ML, Apple Silicon |
| `google/embeddinggemma-2` (original) | 744 M | 8.192 tokens | Texto, imagen, vídeo, audio | Apache 2.0 | PyTorch / safetensors |
| `Mannyking/embeddinggemma-2-text-270m-coreml` | 270 M (variante texto) | ≤ 512 tokens | Texto | Apache 2.0 | Core ML, Apple Silicon, INT4 175,9 MB |

La comparación con otros embedders de la misma categoría (por ejemplo, modelos de la familia BGE o E5) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni agentes; solo genera embeddings.
- La model card no documenta sesgos, cobertura idiomática ni tasas de alucinación; al ser un encoder, el riesgo de alucinación se traslada al sistema que consuma los embeddings (por ejemplo, un RAG mal calibrado).
- Dependencia estricta de iOS/iPadOS 18 y macOS 15 o superiores; no funciona en versiones anteriores ni en plataformas no Apple.
- El preprocesado (tokenización, parcheado, muestreo de vídeo, log-mel) debe implementarse fuera de los `.mlpackage`; errores en esa capa degradan la calidad de los embeddings sin aviso del modelo.
- Los tiers son estáticos: secuencias más largas que el tier elegido requieren usar un tier superior o truncar, con el coste de memoria y latencia asociado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint base `google/embeddinggemma-2` y de los datos de entrenamiento originales antes de desplegar en producción.
- El repo tiene un único "like" y 53 descargas en el momento de la consulta; es una conversión de un tercero, no una publicación oficial de Google, por lo que la garantía de mantenimiento es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Mannyking/embeddinggemma-2-coreml
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio GitHub con scripts de conversión y suites de verificación: https://github.com/Mannyking/embeddinggemma-2-coreml
- Variante texto 270M en INT4: https://huggingface.co/Mannyking/embeddinggemma-2-text-270m-coreml
