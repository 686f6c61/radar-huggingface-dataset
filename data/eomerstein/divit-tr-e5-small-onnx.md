# eomerstein/divit-tr-e5-small-onnx

## Resumen
divit-tr-e5-small-onnx es un modelo de embeddings de frases derivado de intfloat/multilingual-e5-small, publicado por el usuario eomerstein bajo licencia MIT. Está especializado en recuperación semántica en turco, con especial énfasis en textos de ficción y literatura turca, aunque también conserva cobertura básica de inglés. Su objetivo es ofrecer búsqueda semántica y extracción de características en turco con una huella de memoria muy reducida, apta para entornos con recursos limitados o despliegue en el navegador y en CPU.

Técnicamente es un transformer tipo BERT small con un vocabulario original de 250.002 tokens que ha sido podado hasta aproximadamente 42.000 tokens, manteniendo el turco y el inglés básico. Sobre el modelo podado se aplicó destilación por similitud coseno desde el modelo profesor congelado y un ajuste fino contrastivo con datos turcos de NLI, STS y QA. El resultado se exportó a ONNX con cuantización dinámica QInt8, reduciendo el peso del repositorio a unos 36,46 MB, aproximadamente 13 veces menos que el modelo FP32 original de unos 470 MB.

Su relevancia actual radica en que demuestra una estrategia práctica para llevar un modelo multilingüe de embeddings a dispositivos de recursos reducidos mediante poda de vocabulario, destilación y cuantización, con métricas de recuperación mediocres en una evaluación pequeña y cerrada de 26 consultas sobre ficción turca.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT small (familia E5), derivado de intfloat/multilingual-e5-small |
| Parámetros totales | no disponible (el tamaño del repositorio es de 0,0 GB y el archivo INT8 pesa 36,46 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QInt8 dinámica (ONNX) |
| Idiomas soportados | Turco (principal); inglés básico conservado tras la poda de vocabulario |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantización dinámica QInt8), compatible con onnxruntime |

## Arquitectura y entrenamiento
El modelo parte de intfloat/multilingual-e5-small, un transformer tipo BERT small de la familia E5 usado para generación de embeddings de frases. El proceso de adaptación incluye tres fases descritas en la model card: poda del vocabulario multilingüe original de 250.002 tokens a aproximadamente 42.000 tokens conservando el turco y el inglés básico; destilación por similitud coseno desde el modelo profesor congelado; y ajuste fino contrastivo con datos turcos de NLI, STS y QA. Posteriormente el modelo se convirtió a ONNX con cuantización dinámica QInt8.

La model card destaca que el modelo emplea la convención estándar de E5, que exige prefijar las consultas con "query: " y los pasajes con "passage: ". No se documentan el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo etapas de RLHF o DPO. El resultado final es un artefacto de 36,46 MB, frente a los aproximadamente 470 MB del modelo FP32 original.

## Capacidades
- Generación de embeddings de frases y pasajes para búsqueda semántica y recuperación de información en turco.
- Similitud semántica entre consultas y documentos, incluida la búsqueda con variación morfológica propia del turco (sufijos y flexiones).
- Extracción de características (pipeline feature-extraction) y vectorización para bases de datos vectoriales.
- Cobertura básica de inglés para pares consulta-pasaje sencillos.
- Ejecución mediante onnxruntime en CPU y en entornos de recursos reducidos.
- No se documentan capacidad de tool calling, razonamiento multi-paso, agentes, visión ni multimodalidad.

