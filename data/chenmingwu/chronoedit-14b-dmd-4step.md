# ChenmingWu/ChronoEdit-14B-DMD-4step

## Resumen

ChronoEdit-14B-DMD-4step es un transformer de edición de imágenes de 4 pasos desarrollado por ChenmingWu, destilado mediante distribution matching distillation (DMD) a partir de nvidia/ChronoEdit-14B-Diffusers. Resuelve el problema del coste computacional de la edición de imágenes de alta calidad: sustituye el muestreo de 50 pasos con classifier-free guidance (100 evaluaciones de red) por un único muestreo de 4 evaluaciones de red sin guidance, manteniendo un rendimiento cercano al del modelo profesor en los benchmarks GEdit-Bench-EN e ImgEdit.

El checkpoint liberado contiene 16.394.878.784 parámetros en el transformer (formato safetensors, bfloat16), y reemplaza únicamente el transformer del pipeline original; el VAE, el text encoder, el tokenizer y el image encoder son los de nvidia/ChronoEdit-14B-Diffusers. La versión main actual (actualizada el 5 de noviembre de 2026) incorpora anchoring con fuerza 0.3 y prioriza ImgEdit, mientras que la release inicial sin anchoring se conserva en la revisión `cfg5-no-anchor-step200-e72115b9`.

Es relevante ahora porque demuestra que la destilación DMD con anclaje puede llevar un modelo de edición de vídeo/imagen de 14B a régimen de 4 pasos con pérdida acotada de calidad, un paso necesario para desplegar edición de imágenes en producción con latencias y costes de GPU razonables. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (ChronoEditTransformer3DModel) con muestreo LCM-style flow matching; destilado DMD |
| Parametros totales | 16.394.878.784 (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; ventana temporal de 5 frames) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (subcarpeta `transformer`) |
| Modelo base | nvidia/ChronoEdit-14B-Diffusers |
| Tamano del repo | 65.6 GB |
| Pipeline | image-to-image |
| Libreria | diffusers (requiere paquete `chronoedit_diffusers`) |
| Evaluaciones de red (NFE) | 4 (sin classifier-free guidance) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión de 14B (16.394.878.784 parámetros reales) que hereda la arquitectura ChronoEdit de NVIDIA, orientada a edición de imágenes con razonamiento temporal sobre 5 frames (se conserva el último frame como resultado editado). La destilación se realizó con DMD con un fake score entrenable, al estilo de DMD2 / Self-Forcing: el generador se inicializó desde ChronoEdit-14B con su LoRA oficial de destilación a 8 pasos fusionada, con fine-tuning completo, y emplea un sampler de 4 pasos con sigmas [1.0, 0.9375, 0.8333, 0.625] (shift 5 de 1, 0.75, 0.5, 0.25) y re-ruido LCM-style del x0 predicho tras cada paso. La real score es ChronoEdit-14B con CFG 5 y prompt negativo vacío.

La innovación clave es el anchoring: se añade `0.5 * 0.3 * mean((x0 - x0_init)**2)` a la pérdida del generador en el estado de rollout seleccionado, donde el ancla congelada es la inicialización del generador (ChronoEdit-14B con el LoRA de destilación fusionado). El fake score es una copia entrenable de ChronoEdit-14B, entrenada por flow matching sobre las salidas del generador con 4 actualizaciones por cada actualización del generador y un calentamiento inicial solo de crítico. El checkpoint main es el EMA anclado en la iteración 200; el run planificado a 300 iteraciones se interrumpió durante la exportación de la iteración 250.

## Capacidades

- Edición de imágenes guiada por instrucciones en lenguaje natural (image-to-image) a 720p (área 1280x720, lados múltiplos de 16).
- Generación de 5 frames con razonamiento temporal, conservando el último frame como imagen editada.
- Muestreo de 4 pasos sin classifier-free guidance (4 NFE frente a 100 del profesor de 50 pasos con CFG 5).
- Edición de 9 tipos de operaciones evaluadas en ImgEdit (benchmark de edición de imágenes).
- Evaluación en GEdit-Bench-EN (606 ítems) con protocolo VIEScore.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- Capacidades multilingües: no disponibles (el modelo opera sobre instrucciones de edición, sin datos de cobertura idiomática).

