# fastforks/sam2-1-hiera-base-plus-video-fp16

## Resumen

`fastforks/sam2-1-hiera-base-plus-video-fp16` es una conversión a precisión mixta (FP16) del modelo de segmentación de vídeo e imagen SAM 2.1 en su variante Hiera Base Plus, desarrollado originalmente por Meta (Facebook Research). El modelo original resuelve el problema de la segmentación promptable de objetos en imágenes y vídeo, permitiendo generar máscaras a partir de indicaciones como puntos, cajas o máscaras previas, y manteniendo la identidad del objeto a lo largo de fotogramas de vídeo mediante un módulo de memoria.

La aportación de esta ficha no es un nuevo entrenamiento, sino una optimización de despliegue: FastForks convierte el checkpoint original `sam2.1_hiera_base_plus.pt` a FP16 sin reentrenar, manteniendo en FP32 los vectores y tensores sensibles a la precisión. El resultado reduce el tamaño del checkpoint de 323,61 MB a 213,13 MB, lo que disminuye el coste de descarga y almacenamiento para inferencia en CUDA con FP16.

Es relevante porque permite desplegar SAM 2.1 en GPUs de consumo con menor huella de memoria sin pérdida de fidelidad numérica verificada frente al original, según la validación publicada por el autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (vision transformer jerárquico) con encoder de imagen, memory attention, memory encoder y SAM mask decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (precisión mixta; vectores y tensores sensibles permanecen en FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es SAM 2.1 (Segment Anything Model 2.1) en la configuración Hiera Base Plus. Se trata de una arquitectura de segmentación promptable compuesta por un encoder de imagen de tipo Hiera (transformer jerárquico con atención en múltiples resoluciones), un encoder de memoria que almacena representaciones de fotogramas previos, un módulo de memory attention que condiciona el fotograma actual sobre la memoria, y un decoder de máscaras de tipo SAM que produce las máscaras finales a partir de prompts (puntos, cajas o máscaras). Esta combinación permite tanto segmentación de imagen estática como seguimiento de objetos en vídeo con propagación de máscaras entre fotogramas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que esta ficha describe una conversión de precisión y no un entrenamiento nuevo. La innovación destacable de esta variante concreta es la conversión a FP16 con preservación selectiva de tensores en FP32 (incluyendo el neck y el trunk del image encoder, el patch embed, el mask downsample, partes de memory attention y el prompt encoder), lo que mantiene la equivalencia numérica con el checkpoint original. El autor reporta que, en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden idénticos en los modos portable y kernels, y que en seis fotogramas del conjunto DAVIS bike-packing con dos objetos, los prompts de máscara y caja del primer fotograma dieron máscaras, logits y scores de objeto idénticos.

## Capacidades

- Segmentación de imagen promptable a partir de puntos, cajas o máscaras.
- Seguimiento de objetos en vídeo con propagación de máscaras entre fotogramas mediante memoria.
- Segmentación multiobjeto (el autor valida con dos objetos en DAVIS).
- Soporte de prompts de primer fotograma (máscara y caja) para inicializar el seguimiento.
- Inferencia en precisión mixta FP16 en CUDA con equivalencia numérica verificada frente al original.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modo thinking.

## Casos de uso

- Seguimiento de objetos en vídeo de vigilancia o análisis deportivo: el modelo propaga máscaras de un objeto inicializado en el primer fotograma a lo largo de la secuencia gracias a su módulo de memoria, lo que permite contar, medir trayectorias o aislar sujetos sin reanotar cada fotograma.
- Edición de vídeo y rotoscopia asistida: con un prompt de caja o punto sobre el objeto de interés, el modelo genera máscaras por fotograma que se pueden exportar como mattes para composición, sustitución de fondos o efectos.
- Análisis médico o científico de imágenes: la segmentación promptable permite aislar regiones de interés en imágenes con una o varias indicaciones, útil en flujos de anotación asistida donde el especialista aporta el prompt.
- Automatización de anotación de datasets: el modelo acelera el etiquetado de máscaras en pipelines de visión por computador, reduciendo el coste de anotación manual antes de entrenar detectores o segmentadores propios.
- Robótica y manipulación: la segmentación de objetos en escenas de cámara permite identificar y seguir piezas durante tareas de agarre o navegación, usando prompts de caja generados por un detector previo.
- Despliegue en GPU de consumo: al ocupar 213,13 MB en FP16, el checkpoint cabe en GPUs modestas como la RTX 5060 Ti empleada en la validación, lo que facilita prototipos locales de segmentación de vídeo sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una validación de equivalencia numérica frente al checkpoint original (632 tensores en modo portable y 630 en modo kernels, con 1 llamada golden cada uno, y salidas idénticas en seis fotogramas de DAVIS bike-packing con dos objetos), sin métricas de calidad de segmentación como mIoU o J&F.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 213,13 MB en FP16, por lo que la huella de pesos es reducida y el consumo dominante proviene de las activaciones del encoder de imagen y del búfer de memoria en vídeo.
- GPU recomendadas: el autor valida en una RTX 5060 Ti; por tamaño, el modelo es apto para GPUs de consumo con soporte CUDA FP16.
- Cabe en GPU de consumo: sí, según la validación del autor en RTX 5060 Ti.
- Opciones de despliegue: el modelo se distribuye para la librería `fastforks` con inferencia CUDA FP16; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/sam2-1-hiera-base-plus-video-fp16 | no disponible | no disponible | Equivalencia numérica verificada frente al original en FP16 | Apache-2.0 | Hugging Face (fastforks) |
| facebook/sam2.1-hiera-base-plus (original) | no disponible | no disponible | Checkpoint de referencia en precisión completa (323,61 MB) | Apache-2.0 | Hugging Face / Meta |
| SAM 2.1 en otras variantes Hiera (tiny, small, large) | no disponible | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face / Meta |

No se dispone de datos de benchmarks comparativos entre variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: no mejora la calidad de segmentación del original, solo reduce el tamaño del checkpoint.
- La equivalencia numérica se validó en una RTX 5060 Ti y en un conjunto limitado (seis fotogramas de DAVIS bike-packing con dos objetos); no hay garantía de equivalencia en otras GPUs, modos de ejecución o escenas.
- Para precisión completa debe usarse el checkpoint original de Meta.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; las entradas son imágenes, vídeo y prompts geométricos.
- Riesgo de fallo en objetos ocluidos, cambios bruscos de apariencia o escenas con muchos objetos similares, inherente a los modelos de seguimiento con memoria.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base de Meta para cumplir con las atribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam2-1-hiera-base-plus-video-fp16
- Modelo base en Hugging Face: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Repositorio SAM 2 de Meta: https://github.com/facebookresearch/sam2
- Checkpoint original: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_base_plus.pt
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
