# cyttic/exp42-crnn-p3augft-aug-unlab-f2k3p-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-aug-unlab-f2k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de su serie de experimentos `exp42` sobre escritura manuscrita histórica. El modelo está especializado en la lectura de líneas de texto del corpus Pinkas (registros manuscritos históricos judíos) y se obtiene mediante fine-tuning de un modelo previo de la misma serie, `exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43`, con semilla 43.

El problema que resuelve es la transcripción automática de líneas manuscritas de difícil lectura, un cuello de botella habitual en proyectos de humanidades digitales y archivos históricos. El modelo reporta sobre un conjunto de desarrollo de 3 páginas (108 líneas, con contraste estirado y decodificación greedy) un CER de 0,1473 y un WER de 0,4812, métricas que orientan sobre su precisión real: es un modelo experimental de investigación, no un lector de producción.

Es relevante ahora como ejemplo de modelo pequeño (5,3 millones de parámetros) entrenado con aumento de datos y datos no etiquetados, publicado en el Hub con licencia MIT. Su interés es metodológico: muestra cómo adaptar un lector CRNN/CTC a un corpus histórico concreto mediante fine-tuning sobre tan solo 83 líneas reales de 3 páginas de adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre escritura manuscrita del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con cabeza CTC, la arquitectura estándar para reconocimiento de texto en imagen: capas convolucionales que extraen características visuales de la línea de texto, una secuencia recurrente que modela el orden de lectura y una capa CTC que permite alinear las predicciones con la transcripción sin segmentación carácter a carácter. El identificador del modelo indica un backbone CRNN con el prefijo de configuración `p3augft`, coherente con la serie de experimentos `exp42`.

El entrenamiento parte de un checkpoint previo de la misma familia (`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43`) y aplica fine-tuning con semilla 43 sobre 83 líneas reales de Pinkas correspondientes a 3 páginas de adaptación. El aumento de datos en tiempo de entrenamiento está activado (`exp42_pinkas/pinkas_augment.py`) e incluye una rotación con fold 2 (A1 rotation fold 2). Las páginas retenidas para evaluación son pinkas:Page 112_2, pinkas:Page 127_2, pinkas:Page 131_1, pinkas:Page 116_2, pinkas:Page 105_2 y pinkas:Page 113_1. El origen de los datos es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se especifican el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, algo esperable en un modelo discriminativo de este tipo.

## Capacidades

- Reconocimiento de líneas de texto manuscrito del corpus Pinkas (escritura histórica) en imágenes.
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC; la model card reporta las métricas con decodificación greedy.
- Adaptación a un dominio específico mediante fine-tuning con pocas líneas anotadas (83 líneas reales).
- Robustez frente a variaciones geométricas gracias al aumento de datos de rotación activado en entrenamiento.
- No dispone de capacidad de generación de texto conversacional, tool calling, agentes, visión general ni razonamiento multi-paso.
- Soporte multilingüe no documentado; no disponibles idiomas declarados en el Hub.

## Casos de uso

- Transcripción asistida de archivos históricos: el modelo puede pretranscribir líneas del corpus Pinkas para que un paleógrafo las revise, reduciendo el tiempo de etiquetado manual aunque el WER de 0,4812 exija revisión completa.
- Pipeline de humanidades digitales: integración como componente OCR dentro de una cadena de procesado de documentos (detección de líneas, recorte, CRNN CTC, corrección posterior con un modelo de lenguaje).
- Etiquetado semiautomático de nuevos corpus: usar las predicciones en imágenes relevantes del dominio Pinkas como preetiquetas para acelerar la anotación de ground truth.
- Investigación en adaptación de bajo recurso: punto de partida para estudiar fine-tuning con decenas de líneas y aumento de datos en reconocimiento de escritura histórica, reproducible gracias a la semilla 43 fijada.
- Evaluación comparativa de modelos OCR pequeños: línea base de 5,3 M de parámetros para contrastar con lectores OCR genéricos en documentos manuscritos.
- Extracción de texto en entornos con recursos mínimos: al ser un modelo de 5,3 M de parámetros, puede ejecutarse en CPU sin problema para lotes pequeños de líneas recortadas.
- Análisis estadístico de colecciones documentales: transcripción masiva con métricas de confianza CTC para filtrar líneas bien leídas (CER bajo) frente a las dudosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento en la model card son las métricas del conjunto de desarrollo:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1473 | 3 páginas de dev, 108 líneas, contraste estirado, greedy |
| WER | 0,4812 | 3 páginas de dev, 108 líneas, contraste estirado, greedy |

No se proporcionan comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision float32 (5,3 M de parámetros ≈ 21 MB de pesos), con overhead de activaciones mínimo para líneas individuales; no disponible una medición oficial.
- GPU recomendadas: práctica habitual para CRNN de este tamaño es CPU o GPUs de gama media; no disponible una recomendación del autor.
- Cabe en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4090) con holgura amplia, y es viable en CPU para lotes moderados.
- Opciones de despliegue: los pesos están en `model.safetensors`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (modelo no generativo, no aplica normalmente). Requiere el código de inferencia del repositorio del autor o reimplementar el CRNN según la arquitectura del experimento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Metricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-unlab-f2k3p-seed43 | 5,3 M | Pinkas (manuscrito histórico) | no aplica (línea) | CER 0,1473 / WER 0,4812 en dev | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43 | no disponible | Pinkas (checkpoint previo) | no aplica | no disponible | no disponible | Hugging Face |
| OCR genéricos tipo Tesseract | no disponible | imprenta y manuscritos generales | no aplica | no disponible | Apache 2.0 | open source |

La comparativa con otras alternativas queda limitada: no hay métricas disponibles de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Métricas de validación moderadas: CER 0,1473 y WER 0,4812 sobre solo 108 líneas de desarrollo, con contraste estirado y decodificación greedy; el error es alto para uso sin revisión humana.
- Riesgo de sobreajuste: el fine-tuning se hizo con 83 líneas reales de 3 páginas de adaptación, por lo que la generalización a páginas y manos distintas es incierta.
- Sesgo de dominio: el modelo está especializado en el corpus Pinkas; su rendimiento fuera de ese corpus (otra escritura, otra caligrafía, otro idioma) no está documentado.
- Riesgo de alucinación: en un CRNN/CTC el error se manifiesta como sustituciones, inserciones y omisiones de caracteres; las transcripciones pueden contener texto plausible pero incorrecto y no deben tomarse como verdad sin revisión.
- Restricciones de licencia: pesos con licencia MIT, permisiva para uso comercial; sin embargo, los datos de entrenamiento proceden del Pinkas Dataset con licencia CC-BY-4.0, que exige atribución al redistribuir obras derivadas del dataset.
- Documentación escasa: la model card no detalla arquitectura exacta, hiperparámetros, composición del preentrenamiento ni requisitos de entrada (tamaño de imagen, normalización), lo que complica la reproducción.
- Modelo de investigación con 0 descargas y 0 likes en el Hub en el momento de la consulta; sin comunidad ni mantenimiento conocidos.
- No apto como componente único de un flujo de OCR de producción sin un sistema de detección de líneas, preprocesado (el dev usa contraste estirado) y corrección posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f2k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3472444
- Ficheros incluidos en el repo: model.safetensors, results.json, dev_predictions.tsv, train log (disponibles en la página del modelo).
