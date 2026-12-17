# fastforks/mm-grounding-dino-tiny-fp16

## Resumen

mm-grounding-dino-tiny-fp16 es una conversión a precisión FP16 del modelo MM-Grounding-DINO Tiny de OpenMMLab, distribuida por el usuario fastforks para su ecosistema FastForks. Se trata de un modelo de detección de objetos abierta (open-set) basado en la arquitectura Grounding DINO, que combina un backbone visual con un tower de texto para localizar objetos descritos mediante prompts en lenguaje natural, sin necesidad de un conjunto cerrado de clases.

El checkpoint original, openmmlab-community/mm_grounding_dino_tiny_o365v1_goldg_v3det, fue entrenado con datos de detección como Objects365 v1, GoldG y V3Det. La conversión de fastforks no implica reentrenamiento: únicamente reduce el tamaño del checkpoint de 692,02 MB a 565,54 MB manteniendo en FP32 los vectores y tensores sensibles a la precisión (text tower, text projection y bbox_embed).

Su relevancia radica en que permite desplegar un detector open-set en GPUs de consumo con menor huella de almacenamiento y descarga, manteniendo salidas idénticas al modelo original en inferencia CUDA FP16 según la validación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grounding DINO (detector open-set vision-language, transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (tensores sensibles en FP32) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; idiomas no declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Grounding DINO en su variante Tiny, un detector open-set que fusiona un backbone visual con un text encoder para realizar grounding de frases sobre imágenes. El checkpoint base fue entrenado por OpenMMLab sobre una combinación de datasets de detección (Objects365 v1, GoldG y V3Det), lo que le permite generalizar a categorías no vistas durante el entrenamiento mediante prompts textuales.

La conversión realizada por fastforks el 17 de diciembre de 2026 no modifica los pesos ni reentrena el modelo: aplica FP16 a los tensores aptos para ello y conserva en FP32 el text backbone, el text projection y bbox_embed. La validación del autor, ejecutada en una NVIDIA RTX 5060 Ti, reporta tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido en inferencia CUDA FP16 (1039 tensores en modo portable y 1075 en modo kernels, con una llamada de referencia cada uno).

## Capacidades

- Detección de objetos open-set guiada por texto: localiza objetos descritos mediante prompts en lenguaje natural sin depender de un vocabulario cerrado de clases.
- Grounding de frases: asocia expresiones textuales con regiones de la imagen.
- Detección con cajas delimitadoras (bounding boxes) sobre imágenes.
- Integración con el ecosistema Transformers mediante el formato de openmmlab-community.
- Inferencia en CUDA FP16 con resultados equivalentes al checkpoint original.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de visión por computador.

## Casos de uso

- Detección de objetos con clases personalizadas: el modelo permite localizar categorías definidas por el usuario mediante prompts textuales, útil en escenarios donde el conjunto de clases cambia con frecuencia y no se quiere reentrenar un detector cerrado.
- Anotación automática de datasets: generar cajas delimitadoras preliminares sobre imágenes para acelerar el etiquetado humano en pipelines de visión artificial.
- Análisis de imágenes en producción con recursos limitados: al ocupar 565,54 MB en FP16, puede desplegarse en GPUs de consumo para tareas de detección en edge o en servidores modestos.
- Moderación de contenido visual: localizar objetos o elementos descritos por prompt (por ejemplo, armas o determinados productos) en imágenes subidas por usuarios.
- Robótica e inspección industrial: detectar piezas o defectos descritos textualmente en líneas de producción, aprovechando la flexibilidad open-set.
- Búsqueda visual por descripción: combinar el grounding de frases con un índice de imágenes para recuperar o resaltar regiones que coincidan con una consulta textual.
- Preprocesado para pipelines multimodales: usar las cajas generadas como regiones de interés para modelos posteriores de captioning o VQA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada por el autor es la equivalencia de salidas entre el checkpoint original y el convertido en CUDA FP16 sobre una RTX 5060 Ti, sin métricas de precisión (mAP u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 565,54 MB en FP16, por lo que la huella en memoria es del orden de 1-2 GB incluyendo activaciones, aunque el dato exacto no está documentado.
- GPU recomendadas: el autor validó la conversión en una NVIDIA RTX 5060 Ti; por el tamaño del modelo, es apto para GPUs de consumo con soporte CUDA FP16.
- Cabe en GPU de consumo: sí, según la validación en RTX 5060 Ti.
- Opciones de despliegue: ecosistema FastForks (la model card indica usar una versión de FastForks que liste este archivo); el checkpoint base es compatible con Transformers vía openmmlab-community. No se documentan opciones como vLLM, llama.cpp u Ollama, que no aplican a un detector de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mm-grounding-dino-tiny-fp16 (este) | Detector open-set FP16 | no disponible | no disponible | Apache-2.0 | Hugging Face (fastforks) |
| openmmlab-community/mm_grounding_dino_tiny_o365v1_goldg_v3det | Detector open-set (original) | no disponible | no disponible | Apache-2.0 | Hugging Face (openmmlab-community) |
| Grounding DINO (variantes base/large de IDEA-Research) | Detector open-set | no disponible en la informacion | no disponible | no disponible en la informacion | Repositorio oficial |

La comparación principal es con el checkpoint original del que deriva: misma arquitectura y licencia, pero este ocupa 565,54 MB frente a 692,02 MB del original, a cambio de requerir el ecosistema FastForks para su carga automática.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: cualquier limitación del checkpoint base (sesgos de los datasets Objects365, GoldG y V3Det, errores de detección en categorías raras) se hereda íntegramente.
- Riesgo de falsos positivos y negativos propio de los detectores open-set cuando el prompt es ambiguo o la categoría está poco representada en el entrenamiento.
- Los tensores sensibles a la precisión permanecen en FP32; usar el checkpoint original si se necesita precisión completa.
- La licencia Apache-2.0 cubre el modelo y el código, pero los datos de entrenamiento tienen términos separados; no se redistribuyen imágenes ni anotaciones.
- Requiere una versión de FastForks que liste este archivo en la model card para la descarga automática en CUDA FP16; los archivos complementarios se obtienen por separado desde el checkpoint original.
- No se declaran idiomas soportados para los prompts; el rendimiento multilingüe del text tower no está documentado.
- El modelo no genera texto ni razona: no debe usarse para tareas de VQA generativa o captioning sin un modelo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/mm-grounding-dino-tiny-fp16
- Modelo base: https://huggingface.co/openmmlab-community/mm_grounding_dino_tiny_o365v1_goldg_v3det
- Repositorio MMDetection (OpenMMLab): https://github.com/open-mmlab/mmdetection/tree/cfd5d3a985b0249de009b67d04f37263e11cdf3d
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/3c1baa01253404098c2dee8b076b9db661efb42a/tools/convert_fp16.py
