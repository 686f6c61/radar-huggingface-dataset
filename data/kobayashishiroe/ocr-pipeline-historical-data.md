# KobayashiShiroe/OCR-pipeline-historical-data

## Resumen

Los reconocedores de líneas Kraken de KobayashiShiroe son un conjunto de modelos de reconocimiento de escritura manuscrita (HTR) ajustados a partir de PP-OCRv6 *medium* para transcribir el *Livro de Registro de Leis nº 1* de São Carlos (Brasil, 1892-1894), un registro manuscrito en portugués brasileño del siglo XIX. El repositorio incluye los pesos del reconocedor (`st_c1m.safetensors` en su versión final v6 y `st_g3m.safetensors` en v5), una línea base de post-corrección basada en ByT5-small y el código del pipeline asociado, que añade un diccionario de época y un modelo de contexto de trigramas.

El modelo no es un LLM generativo, sino un reconocedor de líneas de texto para la librería Kraken, orientado a digitalización de fondos documentales históricos. Su relevancia radica en que aborda un problema concreto y poco cubierto: la transcripción diplomática de manuscritos administrativos brasileños decimonónicos con una sola mano y un solo libro, con métricas publicadas sobre páginas retenidas.

El repositorio ocupa 3,8 GB y combina los pesos del reconocedor con la línea base de corrección. La licencia es de uso exclusivamente de investigación (`research-use`), lo que condiciona fuertemente cualquier despliegue comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de líneas Kraken, ajustado desde PP-OCRv6 *medium* |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | Portugués (pt), portugués brasileño del siglo XIX |
| Licencia | `research-use` (other); uso comercial restringido |
| Formato de pesos | safetensors (`st_c1m.safetensors`, `st_g3m.safetensors`, `model.safetensors` para ByT5) |

## Arquitectura y entrenamiento

El reconocedor se basa en PP-OCRv6 *medium* (Kiessling, Zenodo 10.5281/zenodo.21788410) y se ha ajustado con la librería Kraken para segmentación y reconocimiento de líneas manuscritas. El entrenamiento de `st_c1m` usó 20 épocas, tasa de aprendizaje 1e-4, aumento de datos, semilla 42 y una única NVIDIA L4. Los datos de entrenamiento son recortes de líneas de 78 páginas del mismo registro, con etiquetas de transcripción diplomática generadas con Gemini 4 Argon y alineadas a las líneas segmentadas; el autor indica explícitamente que esas etiquetas no fueron revisadas por una persona. Las 12 páginas con transcripción oficial y las 10 páginas de test nunca se vieron durante el entrenamiento.

El pipeline completo añade un diccionario de época y un modelo de contexto de trigramas sobre la salida del reconocedor, de modo que las métricas publicadas corresponden al sistema completo y no al reconocedor aislado. Como línea base independiente se incluye `postcorr_byt5_small/`, un `google/byt5-small` entrenado para corregir el texto codicioso de `st_c1m` sobre 80.000 pares sintéticos (líneas limpias de las 78 páginas de entrenamiento y leyes de ALESP 1889-1910, corrompidas con estadísticas de sustitución, borrado e inserción estimadas en 9 páginas de ajuste). Ese entrenamiento usó 1 época, batch 16 × 2, lr 5e-4, máximo 128 bytes, semilla 42 y una T4 (3.395 s), con transformers 4.51.3.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita sobre imágenes de documentos históricos, integrado en Kraken.
- Transcripción diplomática de portugués brasileño decimonónico, incluyendo notación de ordinales como `1.º`.
- Segmentación y reconocimiento dentro de un pipeline por lotes (`ocr_pipeline.batch`) con configuración JSON.
- Post-corrección opcional mediante el modelo ByT5-small incluido como línea base (no usado por el pipeline).
- Verificación de integridad de pesos mediante SHA-256 documentado para cada fichero.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento; es un reconocedor especializado, no un modelo conversacional.
- Capacidad multilingüe: únicamente portugués.

## Casos de uso

