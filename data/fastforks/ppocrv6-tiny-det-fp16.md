# fastforks/ppocrv6-tiny-det-fp16

## Resumen

`fastforks/ppocrv6-tiny-det-fp16` es una conversión a precisión mixta FP16 del detector de texto `PaddlePaddle/PP-OCRv6_tiny_det`, el componente de detección de la familia PP-OCRv6 de PaddleOCR. No es un modelo de lenguaje generativo, sino un detector de regiones de texto pensado para ser integrado en pipelines de OCR (detección, reconocimiento y postprocesado). Lo publica el usuario `fastforks` el 17 de diciembre de 2026 bajo licencia Apache-2.0.

El interés de esta versión es el tamaño: el stream de parámetros pasa de 1,72 MB a 0,87 MB tras convertir 85 matrices a FP16 sin reentrenar. Se mantiene el programa (`inference.json`) y los metadatos originales, y solo se sustituye el fichero de pesos por una versión más pequeña compatible con inferencia CUDA FP16. Es relevante para despliegues de OCR en entornos con restricciones de memoria o ancho de banda, donde cada componente del pipeline cuenta.

El repositorio tiene un tamaño de 0,0 GB y, en el momento de la consulta, 0 descargas y 0 likes. No incluye información sobre idiomas soportados ni resultados de benchmarks propios más allá de la validación funcional descrita por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de texto de PaddleOCR (PP-OCRv6 tiny det); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible en numero de parametros; el stream de pesos ocupa 0,87 MB en FP16 (1,72 MB en el original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision para deteccion de texto) |
| Tipos de cuantizacion | FP16 (precision mixta, 85 matrices convertidas); el original esta en punto flotante nativo de Paddle |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` (formato nativo de PaddlePaddle), con `inference.json` como programa de inferencia |

## Arquitectura y entrenamiento

El modelo es el detector de la familia PP-OCRv6 en variante `tiny`, orientado a detección de regiones de texto en imágenes. No se dispone en la información proporcionada de detalles sobre el backbone, el número de capas, la resolución de entrada o el dataset de entrenamiento original. La conversión realizada por FastForks no implica reentrenamiento: se limitan a convertir 85 matrices del fichero `inference.pdiparams` a FP16 y a mantener intactos el programa `inference.json` y los metadatos.

La validación reportada por el autor se realizó en una RTX 5060 Ti comparando los ficheros originales y los convertidos en dos modos de ejecución (`portable` y `kernels`), con 252 y 257 tensores respectivamente antes y después de la conversión y una llamada de referencia en cada modo. Según la model card, el estado del runner CUDA FP16 fue idéntico antes y después de las llamadas de referencia, y el pipeline OCR completo también pasó con el detector o el reconocedor convertidos por separado, con texto, cajas y puntuaciones coincidentes.

## Capacidades

- Detección de regiones de texto en imágenes, como componente de un pipeline OCR.
- Integración con el resto de componentes de PP-OCRv6 (reconocedor y postprocesado) para obtener texto, cajas y puntuaciones.
- Ejecución en CUDA en FP16 con el programa y los metadatos originales de PaddlePaddle.
- Compatibilidad con el flujo de inferencia nativo de Paddle para precisión completa usando los pesos originales.
- No es un modelo generativo: no soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües en el sentido de un LLM.
- No se documentan capacidades de visión más allá de la detección de texto.

## Casos de uso

- Digitalización de documentos escaneados: el detector localiza las regiones de texto en cada página y las pasa al reconocedor de PP-OCRv6 para extraer el contenido, con un consumo de memoria reducido gracias a los 0,87 MB del stream de pesos.
- OCR en dispositivos con recursos limitados: al ocupar menos de 1 MB en FP16, el detector cabe en entornos embebidos o en GPUs de gama baja donde el pipeline completo debe caber en poca memoria.
- Procesamiento por lotes de imágenes en servidor: la reducción de tamaño del fichero de pesos acelera la carga del modelo en instancias CUDA FP16 y reduce el ancho de banda necesario para distribuir el componente.
- Pipelines de extracción de datos de formularios y facturas: el detector aísla las zonas con texto para que el reconocedor procese solo esas regiones, lo que es habitual en flujos de captura documental.
- Integración en aplicaciones de lectura de matrículas, carteles o etiquetas: el detector funciona como primer paso para localizar el texto antes del reconocimiento.
- Sustitución directa en despliegues existentes de PP-OCRv6 tiny: al mantener el programa y los metadatos originales, el componente convertido puede reemplazar al original en un pipeline ya montado sin cambiar el código de inferencia, según la validación del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es funcional: en una RTX 5060 Ti, los ficheros originales y los convertidos produjeron el mismo estado del runner CUDA FP16 y el pipeline OCR completo pasó con texto, cajas y puntuaciones coincidentes.

| Modo | Tensores antes | Tensores despues | Llamadas de referencia |
|---|---:|---:|---:|
| portable | 252 | 252 | 1 |
| kernels | 257 | 257 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el stream de pesos ocupa 0,87 MB en FP16, por lo que el consumo vendrá dominado por las activaciones y el resto del pipeline OCR.
- GPU recomendadas: el autor validó en una RTX 5060 Ti con CUDA FP16; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 Ti según la validación del autor; el tamaño del componente es inferior a 1 MB.
- Opciones de despliegue: inferencia nativa de PaddlePaddle con el programa `inference.json` y los pesos `.pdiparams`; FastForks en el commit probado; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/ppocrv6-tiny-det-fp16 | Stream de pesos de 0,87 MB en FP16 | No aplica | Validacion funcional en RTX 5060 Ti; sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la consulta) |
| PaddlePaddle/PP-OCRv6_tiny_det | Stream de pesos de 1,72 MB en punto flotante nativo | No aplica | Modelo original de referencia | Apache-2.0 | Hugging Face |
| Otros detectores de texto de PaddleOCR (variantes no tiny) | No disponible | No aplica | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo original y a la versión convertida, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un componente de detección de texto, no un modelo de lenguaje: no debe evaluarse con benchmarks de MMLU, HumanEval o GSM8K.
- La conversión a FP16 puede introducir diferencias numéricas frente al original en precisión completa; el autor recomienda usar los pesos originales para precisión completa e inferencia nativa de Paddle.
- La validación se realizó en una única GPU (RTX 5060 Ti) y con un pipeline concreto; no hay garantía documentada de comportamiento idéntico en otras GPU o versiones de CUDA.
- No se documentan idiomas soportados ni sesgos conocidos.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse el aviso NOTICE y las licencias de los ficheros de conversión incluidos.
- El repositorio figura con 0 descargas y 0 likes en la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.
- El tamaño del repo se reporta como 0,0 GB, lo que puede indicar que los ficheros de pesos no están presentes o que el redondeo oculta su tamaño real; conviene verificar los ficheros antes de desplegar.
- La reproducción requiere verificar los SHA-256 de `inference.json` y `inference.pdiparams` contra `config.json` y usar FastForks en el commit indicado.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/ppocrv6-tiny-det-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det/resolve/d3177d4e5551463292a61e27cfca2b53e7c3fe9d/inference.json
- Parametros originales: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det/resolve/d3177d4e5551463292a61e27cfca2b53e7c3fe9d/inference.pdiparams
- Repositorio FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
