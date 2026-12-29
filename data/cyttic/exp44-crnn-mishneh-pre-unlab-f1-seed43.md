# cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed43

## Resumen

`exp44-crnn-mishneh-pre-unlab-f1-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face y liberado con licencia MIT. Se trata de un lector CRNN con capa CTC, entrenado desde cero con 50.000 líneas sintéticas (conjunto local `mt_glyph_c_f1_50k`) para transcribir escritura sefardí del siglo XV procedente del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037).

El modelo corresponde a la ejecución `c_f1_pre_s43` del experimento exp44, que prueba un método de páginas no etiquetadas sobre un particionado (fold) 1 y la semilla 43. Sus 5.329.926 parámetros lo sitúan en la categoría de modelos ligeros de OCR/HTR, adecuados para inferencia en CPU o GPU de gama baja.

Es relevante ahora porque forma parte de una línea de trabajo abierta en torno a HTR hebreo desarrollada en la HTR Winter School 2025 (grupo de hebreo liderado por Bianca Plattner), donde los pesos están disponibles pero los datos de entrenamiento no, y porque sus resultados en desarrollo (CER 0,2487 / WER 0,8649) permiten evaluar la viabilidad de la técnica de páginas no etiquetadas sobre un manuscrito histórico concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con capa de salida CTC (lector de líneas manuscritas) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de secuencia línea a línea, sin ventana de contexto en el sentido de LLM) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/int8) |
| Idiomas soportados | no disponible (los datos proceden de escritura hebrea sefardí del siglo XV) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenada desde cero (*pretrain from scratch*) sobre 50.000 líneas sintéticas generadas en el conjunto local `mt_glyph_c_f1_50k`. El objetivo es la transcripción de líneas de manuscritos hebreos sefardíes, tomando como referencia el *Mishneh Torah* de la British Library (Or. 10037, siglo XV).

No se documenta el detalle de las capas recurrentes, el vocabulario de caracteres, ni si se aplicó algún ajuste fino o RLHF. El experimento exp44, ejecución `c_f1_pre_s43` (seed 43, fold 1), forma parte de una prueba de un método de páginas no etiquetadas, cuyos datos de entrenamiento e imágenes de página no se publican en el repositorio. Las transcripciones de referencia proceden del repositorio del grupo de hebreo de la HTR Winter School 2025, bajo licencia CC BY-SA 4.0.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea mediante decodificación CTC.
- Transcribir escritura hebrea sefardí de manuscritos históricos (siglo XV) del *Mishneh Torah*.
- Alimentación con imágenes de línea para obtener la secuencia de caracteres correspondiente.
- Funciona como lector de líneas pre-segmentadas, no como modelo de detección de páginas completo.
- No soporta tool calling, razonamiento de varios pasos, visión genérica, audio ni conversación multiturno.
- No es un modelo de lenguaje: no genera texto libre ni mantiene contexto conversacional.

## Casos de uso

- Transcripción asistida de manuscritos hebraicos históricos: el modelo procesa líneas recortadas del *Mishneh Torah* Or. 10037 y devuelve transcripciones, útiles como borrador para revisión humana dado su CER de 0,2487.
- Generación de transcripciones de trabajo para proyectos de humanidades digitales: al estar bajo MIT y tener 5,3 millones de parámetros, se puede integrar en pipelines de catalogación sin restricciones de uso comercial.
- Desarrollo y evaluación de técnicas de HTR con datos no etiquetados: el modelo ilustra el método de páginas no etiquetadas (exp44) y sirve como referencia reproducible (seed 43, fold 1) para comparar configuraciones.
- Etiquetado previo para entrenar modelos de mayor precisión: las transcripciones producidas pueden usarse como pseudo-etiquetas en procesos de anotación asistida.
- Investigación sobre escritura sefardí: el modelo permite cuantificar la dificultad de transcripción de una tipografía histórica concreta (WER 0,8649) y analizar los errores por carácter o palabra.
- Prototipado en entornos de pocos recursos: su tamaño permite ejecutarlo en CPU o en GPU de gama baja para pruebas de concepto de OCR de línea hebrea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación son las métricas de desarrollo del autor sobre 2 páginas (152 líneas) con decodificación greedy:

| Conjunto | Páginas | Líneas | CER | WER |
|---|---|---|---|---|
| Páginas de desarrollo | 2 | 152 | 0,2487 | 0,8649 |

No hay comparación con otros modelos publicada en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,33 millones de parámetros en safetensors el modelo ocupa del orden de decenas de megabytes en disco, por lo que cabe en cualquier GPU consumer y se ejecuta en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es sobrada, y también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual y también en entornos sin GPU.
- Opciones de despliegue: no disponible (el repositorio no documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN-CTC habría que ejecutarlo con un framework de deep learning).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se ha publicado en la información proporcionada comparación con otros modelos de HTR hebreo ni con alternativas de la misma categoría (CRNN-CTC para escritura histórica).

## Limitaciones y advertencias

- Riesgo de alucinación y error alto: el WER de 0,8649 sobre líneas de desarrollo indica que la mayoría de las palabras contienen al menos un error; el CER de 0,2487 implica aproximadamente un error por cada cuatro caracteres.
- Evaluación muy limitada: las métricas provienen de solo 2 páginas y 152 líneas, lo que no permite extrapolar el rendimiento general.
- Dominio estrecho: entrenado con 50.000 líneas sintéticas y orientado a un manuscrito y una tipografía concretos (sefardí siglo XV); su comportamiento en otros manuscritos, ductus o idiomas no está documentado.
- Idiomas soportados no disponibles en la model card; la referencia es hebrea, pero no se documenta cobertura multilingüe.
- Los datos de entrenamiento (imágenes y conjuntos sintéticos) no se publican, lo que impide reproducir el entrenamiento de forma exacta.
- Licencia MIT sobre los pesos, pero las transcripciones de origen están bajo CC BY-SA 4.0 y las imágenes pertenecen a la British Library y a la National Library of Israel (proyecto Ktiv): hay que revisar las condiciones de uso de imágenes si se comercializa un producto derivado.
- No apto para producción sin revisión humana: el modelo es un prototipo de investigación con 0 descargas y 0 "likes" en el Hub en la fecha de creación.
- Es un lector de líneas, no de páginas: requiere un paso previo de detección y segmentación de líneas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed43
- Repositorio de transcripciones HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Manuscrito de referencia: *Mishneh Torah*, British Library, Or. 10037 (sin URL directa en la información disponible)
- Proyecto Ktiv (images): British Library / National Library of Israel (sin URL directa en la información disponible)