- Digitalización de libros de registro municipal: el pipeline procesa lotes de imágenes de páginas y produce transcripciones diplomáticas con un CER del 1,68 % sobre páginas fuera de entrenamiento y selección, adecuado para fondos como el de la Fundação Pró-Memória de São Carlos.
- Investigación histórica y jurídica: permite indexar y buscar leyes de 1892-1894 sin transcripción manual, usando el diccionario de época y el modelo de trigramas para mantener la ortografía original.
- Creación de corpus lingüísticos diacrónicos: las transcripciones diplomáticas sirven para estudios de portugués brasileño del siglo XIX con notación original preservada.
- Archivística y preservación digital: el pipeline por lotes con configuración JSON y verificación SHA-256 encaja en flujos de preservación que exigen trazabilidad de los pesos utilizados.
- Evaluación de HTR en dominios históricos: los pesos y la línea base ByT5 permiten reproducir la comparativa de post-corrección y medir mejoras sobre texto codicioso.
- Prototipado de corrección ortográfica histórica: el ByT5-small incluido sirve como referencia para entrenar correctores sobre pares sintéticos derivados de transcripciones propias.
- Docencia y experimentación con Kraken: el repositorio ofrece un ejemplo completo de ajuste fino de PP-OCRv6 sobre una sola mano y un solo libro.

## Benchmarks y rendimiento

Resultados del pipeline completo v6 (incluye diccionario de época y modelo de trigramas; no son del reconocedor aislado):

| Conjunto | Referencia | WER | CER |
|---|---|---|---|
| 3 páginas retenidas | Transcripción oficial | 18,74 % | 4,43 % |
| 13 páginas fuera de entrenamiento y selección | Referencia diplomática | 4,10 % | 1,68 % |

Resultados de la línea base ByT5-small (beam 4) frente al pipeline v6:

| Sistema | WER retenidas | WER test |
|---|---|---|
| ByT5-small (reentrenamiento) | 21,89 % | 6,81 % |
| ByT5-small (ejecución del paper) | 21,26 % | 6,86 % |
| Pipeline v6 | 18,74 % | 3,49 % |

El autor advierte que el reentrenamiento de ByT5 no es bit-exacto respecto a la ejecución original del paper, cuyos pesos se perdieron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el reconocedor se ejecutó en una NVIDIA L4 durante el entrenamiento y el pipeline está pensado para inferencia por lotes en GPU.
- GPU recomendadas: NVIDIA L4 (entrenamiento), T4 (entrenamiento de la línea base ByT5); cualquier GPU con soporte CUDA para Kraken en inferencia.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras GPU de consumo; el tamaño de 3,8 GB del repositorio incluye pesos y código, pero no se detalla el reparto por fichero.
- Opciones de despliegue: Kraken con el pipeline oficial (`python -m ocr_pipeline.batch --config configs/final_v6.json`), instalación vía `requirements.txt` y `setup_pipeline.py --skip-install`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| KobayashiShiroe/OCR-pipeline-historical-data | HTR Kraken (PP-OCRv6 medium ajustado) | pt | research-use | no aplica | Hugging Face, 0 descargas |
| PP-OCRv6 medium (Kiessling, Zenodo) | OCR/HTR base | multilingüe | no disponible | no aplica | Zenodo |
| google/byt5-small | Corrector seq2seq | multilingüe | no disponible | 128 bytes de salida en el ajuste | Hugging Face |
| Tesseract / Kraken genéricos | OCR/HTR | multilingüe | open source | no aplica | Amplia |

No se dispone de datos de benchmarks comparativos con otros reconocedores HTR en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una sola mano y un solo libro; la generalización a otras manos, libros o épocas es limitada.
- Las etiquetas de entrenamiento fueron generadas automáticamente con Gemini 4 Argon y no revisadas por una persona, lo que introduce errores sistemáticos en el ground truth.
- El modelo aprende la notación de sus etiquetas (por ejemplo, `1.º` para ordinales), que puede no coincidir con la ortografía original del documento.
- Las métricas del pipeline incluyen diccionario y trigramas; no reflejan el reconocedor aislado.
- Licencia `research-use`: el uso comercial está restringido y requiere evaluación legal.
- Las imágenes de origen pertenecen a la Fundação Pró-Memória de São Carlos, con posibles restricciones adicionales sobre los datos.
- Solo portugués; no hay soporte para otros idiomas ni para texto impreso moderno.
- Riesgo de alucinación en la transcripción: al ser un reconocedor, puede generar caracteres o palabras plausibles pero incorrectos, especialmente en líneas degradadas.
- No hay información sobre sesgos más allá del dominio documental acotado.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/KobayashiShiroe/OCR-pipeline-historical-data
- Repositorio del pipeline: https://github.com/DeguShi/OCR-pipeline-historical-data
- PP-OCRv6 medium (Kiessling): https://doi.org/10.5281/zenodo.21788410
- Librería Kraken: no disponible en la información proporcionada
- Fundação Pró-Memória de São Carlos: no disponible en la información proporcionada
