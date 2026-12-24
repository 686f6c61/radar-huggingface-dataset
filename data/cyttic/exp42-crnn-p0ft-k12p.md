# cyttic/exp42-crnn-p0ft-k12p

## Resumen

`exp42-crnn-p0ft-k12p` es un modelo de reconocimiento óptico de caracteres manuscrito (HCR/OCR) desarrollado por el usuario `cyttic`, consistente en un lector CRNN (red convolucional recurrente) con decodificación CTC. No es un modelo de lenguaje general: es un modelo de visión especializado en transcribir líneas de texto manuscrito del corpus histórico *Pinkas* (registros comunitarios judíos), y deriva por ajuste fino del checkpoint previo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`.

El modelo corresponde al experimento interno número 42 del autor, ejecución `crnn_p0ft_k12_s42`, entrenado con semilla 42 sobre 326 líneas reales del corpus Pinkas procedentes de 12 páginas adaptadas. Su relevancia es acotada pero concreta: sirve como referencia reproducible de ajuste fino de OCR manuscrito sobre un conjunto pequeño de datos reales, con métricas publicadas y predicciones de validación incluidas en el repositorio.

El repositorio pesa aproximadamente 0,0 GB (un único `model.safetensors`) y acumula 0 descargas y 0 "likes" desde su creación el 2 de diciembre de 2026, actualizado el 17 de diciembre de 2026. No declara pipeline ni idiomas en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC, para reconocimiento de texto en línea manuscrita |
| Parametros totales | 5.329.926 (metadatos de pesos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión, no secuencia-texto; la longitud la fija la altura de la línea de imagen de entrada) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se indican cuantizaciones GGUF ni int8) |
| Idiomas soportados | No disponible en metadatos del Hub; el corpus de entrenamiento (Pinkas) es manuscrito histórico hebreo |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un lector CRNN con salida CTC, la arquitectura clásica para reconocimiento de líneas de texto manuscrito: extractor convolucional de características seguido de una capa recurrente que modela la secuencia, con la función de pérdida Connectionist Temporal Classification para alinear transcripciones sin necesidad de segmentación por carácter. El modelo no incluye mecanismos de atención, decodificación especulativa ni contexto largo.

El ajuste fino parte de `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` (semilla 42) y se ha realizado sobre 326 líneas reales de Pinkas extraídas de 12 páginas adaptadas, según la model card. El corpus de origen es *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir el procedimiento. No se indica número de tokens, composición detallada del dataset ni si hubo etapas de refinamiento adicionales.

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico en la variante del corpus *Pinkas*.
- Transcripción a nivel de secuencia con alineamiento CTC sin segmentar por carácter.
- Decodificación greedy en las evaluaciones reportadas (CER y WER bajo decodificación voraz).
- Ajuste fino de un lector previo sobre un subconjunto pequeño de páginas reales.
- Evaluación reproducible mediante `dev_predictions.tsv` y `results.json`.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta *tool calling*, agentes ni multi-turno.
- No dispone de modo de razonamiento (etiquetas think) ni capacidad multimodal fuera del reconocimiento de texto en imagen.

## Casos de uso

- Transcripción de manuscritos históricos del corpus *Pinkas*: el modelo está especializado en este formato, por lo que es adecuado para digitalizar líneas de registro previa detección de líneas.
- Investigación en OCR histórico: sirve como punto de partida reproducible para comparar estrategias de ajuste fino con pocas páginas reales, dado que el repo publica el log de entrenamiento y las predicciones de dev.
- Generación de datos etiquetados sintéticos para entrenamiento, combinando el checkpoint previo `p0pre` (que usa datos generados por LLM) con este ajuste fino sobre datos reales.
- Validación de pipelines de preprocesado (por ejemplo, estiramiento de contraste, *contrast-stretched*): las métricas de dev permiten medir el efecto de cambios en el pipeline de imágenes.
- Docencia y prototipos de OCR con pocos datos: el tamaño de 5,3 millones de parámetros permite entrenar y evaluar en una GPU de consumo.
- Base para evaluciones comparativas de CER/WER entre arquitecturas CRNN frente a trOCR o modelos tipo TrOCR/ViT: el conjunto reducido de validación (108 líneas de 3 páginas) sirve como test rápido de regresión.

## Benchmarks y rendimiento

Únicos resultados publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, imágenes con estiramiento de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.2130 |
| WER (dev) | 0.6244 |
| Tipo de decodificacion | Greedy |
| Conjunto | 3 paginas, 108 lineas, contrast-stretched |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 con 5,3 millones de parámetros (los pesos en safetensors ocupan decenas de MB), más la memoria del preprocesado de imágenes.
- GPU recomendadas: cualquier GPU de consumo reciente (por ejemplo, GTX/RTX con más de 4 GB) es suficiente; para procesado por lotes de páginas completas se recomienda una RTX 3060 o superior.
- Cabe en GPU de consumo y también en CPU para inferencia por lotes con procesado no interactivo.
- Opciones de despliegue: no disponibles específicamente declaradas; al ser un CRNN con pesos safetensors, se puede servir con PyTorch o exportar a ONNX/TorchScript, aunque el autor no publica scripts de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. Como alternativas cualitativas de la misma tarea (OCR de líneas manuscritas), se pueden citar TrOCR (Microsoft, transformer encoder-decoder, orientado a inglés manuscrito impreso) y Kraken (sistema CRNN/CTC para manuscritos históricos, muy usado sobre hebreo, árabe y latín), pero no se dispone de cifras comparativas contra este checkpoint en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- El modelo está especializado en el corpus *Pinkas* y en imágenes con estiramiento de contraste; es probable que su rendimiento decaiga fuera de esa distribución (otras lenguas, escrituras o condiciones de captura).
- Las métricas de validación son muy feas para producción (CER 0,213 y WER 0,624 en solo 108 líneas de 3 páginas); el tamaño de validación es reducido y no tiene significación estadística robusta.
- Licencia CC-BY-NC-SA 4.0: prohíbe uso comercial y exige compartir bajo la misma licencia las obras derivadas; además exige atribución. Esto limita cualquier aplicación empresarial.
- El corpus original *Pinkas* es CC-BY-4.0, pero el *checkpoint* está bajo CC-BY-NC-SA, por lo que las restricciones del modelo prevalecen en las obras derivadas.
- Riesgo de sobreajuste a las 12 páginas de ajuste fino: 326 líneas es un volumen muy pequeño.
- No se declara idioma ni script en los metadatos del Hub; asumir hebreo manuscrito a partir de la procedencia del corpus es una inferencia, no un dato declarado.
- Repositorio sin descargas ni "likes" y creado recientemente: no existe validación independiente de terceros.
- No hay indicios de sesgos demográficos más allá de los propios del corpus de entrenamiento, pero tampoco hay evaluación al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset de origen (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): https://zenodo.org/records/ (referencia *The Pinkas Dataset*, Zenodo 2019; URL exacta no disponible en la información proporcionada)
