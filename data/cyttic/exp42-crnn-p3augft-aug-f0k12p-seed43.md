# cyttic/exp42-crnn-p3augft-aug-f0k12p-seed43

## Resumen

`exp42-crnn-p3augft-aug-f0k12p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR de escritura a mano) desarrollado por el usuario `cyttic` como parte de una serie experimental denominada exp42, centrada en la lectura del dataset Pinkas (documentos históricos en hebreo cursivo). Se trata de un CRNN (red neuronal convolucional recurrente) con cabeza CTC, afinado a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` con la semilla 43 sobre 428 líneas reales extraídas de 12 páginas adaptadas del corpus Pinkas.

El modelo no es un modelo de lenguaje generativo, sino un lector de líneas de texto manuscrito entrenado con aumentos de datos en tiempo de entrenamiento (rotación A1, fold 0) y evaluado con decodificación greedy sobre tres páginas de desarrollo (108 líneas, contraste estirado), obteniendo un CER de 0,0939 y un WER de 0,3279. Es relevante ahora por su uso en proyectos de digitalización de registros históricos manuscritos y como punto de referencia experimental reproducible de bajo coste (5,3 millones de parámetros) en la tarea de transcripción de líneas.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creación el 5 de diciembre de 2026 y última actualización el 17 de diciembre de 2026. La licencia CC BY-NC-SA 4.0 restringe el uso a fines no comerciales, y el tamaño del repositorio declarado es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza de decodificacion CTC (reconocimiento de lineas de texto manuscrito) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/texto por lineas, no ventana de contexto autoregresiva) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (entrenado sobre lineas del dataset Pinkas, corpus de documentos historicos) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN con salida CTC para transcripción de líneas de texto manuscrito. El modelo se ha afinado desde el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k`, con semilla 43, sobre 428 líneas reales de 12 páginas adaptadas del corpus Pinkas. Durante el entrenamiento se aplicó aumento de datos mediante `exp42_pinkas/pinkas_augment.py`, incluyendo rotación A1 con fold 0. Las páginas de retención (held-out) fueron `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las líneas citadas.

La evaluación se realizó sobre tres páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy), obteniendo CER 0,0939 y WER 0,3279. El modelo se distribuye con los ficheros `model.safetensors`, `results.json`, `dev_predictions.tsv` y un log de entrenamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de líneas de texto manuscrito del dominio Pinkas (documentos históricos) mediante salida CTC.
- Transcripción a nivel de línea, con métricas reportadas de CER y WER.
- Entrenamiento y evaluación con aumentos de datos (rotación A1) para mejorar la robustez a variaciones de orientación.
- Inferencia con decodificación greedy.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, uso como agente ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles más allá del dominio del corpus Pinkas.

## Casos de uso

- Digitalización de registros históricos manuscritos: el modelo transcribe líneas de documentos del corpus Pinkas, lo que permite convertir imágenes de registros en texto indexable para archivos y bibliotecas.
- Reconstrucción de archivos comunitarios: con un discernimiento a nivel de línea documentado (CER 0,0939 sobre desarrollo), puede usarse como primer paso de un pipeline de transcripción asistida con revisión humana.
- Sistemas de búsqueda sobre fondos manuscritos: las transcripciones generadas pueden alimentar índices de texto completo para localizar pasajes en colecciones históricas.
- Evaluación de técnicas de aumento de datos: el modelo sirve como referencia reproducible para medir el efecto de rotaciones A1 y del afinado sobre un checkpoint previo.
- Investigación en reconocimiento de escritura cursiva histórica: el dominio Pinkas (hebreo cursivo de registros rabínicos) es un caso de estudio específico para modelos CRNN+CTC de bajo coste.
- Prototipado en entornos con recursos limitados: con 5,3 millones de parámetros, es adecuado para experimentos de despliegue ligero en GPU de gama media o incluso CPU en inferencia por lotes.
- Generación de conjuntos de predicciones para análisis de errores: el repositorio incluye `dev_predictions.tsv`, útil para auditar fallos de transcripción y guiar reentrenamientos.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las métricas de desarrollo del autor:

| Conjunto | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|
| Dev (3 paginas, contraste estirado) | 108 | Greedy | 0,0939 | 0,3279 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros en safetensors, la huella de pesos sería muy reducida, pero no se documenta el requisito real.
- GPU recomendadas: no disponibles; no se especifica hardware de entrenamiento ni de inferencia.
- Cabida en GPU de consumo: no disponible; por el tamaño del modelo es plausible, pero no está confirmado en la documentación.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo es un CRNN, no un transformer de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f0k12p-seed43 | 5.329.926 | No aplica | CER 0,0939 / WER 0,3279 en dev (108 lineas) | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k (checkpoint base) | No disponible | No aplica | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| Otros modelos CRNN+CTC para OCR manuscrito | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se limita a 428 líneas reales de 12 páginas del corpus Pinkas, por lo que la generalización fuera de ese dominio es incierta.
- Riesgo de alucinación: en un modelo CTC no hay generación libre, pero sí errores de sustitución e inserción; el WER de 0,3279 indica una tasa de error por palabra elevada.
- Limitaciones de idioma y dominio: los idiomas soportados no están disponibles y el modelo está entrenado sobre escritura cursiva histórica del corpus Pinkas; no se garantiza su uso en otros alfabetos o estilos.
- Restricción de licencia: CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir igual; cualquier aplicación productiva comercial requeriría autorización expresa.
- Caveats para producción: el repositorio no indica pipeline ni proceso de uso, el tamaño declarado del repo es 0,0 GB, y no hay descargas ni validación comunitaria; el modelo debe considerarse experimental.
- La evaluación usa decodificación greedy y contraste estirado en las páginas de desarrollo, condiciones que pueden no reproducirse en datos reales sin preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k12p-seed43
- Checkpoint base referenciado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
