# cyttic/exp42-crnn-p0augft-aug-f1k12p-seed43

## Resumen

exp42-crnn-p0augft-aug-f1k12p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) desarrollado por el autor cyttic dentro de la serie experimental "exp42" sobre el corpus Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, afinada a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 43, sobre 374 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas.

El modelo resuelve la transcripción de texto manuscrito histórico en hebreo sefardí (documentos Pinkas), un dominio con escritura cursiva, variabilidad caligráfica alta y condiciones de digitalización heterogéneas. Con 5.329.926 parámetros, es un modelo compacto orientado a investigación más que a producción general, y su relevancia radica en que documenta una receta reproducible de aumento de datos y partición de validación sobre un corpus histórico poco representado en los modelos HTR comerciales.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card del autor; los datos no disponibles se indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de texto, no de contexto tokenizado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito histórico en hebreo sefardí, según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC, el esquema clásico para HTR de líneas de texto: un extractor convolucional que procesa la imagen de la línea, una capa recurrente que modela la secuencia de características y una cabeza CTC que alinea la salida con la transcripción sin necesidad de segmentación explícita a nivel de carácter. El checkpoint es un fine-tuning del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 43.

El entrenamiento se realizó sobre 374 líneas reales del corpus Pinkas, procedentes de 12 páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La partición de validación usa el pliegue 1 de rotación (A1 rotation fold 1), con páginas reservadas: pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). No se especifican en la información disponible el número de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo HTR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre documentos históricos del corpus Pinkas.
- Transcripción de escritura cursiva sefardí con salida de secuencia alineada mediante CTC.
- Robustez parcial a rotaciones y variaciones geométricas gracias al aumento de datos de entrenamiento (rotación, según la receta `pinkas_augment.py`).
- Evaluación con métricas CER y WER sobre páginas de desarrollo con contraste estirado y decodificación greedy.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el dominio es específico del corpus Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la entrada de imagen de línea.

## Casos de uso

- Digitalización de archivos históricos sefardíes: el modelo transcribe líneas manuscritas del corpus Pinkas y puede integrarse en un pipeline de digitalización masiva de documentos comunitarios históricos, con revisión humana posterior dado su CER de 0,1185 en dev.
- Investigación en HTR histórico: sirve como punto de partida reproducible (semilla 43, partición documentada) para experimentos de aumento de datos y comparación de arquitecturas CRNN sobre corpus de bajo recurso.
- Transcripción asistida de registros comunitarios: adecuado para preanotar líneas que un transcriptor humano corrige después, reduciendo el coste de transcripción manual en documentos con escritura cursiva densa.
- Generación de datasets etiquetados: las predicciones del modelo sobre nuevas páginas pueden usarse como preetiquetado para entrenar modelos mayores o para ampliar el corpus Pinkas con supervisión humana mínima.
- Evaluación de robustez a rotación: dado que el entrenamiento incluye aumento por rotación, puede emplearse en pruebas controladas de sensibilidad geométrica de sistemas HTR.
- Prototipado en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo puede ejecutarse en CPU o GPU de gama baja para validar pipelines de OCR histórico antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del autor:

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1185 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,3964 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos HTR de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (5,3 millones de parámetros); cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es suficiente, y la inferencia en CPU es viable para volúmenes moderados.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no se documentan en la información disponible; al ser un CRNN con pesos safetensors, requeriría un runtime compatible con la arquitectura del autor (no es un modelo de la familia transformers estándar).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos HTR ni datos de rendimiento de alternativas sobre el corpus Pinkas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 374 líneas de 12 páginas del corpus Pinkas; la generalización a otros manuscritos, caligrafías o idiomas no está validada.
- WER de 0,3964 en dev: casi el 40 % de palabras con error, lo que exige revisión humana en cualquier uso de producción.
- CER de 0,1185 en dev: aproximadamente un carácter erróneo de cada ocho, insuficiente para transcripción automática sin corrección.
- Riesgo de sobreajuste a las condiciones de las páginas de entrenamiento y de validación (contraste estirado, decodificación greedy); no se documenta comportamiento con otras condiciones de imagen.
- Sesgos conocidos: no disponible; no se documenta análisis de sesgo por escriba, página o periodo.
- Restricciones de licencia: el modelo es MIT, pero el corpus Pinkas subyacente es CC-BY-4.0, por lo que la atribución correspondiente debe mantenerse en usos derivados.
- Sin datos de cuantización ni de despliegue estándar: la integración en producción requiere trabajo de ingeniería adicional no documentado.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f1k12p-seed43
- Checkpoint base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la información disponible; referencia citada como *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0.
