# cyttic/exp42-crnn-p3ft-k12p-seed44

## Resumen

`exp42-crnn-p3ft-k12p-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por el autor de Hugging Face `cyttic` dentro de una serie de experimentos denominada «pinkas pilot (exp42)». Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC (Connectionist Temporal Classification), especializada en transcribir líneas de texto manuscrito hebreo histórico procedentes del *Pinkas Dataset*. El modelo no es un modelo de lenguaje generativo ni un transformer: es un lector de líneas de imagen a texto.

El modelo es un ajuste fino (fine-tune) del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`, entrenado con 326 líneas reales del Pinkas repartidas en 12 páginas adaptadas, con semilla 44. Sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación voraz) alcanza un CER de 0,1658 y un WER de 0,5276. Es relevante para investigadores en humanidades digitales que trabajan con corpus manuscritos hebreos y necesitan transcripciones automáticas de bajo coste computacional.

Con 5.329.926 parámetros totales, es un modelo muy ligero, pensado para ejecutarse en CPU o en GPU de gama baja. El repositorio contiene `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. La licencia es MIT y no se declaran idiomas soportados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (solo se publica safetensors en fp32/fp16 sin declarar) |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito histórico del Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imágenes: capas convolucionales que extraen características de la imagen de la línea manuscrita, seguidas de capas recurrentes que modelan la secuencia temporal y una cabeza de salida CTC que alinea caracteres sin necesidad de segmentación explícita. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k` (preentrenamiento con glifos sintéticos generados por LLM, según el nombre del checkpoint) y se ajusta con 326 líneas reales del Pinkas sobre 12 páginas adaptadas, con semilla 44.

Los datos de entrenamiento provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se especifica en la información disponible el número de tokens, la composición exacta del dataset de preentrenamiento ni si se aplicaron técnicas de aumento de datos más allá del estiramiento de contraste usado en evaluación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (HTR) sobre escritura hebrea histórica del corpus Pinkas.
- Transcripción línea a línea con decodificación CTC (voraz en los resultados reportados).
- Salida de secuencia de caracteres alineada con la imagen de entrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el modelo está especializado en un único dominio y script.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas de manuscritos del Pinkas, lo que permite a archiveros y bibliotecas generar índices buscables a partir de imágenes escaneadas sin transcripción manual.
- Investigación en humanidades digitales: los historiadores pueden procesar corpus de pinkasim (registros comunitarios judíos) y obtener texto alineado con las imágenes para análisis léxico y estadístico.
- Preprocesado para pipelines de OCR histórico: al ser un modelo ligero de 5,3 M de parámetros, puede integrarse como etapa de reconocimiento en un pipeline mayor (detección de líneas, normalización, reconocimiento) ejecutándose en CPU.
- Evaluación comparativa de arquitecturas HTR: sirve como baseline reproducible (semilla 44, checkpoint preentrenado declarado) para comparar CRNN frente a modelos transformer en HTR hebreo.
- Anotación asistida: las predicciones (`dev_predictions.tsv`) permiten a paleógrafos corregir transcripciones en lugar de escribir desde cero, reduciendo el coste de anotación.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite inferencia en portátiles o servidores sin GPU, útil para proyectos con presupuesto computacional escaso.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación voraz):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,1658 |
| WER (dev) | 0,5276 |
| Lineas de evaluacion | 108 |
| Paginas de evaluacion | 3 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 M de parámetros equivalen a unos 21 MB de pesos); en la práctica, la memoria vendrá dominada por el tamaño del lote de imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en Raspberry Pi para inferencia por línea.
- Opciones de despliegue: PyTorch nativo con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo CRNN-CTC).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos HTR ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con 326 líneas de 12 páginas del Pinkas; probablemente generaliza mal a otros escribanos, épocas o estilos caligráficos no representados.
- Riesgo de alucinación: como todo modelo CTC, puede producir caracteres plausibles pero incorrectos en zonas degradadas de la imagen; el WER de 0,5276 en dev indica que más de la mitad de las palabras contienen algún error.
- Limitaciones de contexto o idioma: especializado en hebreo manuscrito histórico; no se declaran idiomas soportados y no debe usarse fuera de ese dominio.
- Restricciones de licencia: licencia MIT para el modelo; los datos de entrenamiento del Pinkas Dataset son CC-BY-4.0, por lo que la atribución a Rabaev, Kurar Barakat y El-Sana es obligatoria en trabajos derivados.
- Caveat para producción: el CER de 0,1658 se obtiene con estiramiento de contraste y decodificación voraz sobre solo 108 líneas; el rendimiento en producción con imágenes sin preprocesar puede ser peor. No hay datos de robustez ante rotaciones, ruido o resoluciones distintas.
- El repositorio tiene 0 descargas y 0 likes, y no se declara pipeline en Hugging Face; la integración con `transformers` no está garantizada y requerirá cargar los pesos manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): no disponible el enlace directo en la información proporcionada; referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0.
