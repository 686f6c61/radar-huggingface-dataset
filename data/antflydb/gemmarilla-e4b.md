# antflydb/Gemmarilla-E4B

## Resumen

Gemmarilla-E4B es un lector de memoria condicionado por pregunta desarrollado por antflydb. No es un modelo generativo completo, sino un módulo de 18.523.648 parámetros entrenables que transforma un conjunto de vectores de documentos y un vector de pregunta en 16 tokens de memoria continuos que se inyectan en el decodificador Gemma 4 E4B IT. Los dos modelos base de Google (EmbeddingGemma 2 como codificador y Gemma 4 E4B IT como decodificador) permanecen congelados y son dependencias separadas.

La relevancia de esta arquitectura es que permite reutilizar los vectores de documentos entre preguntas distintas: no hace falta re-codificar los documentos para cada consulta, solo recalcular el vector de la pregunta. El lector ocupa unos 74 MB en SafeTensors FP32, lo que lo convierte en un componente ligero frente a las alternativas que entrenan lectores de memoria mucho más grandes (el Memorilla de Stanford con Qwen3-8B usa 194,1 millones de parámetros entrenables para el mismo número de tokens de memoria).

El modelo se publica bajo licencia Apache 2.0, con soporte de idioma inglés y pipeline de question-answering. Existen cuatro variantes de lector independientes: `general` (por defecto), `qa`, `pv4` y `pmv2`, cada una optimizada para tareas concretas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de memoria con atención condicionada por pregunta sobre vectores de documento (8 cabezas de atención, 2 bloques de cross-attention, proyección final a 16 filas de ancho 2560) |
| Parametros totales | 18.523.648 parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; los chunks de documento deben mantenerse dentro de 8192 tokens incluyendo el enmarcado. La salida es siempre de 16 tokens de memoria de dimensión 2560 |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en SafeTensors FP32; el ejemplo de referencia usa BF16 en GPU CUDA) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (PyTorch) |

## Arquitectura y entrenamiento

Gemmarilla-E4B opera como un puente entre un codificador de embeddings y un decodificador. El codificador (EmbeddingGemma 2) produce vectores de 768 dimensiones a partir de documentos y pregunta; el lector toma esos vectores y, mediante 8 cabezas de atención que condicionan slots aprendidos sobre la pregunta, dos bloques de cross-attention que leen las filas de documento y una proyección final, genera 16 filas de ancho 2560. Esos 16 tokens sustituyen a embeddings placeholder tras el escalado de embeddings del decodificador, usando la identidad de pad para sus entradas por capa.

El entrenamiento se realizó en tres fases con ambos backbones congelados: reconstrucción, entrenamiento multitarea mixto y entrenamiento downstream con personalización. En la etapa 2 se reprodujeron hasta 200.000 filas de EnWiki y en la etapa 3 hasta 35.000 por época. FactKG usó un shuffle global dentro de tarea. El mapeo del lector se congeló antes de la generación final de test. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Lectura de memoria condicionada por pregunta: convierte vectores de documentos y un vector de consulta en 16 tokens de memoria continuos para el decodificador.
- Reutilización de vectores de documento entre preguntas distintas sin re-codificación.
- Soporte de lotes con padding mediante `padding_mask` de forma `[batch, documents]`, con la restricción de que cada pregunta debe tener al menos un documento válido.
- Integración con decodificador Gemma 4 E4B IT mediante inyección de los 16 tokens de memoria tras el escalado de embeddings.
- Cuatro variantes de lector especializadas: `general` (por defecto), `qa` (TriviaQA y NarrativeQA), `pv4` (PersonalizationV4) y `pmv2` (PersonaMem-v2).
- Verificación de integridad mediante SHA-256 de cada fichero de pesos antes de la carga estricta.
- No dispone de generación de texto propia, tool calling, capacidades de agente, visión ni audio: es un componente de memoria, no un modelo conversacional.

## Casos de uso

