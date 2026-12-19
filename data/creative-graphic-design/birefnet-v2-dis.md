# creative-graphic-design/birefnet-v2-dis

## Resumen

BiRefNet-V2 es un modelo de segmentación de imágenes de primer plano (dichotomous image segmentation) desarrollado por Zheng Peng y contribuidores, y redistribuido en Hugging Face por la organización creative-graphic-design. Combina un backbone DINOv3 con un módulo de refinamiento bilateral de referencia para separar sujetos complejos de fondos intricados y producir máscaras de alta resolución.

El repositorio publicado agrupa nueve checkpoints convertidos al formato `transformers` (safetensors), cubriendo tareas DIS5K, COD y HRSOD, con backbones DINOv3 de distintos tamaños (S+, B, L, H+ y 7B). El checkpoint DIS5K con backbone DINOv3-L es el que cuenta con verificación de paridad numérica frente a la implementación de referencia.

Su relevancia actual radica en que ofrece una alternativa de código abierto (con matices de licencia por el backbone DINOv3) para tareas de recorte y máscara de primer plano de alta precisión, un problema clásico en pipelines de diseño gráfico, edición de imagen y generación de assets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 (vision transformer) con refinamiento bilateral de referencia (BiRefNet-V2) |
| Parametros totales | No disponible de forma explícita; el checkpoint `dis5k_7b` con backbone DINOv3-7B implica del orden de 7B parámetros en el backbone. El repo completo ocupa 37.1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada por defecto 1024×1024 RGB) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente fp32/fp16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No aplica (modelo de imagen); la metadata declara `en` |
| Licencia | `dinov3-license` (el código upstream es MIT; los pesos derivan de DINOv3 y su redistribución queda sujeta a la DINOv3 License, sección 1(b)(i)) |
| Formato de pesos | safetensors (un único `model.safetensors` de 26,950,951,068 bytes para el checkpoint 7B) |

## Arquitectura y entrenamiento

BiRefNet-V2 empareja un backbone DINOv3 (vision transformer preentrenado por Meta) con un módulo de refinamiento bilateral de referencia que combina características semánticas globales con detalles locales finos. El procesador normaliza las imágenes RGB, las redimensiona por defecto a 1024×1024 y convierte los logits de salida en máscaras de probabilidad a resolución completa. La tarea objetivo es la segmentación dicotómica de imagen (DIS), orientada a separar un sujeto de primer plano de un fondo complejo.

El repositorio publica nueve checkpoints convertidos: `dis5k_l`, `cod_l`, `hrsod_duts_l`, `hrsod_hu_l`, `hrsod_dhu_l` (todos con DINOv3-L), `dis5k_s_plus` (DINOv3-S+), `dis5k_b` (DINOv3-B), `dis5k_h_plus` (DINOv3-H+) y `dis5k_7b` (DINOv3-7B). El conjunto de datos declarado es DIS5K. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica destacable es el refinamiento bilateral de referencia sobre características DINOv3 para preservar bordes finos en máscaras de alta resolución.

## Capacidades

- Segmentación de primer plano (foreground-mask segmentation) de alta resolución sobre imágenes RGB.
- Generación de máscaras de probabilidad a resolución completa a partir de logits.
- Recorte de imagen (image cutout) y separación sujeto-fondo en escenas complejas.
- Soporte de múltiples tareas según checkpoint: DIS5K (segmentación dicotómica), COD (camouflaged object detection) y HRSOD (high-resolution salient object detection, variantes DUTS, HU y DHU).
- Entrada configurable mediante procesador (redimensionado por defecto a 1024×1024).
- No dispone de generación de texto, tool calling, capacidades de agente ni multilingüismo (es un modelo de visión puro).

## Casos de uso

- Recorte automático de producto en e-commerce: el modelo genera una máscara de primer plano que se usa para eliminar el fondo de fotografías de producto antes de publicarlas en catálogo, aprovechando su capacidad de separar sujetos de fondos complejos.
- Edición gráfica y composición: en un pipeline de diseño, la máscara predicha se revisa y se usa como canal alfa para componer el sujeto sobre nuevos fondos, gracias a la resolución de salida completa.
- Detección de objetos camuflados: el checkpoint `cod_l` permite localizar objetos ocultos o mimetizados en escenas naturales, útil en aplicaciones de inspección visual y análisis de imagen.
- Segmentación de objetos salientes en alta resolución: los checkpoints `hrsod_*` sirven para extraer el sujeto más prominente en imágenes de gran tamaño, aplicable a pipelines de curaduría de imágenes y thumbnails automáticos.
- Preprocesado para modelos generativos: la máscara de primer plano puede alimentar pipelines de inpainting o edición condicionada, delimitando la región a modificar.
- Automatización de flujos de diseño gráfico: integrado vía `transformers` `from_pretrained`, el modelo puede ejecutarse en lote sobre carpetas de imágenes para generar assets recortados de forma consistente.

