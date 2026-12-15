# fastforks/clipseg

## Resumen

CLIPSeg es un modelo de segmentación de imágenes guiada por texto desarrollado por Timo Lüddecke y Alexander Ecker (Universidad de Gotinga), presentado en el artículo arXiv:2112.10003 (2022). Combina un codificador CLIP ViT-B/16 congelado con un pequeño decodificador transformer que genera máscaras de segmentación a partir de una indicación textual libre, una caja o un punto. La condición textual se inyecta en el decodificador mediante capas FiLM.

Este repositorio concreto, `fastforks/clipseg`, no aloja pesos: es una model card de un paquete de inferencia experimental llamado fastforks, que descarga los pesos originales de `CIDAS/clipseg-rd64-refined` y los verifica mediante SHA-256. Ofrece tres backends (portable, kernels y TensorRT) con aceleraciones de hasta 5,6x frente al código original en FP32.

La relevancia actual radica en que la segmentación promptable con texto libre permite pipelines de visión por computador sin entrenamiento específico por clase, con un coste computacional muy bajo (menos de 5 ms por imagen de 1024x1024 en GPU consumer).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 congelado + decodificador transformer con condicionamiento FiLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen redimensionada a 352x352) |
| Tipos de cuantizacion | fp16, fp32 (TensorRT en fp16) |
| Idiomas soportados | no disponible (prompts de texto en inglés según el entrenamiento con PhraseCut) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos originales en CIDAS/clipseg-rd64-refined) |

## Arquitectura y entrenamiento

CLIPSeg utiliza un codificador CLIP ViT-B/16 congelado (entrenado por OpenAI con pares imagen-texto web no publicados) y un decodificador transformer ligero que recibe la imagen normalizada a 352x352 junto con el embedding de texto proyectado. La condición textual se aplica mediante capas FiLM (Feature-wise Linear Modulation), lo que permite segmentar cualquier concepto descrito en texto libre sin reentrenamiento.

El decodificador se entrenó sobre PhraseCut, un dataset de máscaras referidas por frases sobre imágenes de Visual Genome. La variante `rd64-refined` usa `reduce_dim=64` y fue refinada respecto al checkpoint base. El artículo original también explora indicaciones visuales (puntos y cajas), aunque este paquete se centra en la modalidad de texto. No se dispone de datos sobre número de tokens de entrenamiento ni sobre uso de RLHF/DPO.

## Capacidades

- Segmentación semántica promptable por texto libre: genera una máscara por prompt que cubre todos los píxeles del concepto nombrado.
- Segmentación promptable por punto y por caja (según la descripción del paquete: "one image plus a point, box or text prompt").
- Salida con máscaras, cajas delimitadoras y puntuaciones de calidad (`boxes`, `scores`, `masks`).
- Resolución de entrada arbitraria (H x W >= 1), redimensionada internamente a 352x352 y reescalada a la imagen original.
- Backends de inferencia: `portable` (PyTorch), `kernels` (kernels personalizados) y TensorRT.
- No es un modelo de generación de texto ni de razonamiento; no soporta tool calling ni agentes.

## Casos de uso

- Segmentación zero-shot en producción: dado un prompt textual ("persona con casco", "coche rojo"), el modelo devuelve la máscara correspondiente sin necesidad de entrenar un detector específico, gracias a la condición FiLM sobre CLIP.
- Anotación automática de datasets: generar máscaras preliminares sobre imágenes nuevas para acelerar el etiquetado humano, con coste de 4,46 ms por imagen de 1024x1024 en el backend portable.
- Edición de imágenes y retoque: aislar objetos por descripción textual para aplicar filtros, reemplazos de fondo o inpainting en pipelines de edición.
- Análisis de imágenes médicas o industriales con prompts descriptivos: localizar regiones de interés descritas en lenguaje natural cuando no existe un modelo específico entrenado.
- Segmentación interactiva en herramientas de anotación: combinar prompts de punto o caja con texto para refinar máscaras en interfaces de etiquetado.
- Automatización de control de calidad visual: detectar y medir áreas de defectos descritos por texto en líneas de inspección, con latencia inferior a 5 ms por imagen en GPU consumer.
- Preprocesado para modelos posteriores: generar máscaras de recorte que alimenten clasificadores, modelos de captioning o pipelines de visión multimodal.

