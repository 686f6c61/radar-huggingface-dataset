# medhuuu/swedish-grammaticality-electra

## Resumen

Swedish grammaticality scorer (ELECTRA base) es un modelo de clasificación de texto afinado para puntuar la corrección gramatical de frases en sueco con un valor continuo entre 0 y 1. Lo desarrolla el usuario medhuuu y parte de KBLab/electra-base-swedish-cased-discriminator, un ELECTRA base de 125M parámetros preentrenado en sueco por el laboratorio KBLab de la Biblioteca Nacional de Suecia. El problema que resuelve es la detección automática de errores gramaticales (GED) y la evaluación de la calidad lingüística de textos en sueco, una tarea con pocos recursos abiertos en comparación con el inglés.

La relevancia actual del modelo está en su enfoque de puntuación graduada: no se limita a una etiqueta binaria correcto/incorrecto, sino que devuelve una probabilidad calibrada (aproximadamente 0,95 para sueco correcto, 0,4 con un error y 0,1 con tres errores). Esto lo hace útil como filtro de calidad en corpus, como señal de recompensa en pipelines de generación o como componente de sistemas de corrección. El modelo se distribuye en formato ONNX y safetensors, con un total de 124.691.713 parámetros y un repositorio de 1,0 GB.

La arquitectura es un transformer ELECTRA base con tokenizador cased para sueco, entrenado sobre 197.546 textos procedentes de un dataset sintético propio y del corpus DaLAJ-GED de SuperLim 2.0. Su ventana de contexto efectiva para el entrenamiento es de 128 tokens, aunque en inferencia trunca a 512. La licencia es CC BY-SA 4.0, lo que condiciona su uso comercial a la atribución y al compartir bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ELECTRA base (discriminador) |
| Parametros totales | 124.691.713 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en inferencia (entrenamiento con max length 128) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un ELECTRA base con 125M parámetros, es decir, un transformer encoder con objetivos de detección de tokens reemplazados (replaced token detection) en lugar del enmascaramiento clásico. Parte del checkpoint KBLab/electra-base-swedish-cased-discriminator, preentrenado en sueco con tokenizador cased, y se le añade una cabeza de clasificación de secuencia con una única salida logit. La puntuación final se obtiene aplicando sigmoid a ese logit, de modo que el modelo produce un valor continuo entre 0 y 1 en lugar de una etiqueta discreta.

El entrenamiento utiliza 197.546 textos de dos fuentes: el dataset sintético medhuuu/swedish-grammaticality-synthetic, que introduce errores basados en reglas sobre frases de Wikipedia sueca, Tatoeba y Talbanken con puntuaciones graduadas, y las particiones train y dev de DaLAJ-GED dentro de SuperLim 2.0, con frases de aprendices etiquetadas como correctas (0,95) o incorrectas (0,4). El objetivo es entropía cruzada binaria contra la puntuación blanda, con 8.000 pasos, batch 32, learning rate 3e-05, warmup del 6%, max length 128, semilla 0 y fp16 en una Tesla T4 durante 16 minutos. El código de entrenamiento está publicado en el repositorio GitHub del autor (commit 3cbaca1) con el comando `train.py --data synthetic dalaj --steps 8000`.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un score continuo entre 0 y 1 que refleja el número y la gravedad de los errores.
- Detección de errores gramaticales (GED) en textos de aprendices y en textos sintéticos con errores inyectados.
- Clasificación de texto con una sola etiqueta de salida (text-classification), integrable mediante `AutoModelForSequenceClassification` y `torch.sigmoid` sobre `logits[:, 0]`.
- Inferencia sin PyTorch mediante ONNX Runtime y el script `predict.py` incluido en el repositorio, con dependencias mínimas (onnxruntime, tokenizers, numpy, huggingface_hub).
- Procesamiento por lotes de ficheros JSONL: cada línea de entrada es `{"id": ..., "text": "..."}` y cada línea de salida es `{"id": ..., "score": ...}`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; es un modelo discriminativo de clasificación, no generativo.
- Capacidad multilingüe limitada al sueco; no se documenta rendimiento en otras lenguas.

## Casos de uso

- Filtrado de calidad de corpus suecos: puntuar cada documento de un corpus web o de un crawl y descartar los que queden por debajo de un umbral (por ejemplo, 0,7) antes de usarlos para preentrenamiento o para construir datasets de instrucciones.
- Evaluación de sistemas de generación en sueco: usar el score como métrica automática de fluidez gramatical para comparar variantes de un modelo generativo o de un sistema de traducción, con la ventaja de ser una señal continua y barata de calcular.
- Corrección de textos de aprendices: integrar el modelo en una herramienta de escritura académica que marque frases sospechosas para revisión humana, aprovechando que el entrenamiento incluye DaLAJ-GED con errores reales de aprendices.
- Señal de recompensa en RLHF o DPO para sueco: emplear el score como componente de recompensa o como filtro de pares preferidos en la construcción de datasets de alineamiento en sueco.
- Control de calidad en pipelines de traducción automática: puntuar las hipótesis generadas y descartar o marcar las que caigan por debajo de un umbral, como paso previo a la revisión humana.
- Moderación de contenido generado por usuarios en foros o plataformas suecas: detectar automáticamente textos con alta densidad de errores que puedan indicar spam, texto generado de baja calidad o contenido no revisado.
- Investigación en GED: servir como línea base reproducible para experimentos de detección de errores gramaticales en sueco, con código de entrenamiento y dataset sintético publicados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo: 598 textos del repositorio inicial de la asignación, ninguno usado en entrenamiento, con intervalos de confianza bootstrap al 95%.