## Benchmarks y rendimiento

Los únicos resultados declarados por el autor en el `model-index` son de paridad numérica frente a la implementación de referencia, no de calidad de segmentación:

| Modelo | Tarea | Dataset / fixture | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| BiRefNet-V2 DIS5K DINOv3-L | Foreground-mask segmentation | Tres imágenes RGB fijas 1024×1024 (fixture de paridad CPU High-RAM) | Vendor parity | tolerance-verified | No |

No se han publicado resultados de benchmarks de calidad (por ejemplo mIoU, F-measure o MAE sobre DIS5K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de memoria del proceso de conversión y paridad en CPU High-RAM, se midió un total de 54.750.392.320 bytes (unos 51,0 GiB) de RAM total, con pico residente de aproximadamente 40,2 GB para la conversión del checkpoint 7B y 40,3 GB para la paridad.
- GPU recomendadas: no disponibles en la información. Por el tamaño del repo (37,1 GB) y del checkpoint 7B (26,95 GB en un único safetensors), se requiere hardware con memoria abundante para los checkpoints grandes; los checkpoints con backbone DINOv3-S+ y DINOv3-B son las opciones ligeras del conjunto.
- Cabe en GPU de consumo: no confirmado en la información disponible; los checkpoints pequeños (S+, B) son los candidatos plausibles, pero no se documenta VRAM exacta.
- Opciones de despliegue: carga mediante `transformers` con `from_pretrained` desde el Hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no aplicables directamente).
- Latencia y throughput: no disponibles. Se documentan tiempos de proceso en CPU: conversión 6:42 (incluyendo descarga de 13.475.749.713 bytes), smoke test round-trip 5:49 y paridad 1:58:12 sobre 8 CPUs.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento en la información proporcionada. Como referencia estructural, el propio repositorio incluye variantes del mismo modelo con distintos backbones DINOv3:

| Variante | Backbone | Tarea | Estado |
|---|---|---|---|
| `dis5k_s_plus` | DINOv3-S+ | DIS5K | published-weights |
| `dis5k_b` | DINOv3-B | DIS5K | published-weights |
| `dis5k_l` | DINOv3-L | DIS5K | published-weights |
| `dis5k_h_plus` | DINOv3-H+ | DIS5K | published-weights |
| `dis5k_7b` | DINOv3-7B | DIS5K | published-weights |

No se conocen en la información disponible modelos alternativos comparables (por ejemplo de la familia SAM u otros segmentadores) con datos de rendimiento para contrastar.

## Limitaciones y advertencias

- La salida no es una anotación ground-truth ni garantiza rendimiento fuera de la tarea DIS5K.
- La licencia de los pesos es `dinov3-license`, no MIT: el código upstream es MIT, pero los pesos contienen componentes derivados de DINOv3 y su redistribución solo se permite bajo la DINOv3 License con copia del acuerdo. Revisar implicaciones para uso comercial antes de producción.
- El resultado de paridad declarado no está verificado (`verified: false`) y se obtuvo sobre tres imágenes sintéticas fijas, no sobre un conjunto representativo.
- No se documentan sesgos específicos, pero al ser un modelo de visión entrenado sobre DIS5K, su comportamiento en dominios fuera de esa distribución no está caracterizado.
- Riesgo de alucinación en el sentido de máscaras incorrectas en escenas ambiguas o con sujetos múltiples; se recomienda revisión humana de la máscara antes de composición o edición.
- El checkpoint 7B requiere del orden de 40 GB de memoria en el proceso de conversión/paridad, lo que limita su despliegue en hardware de consumo.
- No se documentan tipos de cuantización ni formatos alternativos (GGUF), lo que puede dificultar el despliegue en entornos con poca memoria.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/birefnet-v2-dis
- Paper (arXiv): https://arxiv.org/abs/2611.11272
- Repositorio upstream: https://github.com/ZhengPeng7/BiRefNet-V2/tree/48156c6d3e6966f61755604aa681a423e2e68d49
- Pesos originales DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Licencia upstream (MIT): https://github.com/ZhengPeng7/BiRefNet-V2/blob/48156c6d3e6966f61755604aa681a423e2e68d49/LICENSE
- Notas de reproducción y limitaciones: https://github.com/creative-graphic-design/design-generators/blob/main/models/birefnet-v2/REPRODUCING.md#results-and-limitations
