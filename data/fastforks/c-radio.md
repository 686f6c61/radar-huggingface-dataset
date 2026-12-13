# fastforks/c-radio

## Resumen

C-RADIO es una familia de modelos de visión (ViT aglomerativos) desarrollada por NVIDIA, publicada entre 2025 y 2026, que se distribuye aquí a través del repositorio de solo tarjeta `fastforks/c-radio`. No se trata de un modelo de lenguaje, sino de un backbone de extracción de características visuales: recibe una imagen RGB y devuelve tanto tokens densos por parche como un embedding resumen de la imagen completa. La versión v3 se destila de tres profesores (CLIP, SigLIP 2, DINOv2 y SAM), mientras que la v4 lo hace a partir de SigLIP 2-g, DINOv3-7B y SAM 3.

La relevancia de este repositorio es doble. Por un lado, agrupa en un único punto de acceso las variantes ViT-B, L, H, g y SO400M con verificación SHA-256 de los pesos originales de NVIDIA. Por otro, documenta el rendimiento de tres backends (`portable`, `kernels` y el original) en una GPU de consumo (RTX 5060 Ti de 16 GB), con mejoras de velocidad de hasta 4,2x y reducciones de memoria de hasta 3x respecto a la implementación de referencia.

El modelo base usa parches de 16 píxeles y admite entradas de cualquier tamaño hasta 2048 px (probado hasta 3000x4000), lo que lo hace adecuado para tareas de visión densa donde la resolución importa. La licencia NVIDIA Open Model License permite uso comercial, aunque el código de este repositorio se publica bajo Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) aglomerativo con parche 16, tokens densos y embedding resumen |
| Parámetros totales | no disponible (variantes ViT-B, L, H, g y SO400M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de cualquier H x W >= 1, probado hasta 3000x4000 |
| Tipos de cuantización | fp16 (probado); fp32 en la implementación original; otras no disponibles |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | NVIDIA Open Model License (pesos); Apache-2.0 (código del repositorio) |
| Formato de pesos | safetensors (pesos originales de NVIDIA, no alojados en este repo) |

## Arquitectura y entrenamiento

La familia C-RADIO emplea una arquitectura ViT con parche de 16 píxeles que produce simultáneamente `last_hidden_state` (tokens densos por parche), `pooler_output` (embedding resumen de la imagen) y `hidden_states`. El entrenamiento es de tipo aglomerativo por destilación: la v3 destila de tres profesores (DFN CLIP ViT-H/14, SigLIP 2, DINOv2-g y SAM ViT-H), mientras que la v4 lo hace de SigLIP 2-g, DINOv3-7B y SAM 3. Los datos de entrenamiento son el NV-CC-Img-Text-Dataset de NVIDIA (700 millones de imágenes web), que no se distribuye públicamente.

La innovación práctica del repositorio `fastforks` no está en el modelo, sino en la implementación: ofrece tres backends (original, `portable` y `kernels`) que reproducen el comportamiento del código de NVIDIA usando la VisionTransformer de timm más un recorrido propio, sin vendorizar código de NVIDIA. El backend `kernels` aplica kernels optimizados para CUDA y logra aceleraciones de 2,3x a 4,2x sobre el original, con una reducción de memoria pico de aproximadamente 3x en las variantes grandes.

## Capacidades

- Extracción de características visuales densas: devuelve un token por parche de 16x16 píxeles, útil para segmentación, detección y tareas densas.
- Embedding resumen de imagen completa (`pooler_output`) para clasificación, recuperación o búsqueda por similitud.
- Soporte de resolución variable: cualquier H x W >= 1, con redimensionado o padding interno; probado hasta 3000x4000.
- Compatibilidad con tres backends de ejecución: `original`, `portable` y `kernels`.
- Verificación de integridad de pesos mediante SHA-256 contra los ficheros originales de NVIDIA.
- No soporta tool calling, agentes, generación de texto, razonamiento ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Segmentación semántica y detección de objetos: los tokens densos por parche permiten alimentar cabezas de segmentación o detección sin necesidad de un backbone adicional, aprovechando la destilación desde SAM y DINOv2.
- Búsqueda y recuperación de imágenes: el `pooler_output` sirve como embedding de imagen para índices vectoriales en sistemas de búsqueda visual o deduplicación de catálogos.
- Clasificación de imágenes de alta resolución: al admitir entradas de hasta 3000x4000, se puede usar en inspección industrial o imágenes médicas donde el detalle fino es crítico.
- Preprocesamiento para pipelines multimodal: las características visuales pueden alimentar un LLM o un modelo de captioning como extractor congelado.
- Control de calidad en producción: con el backend `kernels` y una RTX 5060 Ti de 16 GB, se puede desplegar la variante v3-b con 1,36 ms por imagen a 224x224, adecuado para líneas de inspección en tiempo real.
- Investigación en destilación y representaciones visuales: la familia v3/v4 permite comparar el efecto de distintos profesores (CLIP, SigLIP 2, DINOv2, SAM 3) sobre las mismas arquitecturas.
- Análisis de imágenes satelitales o aéreas: la resolución variable y el bajo consumo de memoria de la variante v3-b (1,7 GiB pico a 3000x4000) facilitan el procesamiento de teselas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, ImageNet, etc.) en la información disponible. Sí se documentan métricas de velocidad y memoria medidas en una RTX 5060 Ti de 16 GB con entradas sintéticas de 224x224:

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|
| c-radio-v3-b | 6,31 | 3,04 | 1,36 | 4,2x | 217 / 246 |
| c-radio-v3-g | 58,0 | 14,6 | 10,7 | 2,8x | 2266 / 2308 |
| c-radio-v3-h | 34,5 | 8,90 | 7,43 | 2,3x | 1289 / 1308 |
| c-radio-v3-l | 16,8 | 5,53 | 3,28 | 3,3x | 648 / 686 |
| c-radio-v4-h | no disponible | 8,91 | 7,40 | 2,3x | 1286 / 1308 |
| c-radio-v4-so400m | no disponible | 6,22 | 4,14 | 2,8x | 861 / 906 |