| Metrica | Resultado | Intervalo 95% |
|---|---|---|
| Spearman | 0,869 | 0,850–0,883 |
| ROC-AUC (good vs poor) | 0,993 | 0,987–0,997 |
| Pares good/poor ordenados correctamente | 100,0% | no disponible |

Línea base del repositorio inicial (embeddings de ModernBERT-large + SVR, 120 textos de test): Spearman 0,528 y AUC 0,783.

Tiempos de puntuación de 120 textos con `predict.py`, incluyendo la carga del modelo (mediana de 3 ejecuciones):

| Hardware | Backend | Tiempo |
|---|---|---|
| Tesla T4 | torch | 10,0 s |
| CPU (4 hilos) | torch | 11,2 s |
| CPU (4 hilos) | onnx | 4,2 s |

No se han publicado resultados en benchmarks estándar de GED (por ejemplo, F1 en DaLAJ test) ni comparaciones con otros modelos ELECTRA o XLM-R en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 124,7M parámetros, aproximadamente 0,5 GB en fp32 y 0,25 GB en fp16; con overhead de activaciones y tokenizador, cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se ha validado en Tesla T4. Funciona también en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: ONNX Runtime (recomendado por el autor, 4,2 s para 120 textos en CPU de 4 hilos), PyTorch con `AutoModelForSequenceClassification`, y potencialmente vLLM o TGI aunque no están documentados para este checkpoint; llama.cpp y Ollama no aplican directamente porque el modelo no es generativo.
- Latencia y throughput estimados: en CPU de 4 hilos con ONNX, unos 35 ms por texto; en Tesla T4 con torch, unos 83 ms por texto incluyendo carga. El throughput en GPU es mayor si se procesa en lotes, aunque no se publican cifras de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medhuuu/swedish-grammaticality-electra | 124,7M | 512 tokens | Puntuación de gramaticalidad en sueco | CC BY-SA 4.0 | Hugging Face, ONNX y safetensors |
| KBLab/electra-base-swedish-cased-discriminator | 125M | 512 tokens | Modelo base ELECTRA en sueco (no afinado para GED) | no disponible en la información | Hugging Face |
| ModernBERT-large + SVR (línea base del repositorio) | no disponible | no disponible | Puntuación de gramaticalidad en sueco | no disponible | Repositorio de la asignación |
| DaLAJ-GED (sistemas participantes) | no disponible | no disponible | Detección de errores gramaticales en sueco | no disponible | SuperLim 2.0 |

La comparación cuantitativa disponible se limita a la línea base de ModernBERT-large + SVR, sobre la que este modelo mejora claramente (Spearman 0,869 frente a 0,528; AUC 0,993 frente a 0,783). No se dispone de comparaciones con otros sistemas de GED en sueco en la información proporcionada.

## Limitaciones y advertencias

- Entrenado mayoritariamente con errores sintéticos basados en reglas; los errores reales de aprendices solo están cubiertos por DaLAJ, lo que puede reducir el rendimiento en textos reales no representados.
- Punto débil documentado en preposiciones; los errores léxicos y los calcos no están presentes en el dataset sintético y probablemente no se detecten bien.
- Las puntuaciones reflejan el número y tipo de errores definidos por los datos de entrenamiento, no valoraciones humanas de calidad; no deben interpretarse como juicios lingüísticos absolutos.
- Los textos se truncan a 512 tokens, de modo que errores más allá de ese límite no se puntúan; además, el entrenamiento usó max length 128, por lo que el comportamiento más allá de 128 tokens no está validado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de calibración: la relación entre score y gravedad real puede desviarse en dominios distintos de Wikipedia, Tatoeba, Talbanken y DaLAJ.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus adaptaciones.
- Modelo de un solo idioma (sueco) y de una sola tarea; no debe esperarse transferencia a otros idiomas ni a otras tareas de clasificación sin reentrenamiento.
- Sesgos no documentados en la model card; al entrenarse sobre Wikipedia, Tatoeba, Talbanken y DaLAJ, puede heredar los sesgos de esas fuentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medhuuu/swedish-grammaticality-electra
- Modelo base: https://huggingface.co/KBLab/electra-base-swedish-cased-discriminator
- Dataset sintético: https://huggingface.co/datasets/medhuuu/swedish-grammaticality-synthetic
- SuperLim 2.0 (incluye DaLAJ-GED): https://huggingface.co/datasets/sprakbanken-se/superlim-2
- Código de entrenamiento: https://github.com/medhuuuu/Swedish_Grammaticality_Scoring (commit 3cbaca1)
