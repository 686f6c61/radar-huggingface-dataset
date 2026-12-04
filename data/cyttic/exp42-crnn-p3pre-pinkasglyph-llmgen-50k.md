# cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, publicado por el usuario cyttic, es una red neuronal convolucional recurrente (CRNN) con capa de salida CTC para reconocimiento óptico de escritura manuscrita hebrea histórica. No es un modelo de lenguaje generativo pese a su nombre: se trata de un lector de líneas de texto (line-level text recognition) entrenado desde cero sobre un conjunto sintético de glifos denominado `cyttic/heb-pinkasglyph-llmgen-50k`, y validado sobre páginas del corpus Pinkas.

El modelo forma parte de una serie de experimentos (exp42, run `crnn_p3pre`) orientados al reconocimiento de documentos manuscritos hebreos de tipo pinkas (registros comunitarios históricos). Con 5.329.926 parámetros totales, es un modelo muy compacto, pensado para investigación en HTR (handwritten text recognition) sobre materiales históricos y no para tareas generales de NLP.

Su relevancia es acotada: se publica con licencia MIT y pesos en safetensors, pero los resultados en el conjunto de desarrollo son muy pobres (CER 0,4985 y WER 0,9975 sobre 3 páginas y 108 líneas), lo que indica un modelo en fase piloto, no apto para producción. Resulta útil como referencia reproducible de un pipeline CRNN-CTC aplicado a escritura hebrea histórica y como punto de partida para experimentos de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento y validacion es hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC ("crnn CTC reader"), es decir, una pila de capas convolucionales que extraen características visuales de la imagen de la línea de texto, seguida de capas recurrentes que modelan la secuencia horizontal, y una capa de salida CTC que alinea la secuencia de caracteres sin segmentación explícita. El modelo se entrenó desde cero (pretrain from scratch) con semilla 42, sin indicios de inicialización desde un modelo previo.

El entrenamiento se realizó sobre el conjunto sintético `cyttic/heb-pinkasglyph-llmgen-50k`, generado a partir de glifos de tipo pinkas. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos, RLHF o DPO (no procede en un modelo de reconocimiento). La evaluación se hizo en modo greedy sobre 3 páginas del conjunto de desarrollo (108 líneas), con contraste estirado (contrast-stretched), obteniendo CER 0,4985 y WER 0,9975. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y auditar el experimento.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo histórico (HTR) mediante decodificación CTC greedy.
- Procesamiento de imágenes de línea con contraste estirado; sensible al preprocesado de la imagen de entrada.
- Salida de secuencia de caracteres alineada con la imagen de entrada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües declaradas; el entrenamiento es específico de glifos hebreos de tipo pinkas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto libre.
- No es un modelo de chat ni de instrucciones.

## Casos de uso

- Investigación en HTR de manuscritos hebreos históricos: sirve como línea base reproducible (semilla fija, dataset sintético publicado) para comparar arquitecturas CRNN-CTC en la misma tarea.
- Generación de datos sintéticos y validación de pipelines: el par modelo + dataset `heb-pinkasglyph-llmgen-50k` permite probar flujos de aumento de datos y preprocesado (contraste, binarización) antes de escalar a corpus reales.
- Transcripción asistida de registros comunitarios (pinkasim): con CER cercano a 0,5, solo es viable como borrador inicial que un humano revisa íntegramente, no como transcripción automática.
- Estudio de robustez al preprocesado: permite medir cómo varía el CER al aplicar distintos estiramientos de contraste o normalizaciones, dado que la evaluación se hizo con contraste estirado.
- Docencia y experimentación en CTC: por su tamaño reducido (5,3 M de parámetros), se puede entrenar y depurar en una sola GPU de consumo, lo que lo hace útil para enseñar alineamiento CTC y decodificación greedy.
- Reutilización como extractor de características visuales: las capas convolucionales pueden servir de inicialización para tareas relacionadas (detección de líneas, clasificación de glifos) en la misma familia de documentos.
- Reproducción de experimentos: los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten replicar el experimento exp42 y auditar sus métricas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, contraste estirado) | 0,4985 | Dev: 3 paginas, 108 lineas |
| WER (greedy, contraste estirado) | 0,9975 | Dev: 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no proceden para un modelo de reconocimiento de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,3 M de parámetros (unos 21 MB de pesos); el cuello de botella es la imagen de entrada, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una GTX 1650, RTX 3050 o incluso CPU son suficientes.
- Cabe en cualquier GPU de consumo actual e incluso en entornos sin GPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo de visión con cabecera CTC y pesos safetensors, requiere un runtime personalizado (PyTorch o similar) que implemente la arquitectura CRNN; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos CRNN-CTC para HTR hebreo ni con alternativas de reconocimiento de escritura histórica, por lo que no se pueden ofrecer cifras contrastadas.

## Limitaciones y advertencias

- Rendimiento muy bajo en el conjunto de desarrollo: CER 0,4985 y WER 0,9975 implican que aproximadamente la mitad de los caracteres y prácticamente todas las palabras se reconocen mal; no es apto para producción.
- Evaluación sobre una muestra minúscula (3 páginas, 108 líneas), por lo que las métricas tienen alta varianza y no son representativas de un corpus completo.
- Entrenado con datos sintéticos; se desconoce su generalización a manuscritos reales del corpus Pinkas más allá de las páginas de desarrollo.
- Sensible al preprocesado: la evaluación se realizó con contraste estirado, de modo que imágenes sin ese tratamiento pueden degradar aún más el CER.
- Sesgos conocidos: no documentados; al entrenarse solo con glifos sintéticos de una tradición gráfica concreta, probablemente falla con otras manos, estilos o épocas.
- Riesgo de alucinación: en un modelo CTC no hay generación libre, pero sí puede producir secuencias de caracteres plausibles pero incorrectas, especialmente en zonas de baja legibilidad.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), por lo que debe respetarse la atribución correspondiente.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, chat, código ni tareas de NLP; su nombre puede inducir a confusión.
- Sin garantías de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto de investigación sin soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Dataset sintético citado en la model card: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-llmgen-50k (referencia textual; no verificado)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0 (referencia textual; URL no incluida en la información disponible)