Memoria pico a 3000x4000 en fp16 (portable, RTX 5060 Ti 16 GB): v3-b 1,7 GiB asignados / 2,0 reservados; v3-g 4,8 / 5,4; v3-h 3,5 / 3,9; v3-l 2,5 / 2,8; v4-h 3,4 / 4,0; v4-so400m 2,7 / 3,3.

## Requisitos de hardware

- VRAM estimada: desde 217 MiB (v3-b, 224x224, portable) hasta 2,3 GiB (v3-g, 224x224, portable); a 3000x4000, entre 1,7 y 4,8 GiB según variante.
- GPU recomendadas: RTX 5060 Ti 16 GB es la GPU de referencia probada; cualquier GPU con al menos 6 GB de VRAM puede ejecutar las variantes pequeñas. Para las variantes g y h a alta resolución se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, todas las variantes probadas caben en una RTX 5060 Ti de 16 GB, incluso a 3000x4000.
- Opciones de despliegue: el repositorio `fastforks` con backends `portable` y `kernels`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- Latencia y throughput: 1,36 ms por imagen a 224x224 con kernels en v3-b; 10,7 ms en v3-g. El tiempo de carga y primera llamada está documentado en la model card pero truncado en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C-RADIO (v3/v4) | ViT aglomerativo | no disponible (B/L/H/g/SO400M) | hasta 2048 px, probado 3000x4000 | NVIDIA Open Model License | Pesos en repos de NVIDIA; tarjeta en fastforks |
| DINOv2 | ViT auto-supervisado | ViT-S/B/L/g | resolución fija típica 518 px | Apache-2.0 (código), licencia propia de pesos | Hugging Face |
| SigLIP 2 | ViT + texto | So400m y otros | resolución variable | Apache-2.0 / licencia propia | Hugging Face |
| CLIP (DFN) | ViT + texto | ViT-H/14 y otros | 224 px típico | MIT (código), pesos con condiciones | Hugging Face |

C-RADIO se diferencia por combinar destilación de varios profesores en un único backbone y por admitir resoluciones muy altas con memoria contenida. DINOv2 y SigLIP 2 son alternativas más establecidas y con más benchmarks públicos, pero no ofrecen la misma flexibilidad de resolución ni la verificación de integridad de pesos de este repositorio.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: solo la tarjeta del modelo. Es necesario descargar los ficheros originales de NVIDIA y verificar el SHA-256.
- No se han publicado benchmarks de calidad en la información disponible; no se puede evaluar su rendimiento frente a DINOv2 o SigLIP 2 sin pruebas propias.
- El modelo es exclusivamente visual: no procesa texto, no genera lenguaje y no soporta tool calling ni agentes.
- Los datos de entrenamiento (NV-CC-Img-Text-Dataset, 700 M imágenes) no se distribuyen, lo que limita la auditoría de sesgos y la reproducibilidad.
- Riesgo de sesgos heredados de los profesores (CLIP, SigLIP 2, DINOv2, SAM) y de los datos web de NVIDIA; no se documentan evaluaciones de sesgo.
- La licencia NVIDIA Open Model License permite uso comercial según la model card, pero el repositorio se marca como "research-use package"; conviene revisar los términos antes de producción.
- El backend `kernels` requiere CUDA y está probado en una única GPU (RTX 5060 Ti); el rendimiento en otras arquitecturas no está documentado.
- La información sobre tiempos de carga y primera llamada está truncada en la tarjeta, por lo que no se puede dar una cifra fiable de latencia en frío.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/c-radio
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Pesos originales C-RADIOv3-B: https://huggingface.co/nvidia/C-RADIOv3-B
- Pesos originales C-RADIOv3-H: https://huggingface.co/nvidia/C-RADIOv3-H
- Pesos originales C-RADIOv3-L: https://huggingface.co/nvidia/C-RADIOv3-L
- Pesos originales C-RADIOv3-g: https://huggingface.co/nvidia/C-RADIOv3-g
- Pesos originales C-RADIOv4-H: https://huggingface.co/nvidia/C-RADIOv4-H
- Pesos originales C-RADIOv4-SO400M: https://huggingface.co/nvidia/C-RADIOv4-SO400M
- Evidencia de licencia (v3-B): https://huggingface.co/nvidia/C-RADIOv3-B/blob/44653a0482cf460bb4f12595fc3cc3dfecc403d1/README.md
- Evidencia de licencia (v4-SO400M): https://huggingface.co/nvidia/C-RADIOv4-SO400M/blob/c0457f5dc26ca145f954cd4fc5bb6114e5705ad8/README.md
- Hashes completos en card.toml: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/c_radio/card.toml
