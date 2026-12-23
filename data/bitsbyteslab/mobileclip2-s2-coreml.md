# bitsbyteslab/MobileCLIP2-S2-CoreML

## Resumen
MobileCLIP2-S2-CoreML es una conversión a CoreML optimizada para el Apple Neural Engine (ANE) del modelo MobileCLIP2-S2 de Apple, publicada por el usuario bitsbyteslab en Hugging Face. El modelo base es un modelo CLIP compacto (encoder de imagen FastViT-MCi2 y un TextTransformer bidireccional de 12 capas con dimensión de embedding de 512) diseñado para clasificación zero-shot de imágenes y recuperación imagen-texto en dispositivos móviles.

Esta conversión se dirige específicamente a desarrolladores iOS/macOS que necesitan ejecutar CLIP completamente on-device: el paquete ocupa 107,87 MB gracias a una cuantización heterogénea de 8 bits y consigue una residencia del 100 % en el ANE (sin uso de GPU ni CPU), latencias de 5,64 ms para imágenes y 1,48 ms para texto en un iPhone 17 Pro, y un acuerdo Top-1 del 100 % con la referencia PyTorch FP32. Es relevante porque resuelve los problemas típicos de portar modelos CLIP al ANE (colapso de GELU, underflow FP16, outliers de cuantización) con soluciones documentadas y verificadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual encoder: FastViT-MCi2 (imagen) + TextTransformer bidireccional de 12 capas (texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 77 tokens (texto) |
| Tipos de cuantizacion | 8 bits heterogénea (W8A16 por canal en convs 1×1 y Linear de imagen; LUT8 K-Means por grupo de canal g=32 en el tower de texto); FP16 en capas sensibles; INT8 por fila en la tabla de embeddings |
| Idiomas soportados | no disponible (tokenizer CLIP BPE, orientado a inglés) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License, "other") |
| Formato de pesos | CoreML MLProgram precompilado (.mlmodelc) + safetensors (tabla de embeddings INT8) |

## Arquitectura y entrenamiento
El modelo base MobileCLIP2-S2 combina un encoder de imagen FastViT-MCi2 (arquitectura híbrida con bloques MobileOne reparametrizables, RepMixer, convoluciones depthwise 3×3/7×7, SE layers y atención en la etapa 3) con un TextTransformer bidireccional de 12 capas. Ambos proyectan a un espacio compartido de 512 dimensiones, con un logit_scale de 4,023 (exp ≈ 55,87). La conversión no modifica los pesos originales: es una reingeniería para el ANE que incluye reparametrización FP64 de los 131 bloques reparametrizables, plegado de BatchNorm, reescritura de las 66 operaciones GELU como composiciones algebraicas exactas (evitando el colapso de la LUT del ANE, +23 dB), despliegue de LayerScale2d para evitar underflow FP16 (FTZ), atención puramente 4D y pooling EOT estático.

Sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no se ha proporcionado información en la model card; debe consultarse la ficha de apple/MobileCLIP2-S2.

## Capacidades
- Clasificación zero-shot de imágenes mediante similitud coseno entre embeddings de imagen y texto (512 dimensiones).
- Recuperación imagen-texto (image-text retrieval) bidireccional.
- Ejecución 100 % on-device en el Apple Neural Engine (iOS 18+ / macOS 15+), sin dependencia de GPU/CPU.
- Tabla de vocabulario CLIP desacoplada de 49.408 × 512 embeddings (INT8, mapeada con mmap zero-copy) para búsqueda eficiente de textos.
- Preprocesamiento simplificado: entrada ImageType sRGB 256×256 con scale = 1,0 (el factor 1/255 está plegado en el stem).
- Tokenizer CLIP BPE incluido (vocab.json, merges.txt).
- No soporta generación de texto, tool calling ni agentes: es un modelo de embeddings, no un LLM.

## Casos de uso
- Clasificación zero-shot en apps iOS: categorizar fotos del usuario (documentos, productos, escenas) sin servidor, con 5,64 ms por imagen en un iPhone 17 Pro.
- Moderación de contenido on-device: filtrar imágenes sensatas comparándolas contra prompts de texto antes de subirlas, garantizando privacidad al no enviar datos a la nube.
- Búsqueda semántica en galerías fotográficas: indexar la librería de fotos del dispositivo con los embeddings de imagen (43,17 MB) y consultar en lenguaje natural con el tower de texto (1,48 ms por prompt).
- Escaneo y organización de documentos: el propio autor lo verificó con documentos escaneados reales; útil para apps de escáner que clasifican automáticamente facturas, DNI o recibos.
- Etiquetado automático de fotos en tiempo real en la cámara: la latencia baja permite clasificar frames en vivo sin afectar al rendimiento de la UI.
- Deduplicación y agrupado semántico: clustering de embeddings de imagen para organizar colecciones grandes sin backend.
- Accesibilidad: descripción aproximada de escenas para usuarios con discapacidad visual, emparejando la imagen con un conjunto de descripciones candidatas.