- Preguntas sobre corpus documentales reutilizando embeddings: se codifican los documentos una sola vez con EmbeddingGemma 2 y, para cada nueva pregunta, solo se recalcula el vector de consulta; el lector produce los 16 tokens de memoria que el decodificador usa para responder. Adecuado porque evita re-codificar el corpus en cada consulta.
- Sistemas de QA sobre documentación técnica o wikis internas: con la variante `qa` (seleccionada para TriviaQA y NarrativeQA) se obtiene memoria compacta de 16 tokens que el decodificador Gemma 4 E4B IT consume para responder preguntas factuales.
- Personalización de respuestas por usuario: las variantes `pv4` y `pmv2` están entrenadas para tareas de personalización (PersonalizationV4 y PersonaMem-v2), lo que permite condicionar la respuesta del decodificador a preferencias o historial del usuario representados como documentos.
- Verificación de hechos sobre grafos de conocimiento: la variante `general` alcanza 78,66 de accuracy en FactKG frente a 58,36 en closed-book y 70,48 con RAG-5, por lo que es adecuada para tareas de fact checking con documentos estructurados.
- Resumen y respuesta sobre narrativas largas: en NarrativeQA la variante seleccionada obtiene 18,43 de ROUGE-L frente a 8,62 en closed-book, lo que la hace útil para preguntas sobre textos narrativos extensos divididos en chunks.
- Integración en pipelines de búsqueda aumentada con memoria compacta: en lugar de inyectar cinco chunks completos como texto (RAG-5), se inyectan 16 tokens de memoria, reduciendo el consumo de contexto del decodificador y permitiendo ventanas más largas para otras instrucciones.
- Evaluación comparativa de lectores de memoria: el repositorio incluye `results.json` con intervalos bootstrap de 10.000 remuestreos, útil para reproducir y comparar variantes en tareas de QA factual y personalización.

## Benchmarks y rendimiento

Los resultados se publican en escala 0-100. Closed-book usa el mismo decodificador sin documentos; RAG-5 suministra los cinco chunks recuperados como texto; Selected usa el lector seleccionado por tarea; General usa el lector `general` en las seis tareas no personalizadas.

| Benchmark | Metrica | Closed-book | RAG-5 | Selected | General |
|---|---|---:|---:|---:|---:|
| PersonalizationV4 | Accuracy | 58,11 | 63,87 | 68,33 | — |
| PersonaMem-v2 | Accuracy | 26,34 | 28,34 | 40,70 | — |
| FactKG | Accuracy | 58,36 | 70,48 | 78,66 | 78,66 |
| TriviaQA | Exact match | 39,80 | 50,80 | 54,20 | 53,00 |
| NarrativeQA | ROUGE-L | 8,62 | 9,01 | 18,43 | 18,83 |
| PubMedQA | Accuracy | 17,00 | 59,00 | 58,00 | 58,00 |
| LaMP-4 | ROUGE-L | 5,72 | 6,07 | 16,69 | 16,69 |
| LaMP-7 | ROUGE-L | 35,94 | 39,90 | 47,07 | 47,07 |

Los lectores seleccionados superaron a closed-book en las ocho tareas y a RAG-5 en seis, con intervalos bootstrap pareados al 95 % por encima de cero. Las comparaciones de TriviaQA y PubMedQA frente a RAG-5 fueron inconcluyentes. Sustituir la memoria de FactKG por ruido redujo la accuracy en 20,71 puntos.

Comparación con Stanford Memorilla (Qwen3-8B): Gemmarilla promedió 47,76 en las ocho tareas, 1,92 puntos por debajo del resultado publicado de Memorilla con Qwen3-8B. Ambos sistemas usan 16 tokens de memoria; cada lector de Gemmarilla tiene 18,5 millones de parámetros entrenables frente a 194,1 millones del lector de Memorilla con Qwen3-8B.

