# fastforks/sam-hq-vit-h-fp16

## Resumen

`fastforks/sam-hq-vit-h-fp16` es una conversión a FP16 de los pesos del modelo HQ-SAM ViT-H, un modelo de segmentación de imágenes desarrollado originalmente por Lei Ke y colaboradores sobre la arquitectura SAM de Meta AI. No es un modelo de lenguaje: es un modelo de visión para segmentación de objetos guiada por prompts (puntos, cajas o máscaras), con una variante de alta calidad que refina los bordes de las máscaras.

El repositorio lo publica el usuario `fastforks` como una extracción de los 619 tensores del checkpoint original (`sam_hq_vit_h.pth`) y la conversión selectiva a FP16, sin reentrenamiento. El objetivo es reducir el tamaño de descarga de 2570,94 MB a 1308,72 MB manteniendo resultados de inferencia equivalentes; el codificador de prompts y el decodificador de máscaras se conservan en FP32 para preservar la precisión.

Es relevante para desarrolladores que despliegan segmentación de alta calidad en GPU con VRAM limitada y usan el runtime FastForks, ya que permite cargar el modelo en FP16 con menor huella de memoria. La licencia declarada es Apache 2.0, aunque la model card remite también a la licencia original de SAM y a la de HQ-SAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-H) tipo SAM con prompt encoder y mask decoder; variante HQ-SAM de alta calidad |
| Parametros totales | no disponible (619 tensores en el checkpoint; tamaño de pesos 1308,72 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (pesos seleccionados) y FP32 (prompt encoder y mask decoder retenidos en FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | apache-2.0 (con remisión a la licencia original de SAM y de HQ-SAM) |
| Formato de pesos | safetensors (checkpoint aplanado `sam-hq-vit-h-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SAM (Segment Anything Model) en su variante ViT-H, con un codificador de imagen basado en Vision Transformer de gran tamaño, un codificador de prompts y un decodificador de máscaras. HQ-SAM introduce un mecanismo de refinamiento de alta calidad que mejora la precisión de los bordes de las máscaras segmentadas respecto al SAM original.

Esta copia concreta no ha sido reentrenada: FastForks extrajo los 619 tensores del checkpoint original `sam_hq_vit_h.pth` y convirtió pesos seleccionados a FP16 el 17 de diciembre de 2026. El prompt encoder y el mask decoder se mantienen en FP32 para conservar los resultados de inferencia. La validación en una NVIDIA RTX 5060 Ti mostró tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido, en los modos `portable` (715 tensores, 1 llamada de referencia) y `kernels` (651 tensores, 1 llamada de referencia). No se proporcionan datos sobre el conjunto de entrenamiento ni sobre el proceso de entrenamiento de HQ-SAM en la información disponible.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos, cajas delimitadoras y máscaras.
- Segmentación de alta calidad con refinamiento de bordes (característica de HQ-SAM).
- Generación de máscaras de segmentación para objetos individuales o múltiples.
- No es un modelo de lenguaje: no genera texto, código ni razonamiento.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No dispone de capacidades multilingües ni de procesamiento de audio.
- Inferencia en FP16 con pesos seleccionados en FP32 para el prompt encoder y el mask decoder.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el modelo recibe puntos o cajas del usuario y devuelve máscaras de alta calidad, adecuado por su refinamiento de bordes de HQ-SAM.
- Anotación automática de datasets de visión por computador: generar máscaras de objetos para entrenar modelos de detección o segmentación, aprovechando la reducción de tamaño en FP16 para procesar lotes en GPU con VRAM limitada.
- Segmentación en pipelines de análisis de imagen médica o industrial: extraer regiones de interés con bordes precisos, donde el refinamiento de HQ-SAM mejora la delimitación respecto a SAM estándar.
- Integración en aplicaciones de recorte y eliminación de fondo: el modelo produce máscaras de objeto que se usan para recortar o sustituir fondos en flujos de producción.
- Despliegue en entornos con GPU consumer: al ocupar 1308,72 MB en FP16 frente a 2570,94 MB del original, cabe en GPUs como la RTX 5060 Ti validada por el autor, permitiendo inferencia local.
- Segmentación de objetos en vídeo o secuencias de imágenes: aplicar el modelo fotograma a fotograma con prompts recurrentes para seguimiento de objetos, aprovechando el menor consumo de memoria del checkpoint convertido.
- Reproducción de resultados de investigación: el repositorio incluye scripts de conversión y hashes SHA-256 para verificar que la conversión FP16 reproduce las salidas del checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es la equivalencia de tensores y salidas de referencia entre el checkpoint original y el convertido en una NVIDIA RTX 5060 Ti, en los modos `portable` y `kernels`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint convertido ocupa 1308,72 MB en disco; el original ocupa 2570,94 MB. La VRAM de inferencia real no está especificada en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: sí, validado en NVIDIA RTX 5060 Ti por el autor.
- Opciones de despliegue: runtime FastForks (librería `fastforks`), con modos `portable` y `kernels`; requiere una versión de FastForks que liste este archivo en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/sam-hq-vit-h-fp16 | no disponible (619 tensores, 1308,72 MB FP16) | no aplica | Equivalente al checkpoint original según validación del autor | apache-2.0 | Hugging Face |
| lkeab/hq-sam (original) | no disponible (2570,94 MB) | no aplica | Referencia de HQ-SAM ViT-H | Licencia original de SAM y HQ-SAM | Hugging Face |
| SAM ViT-H (Meta AI) | no disponible | no aplica | Segmentación estándar sin refinamiento HQ | Licencia original de SAM | Repositorio de Meta AI |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generación de texto, código ni tareas conversacionales.
- La model card remite a la licencia original de SAM y a la licencia de HQ-SAM; aunque el repositorio declara apache-2.0, deben revisarse las restricciones de la licencia original para uso comercial.
- El prompt encoder y el mask decoder se mantienen en FP32; no se debe asumir que todo el modelo está en FP16.
- La conversión no incluye reentrenamiento; cualquier limitación del HQ-SAM original aplica a esta copia.
- No se incluyen imágenes de entrenamiento ni anotaciones en el repositorio.
- Requiere una versión de FastForks que liste este archivo en la model card; una descarga CUDA FP16 nueva selecciona esta copia automáticamente, pero para precisión completa debe usarse el checkpoint original.
- No se han publicado datos de sesgos, tasas de error ni rendimiento en benchmarks en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam-hq-vit-h-fp16
- Modelo base: https://huggingface.co/lkeab/hq-sam
- Model card original de HQ-SAM: https://huggingface.co/lkeab/hq-sam/blob/09b02a333b37772133eff3997bdba997867374b7/README.md
- Checkpoint original: https://huggingface.co/lkeab/hq-sam/resolve/09b02a333b37772133eff3997bdba997867374b7/sam_hq_vit_h.pth
- Licencia original de SAM: https://github.com/facebookresearch/segment-anything#license
- Licencia de HQ-SAM: https://raw.githubusercontent.com/SysCV/sam-hq/e696978d60352dc9a26b12631cd91781502c6546/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
