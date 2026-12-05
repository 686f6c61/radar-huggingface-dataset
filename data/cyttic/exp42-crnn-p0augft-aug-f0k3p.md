# cyttic/exp42-crnn-p0augft-aug-f0k3p

## Resumen

`exp42-crnn-p0augft-aug-f0k3p` es un modelo de reconocimiento óptico de escritura manuscrita (HTR) desarrollado por el usuario `cyttic` como parte de la serie experimental "exp42" o "Pinkas pilot". Se trata de un modelo CRNN (red convolucional recurrente) con decodificación CTC, entrenado específicamente para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos anotados manualmente. El modelo parte de un checkpoint previo (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se afina con 108 líneas reales del corpus.

Con 5.329.926 parámetros totales, es un modelo compacto orientado a una tarea muy concreta: la transcripción de líneas manuscritas. No es un modelo generativo de propósito general ni un LLM; su relevancia radica en el ámbito de la digitalización de patrimonio documental, donde los modelos especializados con pocos parámetros pueden superar a sistemas genéricos en dominios con escritura histórica difícil.

La model card reporta un CER de 0,1682 y un WER de 0,5264 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con preprocesado de contraste y decodificación greedy. El repositorio incluye pesos en safetensors, resultados y predicciones de desarrollo, lo que facilita la reproducibilidad dentro de su contexto experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas, no de contexto tokenizado) |
| Tipos de cuantización | no disponible (solo safetensors publicado) |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas, presumiblemente hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con CTC, una arquitectura clásica en HTR: capas convolucionales que extraen características visuales de la imagen de línea, seguidas de capas recurrentes que modelan la secuencia temporal y una cabeza CTC que alinea la salida con la transcripción sin necesidad de segmentación carácter a carácter. No se dispone de detalles sobre el número de capas, canales o unidades recurrentes en la información proporcionada.

El entrenamiento consiste en un fine-tuning desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 42 y 108 líneas reales de 3 páginas adaptadas del corpus Pinkas. Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotación (A1 rotation fold 0). Las páginas de validación retenidas fueron Pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). No se especifica el número de tokens ni la composición completa del dataset de preentrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imágenes de líneas a secuencia de caracteres).
- Decodificación CTC greedy (reportada en la model card).
- Aumento de datos de rotación y variaciones de contraste durante el entrenamiento.
- Especialización en escritura histórica del corpus Pinkas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento, visión general ni audio.
- Capacidades multilingües: no disponible; el dominio es el corpus Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas de documentos del corpus Pinkas, adecuado por su entrenamiento específico sobre esa escritura y su bajo coste computacional.
- Investigación en HTR: sirve como baseline reproducible (semilla 42, pesos y predicciones publicadas) para comparar técnicas de aumento de datos o fine-tuning en corpus pequeños.
- Anotación asistida de archivos: puede pretranscribir líneas para que humanistas corrijan, reduciendo el esfuerzo manual en colecciones con escritura similar.
- Experimentos de adaptación de dominio: al ser un fine-tuning desde un checkpoint previo, es útil para estudiar cómo 108 líneas reales afectan al CER en escritura histórica.
- Evaluación de preprocesado: la model card reporta resultados con estiramiento de contraste, por lo que el modelo permite medir el impacto de técnicas de preprocesado de imagen en HTR.
- Docencia y prototipado: con ~5,3 M de parámetros, puede ejecutarse en CPU o GPU modesta para demostraciones de pipelines OCR/HTR en entornos educativos.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1682 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,5264 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, los pesos en fp32 ocupan aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; una GTX 1050, RTX 3050 o incluso CPU son suficientes para inferencia por líneas.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM.
- Opciones de despliegue: al ser un CRNN con CTC y pesos safetensors, requiere un runtime compatible con la arquitectura (por ejemplo, PyTorch con el código del autor); no se indica soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a transformers generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma serie o categoría con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo experimental de un solo autor, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Entrenado sobre un corpus muy específico (Pinkas) y con solo 108 líneas de fine-tuning; la generalización a otras escrituras o dominios es incierta.
- WER elevado (0,5264) en desarrollo, lo que implica que más de la mitad de las palabras pueden contener errores; requiere corrección humana.
- Riesgo de sobreajuste a las páginas y al preprocesado reportados (contraste estirado, decodificación greedy).
- Idiomas soportados no documentados; no se garantiza funcionamiento fuera del hebreo histórico del corpus.
- Licencia MIT permite uso comercial, pero el corpus Pinkas subyacente es CC-BY-4.0 y debe atribuirse según sus términos.
- No se documentan sesgos, pero al tratarse de un corpus histórico limitado, los errores pueden concentrarse en estilos de escritura poco representados.
- No hay información sobre cuantizaciones ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Corpus Pinkas (Zenodo 2019): https://zenodo.org/records/3231929 (referencia indicada en la model card como "The Pinkas Dataset", CC-BY-4.0)