| Benchmark | Metrica principal | Memorilla · Qwen3-8B | Gemmarilla · selected | Diferencia (puntos) |
|---|---:|---:|---:|---:|
| PersonalizationV4 | Accuracy | no disponible en la información | 68,33 | no disponible |
| PersonaMem-v2 | Accuracy | no disponible en la información | 40,70 | no disponible |
| FactKG | Accuracy | no disponible en la información | 78,66 | no disponible |
| TriviaQA | Exact match | no disponible en la información | 54,20 | no disponible |
| NarrativeQA | ROUGE-L | no disponible en la información | 18,43 | no disponible |
| PubMedQA | Accuracy | no disponible en la información | 58,00 | no disponible |
| LaMP-4 | ROUGE-L | no disponible en la información | 16,69 | no disponible |
| LaMP-7 | ROUGE-L | no disponible en la información | 47,07 | no disponible |

## Requisitos de hardware

- El lector en sí ocupa unos 74 MB en SafeTensors FP32, por lo que cabe holgadamente en cualquier GPU consumer; el requisito real viene de los dos backbones congelados (EmbeddingGemma 2 y Gemma 4 E4B IT), cuyos requisitos de VRAM no están detallados en la información disponible.
- El ejemplo de referencia se ejecutó en una NVIDIA GB10 con GPU CUDA con capacidad BF16; se recomienda GPU CUDA con soporte BF16.
- Entorno de ejecución indicado: Python 3.12, PyTorch para el hardware elegido y Hugging Face CLI para la descarga.
- No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI; el cargador es un loader PyTorch personalizado que lee `config.json` y verifica el SHA-256 del fichero seleccionado antes de la carga estricta.
- No se publican cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros del lector | Tokens de memoria | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Gemmarilla-E4B (antflydb) | 18,5 M entrenables | 16 | Apache 2.0 | Hugging Face, 8 descargas, 0 likes |
| Memorilla con Qwen3-8B (Stanford) | 194,1 M entrenables | 16 | no disponible en la información | Publicado en memory.stanford.edu |

Gemmarilla usa aproximadamente una décima parte de parámetros entrenables que el lector de Memorilla con Qwen3-8B para el mismo número de tokens de memoria, con una diferencia media de 1,92 puntos por debajo en el promedio de las ocho tareas. No se dispone de datos de otros lectores comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de funcionamiento en otros idiomas.
- Es un componente de memoria, no un modelo generativo: requiere obligatoriamente EmbeddingGemma 2 y Gemma 4 E4B IT como dependencias separadas y una integración propia del decodificador (inyección de los 16 tokens tras el escalado de embeddings).
- Los chunks de documento deben mantenerse dentro de 8192 tokens incluyendo el enmarcado; superar ese límite no está contemplado en la documentación.
- Cada pregunta debe tener al menos un documento válido; el `padding_mask` debe marcar correctamente las filas ignoradas.
- Los vectores de documento deben generarse con el prefijo `title: none | text: `, la pregunta con `task: search result | query: `, SentencePiece con BOS y EOS, mean-pooling de los estados ocultos normalizados finales, proyección a 768 dimensiones, normalización L2 en FP32 y redondeo a FP16 antes de pasarlos al lector como FP32. Desviarse de este pipeline degrada el resultado.
- Solo hay un seed de entrenamiento reportado en los intervalos bootstrap; la comparación con RAG-5 en TriviaQA y PubMedQA es inconcluyente.
- El modelo tiene 8 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa muy limitada.
- Riesgo de alucinación: no es un modelo generativo, pero el decodificador Gemma 4 E4B IT sí puede alucinar cuando la memoria de 16 tokens no contiene la información necesaria.
- La licencia Apache 2.0 permite uso comercial del lector, pero el uso de los modelos base de Google (EmbeddingGemma 2 y Gemma 4 E4B IT) está sujeto a sus propias licencias, que no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/antflydb/Gemmarilla-E4B
- Modelo base codificador: https://huggingface.co/google/embeddinggemma-2
- Modelo base decodificador: https://huggingface.co/google/gemma-4-E4B-it
- Referencia de Memorilla de Stanford: https://memory.stanford.edu/
- Paper (arXiv): 2610.21375
