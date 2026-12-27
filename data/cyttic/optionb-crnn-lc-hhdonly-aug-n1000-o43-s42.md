# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o43-s42

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o43-s42` es un modelo de reconocimiento de escritura manuscrita (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado por el usuario cyttic siguiendo el esquema de PyLaia. El modelo lee líneas de texto manuscrito completas a partir de una imagen de la línea y transcribe su contenido, resolviendo la tarea clásica de transcripción offline de manuscritos históricos o colecciones documentales.

Se trata de un experimento de *learning curve*: se ha entrenado desde cero con solo 1000 líneas de entrenamiento procedentes de 77 escritores del split HHD Option-B (`cyttic/hhd-optionb-split`, subconjunto anidado con semilla 43), con aumento de datos activado. El modelo tiene 5.329.926 parámetros y su mejor época fue la 58 sobre el conjunto de desarrollo fijo (20 % de escritores). Sobre el conjunto de test (955 líneas, decodificación greedy e imágenes con contraste estirado) obtiene un CER de 0,1066 y un WER de 0,4341.

Su relevancia radica en que documenta el rendimiento alcanzable con un presupuesto de datos muy reducido (1000 líneas) en una arquitectura CRNN-CTC compacta, útil como referencia para evaluar la viabilidad de transcripción manuscrita en escenarios con pocos datos etiquetados. El repositorio incluye, además de los pesos en safetensors, el fichero `results.json`, las predicciones de test (`test_predictions.tsv`) y los logs de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC tipo PyLaia: 5 bloques convolucionales + BiLSTM de 3 capas |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas basado en imagen; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (acompañado de `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN de PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia, y una salida lineal decodificada con CTC. El entrenamiento se realizó desde cero (*from scratch*) sobre el split HHD Option-B con 1000 líneas de entrenamiento de 77 escritores, usando subconjuntos anidados de escritores con semilla 43 (`SUBSET_SEED 43`).

El aumento de datos estuvo activado (implementado en `exp42_pinkas/pinkas_augment.py`), y no se aplicó una segunda fase de entrenamiento (*no phase 2*). La mejor época fue la 58, seleccionada sobre un conjunto de desarrollo fijo del 20 % de escritores. En test, con decodificación greedy y entrada con contraste estirado (*contrast-stretched*), se obtuvieron CER 0,1066 y WER 0,4341 sobre 955 líneas.

## Capacidades

- Transcripción de líneas manuscritas a texto (HTR offline) mediante CRNN + CTC.
- Reconocimiento de secuencias de caracteres sobre imágenes de línea, apto para documentos históricos o formularios manuscritos.
- Entrada de imagen con preprocesado específico: el test se realizó con entrada de contraste estirado, por lo que el modelo espera imágenes sometidas a ese tratamiento.
- No incluye tool calling ni function calling (no es un modelo de lenguaje generativo).
- No soporta agentes ni razonamiento multietapa.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- No dispone de modo *thinking*, visión de imágenes naturales, audio ni otras capacidades especiales fuera de la lectura de líneas.

## Casos de uso

- Digitalización de colecciones manuscritas: transcribir líneas de documentos escaneados con un modelo compacto de 5,3 M de parámetros, adecuado para procesar grandes volúmenes en CPU o GPU modestas.
- Línea base de investigación en HTR con pocos datos: serve como referencia cuantitativa (CER 0,1066, WER 0,4341 con 1000 líneas) para comparar estrategias de aumento de datos o selección de escritores.
- Evaluación de curvas de aprendizaje: su nombre (`lc_..._n1000`) y configuración lo hacen idóneo para estudiar cómo escala la precisión de transcripción al variar el número de líneas etiquetadas.
- Procesado de formularios y registros manuscritos: transcripción línea a línea en flujos de digitalización donde las regiones de texto ya han sido segmentadas.
- Reproducción de experimentos: al incluir `results.json`, `test_predictions.tsv` y logs, permite auditar y reproducir experimentos de HTR con una arquitectura PyLaia estándar.
- Integración en herramientas de etiquetado asistido: usar sus transcripciones como preanotación preliminar de líneas manuscritas para reducir el trabajo manual de revisión, teniendo en cuenta el WER de 0,4341.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1066 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0,4341 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| Mejor época | 58 | Conjunto de desarrollo fijo (20 % de escritores) |
| Líneas de entrenamiento | 1000 | 77 escritores, split HHD Option-B, semilla 43 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje general.

## Requisitos de hardware

- Con 5.329.926 parámetros y pesos en safetensors, la huella en memoria es reducida (del orden de decenas de MB en precisión estándar), por lo que cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote de imágenes; modelos como RTX 4090, RTX 3080 o incluso GPUs de entrada son más que suficientes. En el rango profesional, A100 o H100 no son necesarios salvo por velocidad de procesado masivo.
- Cabe en GPU de consumo, incluida la gama baja, y es viable en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch (safetensors) o la librería PyLaia; no se documenta soporte GGUF, vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles. No se proporcionan mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o43-s42 | 5.329.926 | no aplica | CER 0,1066 / WER 0,4341 (HHD test) | MIT | Hugging Face |
| Otros modelos PyLaia / HTR (p. ej. transkribus, kraken) | no disponible | no aplica | no disponible | varía | no disponible en la información proporcionada |

No se dispone de datos de modelos comparables concretos en la información proporcionada; el modelo pertenece a la familia de CRNN-CTC estilados en PyLaia y las comparaciones numéricas requerirían ejecutar los mismos datos (split HHD Option-B) bajo idénticas condiciones.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy pequeño (1000 líneas, 77 escritores), lo que limita la generalización a nuevas manos, estilos y caligrafías no vistas.
- El WER de 0,4341 indica que, aunque el CER es ligeramente superior a 0,10, muchas palabras se reconstruyen con errores; no es adecuado para transcripción sin revisión humana.
- La evaluación se hizo con entrada de contraste estirado y decodificación greedy; el rendimiento puede degradarse con imágenes no preprocesadas de esa forma o con decodificación distinta (p. ej. beam search).
- No se documentan idiomas ni sesgos específicos; la cobertura lingüística queda supeditada al corpus HHD utilizado, cuyas características no se detallan en la información disponible.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia.
- No se proporcionan métricas de robustez (ruido, rotaciones, resolución), ni detalles sobre el preprocesado esperado más allá del contraste estirado.
- No es un modelo de lenguaje: no genera texto libre ni admite prompts, por lo que no debe compararse con modelos conversacionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o43-s42
- Split de datos referenciado: `cyttic/hhd-optionb-split` (https://huggingface.co/datasets/cyttic/hhd-optionb-split, según la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
