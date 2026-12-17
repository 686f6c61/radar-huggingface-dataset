# fastforks/sam2-1-hiera-small-video-fp16

## Resumen

`fastforks/sam2-1-hiera-small-video-fp16` es una conversión a precisión mixta (FP16) del checkpoint `facebook/sam2.1-hiera-small` de Meta, realizada por el proyecto FastForks sin reentrenamiento. SAM 2.1 es un modelo de segmentación de imágenes y vídeo "promptable": dado un prompt (punto, caja o máscara) sobre un fotograma, genera y propaga máscaras de objeto a lo largo de la secuencia de vídeo. La variante Hiera Small emplea un backbone jerárquico Hiera de tipo transformer con atención local y global, combinado con un encoder de memoria para el seguimiento temporal.

El interés de esta revisión concreta no es de capacidad sino de empaquetado: reduce el checkpoint de 184,42 MB a 109,09 MB manteniendo en FP32 los tensores sensibles a la precisión (vectores y proyecciones concretas), de modo que la salida numérica coincide con la del checkpoint original en inferencia CUDA FP16. La model card reporta paridad exacta de tensores y salidas "golden" sobre una RTX 5060 Ti, así como máscaras, logits y scores idénticos en un test de tracking con seis fotogramas de DAVIS.

Es relevante para desarrolladores que despliegan seguimiento y segmentación de vídeo en GPUs de consumo (por ejemplo, pipelines de edición, análisis deportivo o anotación automática) y necesitan un artefacto más ligero en disco y descarga sin recalibrar el pipeline. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (transformer jerárquico) como image encoder + prompt encoder + memory attention/encoder + mask decoder (SAM 2.1) |
| Parametros totales | no disponible (la model card solo indica tamaño del checkpoint: 184,42 MB en el original y 109,09 MB en esta conversión FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión/vídeo; no hay ventana de contexto textual) |
| Tipos de cuantizacion | FP16 con precisión mixta (vectores y tensores seleccionados en FP32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo sin interfaz de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`sam2.1-hiera-small-fp16.safetensors`) |

## Arquitectura y entrenamiento

SAM 2.1 sigue el diseño de SAM 2: un image encoder Hiera jerárquico que extrae características multiescala, un prompt encoder que codifica puntos, cajas y máscaras, un mask decoder de tipo transformer que fusiona ambas representaciones, y un módulo de memoria (memory attention con capas de self-attention y cross-attention, memory encoder y `memory_encoder.fuser`) que permite propagar la identidad del objeto entre fotogramas. La model card menciona además pesos "lazy" del video tracker, lo que confirma que el artefacto cubre la ruta de segmentación en vídeo y no solo la de imagen.

Esta revisión no reentrena ni modifica la arquitectura: es una conversión de precisión ejecutada con las herramientas de FastForks (`flatten_checkpoint.py` y `convert_fp16.py`) el 2026-12-17. El script conserva explícitamente en FP32 un conjunto amplio de prefijos de tensor, que incluyen la mayor parte del image encoder (neck, trunk, patch embed), el `mask_downsample`, las codificaciones posicionales de memoria (`maskmem_tpos_enc`, `no_mem_pos_enc`, `no_obj_ptr`), todas las capas de `memory_attention` (self-attention y cross-attention), el `memory_encoder` completo y el `sam_prompt_encoder` y `sam_mask_decoder`. El resto se almacena en FP16. No se documenta en el material disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, ya que el modelo base es de visión y no de lenguaje.

La innovación técnica destacable es la validación de paridad numérica: en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia producen tensores de runner y salidas golden idénticos en dos modos ("portable" con 540 tensores y 1 llamada golden; "kernels" con 534 tensores y 1 llamada golden), incluyendo los pesos del video tracker cargados de forma perezosa. En seis fotogramas de DAVIS bike-packing con dos objetos y prompts de máscara y caja en el primer fotograma, las máscaras, logits y scores de objeto coinciden. La primera revisión de esta conversión daba logits ligeramente distintos en el modo portable de tracking SAMURAI; esta revisión lo corrige.

## Capacidades

- Segmentación de imágenes con prompts: puntos, cajas y máscaras como entrada.
- Segmentación y seguimiento de objetos en vídeo con propagación de máscaras entre fotogramas mediante el módulo de memoria.
- Seguimiento multiobjeto (la validación se realizó con dos objetos simultáneos).
- Soporte de tracking portable SAMURAI en Linux (modo "portable") y de kernels CUDA (modo "kernels").
- Carga perezosa de pesos del video tracker, lo que permite usar solo la ruta de imagen si no se necesita vídeo.
- Inferencia en CUDA FP16 con paridad numérica respecto al checkpoint original.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe: es un modelo puramente visual.

## Casos de uso

