# metalmon80/rubert-nli-threeway-onnx

## Resumen

rubert-nli-threeway-onnx es la exportación a ONNX del modelo cointegrated/rubert-base-cased-nli-threeway, un cross-encoder de inferencia de lenguaje natural (NLI) en ruso que clasifica pares de frases en tres categorías: implicación (entailment), contradicción y neutral. Lo publica el usuario metalmon80 en Hugging Face y está pensado para su uso con onnxruntime en lugar de PyTorch, lo que facilita el despliegue en entornos de producción sin dependencias del framework original.

El modelo resuelve la tarea de determinar la relación lógica entre una premisa y una hipótesis, una capacidad fundamental para sistemas de verificación de hechos, detección de contradicciones y filtrado de respuestas generadas. Se distribuye en tres variantes de precisión (fp32, fp16 e int8) que mantienen la misma interfaz de entrada y salida, de modo que el consumidor puede intercambiar variantes sin modificar su código.

La relevancia actual radica en que ofrece una vía de despliegue ligera y optimizada para CPU o GPU de un modelo BERT base en ruso, con cuantización int8 que reduce el tamaño y acelera la inferencia en CPU manteniendo la paridad de clases respecto a fp32. El repositorio ocupa 1,5 GB e incluye los tres ficheros ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) exportado a ONNX |
| Parametros totales | no disponible (modelo base rubert-base-cased, aproximadamente 178 M segun arquitectura BERT base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp32, fp16, int8 dinamica (capas lineales MatMul; embeddings en fp32) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model.fp16.onnx, model.int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT base con vocabulario case-sensitive para ruso (rubert-base-cased), exportado a formato ONNX. La arquitectura subyacente es un transformer encoder que recibe el par (premisa, hipótesis) concatenado y produce una clasificación de tres clases sobre el token [CLS]. Las entradas son input_ids, attention_mask y token_type_ids (int64), y la salida es un tensor logits de forma [b, 3] con el mapeo id2label {0: entailment, 1: contradiction, 2: neutral}.

La model card no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica de esta publicación es la exportación multiformato: la variante fp16 está pensada para GPU y reduce el tamaño aproximadamente a la mitad; la variante int8 aplica cuantización dinámica solo a las capas lineales (MatMul) y mantiene los embeddings en fp32 para preservar la paridad de clases. Las tres variantes conservan E/S en fp32 (ids int64, logits float32), de modo que los consumidores no necesitan cambios. La validación se realizó sobre 8 tripletas genéricas (premisa, frase implicada, frase contradictoria), preservando la clase predicha en todos los pares para todas las variantes, con una deriva máxima de probabilidad int8 frente a fp32 de 0,03.

## Capacidades

- Clasificación de inferencia de lenguaje natural en tres clases: implicación, contradicción y neutral.
- Detección de contradicciones entre pares de frases en ruso.
- Verificación de si una hipótesis se deduce de una premisa.
- Puntuación de similitud semántica orientada a relación lógica (cross-encoder).
- Inferencia optimizada con onnxruntime en CPU y GPU.
- Intercambio de variantes de precisión (fp32, fp16, int8) sin cambios en el código del consumidor.
- Descarga de variantes mediante la herramienta kbx nli download con flags --fp16 o --int8.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificación de hechos en ruso: dado un artículo o base de conocimiento como premisa y una afirmación generada o extraída como hipótesis, el modelo clasifica si la afirmación está implicada, contradicha o es neutral, permitiendo filtrar afirmaciones no respaldadas.
- Detección de alucinaciones en sistemas RAG: comparar la respuesta generada por un LLM con los fragmentos recuperados y marcar como contradictorias aquellas respuestas que no se deducen del contexto.
- Moderación y consistencia de contenido: comprobar si dos afirmaciones de un mismo documento o de fuentes distintas entran en contradicción, útil en pipelines de revisión editorial automatizada.
- Deduplicación semántica con criterio lógico: en lugar de similitud coseno pura, usar la clase neutral frente a entailment para distinguir paráfrasis de implicaciones reales en corpus rusos.
- Enrutado en atención al cliente: clasificar si la respuesta de un agente o bot contradice la política documentada de la empresa, con despliegue en CPU mediante la variante int8.
- Evaluación de traducciones o resúmenes: comprobar si el texto generado implica el contenido del original y detectar contradicciones introducidas por el sistema generativo.
- Filtrado en anotación de datos: preetiquetar pares de frases para proyectos de NLI en ruso y reducir el trabajo manual de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación cualitativa sobre 8 tripletas genéricas: la clase predicha se preservó en todos los pares para las tres variantes y la deriva máxima de probabilidad entre int8 y fp32 fue de 0,03.

## Requisitos de hardware

- VRAM estimada: el modelo base BERT base ronda los 178 M de parámetros; en fp32 ocupa aproximadamente 0,7 GB de pesos, en fp16 unos 0,35 GB y en int8 menos de 0,2 GB. La VRAM total dependerá del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16 con lotes pequeños; tarjetas como RTX 3060, RTX 4090, A100 o H100 son válidas, aunque el modelo es pequeño y no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, e incluso en CPU para la variante int8.
- Opciones de despliegue: onnxruntime (librería declarada), con soporte para CPU y GPU; la herramienta kbx nli download permite obtener las variantes. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rubert-nli-threeway-onnx (este) | no disponible (BERT base, ~178 M) | no disponible | ruso | Apache 2.0 | ONNX (fp32/fp16/int8) |
| cointegrated/rubert-base-cased-nli-threeway | no disponible (BERT base, ~178 M) | no disponible | ruso | Apache 2.0 | PyTorch (safetensors/bin) |
| RuBERT base cased (DeepPavlov) | ~178 M | 512 tokens (estándar BERT) | ruso | Apache 2.0 (según versión) | PyTorch |

La comparativa se limita al modelo base del que deriva esta exportación y a la familia RuBERT; no se dispone de datos de benchmarks para comparar rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso; no está entrenado ni validado para otros idiomas.
- Es un cross-encoder de clasificación de pares: no genera texto ni mantiene conversaciones multi-turno.
- La validación reportada es muy reducida (8 tripletas), por lo que la robustez en dominios específicos no está demostrada.
- La cuantización int8 puede introducir deriva de probabilidad (hasta 0,03 en la validación) y degradar casos límite no cubiertos por la muestra de prueba.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en pares ambiguos o con negaciones complejas.
- La longitud máxima de contexto no se especifica en la model card; se asume la del BERT base subyacente, pero no está confirmada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original.
- El repositorio tiene muy pocas descargas (16) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/metalmon80/rubert-nli-threeway-onnx
- Modelo base: https://huggingface.co/cointegrated/rubert-base-cased-nli-threeway