## Casos de uso
- Búsqueda semántica en corpus de literatura turca: el modelo se usaría para indexar pasajes de novelas o relatos y recuperar los fragmentos más relevantes ante consultas de usuarios, aprovechando su entrenamiento específico en ficción turca y su Recall@5 del 100 % en la evaluación cerrada del autor.
- Motor de recomendación de lectura: indexación de sinopsis y fragmentos en turco para recomendar libros similares según una consulta o un pasaje; su tamaño de 36,46 MB permite ejecutarlo junto a otras piezas del servicio en CPU.
- Clasificación y agrupamiento de documentos turcos: generación de embeddings para clustering temático de noticias, artículos o reseñas, aprovechando el bajo coste de inferencia del modelo cuantizado.
- Búsqueda en FAQ y bases de conocimiento internas en turco: recuperación de respuestas candidatas antes de pasarlas a un generador, ideal para entornos con poca VRAM o despliegue en edge.
- Deduplicación de contenidos en turco: cálculo de similitud coseno entre documentos para detectar duplicados o versiones casi idénticas en bases de datos editoriales.
- Sistemas de búsqueda en el navegador o en aplicaciones móviles: el formato ONNX con QInt8 permite ejecutar el modelo en dispositivos cliente sin GPU, con coste de memoria muy contenido.
- Evaluación comparativa de pipelines de embeddings podados: como referencia práctica de cómo afecta la poda de vocabulario a la calidad de recuperación en lenguas morfológicamente ricas.

## Benchmarks y rendimiento
Los únicos datos disponibles son los de la evaluación interna del autor (TURKISH_EVAL_SET: 20 pasajes, 26 consultas, conjunto cerrado y no usado en entrenamiento):

| Tipo de consulta | Recall@1 | Recall@5 | MRR |
|---|---:|---:|---:|
| General (26 consultas) | 88,46 % | 100,0 % | 0,9423 |
| Léxica (lexical, 6) | 100,0 % | 100,0 % | 1,0000 |
| Morfológica (morphology, 6) | 100,0 % | 100,0 % | 1,0000 |
| Semántica (meaning, 14) | 78,57 % | 100,0 % | 0,8929 |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible. La model card indica explícitamente que el modelo no presenta una reivindicación de tabla de clasificación MTEB para turco general.

## Requisitos de hardware
- VRAM estimada: el archivo ONNX QInt8 pesa 36,46 MB, por lo que la inferencia puede ejecutarse en CPU con un consumo de memoria muy bajo; el modelo FP32 original de referencia ronda los 470 MB de peso.
- GPU recomendadas: no son necesarias; el modelo está pensado para onnxruntime en CPU. En GPU, cualquier tarjeta con memoria modesta (por ejemplo, GTX 1650 o superiores) sería más que suficiente, aunque el dato no está documentado.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) con enorme margen; también en entornos sin GPU, navegadores y dispositivos edge.
- Opciones de despliegue: onnxruntime (biblioteca declarada), y de forma indirecta cualquier stack que consuma ONNX; no se documentan despliegues con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Dado el tamaño del artefacto y la cuantización QInt8, cabe esperar una latencia baja en CPU, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divit-tr-e5-small-onnx | no disponible (ONNX QInt8 de 36,46 MB) | no disponible | 88,46 % R@1 y 100 % R@5 en set interno turco de 26 consultas | MIT | Hugging Face |
| intfloat/multilingual-e5-small | no disponible en la información | no disponible | no disponible en la información | MIT | Hugging Face |
| Otros modelos de embeddings en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con su modelo base, intfloat/multilingual-e5-small, del que se hereda la licencia MIT y cuya versión FP32 ocupa unos 470 MB frente a los 36,46 MB del modelo podado y cuantizado.

## Limitaciones y advertencias
- La poda de vocabulario está orientada al turco y al inglés básico, por lo que la calidad en otros idiomas (árabe, chino, cirílico, etc.) se ha reducido de forma deliberada.
- La evaluación se ha realizado solo con 26 consultas sobre un pequeño conjunto de ficción turca; no constituye una validación general del rendimiento en turco.
- Es obligatorio respetar la convención de prefijos de E5 ("query: " para consultas y "passage: " para pasajes); ignorarla degrada la calidad de recuperación.
- No se documentan sesgos específicos, pero como modelo de embeddings hereda los posibles sesgos del modelo profesor y del corpus de entrenamiento.
- No se han publicado datos sobre el riesgo de alucinación ni sobre el comportamiento en contextos largos, al no tratarse de un modelo generativo.
- La licencia MIT permite uso comercial, aunque conviene revisar la licencia y condiciones del modelo base intfloat/multilingual-e5-small.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha y se creó el 1 de enero de 2027, por lo que no existe un historial de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/eomerstein/divit-tr-e5-small-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