- Anotación automática de vídeo para datasets de visión: el modelo propaga una máscara inicial dada por un punto o una caja a lo largo de toda la secuencia, reduciendo el etiquetado manual a un prompt por objeto en el primer fotograma; el checkpoint FP16 de 109 MB facilita distribuirlo en estaciones de trabajo con GPU de consumo.
- Edición de vídeo con rotoscopia asistida: en herramientas de postproducción, el operador marca el objeto en un fotograma y el modelo mantiene la máscara en el resto del plano; el soporte multiobjeto permite tratar varias capas a la vez.
- Analítica deportiva y de tráfico: seguimiento de jugadores o vehículos fotograma a fotograma con prompts de caja iniciales, usando la memoria temporal para mantener la identidad del objeto pese a oclusiones parciales.
- Robótica y visión embarcada en GPU de consumo: segmentación de objetos de interés en flujos de cámara con un presupuesto de memoria reducido, aprovechando la carga perezosa del tracker para no cargar pesos de vídeo si solo se necesita imagen.
- Pipelines de control de calidad industrial: segmentación de piezas o defectos en vídeo de línea de producción, con prompts fijos por cámara y propagación temporal para detectar cambios entre fotogramas.
- Investigación en segmentación promptable: reproducción exacta de resultados del checkpoint original en FP16 para experimentos comparativos, con verificación de integridad mediante el SHA-256 documentado (`44bad21b7b1cb3d567cd3e88d33799bef65c90b468ee36372b22f79bff2c2053`).
- Despliegue en entornos con ancho de banda limitado: la reducción de 184,42 MB a 109,09 MB abarata la descarga y el almacenamiento en flotas de inferencia o contenedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación de equivalencia numérica frente al checkpoint original (tensores y salidas golden idénticos en los modos portable y kernels, y máscaras, logits y scores idénticos en seis fotogramas de DAVIS bike-packing con dos objetos). No se incluyen métricas de calidad tipo J&F, mIoU ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint pesa 109,09 MB en disco (FP16 con tensores FP32), por lo que el peso en memoria es del orden de cientos de MB y el consumo dominante será el de las activaciones del encoder Hiera y del búfer de memoria de vídeo, que dependen de la resolución y del número de fotogramas.
- GPU recomendadas: la model card valida en una RTX 5060 Ti en CUDA FP16. No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- GPU de consumo: sí cabe en GPU de consumo; la validación se hizo en una RTX 5060 Ti, y el tamaño del checkpoint es compatible con GPUs de gama media con varios GB de VRAM.
- Opciones de despliegue: el artefacto se carga con la librería `fastforks` (campo `library_name: fastforks`) y las herramientas de conversión del repositorio `kleinicke/fastforks`; la model card indica que una versión de FastForks que liste este archivo lo selecciona automáticamente en una descarga nueva para inferencia CUDA FP16. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/sam2-1-hiera-small-video-fp16` | no disponible (checkpoint 109,09 MB) | vídeo, sin ventana textual | paridad numérica con el original en CUDA FP16; sin métricas de calidad publicadas | Apache-2.0 | Hugging Face, librería `fastforks` |
| `facebook/sam2.1-hiera-small` (original) | no disponible (checkpoint 184,42 MB) | vídeo, sin ventana textual | referencia de la conversión; sin métricas en el material disponible | Apache-2.0 | Hugging Face / Meta |
| Otras variantes SAM 2.1 (p. ej. hiera-tiny, hiera-base-plus) | no disponible | vídeo, sin ventana textual | no disponible en el material proporcionado | Apache-2.0 | Hugging Face / Meta |

La comparativa se limita al modelo base y a la familia SAM 2.1 porque el material proporcionado no incluye datos de parámetros, contexto ni benchmarks de alternativas. La diferencia práctica frente al original es el tamaño del checkpoint (109,09 MB frente a 184,42 MB) con salidas idénticas en FP16.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-turno; cualquier ficha que lo trate como LLM sería incorrecta.
- La paridad numérica solo está verificada en CUDA FP16 sobre una RTX 5060 Ti y en un test de tracking concreto (seis fotogramas de DAVIS bike-packing, dos objetos); no hay garantía documentada en otras GPU, otras precisiones o cargas de trabajo distintas.
- La primera revisión de esta conversión producía logits ligeramente distintos en el modo portable de tracking SAMURAI; hay que usar esta revisión o una posterior.
- Los tensores mantenidos en FP32 (image encoder, memory attention, memory encoder, prompt encoder y mask decoder) hacen que el ahorro de memoria sea menor que el de una conversión FP16 completa.
- No se publican métricas de calidad (J&F, mIoU) ni latencias, por lo que no se puede evaluar el impacto en rendimiento sin medirlo en el propio entorno.
- Riesgo de sesgo y de error de segmentación heredado del modelo base de Meta: el material disponible no documenta sesgos específicos ni tasas de fallo.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE del repositorio; el modelo base es de Meta y la conversión es de FastForks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El campo `pipeline` no está definido y la librería es `fastforks`, no `transformers`; la integración requiere las herramientas o el runtime de FastForks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/sam2-1-hiera-small-video-fp16
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- Repositorio SAM 2 de Meta (licencia y README): https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/README.md#license
- Checkpoint original: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_small.pt
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
- Licencia de las herramientas de conversión: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/LICENSE-conversion