## Benchmarks y rendimiento
Datos medidos por el autor en un iPhone 17 Pro físico (A19 Pro, iOS 27.2.1) con 9 imágenes y 10 prompts:

| Metrica | Esta conversión (8 bits) | Referencia FP16 pura |
|---|---:|---:|
| Tamaño desplegable total | 107,87 MB | 198,91 MB |
| Residencia ANE (imagen / texto) | 1174/1174 y 401/401 (100 %) | 1174/1174 y 401/401 (100 %) |
| Compilación en frío / recarga cacheada (img) | 3,14 s / 44,6 ms | 4,10 s / 39,2 ms |
| Compilación en frío / recarga cacheada (txt) | 1,83 s / 17,2 ms | 1,57 s / 15,3 ms |
| RAM (phys_footprint) | +71,8 MB (pico 98,0 MB) | +141,2 MB (pico 155,9 MB) |
| Latencia ANE imagen (vs GPU) | 5,64 ms (6,79 ms) | 5,60 ms (6,84 ms) |
| Latencia ANE texto (vs GPU) | 1,48 ms (4,02 ms, 2,7× más rápido) | 1,60 ms (3,22 ms, 2,0× más rápido) |
| Zero-copy outputBackings | 100 % | 100 % |
| Acuerdo Top-1 zero-shot vs PyTorch FP32 | 100,0 % | — |
| SNR tabla de embeddings | 42,56 dB | — |
| KL(FP32‖ANE) cross-modal | 0,000658 (686× menor que cuantización ingenua) | — |

No se han publicado resultados de benchmarks estándar (ImageNet zero-shot, COCO retrieval, etc.) en la información disponible para esta conversión; consúltese la ficha del modelo base.

## Requisitos de hardware
- Objetivo: Apple Neural Engine en dispositivos con iOS 18+ / macOS 15+ (verificado en iPhone 17 Pro con chip A19 Pro).
- RAM en dispositivo: ~72 MB de footprint adicional (pico de 98 MB) para la versión de 8 bits; ~141 MB para la FP16.
- Almacenamiento: 107,87 MB en total (imagen 43,17 MB, texto 39,22 MB, embeddings 25,47 MB, tokenizer ~1,3 MB).
- No requiere GPU de escritorio ni VRAM: todo el cómputo pesado ocurre en el ANE; la tabla de embeddings se sirve desde CPU host vía mmap.
- Despliegue: CoreML (MLProgram, .mlmodelc precompilado) con MLComputePlan; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia en A19 Pro: 5,64 ms por imagen y 1,48 ms por prompt de texto en estado estacionario; compilación en frío de 3,14 s (imagen) y 1,83 s (texto), con recarga cacheada de ~45 ms y ~17 ms.

## Comparativa con modelos similares
| Modelo | Formato | Tamaño | Objetivo | Licencia |
|---|---|---|---|---|
| bitsbyteslab/MobileCLIP2-S2-CoreML | CoreML ANE (8 bits) | 107,87 MB | iPhone 17 Pro (A19 Pro), 100 % ANE | apple-amlr |
| apple/MobileCLIP2-S2 (base) | PyTorch | no disponible | Investigación / conversión | apple-amlr |
| Referencia FP16 pura (misma conversión) | CoreML ANE | 198,91 MB | Mismo dispositivo | apple-amlr |

No se dispone de datos comparativos directos con otros CLIP móviles (por ejemplo, versiones CoreML de SigLIP o OpenCLIP) en la información proporcionada.

## Limitaciones y advertencias
- Licencia apple-amlr: es una licencia de investigación de Apple con restricciones; revisa el archivo LICENSE antes de cualquier despliegue comercial.
- Verificación limitada: las métricas se auditaron con solo 9 imágenes y 10 prompts; el acuerdo del 100 % Top-1 no garantiza paridad en distribución abierta de imágenes.
- El tower de texto usa un tokenizer CLIP BPE orientado a inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Contexto de texto limitado a 77 tokens, herencia del CLIP original.
- La conversión depende de APIs de iOS 18+/macOS 15+ (MLProgram, MLComputePlan, outputBackings); no es retrocompatible con versiones anteriores.
- Las optimizaciones (GELU algebraico, plegado BN, cuantización heterogénea) son específicas de esta arquitectura; no son transferibles directamente a otros modelos.
- Modelo de embeddings: no genera texto ni razona; no confundir con un LLM.
- Riesgo de alucinación no aplicable en el sentido de generación, pero la clasificación zero-shot puede fallar en clases finas o fuera del dominio de entrenamiento del CLIP original.

## Enlaces
- Ficha del modelo: https://huggingface.co/bitsbyteslab/MobileCLIP2-S2-CoreML
- Modelo base: https://huggingface.co/apple/MobileCLIP2-S2
- Licencia (en el repositorio): https://huggingface.co/bitsbyteslab/MobileCLIP2-S2-CoreML/blob/main/LICENSE
- No se han proporcionado enlaces adicionales (papers, blogs o demos) en la información disponible.
