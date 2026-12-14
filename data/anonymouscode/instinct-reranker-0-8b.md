# anonymouscode/instinct-reranker-0.8b

## Resumen

Instinct-Reranker-0.8B es un modelo de reranking pointwise construido mediante un ajuste fino con LoRA (fusionado en los pesos finales) sobre el checkpoint Qwen3.5-0.8B. Lo desarrolla el autor anónimo "anonymouscode" como copia para revisión a doble ciego de un artículo enviado a SIGIR 2027 titulado "Instinct-Reranker: From Ranking to Decisions in Retrieval". El modelo no genera texto libre: para cada par consulta-documento devuelve la probabilidad P(yes) de que el documento satisfaga la consulta bajo una instrucción de tarea, lo que permite ordenar candidatos o aplicar un umbral de selección.

Su relevancia radica en unificar ranking y decisión en una sola salida probabilística calibrada: en lugar de un score de relevancia sin interpretación directa, ofrece una probabilidad que puede usarse tanto para ordenar como para filtrar con un umbral (por ejemplo, 0,5). Con 873 millones de parámetros y un tamaño de repositorio de 1,8 GB en safetensors, está pensado para etapas de reranking en pipelines de recuperación de información donde el coste por par debe ser bajo.

El modelo es solo texto, aunque el checkpoint base Qwen3.5-0.8B es multimodal (etiqueta image-text-to-text). La ventana de contexto efectiva para documentos se limita a 2048 tokens, longitud usada en entrenamiento y evaluación, y los documentos más largos se truncan. Se distribuye bajo licencia Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino con LoRA fusionado; cabecera de clasificación implícita vía logits de los tokens "yes"/"no" |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens para el documento (longitud de entrenamiento y evaluación); contexto total del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-ranking |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de 873 millones de parámetros. Sobre él se aplica un ajuste fino supervisado con LoRA que después se fusiona en los pesos, de modo que la inferencia se realiza con un `AutoModelForCausalLM` estándar de transformers sin adaptadores separados. La tarea se formula como una clasificación binaria generativa: se construye un prompt con un mensaje de sistema que exige responder solo "yes" o "no", una instrucción de tarea, la consulta y el documento; se leen los logits del último token y se calcula P(yes) mediante un softmax restringido a los tokens "yes" y "no" (logsumexp sobre sus variantes con y sin espacio inicial, y sigmoide sobre la diferencia de log-probabilidades).

El entrenamiento usa un formato de prompt con etiquetas `<Instruct>`, `<Query>` y `<Document>`, plantilla de chat con `enable_thinking=False` y truncado del documento a 2048 tokens. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el artículo asociado (SIGIR 2027) es la referencia para esos detalles. La innovación principal declarada es el paso "de ranking a decisiones": una única salida probabilística sirve para ordenar y para seleccionar con umbral.

## Capacidades

- Reranking pointwise de pares consulta-documento con salida P(yes) interpretable como probabilidad de relevancia.
- Ordenación de candidatos por score y selección por umbral (por ejemplo, P(yes) ≥ 0,5) en una sola pasada.
- Configuración de la definición de relevancia mediante instrucción de tarea (búsqueda web, refutación de afirmaciones, etc.).
- Procesamiento por lotes con padding a la izquierda para calcular scores de varios documentos a la vez.
- Soporte de plantilla de chat del modelo base con modo thinking desactivado.
- Solo texto: no explota las capacidades multimodales del checkpoint base.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo generativo de propósito general.

## Casos de uso

- Reranking en búsqueda web: tras una primera etapa de recuperación densa o léxica, reordenar los candidatos según P(yes) con la instrucción "Given a web search query, retrieve relevant passages that answer the query", mejorando la precisión de los primeros resultados.
- Filtrado por umbral en RAG: seleccionar solo los pasajes con P(yes) ≥ 0,5 antes de pasarlos al modelo generador, reduciendo contexto irrelevante y coste de tokens en el LLM de respuesta.
- Verificación de afirmaciones: usar la instrucción "Given a claim, find documents that refute the claim" para localizar evidencias que refuten una afirmación, aprovechando la formulación probabilística como señal de confianza.
- Deduplicación y control de calidad de corpus: puntuar pares consulta-documento en conjuntos de evaluación para detectar etiquetas ruidosas o pasajes que no responden a la consulta.
- Enrutamiento de preguntas frecuentes: decidir si un documento de la base de conocimiento responde realmente a la consulta del usuario antes de mostrarlo, con umbral ajustable según la tolerancia a falsos positivos.
- Evaluación de sistemas de recuperación: generar scores de relevancia reproducibles para comparar pipelines de retrieval en experimentos, dado el bajo coste de un modelo de 0,8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 1,8 GB solo para pesos, más activaciones y caché KV; en la práctica cabe holgadamente en GPUs con 4-6 GB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs de datacenter (A100, H100) para despliegues por lotes a gran escala.
- Despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer` (padding a la izquierda) tal como muestra la model card; el uso de vLLM, TGI, llama.cpp u Ollama no está documentado y requeriría adaptar la lectura de logits de "yes"/"no".
- CPU: viable para volúmenes pequeños, aunque el cálculo por par es más lento.
- Latencia y throughput: no disponibles; al ser pointwise, el coste crece linealmente con el número de candidatos a rerankear.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto documento | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Instinct-Reranker-0.8B | 873 M | 2048 tokens | P(yes) pointwise | Apache-2.0 | Hugging Face |
| Rerankers basados en BGE (p. ej. bge-reranker-base) | ~278 M | 512 tokens | Score de relevancia | MIT | Hugging Face |
| Rerankers basados en Qwen (p. ej. gte-reranker de la familia Qwen) | variable (0,6B-7B) | 8192 tokens en algunas variantes | Score o probabilidad | Apache-2.0 o similar | Hugging Face |

No se dispone de datos de rendimiento comparativo del modelo en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos: no documentados; al derivar de Qwen3.5-0.8B, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Alucinación: al ser un clasificador binario restringido a "yes"/"no", el riesgo de texto inventado es bajo, pero la probabilidad puede estar mal calibrada fuera de la distribución de entrenamiento.
- Contexto: los documentos de más de 2048 tokens se truncan, lo que puede perder evidencia relevante al final de pasajes largos.
- Idioma: no se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- Modalidad: solo texto, pese a que el checkpoint base es multimodal.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-0.8B.
- Madurez: es una copia anónima para revisión a doble ciego, con 0 descargas y 0 likes; no debe tratarse como un artefacto estable de producción y su disponibilidad futura no está garantizada.
- Dependencia de la instrucción: el score depende de la instrucción de tarea; cambios en su redacción pueden alterar la calibración y requieren reevaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anonymouscode/instinct-reranker-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Artículo asociado: "Instinct-Reranker: From Ranking to Decisions in Retrieval", SIGIR 2027 (referenciado en la model card; enlace no disponible)