## Casos de uso

- Edición de imágenes por lotes en producción: con solo 4 evaluaciones de red por edición, el coste por imagen se reduce aproximadamente 25 veces frente al profesor de 50 pasos con CFG 5, lo que permite procesar catálogos de e-commerce o assets de marketing a escala.
- Retoque interactivo de baja latencia: integrado en una interfaz de edición donde el usuario escribe una instrucción y recibe el resultado en pocos pasos de muestreo, adecuado para iteración rápida sobre variantes.
- Pipelines de generación de contenido para publicidad: edición de imágenes base con instrucciones específicas (cambio de fondo, estilo, objetos) manteniendo la consistencia semántica medida por GEdit SC (5.551 en el release actual).
- Preprocesado de datasets de visión: aumento y modificación controlada de imágenes de entrenamiento mediante instrucciones, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigación en destilación de modelos de difusión: el checkpoint y las revisiones publicadas (inicial sin anchoring y main con anchoring 0.3) sirven como referencia reproducible para estudiar el compromiso entre calidad y número de pasos.
- Edición de frames en contenido audiovisual corto: el pipeline opera sobre 5 frames y conserva el último, lo que permite editar secuencias cortas o keyframes con consistencia temporal.
- Despliegue en infraestructura con GPUs de memoria media-alta: al eliminar CFG y reducir pasos, el presupuesto de cómputo por edición baja drásticamente, facilitando servir el modelo en nodos con una sola GPU de 80 GB en bfloat16.

## Benchmarks y rendimiento

Resultados publicados en la model card. Configuración: 720p (área 1280x720, lados múltiplos de 16), 5 frames, último frame conservado, seed 0, instrucciones crudas sin prompt enhancer. Los jueces son modelos open source (Qwen2.5-VL-72B-Instruct-AWQ para GEdit; ImgEdit-Judge para ImgEdit), por lo que los valores absolutos no son comparables con papers que usan GPT-4.1 / GPT-4o.

| Modelo | NFE | GEdit SC | GEdit PQ | GEdit O | ImgEdit (oficial / lenient) |
|---|---|---|---|---|---|
| ChronoEdit-14B, 50 pasos, CFG 5 | 100 | 5.803 | 7.269 | 5.644 | 3.487 / 3.466 |
| ChronoEdit-14B + LoRA oficial de destilacion a 8 pasos | 8 | 3.621 | 7.589 | 3.637 | 3.444 / 3.457 |
| Release inicial 4 pasos, sin anchoring | 4 | 5.860 | 7.468 | 5.772 | 3.306 / 3.324 |
| Main actual: anchor 0.3, iteracion 200 | 4 | 5.551 | 7.469 | 5.465 | 3.400 / 3.379 |

Analisis pareado con bootstrap al 95% de confianza (medias por ítem, agregación distinta a la tabla): frente al profesor de 50 pasos, GEdit O -0.120 [-0.362, +0.125] sobre 606 pares; ImgEdit -0.103 [-0.195, -0.015] sobre 737 pares con parser lenient. Frente al release inicial sin anchoring: GEdit O -0.338 [-0.518, -0.162]; ImgEdit +0.062 [-0.003, +0.131]. La mejora en ImgEdit no está establecida estadísticamente. El parser oficial de ImgEdit puntúa 651/737 salidas del release actual; el lenient puntúa las 737.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del transformer en bfloat16 ocupan aproximadamente 32.8 GB (16.394.878.784 parámetros x 2 bytes); sumando VAE, text encoder, image encoder y activaciones, se requiere una GPU de 80 GB para el pipeline completo en bfloat16. No se han publicado cifras oficiales de VRAM ni de cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 80 GB de memoria para el pipeline completo sin cuantizar.
- Cabe en consumer GPU: no disponible; con 16.4B parámetros en bfloat16 no cabe en GPUs consumer de 24 GB sin cuantización, y no se documentan pesos GGUF ni cuantizados.
- Opciones de despliegue: `diffusers` con el paquete `chronoedit_diffusers` del repositorio de ChronoEdit (ChronoEditPipeline + ChronoEditTransformer3DModel); requiere `FlowMatchEulerDiscreteScheduler` con `shift=5.0` y `stochastic_sampling=True`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables directamente a este pipeline de difusión).
- Latencia y throughput: no disponibles; la model card solo indica que una edición requiere 4 NFE frente a 100 del profesor.

