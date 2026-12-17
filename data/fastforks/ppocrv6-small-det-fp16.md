# fastforks/ppocrv6-small-det-fp16

## Resumen

`fastforks/ppocrv6-small-det-fp16` es una conversión a precisión mixta (FP16) del detector de texto `PaddlePaddle/PP-OCRv6_small_det`, componente del pipeline de reconocimiento óptico de caracteres (OCR) PP-OCRv6 de PaddlePaddle. El modelo original es un detector de regiones de texto que forma parte de la familia PP-OCRv6, publicada por PaddlePaddle y la comunidad de PaddleOCR, y esta conversión la realiza el proyecto FastForks para su uso en su propio runtime.

El cambio principal es de tamaño: el flujo de parámetros pasa de 9,82 MB a 4,93 MB tras convertir 85 matrices a FP16 sin reentrenamiento. El autor reporta que, en una RTX 5060 Ti, el estado del runner CUDA FP16 con los ficheros originales y con los convertidos es idéntico antes y después de las llamadas de referencia, y que el pipeline OCR completo produce el mismo texto, cajas y puntuaciones cuando se convierte solo el detector o solo el reconocedor.

Su relevancia es práctica: permite ejecutar el detector de PP-OCRv6 con la mitad de peso en memoria en GPUs con soporte FP16, manteniendo la salida numérica del modelo original. No es un modelo nuevo ni un fine-tuning, sino una reempaquetación de pesos con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de texto componente de PP-OCRv6; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible en número de parámetros; el flujo de parámetros ocupa 4,93 MB en FP16 (9,82 MB en el original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión para detección de texto, no un LLM) |
| Tipos de cuantizacion | FP16 (conversión de precisión mixta de 85 matrices); pesos originales en precisión nativa Paddle disponibles en el modelo base |
| Idiomas soportados | no disponible (el modelo base PP-OCRv6 soporta múltiples idiomas según PaddleOCR, pero la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` (formato PaddlePaddle, con `inference.json` como programa); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del detector: solo indica que es un componente del pipeline `ppocrv6-small` y que el modelo base es `PaddlePaddle/PP-OCRv6_small_det`. El proceso de conversión no implica entrenamiento: se convirtieron 85 matrices a FP16 el 17 de diciembre de 2026, manteniendo el programa (`inference.json`) y los metadatos originales, y sustituyendo únicamente el flujo de parámetros por la versión reducida.

La validación reportada por el autor se hizo en una RTX 5060 Ti comparando el estado del runner CUDA FP16 antes y después de las llamadas de referencia en dos modos: `portable` (323 tensores antes y después, 1 llamada de referencia) y `kernels` (327 tensores antes y después, 1 llamada de referencia). El pipeline OCR completo también pasó con el detector o el reconocedor convertidos por separado, con coincidencia en texto, cajas y puntuaciones. La reproducibilidad se documenta con SHA-256 esperados para `inference.json`, `inference.pdiparams` y el fichero convertido `ppocrv6-small-det-fp16.pdiparams` (`a68ddf1d042759b7dd14417ba8709115fcd0cae5e63b559e962976cc2cc93c25`).

## Capacidades

- Detección de regiones de texto en imágenes, como componente del pipeline OCR PP-OCRv6.
- Inferencia en CUDA FP16 con el runtime FastForks, usando el programa y los metadatos originales de PaddlePaddle.
- Integración en el pipeline OCR completo junto al reconocedor de PP-OCRv6 (el autor valida el pipeline con detector o reconocedor convertidos por separado).
- Salida equivalente al modelo original en texto, cajas y puntuaciones según la validación del autor.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multimodalidad más allá de la visión para OCR.

## Casos de uso

- Digitalización de documentos en producción: el detector localiza las líneas de texto en escaneos y fotografías antes de pasarlas al reconocedor; al ocupar 4,93 MB en FP16, cabe en GPUs modestas y reduce el consumo de memoria del pipeline.
- Procesamiento por lotes de facturas y formularios: el detector se ejecuta sobre cada página para obtener cajas de texto que después se recortan y se envían al reconocedor, con la ventaja de que el resultado numérico coincide con el modelo original.
- OCR en dispositivos con GPU de gama media: la reducción de 9,82 MB a 4,93 MB permite desplegar el detector en entornos con VRAM limitada sin cambiar el programa de inferencia.
- Integración en pipelines de extracción de texto para búsqueda e indexación: el detector alimenta un sistema de extracción de texto de capturas y PDF renderizados, manteniendo la compatibilidad con el ecosistema PaddleOCR.
- Validación y auditoría de conversiones: el repositorio incluye herramientas de conversión Apache-2.0 y hashes SHA-256, útiles para verificar que una conversión FP16 reproduce el comportamiento del modelo base antes de adoptarla.
- Prototipado de sistemas de lectura de matrículas, carteles o rótulos: el detector aísla las regiones de texto en imágenes de escena y el reconocedor las transcribe, con un coste de memoria bajo para pruebas en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia funcional en una RTX 5060 Ti: estado del runner CUDA FP16 idéntico antes y después de las llamadas de referencia en los modos `portable` (323 tensores) y `kernels` (327 tensores), y coincidencia de texto, cajas y puntuaciones en el pipeline OCR completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el flujo de parámetros ocupa 4,93 MB en FP16, por lo que el peso en memoria es mínimo y el consumo real dependerá del runtime y de las imágenes de entrada.
- GPU recomendadas: el autor valida en una RTX 5060 Ti con CUDA FP16; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: sí, según la validación en RTX 5060 Ti; no se especifican otros modelos.
- Opciones de despliegue: runtime FastForks en CUDA FP16 (commit probado `32540c94ea544710d720b26d27b5ef3c126debaa`); para precisión completa y inferencia nativa se recomienda el modelo base con PaddlePaddle. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/ppocrv6-small-det-fp16` | 4,93 MB en FP16 (85 matrices convertidas) | no aplica (detector) | Equivalente al original según validación del autor en RTX 5060 Ti | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `PaddlePaddle/PP-OCRv6_small_det` | 9,82 MB en precisión nativa | no aplica (detector) | Modelo de referencia | Apache-2.0 | Hugging Face (modelo base) |
| Otros detectores de la familia PP-OCRv6 | no disponible | no aplica (detector) | no disponible | Apache-2.0 (según PaddleOCR) | Hugging Face / PaddleOCR |

No se dispone de datos de benchmarks ni de comparativas con detectores de otras familias (por ejemplo, basados en DBNet o EAST) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: cualquier limitación del detector `PP-OCRv6_small_det` original se hereda.
- La validación se limita a una RTX 5060 Ti y a dos modos del runner; no hay pruebas publicadas en otras GPU ni en cargas de producción.
- El formato de pesos es `.pdiparams` con programa `inference.json`, no safetensors ni GGUF; requiere el runtime FastForks o PaddlePaddle para su uso.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de repo de 0,0 GB, lo que sugiere que los ficheros pueden no estar presentes o que el repositorio es reciente; conviene verificar los SHA-256 antes de usarlo.
- La model card no detalla idiomas soportados ni sesgos conocidos; para aplicaciones multilingües hay que consultar la documentación de PaddleOCR.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí existe riesgo de falsos positivos o negativos en la detección de cajas de texto, no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso NOTICE y la atribución a PaddlePaddle y a los contribuidores de PaddleOCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/ppocrv6-small-det-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det
- README del modelo base (commit referenciado): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det/blob/106c97591b235f607453300d9fc8c1cad1b25488/README.md
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det/resolve/106c97591b235f607453300d9fc8c1cad1b25488/inference.json
- Parámetros originales: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det/resolve/106c97591b235f607453300d9fc8c1cad1b25488/inference.pdiparams
- Runtime FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
