# cyttic/exp42-crnn-p3ft-k1p

## Resumen

exp42-crnn-p3ft-k1p es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por el grupo cyttic, especializado en la lectura de texto hebreo manuscrito histórico mediante una arquitectura CRNN (red convolucional recurrente) con decodificación CTC. Se trata de un fine-tuning del modelo base `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k`, entrenado con 12 líneas reales del corpus Pinkas y una página de adaptación, con semilla 42.

El modelo resuelve el problema de transcripción de manuscritos históricos en hebreo, un dominio donde los OCR comerciales fallan por la variabilidad caligráfica, la degradación del papel y la ausencia de separación clara entre palabras. Su relevancia radica en que forma parte de una línea experimental (exp42) orientada a adaptar modelos preentrenados con datos sintéticos generados por LLM a dominios reales con muy pocos ejemplos anotados.

Con 5,3 millones de parámetros, es un modelo extremadamente compacto pensado para investigación y experimentación, no para producción a gran escala. Los resultados reportados en el conjunto de desarrollo (CER 0,6020, WER 0,9849) indican que el modelo se encuentra en una fase piloto temprana y su precisión es todavía limitada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito histórico, inferido del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con función de pérdida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila de capas convolucionales extrae características visuales de la imagen de la línea de texto, una capa recurrente modela la secuencia temporal y una cabeza CTC produce la transcripción sin necesidad de alineación explícita entre caracteres e imagen.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k`, un modelo preentrenado con glifos sintéticos generados por LLM (de ahí el sufijo `llmgen`). El fine-tuning se realizó con 12 líneas reales del corpus Pinkas más una página de adaptación, con semilla 42 y contraste estirado de las imágenes. El corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0) contiene manuscritos hebreos históricos. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de texto hebreo histórico.
- Transcripción a nivel de carácter mediante decodificación CTC (greedy en la evaluación reportada).
- Adaptación a dominio mediante fine-tuning con pocas muestras (12 líneas reales).
- Procesamiento de imágenes con preprocesado de contraste estirado.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües más allá del hebreo del corpus de entrenamiento.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede transcribir líneas de texto de documentos del corpus Pinkas, sirviendo como base para pipelines de digitalización de archivos históricos.
- Investigación en HWR de baja resource: sirve como punto de partida para experimentar con adaptación de dominio usando pocas muestras anotadas, replicando el esquema de fine-tuning del autor.
- Generación de datos sintéticos para OCR: el modelo preentrenado con glifos generados por LLM puede usarse para estudiar la transferencia de datos sintéticos a dominios reales.
- Evaluación comparativa de arquitecturas CRNN: su tamaño reducido (5,3 M de parámetros) permite ejecutar experimentos de ablación en hardware modesto.
- Prototipado de lectores CTC: útil para desarrolladores que quieran integrar un lector CTC en un pipeline de OCR y necesiten un checkpoint ligero de referencia.
- Docencia y reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita la reproducibilidad en entornos académicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER (dev, 3 páginas, 108 líneas) | 0,6020 |
| WER (dev, 3 páginas, 108 líneas) | 0,9849 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 5,3 M de parámetros en safetensors).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por líneas.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime personalizado (PyTorch) más que servidores de LLM como vLLM, TGI u Ollama, que no aplican a esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-k1p | 5,3 M | no disponible | HWR hebreo histórico | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k | no disponible | no disponible | HWR hebreo (preentrenado) | no disponible | Hugging Face |
| Tesseract (LSTM) | no disponible | no disponible | OCR general | Apache 2.0 | GitHub |
| Kraken | no disponible | no disponible | HWR histórico | Apache 2.0 | GitHub |

No se dispone de datos de rendimiento comparables publicados para estos modelos en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Precisión muy baja en el conjunto de desarrollo: CER 0,6020 y WER 0,9849 indican que más de la mitad de los caracteres se transcriben incorrectamente y casi ninguna palabra completa coincide.
- Entrenado con solo 12 líneas reales y una página de adaptación, lo que limita severamente su generalización.
- Sesgos conocidos: no documentados, pero el corpus Pinkas representa un subconjunto específico de manuscritos hebreos históricos.
- Riesgo de alucinación: en modelos CTC la salida está restringida al vocabulario de caracteres, pero las confusiones entre glifos similares son frecuentes.
- Limitaciones de idioma: únicamente hebreo del corpus Pinkas; no se ha validado en otros idiomas ni en hebreo moderno impreso.
- Restricciones de licencia: MIT permite uso comercial, pero el corpus de entrenamiento (Pinkas, CC-BY-4.0) impone atribución.
- Caveat para producción: no apto para uso en producción dado su nivel de error; es un checkpoint de investigación piloto.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k1p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k
- Corpus Pinkas (Zenodo 2019): https://zenodo.org/records/3233824 (Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0)
