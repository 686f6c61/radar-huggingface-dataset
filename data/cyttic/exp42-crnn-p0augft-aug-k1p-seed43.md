# cyttic/exp42-crnn-p0augft-aug-k1p-seed43

## Resumen

`exp42-crnn-p0augft-aug-k1p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) para texto manuscrito histórico, desarrollado por el usuario `cyttic` en el marco de una serie de experimentos denominada "exp42". Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, diseñada específicamente para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos hebreos históricos. El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con la semilla 43 sobre 12 líneas reales del Pinkas con una página de adaptación.

El modelo resuelve un problema muy concreto: la transcripción automática de líneas de manuscritos hebreos históricos con dominios de datos muy limitados (pocas líneas de entrenamiento). Su relevancia es acotada y experimental: no es un modelo de propósito general, sino una pieza de investigación dentro de una campaña de experimentos de OCR histórico. Con 5,3 millones de parámetros, es un modelo extremadamente pequeño orientado a un dominio estrecho, y sus métricas de desarrollo (CER 0,4012, WER 0,9290) reflejan un rendimiento todavía limitado propio de un escenario de adaptación con muy pocos datos.

No se dispone de información sobre la arquitectura interna detallada, el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las 12 líneas reales de Pinkas y la página de adaptación mencionadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un diseño clásico para reconocimiento de texto en imágenes: capas convolucionales para extraer características visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza CTC que alinea la salida con la transcripción sin necesidad de segmentación a nivel de carácter. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta con la semilla 43 sobre 12 líneas reales del corpus Pinkas, con una sola página de adaptación y aumento de datos activado en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`).

El conjunto de datos procede del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). El entrenamiento es de tipo supervisado con CTC; no se menciona RLHF, DPO ni ninguna técnica de alineación. La innovación principal es metodológica: evaluar la capacidad de adaptación de un CRNN preentrenado a un dominio manuscrito con muy pocos datos reales, apoyándose en aumento de datos.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo histórico (transcripción de imagen a texto).
- Decodificación CTC greedy sobre líneas de imagen preprocesadas (contraste estirado en el conjunto de desarrollo).
- Adaptación a dominio mediante finetune con pocas muestras (12 líneas reales).
- Aumento de datos en tiempo de entrenamiento para robustez frente a variaciones de escritura.
- No soporta tool calling ni function calling.
- No está orientado a razonamiento multi-paso ni a agentes.
- Capacidades multilingües: no disponible; el dominio es específicamente manuscrito hebreo del corpus Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo transcribe líneas de documentos del corpus Pinkas, útil para proyectos de archivo y humanidades digitales que necesiten texto buscable a partir de imágenes.
- Investigación en OCR de bajo recurso: sirve como punto de partida para estudiar cómo se comporta un CRNN preentrenado al adaptarse con muy pocas líneas reales y aumento de datos.
- Reproducción de experimentos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite reproducir y auditar la campaña exp42 con la semilla 43.
- Baseline para comparativas de adaptación de dominio: su CER de 0,4012 en desarrollo ofrece una referencia para medir mejoras de otras estrategias de aumento o de arquitecturas alternativas.
- Preprocesado en pipelines de transcripción asistida: puede integrarse como primer paso de un flujo que combine OCR y corrección humana o por modelo de lenguaje sobre las líneas con mayor confianza.
- Docencia y prototipado en OCR histórico: su tamaño reducido (5,3 M de parámetros) y licencia MIT permiten usarlo en entornos académicos y pruebas de concepto sin coste de licencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,4012 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0,9290 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros); en la práctica cabe en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, con enorme margen.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia por línea en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-k1p-seed43 | 5,3 M | no disponible | CER 0,4012 / WER 0,9290 (dev) | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros CRNN-CTC para OCR histórico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,4012 y WER de 0,9290 en desarrollo indican que una gran parte del texto transcrito contiene errores; no es apto para producción sin revisión humana.
- Dominio muy estrecho: entrenado sobre 12 líneas reales del corpus Pinkas con una página de adaptación; la generalización a otros manuscritos, escribas o estilos es incierta.
- Sesgos conocidos: no documentados; al derivar de un corpus histórico concreto, puede heredar sesgos de ese material en cuanto a estilos de escritura y vocabulario.
- Riesgo de alucinación: en OCR, el equivalente son caracteres o palabras inventados en la decodificación CTC; con CER alto este riesgo es considerable.
- Limitaciones de contexto e idioma: no se documentan ventanas de contexto ni idiomas soportados; el uso previsto es el hebreo manuscrito histórico.
- Restricciones de licencia: licencia MIT, que permite uso comercial; el corpus Pinkas subyacente es CC-BY-4.0, por lo que conviene respetar la atribución de los datos.
- Caveat para producción: modelo experimental de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k1p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3234345 (referencia citada en la model card; enlace no verificado en la búsqueda)