## Benchmarks y rendimiento

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels | TensorRT |
|---|---|---|---|---|---|---|
| clipseg | COCO val2017 (cada 10ª imagen), mIoU clase / prompt (%) | 54,96 / 38,38 | 55,00 / 38,37 | 55,02 / 38,38 | 55,02 / 38,37 | 55,00 / 38,38 |

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), torch 2.14.1+cu130, imagen sintética de 1024x1024:

| Backend | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|
| Original fp32 | no disponible | 346 / 404 |
| Original (fp16) | 15,3 | no disponible |
| Portable | 4,46 | 328 / 356 |
| Kernels | 2,76 | 335 / 362 |
| torch.compile | 3,19 | 348 / 374 |
| TensorRT fp16 (solo red de segmentación) | 1,75 | 464 / 480 |

Tiempos de carga y primera llamada: carga 3,05 s (original), 4,93 s (portable), 4,54 s (kernels); primera llamada 0,02 s (original), 0,29 s (portable), 0,24 s (kernels).

## Requisitos de hardware

- VRAM estimada: aproximadamente 328-480 MiB de memoria pico según backend, suficiente para cualquier GPU con más de 1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; los benchmarks se realizaron en RTX 5060 Ti 16 GB. Funciona en GPU consumer de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU NVIDIA moderna (incluso RTX 3050 o inferiores).
- Opciones de despliegue: paquete `fastforks` con backends portable, kernels y TensorRT; el modelo original puede ejecutarse con la librería `transformers` de Hugging Face (commit `c4c4605f9618`).
- Latencia y throughput: 2,76 ms por imagen de 1024x1024 en backend kernels (5,6x más rápido que el original fp32); 1,75 ms en TensorRT fp16 para la red de segmentación.
- Preparación: compilación con torch.compile en 9,92 s; build ONNX + engine TensorRT en 39,9 s.
- Tamaño de entrada probado: hasta 3000x4000 píxeles en fp16 con 0,7 GiB pico asignado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIPSeg (rd64-refined) | no disponible | imagen redimensionada a 352x352 | mIoU COCO 55,00 / 38,37 | Apache-2.0 | Hugging Face (CIDAS) |
| SAM (Segment Anything) | no disponible | 1024x1024, prompts de punto/caja | no disponible en la información | Apache-2.0 | Meta AI |
| Grounding DINO | no disponible | texto + imagen, detección | no disponible en la información | Apache-2.0 | Hugging Face |
| OWL-ViT | no disponible | texto + imagen, detección | no disponible en la información | Apache-2.0 | Hugging Face |

CLIPSeg se distingue por su bajo coste computacional (menos de 5 ms por imagen) y su capacidad de segmentación semántica por texto libre, frente a enfoques como SAM que requieren prompts visuales o Grounding DINO que produce cajas en lugar de máscaras densas. No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Resolución interna fija de 352x352: objetos pequeños o detalles finos pueden perderse tras el redimensionado.
- Entrenado sobre PhraseCut (Visual Genome), por lo que el vocabulario de prompts está sesgado hacia conceptos presentes en ese dataset; conceptos raros o muy específicos pueden segmentarse mal.
- No se han publicado datos sobre sesgos demográficos o culturales del modelo.
- Riesgo de alucinación de máscaras: el modelo siempre devuelve una máscara para cualquier prompt, incluso si el concepto no está presente en la imagen.
- Licencia Apache-2.0 en el código y en los pesos según la model card, pero el paquete fastforks se marca como "experimental" y de uso en investigación; conviene revisar los términos antes de uso comercial.
- Los pesos no están alojados en este repositorio: se descargan de CIDAS/clipseg-rd64-refined y se verifican por SHA-256, lo que introduce una dependencia externa.
- El modelo no genera texto ni razona: es exclusivamente un segmentador; no debe usarse para tareas de comprensión o generación.
- Idiomas soportados no disponibles: los prompts de texto probablemente funcionan mejor en inglés, dado el entrenamiento con CLIP de OpenAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/clipseg
- Pesos originales: https://huggingface.co/CIDAS/clipseg-rd64-refined
- Código del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original (transformers): https://github.com/huggingface/transformers (commit `c4c4605f9618`)
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Artículo CLIPSeg: https://arxiv.org/abs/2112.10003
