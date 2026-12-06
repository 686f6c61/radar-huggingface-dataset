# leon6523/angrybert-lstm-smsa

## Resumen

angrybert-lstm-smsa es un modelo de clasificación de texto publicado en Hugging Face por el usuario leon6523. Según la model card, se trata de un modelo afinado con la librería TextAttack para una tarea de clasificación, con una función de pérdida de entropía cruzada y un proceso de entrenamiento de 20 épocas con batch size de 64 y learning rate inicial de 0,001. El mejor resultado reportado en el conjunto de evaluación es una exactitud de 0,8928571428571429, alcanzada tras 9 épocas.

El nombre del repositorio sugiere una combinación de un encoder basado en BERT (probablemente una variante denominada "angrybert") con una capa LSTM, orientada a la tarea SMSA (probablemente *sentiment analysis* sobre SMS o *short message sentiment analysis*). Sin embargo, esta interpretación no está confirmada por la model card, que es genérica y generada automáticamente por TextAttack, y no aporta detalles sobre la arquitectura interna, el dataset de entrenamiento ni el etiquetado.

El modelo tiene un tamaño de repositorio de 0,3 GB, lo que es coherente con un transformer de tamaño pequeño o base más una capa recurrente. No obstante, no se dispone de información sobre el número de parámetros, la longitud de contexto, los idiomas soportados ni la licencia. Su relevancia actual es limitada: se trata de un artefacto de investigación sin descargas ni interacciones, sin documentación técnica sustantiva y sin benchmarks publicados más allá de la métrica de evaluación interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere BERT + LSTM, sin confirmar) |
| Parametros totales | No disponible (repo de 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo usa PyTorch; probablemente .bin o .pt, sin confirmar) |

## Arquitectura y entrenamiento

La model card únicamente indica que el modelo fue afinado con TextAttack durante 20 épocas, con batch size de 64, learning rate inicial de 0,001 y pérdida de entropía cruzada, propio de una tarea de clasificación. El mejor resultado en el conjunto de evaluación fue 0,8928571428571429 de exactitud, obtenido tras 9 épocas. No se especifica la arquitectura base, el número de tokens de entrenamiento, la composición del dataset, ni si hubo técnicas de alineación como RLHF o DPO.

El nombre del repositorio sugiere una combinación de un encoder tipo BERT con una capa LSTM para clasificación de secuencias cortas, posiblemente orientada a análisis de sentimiento en mensajes SMS. No hay información en la model card que confirme esta interpretación, ni detalles sobre tokenizador, vocabulario o innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto: el modelo fue entrenado con entropía cruzada para una tarea de clasificación, según la model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de sentimiento en mensajes cortos: si el modelo sigue el patrón que sugiere su nombre (SMSA), podría emplearse para etiquetar opiniones en SMS o mensajes de texto breve, aunque no hay documentación que confirme la tarea exacta ni las etiquetas.
- Filtrado de contenido en pipelines de moderación: un clasificador afinado con TextAttack podría integrarse como etapa de cribado en un sistema de moderación, siempre que se valide antes su comportamiento en el dominio objetivo.
- Investigación sobre robustez adversarial: al haber sido entrenado con TextAttack, es plausible usarlo como punto de partida en estudios de ataques adversariales y defensas en clasificación de texto, aunque la model card no detalla el tipo de aumentación aplicada.
- Prototipado académico de clasificadores BERT+LSTM: útil como referencia para comparar arquitecturas híbridas en tareas de clasificación de secuencias cortas, dado su reducido tamaño de repositorio (0,3 GB).
- Etiquetado asistido en anotación de datasets: podría emplearse para preetiquetar muestras y reducir el esfuerzo humano, con revisión posterior obligatoria dada la falta de documentación.
- Baseline en experimentos de NLP: sirve como línea base reproducible (20 épocas, batch 64, lr 0,001) para comparar con otros clasificadores en tareas de texto corto.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Exactitud en eval set | 0,8928571428571429 | Mejor resultado, tras 9 épocas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. El único dato es la exactitud interna de evaluación reportada por TextAttack, sin comparación con otros modelos ni descripción del conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,3 GB), es probable que quepa en GPUs consumer con 4-8 GB, pero no está confirmado.
- GPU recomendadas: no disponibles; un modelo de este tamaño podría ejecutarse en RTX 3060, RTX 4090 o incluso CPU, sin datos verificados.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del repo, pero sin confirmación oficial.
- Opciones de despliegue: no documentadas; al estar en formato PyTorch, podría cargarse con Hugging Face Transformers o TextAttack, pero no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite identificar modelos comparables de la misma categoría (clasificación de texto corto con arquitectura híbrida BERT+LSTM) ni ofrece datos suficientes para establecer una comparación rigurosa en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card es genérica y generada automáticamente por TextAttack; no describe la arquitectura, el dataset ni la tarea con precisión.
- No se especifica la licencia, por lo que el uso comercial es incierto y requiere contactar con el autor.
- No se documentan los idiomas soportados; el nombre "smsa" sugiere texto corto, pero se desconoce si es multilingüe o solo inglés.
- Riesgo de alucinación no aplica directamente a un clasificador, pero sí de clasificaciones erróneas fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados; cualquier modelo afinado sobre datos no descritos puede heredar sesgos del corpus original.
- El resultado de 0,8928 de exactitud corresponde a un conjunto de evaluación no descrito; no es extrapolable a producción sin validación propia.
- Ausencia total de descargas y likes: no hay evidencia de uso comunitario ni validación externa.
- No se indica el formato exacto de los pesos ni la compatibilidad con frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/leon6523/angrybert-lstm-smsa
- TextAttack en GitHub: https://github.com/QData/TextAttack
