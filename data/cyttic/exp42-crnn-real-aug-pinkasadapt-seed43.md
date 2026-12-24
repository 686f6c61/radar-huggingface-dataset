# cyttic/exp42-crnn-real-aug-pinkasadapt-seed43

## Resumen

`cyttic/exp42-crnn-real-aug-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de un proyecto de investigación denominado Pinkas pilot. El modelo se ha entrenado desde cero (finetune from scratch) con la semilla 43 sobre 564 líneas reales procedentes de 18 páginas adaptadas del corpus Pinkas, aplicando aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`.

El problema que resuelve es la transcripción automática de texto manuscrito histórico en documentos del tipo Pinkas (registros comunitarios judíos), un dominio con caligrafía compleja y variabilidad intra e inter-escribano. En las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado y decodificación greedy) el modelo alcanza un CER de 0,1127 y un WER de 0,3769, lo que lo sitúa como un punto de partida experimental reproducible pero todavía lejos de calidad de producción. El repositorio contiene 5.329.926 parámetros y pesa aproximadamente 0 GB, con licencia CC-BY-NC-SA-4.0, lo que restringe su uso comercial.

Su relevancia actual es limitada pero específica: es un experimento con semilla fijada (seed 43) que forma parte de una serie de ejecuciones comparables (`exp42`), útil para investigadores que quieran reproducir o comparar técnicas de aumentación sobre el dataset Pinkas publicado en Zenodo en 2019.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con decodificacion CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje; entrada variable por línea de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida restringida por el alfabeto del dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN, es decir, una red convolucional que extrae características de la imagen de la línea manuscrita seguida de capas recurrentes y una cabeza de clasificación entrenada con la función de pérdida CTC (Connectionist Temporal Classification). Este diseño permite mapear una secuencia de fotogramas visuales de longitud variable a una secuencia de caracteres sin necesidad de alineación previa entre imagen y transcripción.

El entrenamiento parte de pesos inicializados aleatoriamente (from scratch) con semilla 43, sobre 564 líneas reales extraídas de 18 páginas adaptadas del corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0). Se aplica aumentación de datos en tiempo de entrenamiento. No se proporciona información sobre número de épocas, tamaño de lote, criterio de parada ni si hubo ajuste fino posterior; tampoco se describe explícitamente la composición del dataset de entrenamiento más allá del recuento de líneas y páginas.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (line-level OCR/HWR) sobre imágenes adaptadas del dominio Pinkas.
- Transducción secuencia-a-secuencia mediante CTC, con salida alineada carácter a carácter sin segmentación previa.
- Decodificación greedy como modo de inferencia por defecto (según los resultados reportados en la model card).
- Funciona con imágenes preprocesadas con contraste estirado (contrast-stretched), tal y como se usó en las páginas de desarrollo.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general ni capacidades multimodales fuera del OCR.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingües más allá del alfabeto presente en el corpus de entrenamiento.

## Casos de uso

- Digitalización de registros comunitarios históricos (Pinkas): el modelo puede transcribir línea a línea páginas escaneadas del corpus Pinkas con un CER de 0,1127 en desarrollo, como primer paso para búsquedas o indexación de los registros.
- Línea base de investigación en HWR: al estar entrenado con una semilla fija (43) y documentar la aumentación aplicada, sirve como punto de comparación reproducible para evaluar técnicas de aumentación o variantes de arquitectura CRNN.
- Extracción de datos para humanidades digitales: investigadores pueden procesar lotes de páginas y obtener transcripciones preliminares que luego se corrigen manualmente, reduciendo el tiempo de anotación.
- Validación de pipelines de preprocesado: el modelo permite medir cómo afectan técnicas como el contraste estirado u otras normalizaciones al CER/WER sobre el mismo conjunto de desarrollo.
- Experimentación con decodificación CTC: comparar decodificación greedy frente a búsqueda por haz (beam search) o modelos de lenguaje externos sobre las predicciones guardadas en `dev_predictions.tsv`.
- Reproducción de experimentos: con los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento se puede auditar el efecto del aumento de datos y la semilla en un entorno controlado.
- Prototipado académico de reconocimiento de manuscrito en alfabetos específicos: útil para grupos que quieran adaptar una CRNN a otro corpus de características similares sin partir de un modelo comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,1127 | Dev: 3 páginas, 108 líneas | Contraste estirado, decodificación greedy |
| WER | 0,3769 | Dev: 3 páginas, 108 líneas | Contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje general sino de OCR especializado. El CER y el WER se reportan en la model card del autor y no se comparan contra otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5,33 millones de parámetros, la huella en memoria de los pesos en fp32 sería de aproximadamente 21 MB (5.329.926 × 4 bytes), por lo que cabe holgadamente en cualquier GPU convencional; la memoria real dependerá del tamaño de las imágenes de entrada y de las activaciones.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de parámetros, cualquier GPU consumer moderna es suficiente; no se detallan requisitos mínimos.
- Encaje en GPU consumer: sí, por el reducido número de parámetros, aunque no se documentan pruebas en hardware concreto.
- Opciones de despliegue: el repositorio proporciona `model.safetensors`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con formatos GGUF. El despliegue requiere cargar los pesos en el framework de entrenamiento original (no especificado en la model card) o portarlos manualmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-aug-pinkasadapt-seed43 | 5.329.926 | no disponible (entrada por línea de imagen) | CER 0,1127 / WER 0,3769 en dev (3 páginas, 108 líneas) | cc-by-nc-sa-4.0 | Hugging Face, 0 descargas, 0 likes |
| cyttic/exp42 (otras ejecuciones/seed) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otros modelos HWR/Pinkas publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información en la búsqueda proporcionada sobre modelos alternativos comparables en el dominio Pinkas ni sobre otros OCR/HWR publicados con métricas equivalentes; por tanto, la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial, exige atribución, obliga a compartir derivados con la misma licencia (ShareAlike) y no permite aplicar restricciones adicionales. Cualquier uso en producto comercial queda excluido.
- Entrenado únicamente sobre 564 líneas reales de 18 páginas adaptadas; el conjunto es muy reducido, lo que probablemente limita la generalización a otras páginas, escribanos o condiciones de captura.
- Métricas reportadas sobre un conjunto de desarrollo de solo 3 páginas y 108 líneas, con lo que la varianza de las estimaciones es alta y no se ofrece conjunto de test independiente en la información disponible.
- Riesgo alto de alucinación de caracteres: el WER de 0,3769 indica que aproximadamente 1 de cada 3 palabras se transcribe incorrectamente en desarrollo, incluso con contraste estirado.
- Dependencia del preprocesado: las métricas se obtuvieron con imágenes con contraste estirado y decodificación greedy; con otros preprocesados o decodificación el rendimiento puede diferir sustancialmente.
- No se especifican idiomas soportados ni el alfabeto de salida en la información disponible, más allá de que proviene del corpus Pinkas.
- No hay información sobre sesgos, datos de validación adicionales, ni sobre la estabilidad del modelo fuera del dominio.
- Repositorio con 0 descargas y 0 likes, y tamaño de repo reportado como 0.0 GB: conviene verificar la integridad y disponibilidad real de los artefactos antes de usarlo en producción.
- No es un modelo de propósito general: no sirve para generación de texto, razonamiento, código ni tareas multimodales distintas del OCR de línea.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt-seed43
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — sin URL directa en la información proporcionada.
- No se han encontrado en la búsqueda web otros enlaces relevantes (papers, blogs, repos, demos) para este modelo.
