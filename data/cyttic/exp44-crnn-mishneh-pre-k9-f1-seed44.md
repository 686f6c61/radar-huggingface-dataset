# cyttic/exp44-crnn-mishneh-pre-k9-f1-seed44

## Resumen

`cyttic/exp44-crnn-mishneh-pre-k9-f1-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario cyttic en Hugging Face. Se trata del experimento número 44 de una línea de investigación sobre un método de "páginas sin etiquetar" aplicado a manuscritos hebreos, en concreto al *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardí). El modelo es un lector CRNN con decodificación CTC entrenado desde cero (sin preentrenamiento) con 50.000 líneas sintéticas generadas localmente.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks públicos ni model card extensa. Aporta, eso sí, un punto de referencia reproducible (semilla 44, fold 1) para medir el rendimiento de un CRNN CTC entrenado con datos sintéticos sobre un corpus histórico real, con métricas de desarrollo publicadas (CER 0,2764 y WER 0,9030 sobre 152 líneas de dos páginas).

El modelo tiene 5.329.926 parámetros según los metadatos del Hub, licencia MIT y pesos en formato safetensors. No se declaran idiomas soportados ni pipeline en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el corpus objetivo es hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con cabecera CTC, es decir, una red convolucional que extrae características de la imagen de la línea manuscrita seguida de capas recurrentes y una capa de salida CTC que produce la transcripción sin necesidad de segmentación a nivel de carácter. Se entrenó desde cero (sin inicialización preentrenada) con 50.000 líneas sintéticas del conjunto local `mt_glyph_d_f1_50k`, en la ejecución `d_f1_pre_s44`, semilla 44 y fold 1.

El experimento forma parte de un método denominado "unlabelled-pages" (exp44) probado sobre un segundo manuscrito. No se documentan en la información disponible detalles sobre número de épocas, optimizador, aumentos de datos, tamaño de las imágenes de entrada ni composición del conjunto sintético más allá del recuento de líneas. Las transcripciones de referencia provienen del taller HTR Winter School 2025 (grupo de hebreo, liderado por Bianca Plattner, CC BY-SA 4.0) y las imágenes del proyecto "Ktiv" de la British Library y la National Library of Israel.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre escritura hebrea sefardí histórica.
- Transcripción con decodificación CTC (greedy según la model card).
- Entrenamiento y evaluación sobre un manuscrito concreto (*Mishneh Torah*, British Library Or. 10037).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo más allá del hebreo del corpus objetivo.

## Casos de uso

- Transcripción asistida de manuscritos hebreos medievales: el modelo produce una hipótesis de transcripción por línea que un investigador puede corregir, útil como primer paso en proyectos de edición digital de textos históricos.
- Evaluación de métodos de entrenamiento sintético para HTR: al estar entrenado solo con 50.000 líneas sintéticas y publicar CER/WER de desarrollo, sirve como línea base reproducible (semilla 44, fold 1) para comparar variantes del método exp44.
- Investigación en métodos de "páginas sin etiquetar": el checkpoint documenta un punto concreto de una serie experimental sobre aprendizaje con datos no etiquetados en manuscritos.
- Análisis de errores en escritura sefardí del siglo XV: los valores CER 0,2764 y WER 0,9030 permiten estudiar qué tipos de glifos o ligaduras fallan en un CRNN CTC de 5,3 M de parámetros.
- Prototipado de pipelines HTR ligeros: con algo más de 5 millones de parámetros, el modelo puede ejecutarse en hardware modesto para experimentos de decodificación CTC o ajuste fino sobre nuevas líneas.
- Reproducción académica del experimento: la semilla y el fold están fijados en el nombre del modelo, lo que facilita replicar la configuración en estudios comparativos de HTR.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de desarrollo sobre 2 páginas (152 líneas) con decodificación greedy:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2764 |
| WER (Word Error Rate) | 0,9030 |
| Conjunto de evaluacion | 2 paginas, 152 lineas, decodificacion greedy |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo HTR de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros y pesos en safetensors, la huella en memoria es del orden de decenas de megabytes en precisión completa, aunque el coste real depende del tamaño de las imágenes de línea.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con soporte para operaciones convolucionales y recurrentes (incluidas GPUs consumer) sería suficiente en principio.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se documenta en la información disponible.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI; son herramientas orientadas a LLM y no aplican directamente a un CRNN CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (HTR sobre hebreo manuscrito) ni resultados de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción.
- Los datos de entrenamiento (imágenes de línea y conjuntos sintéticos) no están publicados, lo que impide reproducir el entrenamiento por completo.
- Métricas de desarrollo elevadas: CER 0,2764 y WER 0,9030 sobre solo 2 páginas (152 líneas) con decodificación greedy; el WER superior al 90 % indica una calidad de transcripción baja a nivel de palabra.
- Ámbito muy restringido: un único manuscrito (*Mishneh Torah*, Or. 10037) y una sola escritura (sefardí del siglo XV); no hay garantía de generalización a otros manuscritos o escrituras.
- No se declaran idiomas soportados en el Hub; el modelo está orientado al hebreo del corpus.
- Licencia MIT para los pesos, pero las transcripciones de referencia son CC BY-SA 4.0 y las imágenes pertenecen a la British Library y la National Library of Israel, con condiciones de uso propias que deben respetarse.
- No hay información sobre sesgos, alucinación (en el sentido de transcripciones incorrectas) ni restricciones adicionales de uso comercial más allá de la licencia MIT.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f1-seed44
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imágenes): British Library / The National Library of Israel (sin URL directa en la información disponible)
