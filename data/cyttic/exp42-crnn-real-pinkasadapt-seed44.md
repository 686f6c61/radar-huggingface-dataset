# cyttic/exp42-crnn-real-pinkasadapt-seed44

## Resumen

`exp42-crnn-real-pinkasadapt-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwriting text recognition*) desarrollado por el usuario `cyttic`, entrenado con la arquitectura CRNN (red convolucional recurrente) y pérdida CTC para transcribir líneas de texto manuscrito del corpus histórico Pinkas. El modelo se ha afinado desde cero (*finetune from scratch*) sobre 564 líneas reales procedentes de 18 páginas del dominio Pinkas, con la semilla 44, lo que lo convierte en un experimento reproductible y acotado de adaptación a un dominio documental muy específico.

El interés de este modelo es metodológico y de nicho: sirve como punto de referencia para tareas de transcripción de manuscritos históricos hebreos o judeoalemanes (los Pinkas son registros comunitarios), con un tamaño reducido de unos 5,3 millones de parámetros que permite entrenamiento e inferencia en hardware modesto. Los resultados publicados en la model card son CER 0,1549 y WER 0,4981 sobre 3 páginas de desarrollo (108 líneas), lo que indica un rendimiento preliminar propio de un piloto y no de un sistema listo para producción.

No dispone de descargas ni likes, no declara pipeline ni idiomas soportados en los metadatos del Hub y su licencia CC-BY-NC-SA-4.0 restringe el uso comercial. La fecha de creación es diciembre de 2026 y la última actualización, diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el dominio de entrenamiento son lineas del corpus Pinkas |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: un extractor de características convolucional sobre la imagen de la línea de texto, seguido de una capa recurrente que modela la secuencia y una cabeza de salida CTC para alinear la secuencia de caracteres sin segmentación previa. El entrenamiento se realiza *from scratch* sobre 564 líneas reales extraídas de 18 páginas del corpus Pinkas, con semilla 44 para garantizar reproducibilidad. No consta información sobre número de épocas, tasa de aprendizaje, aumentos de datos, ni sobre el uso de RLHF/DPO, que no aplican a una tarea de transcripción supervisada.

La model card indica que la evaluación en desarrollo se realizó con decodificación greedy sobre 3 páginas (108 líneas) con contraste estirado (*contrast-stretched*). No se especifica si el modelo se entrenó con ese mismo preprocesado ni cómo se gestiona el vocabulario o los espacios entre palabras, factores críticos para interpretar el WER reportado. La innovación principal no es arquitectónica, sino de adaptación de dominio: ajustar un CRNN genérico de pequeño tamaño a un corpus documental concreto con muy pocos datos y mantener un paquete reproducible (pesos, predicciones de desarrollo y log de entrenamiento).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen mediante decodificación CTC.
- Transcripción de documentos históricos del dominio Pinkas (registros comunitarios manuscritos).
- Evaluación cuantitativa con métricas CER y WER sobre un conjunto de desarrollo acotado.
- Paquete reproducible: incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento junto a los pesos.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión general más allá de la lectura de líneas.
- No consta soporte de *tool calling*, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el alcance se limita al corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo puede transcribir líneas de manuscritos tipo Pinkas como primer paso de un pipeline de indexación, reduciendo el coste de transcripción manual sobre un dominio acotado.
- Investigación en HTR de bajo coste: su tamaño de 5,3 millones de parámetros permite reproducir experimentos de ajuste fino en una única GPU de consumo, útil como línea base en estudios de reconocimiento de manuscritos.
- Generación de datos etiquetados asistida: las predicciones de desarrollo incluidas (`dev_predictions.tsv`) sirven para comparar configuraciones de preprocesado (por ejemplo, contraste estirado) antes de escalar a más páginas.
- Prototipado de buscadores de archivo: la transcripción preliminar, aunque con WER alto, puede alimentar índices de búsqueda por palabras clave en colecciones pequeñas donde el objetivo es localizar páginas, no publicar transcripciones finales.
- Validación de métricas en tareas documentales: el par CER/WER publicado (0,1549 / 0,4981) permite contrastar implementaciones de evaluación de HTR y detectar diferencias de normalización.
- Educación y formación: el paquete completo (pesos, log y predicciones) es un ejemplo autocontenido para enseñar arquitecturas CRNN-CTC y su evaluación en documentos históricos.
- Filtrado de calidad en digitalización masiva: como clasificador indirecto, las líneas con CER estimado alto podrían marcarse para revisión humana antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de desarrollo del propio modelo, medidos con decodificación greedy sobre 3 páginas (108 líneas) con contraste estirado:

| Conjunto | Lineas | Metrica | Valor |
|---|---|---|---|
| Dev (3 paginas, contraste estirado, greedy) | 108 | CER | 0,1549 |
| Dev (3 paginas, contraste estirado, greedy) | 108 | WER | 0,4981 |
| Entrenamiento (18 paginas) | 564 | no disponible | no disponible |

No hay comparación con otros modelos publicada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (5,3 millones de parámetros); no se han publicado mediciones. Con pesos en FP32 el modelo ocupa alrededor de 21 MB, y en FP16 unos 11 MB, por lo que cabe en cualquier GPU de consumo y en CPU.
- GPU recomendadas: cualquier GPU NVIDIA moderna (por ejemplo, RTX 3060, RTX 4090) es sobrada; para entrenamiento desde cero, una GPU de consumo con 8-12 GB de VRAM debería ser suficiente para este tamaño, aunque no está confirmado en la documentación.
- Cabe en GPU de consumo: sí, en todas las categorías actuales, dado el reducido número de parámetros.
- Opciones de despliegue: los pesos están en `safetensors`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que además no encajan con un modelo de lectura de imágenes. Habría que cargar los pesos en PyTorch con un código de inferencia CRNN propio, no incluido en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada; se trata de un experimento muy específico de dominio. Como referencia estructural de la misma familia (CRNN-CTC para HTR), existirían implementaciones clásicas de HTR histórico, pero no se dispone aquí de datos verificados de parámetros, contexto ni rendimiento para compararlos.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-pinkasadapt-seed44 | 5.329.926 | no aplica | 0,1549 | CC-BY-NC-SA-4.0 | Hub (0 descargas) |
| Alternativas CRNN-CTC para HTR | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El WER de 0,4981 en desarrollo es alto: casi la mitad de las palabras se transcriben incorrectamente, lo que limita su uso directo en producción sin revisión humana.
- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas) y procede del mismo dominio que el de entrenamiento; la generalización a otras manos, épocas o calidades de escaneo no está demostrada.
- El entrenamiento se hizo con solo 564 líneas de 18 páginas, un volumen insuficiente para robustez frente a variaciones de escritura.
- No se especifican los idiomas ni el vocabulario cubiertos, aunque el corpus Pinkas es de manuscritos históricos; no debe asumirse soporte multilingüe.
- No hay información sobre sesgos de escritor, género o época en los datos, que pueden reflejarse en el modelo.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige atribución y compartir igual; cualquier despliegue en producto comercial queda excluido.
- No se documenta el preprocesado exacto de inferencia (por ejemplo, el contraste estirado usado en la evaluación); una aplicación distinta puede degradar el rendimiento.
- No hay pruebas unitarias, código de inferencia oficial ni pipeline declarado en el Hub; el repositorio figura con tamaño de 0,0 GB en la interfaz, lo que conviene verificar antes de descargar.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres en la transcripción CTC; sin confianza por carácter publicada, la detección de errores depende de revisión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-pinkasadapt-seed44
- Dataset citado en la model card: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