## Comparativa con modelos similares

| Modelo | Parametros | NFE | GEdit O | ImgEdit (oficial) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChronoEdit-14B-DMD-4step (este) | 16.4B | 4 | 5.465 | 3.400 | Apache 2.0 | Hugging Face (ChenmingWu) |
| ChronoEdit-14B (profesor) | 14B (nominal) | 100 | 5.644 | 3.487 | no disponible en la informacion | Hugging Face (nvidia) |
| ChronoEdit-14B + LoRA oficial 8 pasos | 14B (nominal) | 8 | 3.637 | 3.444 | no disponible en la informacion | Hugging Face (nvidia) |
| Release inicial 4 pasos sin anchoring | 16.4B | 4 | 5.772 | 3.306 | Apache 2.0 | Revision `cfg5-no-anchor-step200-e72115b9` |

La comparativa se limita a las variantes de ChronoEdit documentadas en la model card; no se dispone de datos de otros modelos de edición de imágenes comparables en la información proporcionada.

## Limitaciones y advertencias

- El release actual intercambia rendimiento en GEdit por una estimación puntual mayor en ImgEdit: GEdit O baja 0.307 respecto al release inicial y la mejora de ImgEdit (+0.094 oficial) no está estadísticamente establecida en el análisis pareado.
- Frente al profesor de 50 pasos, la pérdida en ImgEdit es estadísticamente significativa con parser lenient (-0.103, IC 95% [-0.195, -0.015]); en GEdit la diferencia no es concluyente.
- La selección del checkpoint se hizo sobre un cuarto fijo de GEdit-Bench-EN (152 ejemplos) y los benchmarks completos informaron posteriormente la elección de la variante liberada, por lo que no son tests intactos.
- El run planificado a 300 iteraciones se interrumpió durante la exportación de la iteración 250; el checkpoint liberado es la iteración 200.
- Los jueces de evaluación son modelos open source (Qwen2.5-VL-72B-Instruct-AWQ e ImgEdit-Judge), no GPT-4.1/4o, por lo que los números absolutos no son comparables con papers que usan esos jueces.
- El parser oficial de ImgEdit omite 86 de 737 salidas (651/737 puntuadas); el parser lenient cubre las 737. Las omisiones no son juicios ausentes.
- Requiere el paquete `chronoedit_diffusers` y configuración manual del scheduler (sigmas personalizados y re-ruido LCM-style); no funciona como un pipeline estándar de diffusers sin esos ajustes.
- No se documentan sesgos conocidos, cobertura idiomática ni riesgo de alucinación específicos; al ser un modelo de edición de imágenes, los riesgos relevantes son de fidelidad a la instrucción y de generación de contenido no deseado, no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (nvidia/ChronoEdit-14B-Diffusers) debe verificarse por separado; su licencia no se detalla en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChenmingWu/ChronoEdit-14B-DMD-4step
- Modelo base: https://huggingface.co/nvidia/ChronoEdit-14B-Diffusers
- Repositorio ChronoEdit (paquete `chronoedit_diffusers`): https://github.com/nv-tlabs/ChronoEdit
- Revisión del release inicial sin anchoring: `cfg5-no-anchor-step200-e72115b9` (en el mismo repositorio de Hugging Face)
