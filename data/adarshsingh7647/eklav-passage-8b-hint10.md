# AdarshSingh7647/Eklav-Passage-8B-Hint10

## Resumen

Eklav-Passage-8B-Hint10 es un modelo de reranking de pasajes (pointwise) obtenido por ajuste fino supervisado de Qwen3-8B mediante el método Eklav, descrito en el artículo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). Lo desarrolla AdarshSingh7647 y forma parte de una colección de ablaciones y modelos principales que comparten receta de entrenamiento. El modelo no genera texto libre como tarea principal: escribe su razonamiento dentro de etiquetas think y termina emitiendo `true` o `false`, de modo que la puntuación de relevancia se obtiene como la probabilidad del token `true` en la última posición.

La variante Hint10 se distingue del modelo principal (Hint50) por usar únicamente el primer 10 % de la traza filtrada como pista en el lado del prompt durante el entrenamiento. En inferencia no se usa contexto de profesor. Según los resultados del artículo, alcanza un nDCG@10 medio (×100) de 34,98 en BRIGHT (12 dominios), por encima del modelo principal Eklav de 8B (34,24) y de la línea base std-CoT (31,51), y 49,24 en BEIR (7 colecciones reservadas).

El modelo hereda la arquitectura y el tokenizador de Qwen3-8B, con 8.190.735.360 parámetros totales y pesos en safetensors (16,4 GB en el repositorio). Es relevante ahora porque demuestra que la supervisión solo sobre la respuesta, combinada con pistas de traza parciales, puede mejorar el razonamiento de un reranker sin necesidad de supervisar la cadena de pensamiento completa, y porque el autor publica una barrida sistemática de tamaños (0,6B a 32B) y de fracciones de prefijo (10 %, 25 %, 50 %, 75 %, 100 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso configura max_model_len=20000) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; el autor no documenta GGUF ni AWQ) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen3-8B, no declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.190.735.360 parametros, y se ajusta con LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, tasa de aprendizaje 1e-4 con decaimiento coseno y 5 % de warmup, batch efectivo de 128, precision bf16, dos epocas y corte de 2.500 tokens. El repositorio contiene el modelo ya fusionado (merged), listo para inferencia con transformers o vLLM.

La innovacion del metodo Eklav es la supervision solo sobre la respuesta (answer-only supervision): el modelo aprende a producir una traza de razonamiento clave sin que se supervise explicitamente cada paso de la cadena, usando como pista en el prompt una fraccion de la traza filtrada generada por un profesor. En esta variante la pista es solo el 10 % inicial de la traza, frente al 50 % del modelo principal, lo que reduce la informacion auxiliar disponible en entrenamiento. El articulo incluye controles (Naive-SFT, control de colocacion, std-CoT con longitud emparejada, pesos de perdida alternativos) y un segundo profesor (DeepSeek-R1 y gpt-oss-120b) para aislar el efecto del metodo.

## Capacidades

- Reranking pointwise de pasajes: dada una consulta y un pasaje, emite un juicio binario de relevancia (`true`/`false`) precedido de razonamiento interno en etiquetas think.
- Puntuacion calibrada mediante logprobs: la probabilidad del token `true` en la ultima posicion sirve como score continuo para ordenar pasajes.
- Razonamiento multi-paso dentro de la traza antes de emitir el veredicto.
- Formato conversacional mediante plantilla de chat de Qwen3 con `enable_thinking=True`.
- Integracion con vLLM y text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Capacidades generales heredadas de Qwen3-8B (generacion de texto, codigo, matematicas, multilingue) no verificadas especificamente para este ajuste; la model card no las documenta.
- No se documenta soporte de tool calling, agentes, vision ni audio para este modelo.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un retriever denso o BM25, el modelo reordena los pasajes candidatos puntuando cada par consulta-pasaje con la probabilidad de `true`; es adecuado porque su entrenamiento esta especificamente orientado a juicios de relevancia pointwise.
- Busqueda cientifica y tecnica en dominios BRIGHT: el modelo obtiene 34,98 de nDCG@10 medio en 12 dominios, por lo que puede desplegarse como segunda etapa en buscadores especializados (biologia, fisica, codigo, matematicas).
- Evaluacion de calidad de recuperacion en BEIR: con 49,24 de nDCG@10 medio en 7 colecciones reservadas, sirve para comparar sistemas de recuperacion sobre corpus heterogeneos.
- Filtrado de contexto antes de generacion: dado un contexto recuperado largo, el modelo descarta pasajes irrelevantes antes de pasarlos al LLM generador, reduciendo tokens de entrada y alucinaciones por contexto ruidoso.
- Analisis de ablaciones y reproducibilidad: al formar parte de una coleccion con variantes de prefijo (10/25/50/75/100 %) y controles, es util para estudiar el efecto de la cantidad de pista en el entrenamiento de rerankers.
- Investigacion sobre supervision solo en respuesta: sirve como referencia empirica para experimentos que comparen Eklav frente a std-CoT y Naive-SFT en tareas de ranking.
- Despliegue en entornos con licencia permisiva: al ser apache-2.0, puede integrarse en productos comerciales de busqueda sin restricciones de uso derivadas del modelo base.

## Benchmarks y rendimiento

| Metrica | Eklav-Passage-8B-Hint10 | Eklav-Passage-8B (Hint50) | std-CoT (Qwen3-8B) |
|---|---|---|---|
| BRIGHT, nDCG@10 medio ×100 (12 dominios) | 34,98 | 34,24 | 31,51 |
| BEIR, nDCG@10 medio ×100 (7 colecciones reservadas) | 49,24 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 24 GB para secuencias cortas y bastante mas para contextos largos (el ejemplo de uso fija `max_model_len=20000`).
- Cuantizacion en 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4,5-5 GB, aunque el autor no publica artefactos cuantizados.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para produccion con contexto largo; RTX 4090 (24 GB) viable en bf16 con pasajes moderados.
- Cabe en GPU de consumo: si en bf16 en RTX 4090/3090 (24 GB) con margen limitado; en cuantizacion de 8 o 4 bits cabria en GPUs de 12-16 GB, aunque sin artefactos oficiales.
- Opciones de despliegue: vLLM (usado en el ejemplo oficial), text-generation-inference (tag `text-generation-inference`), transformers; llama.cpp/Ollama no estan documentados para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste por consulta depende del numero de pasajes a puntuar y de la longitud de la traza generada (hasta 4096 tokens de salida en el ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT nDCG@10 ×100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-Passage-8B-Hint10 | 8,19B | no disponible | 34,98 | apache-2.0 | Hugging Face |
| Eklav-Passage-8B (Hint50) | 8,19B | no disponible | 34,24 | apache-2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19B | no disponible | 31,51 (std-CoT) | apache-2.0 | Hugging Face |
| Eklav-Passage-8B-Hint25 (recomendado por el autor) | 8,19B | no disponible | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con rerankers de proposito general (por ejemplo, familias BGE o Cohere Rerank) ni de sus resultados en BRIGHT.

## Limitaciones y advertencias

- Modelo especializado en reranking: no esta pensado como asistente conversacional general; usarlo para generacion libre puede dar respuestas de baja calidad.
- La puntuacion depende de la extraccion correcta del logprob del token `true` en la ultima posicion; una tokenizacion o parada distinta puede invalidar el score.
- El razonamiento interno consume hasta 4096 tokens de salida por par consulta-pasaje, lo que encarece el reranking a gran escala frente a cross-encoders clasicos.
- El autor recomienda la variante Hint25 sobre Hint10, lo que sugiere que Hint10 no es la configuracion optima de la familia.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion proporcionada; al heredar Qwen3-8B, cabe esperar los sesgos del modelo base.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y de los datos de entrenamiento no documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- El identificador arXiv:2607.25182 y la fecha de creacion (diciembre de 2026) deben tratarse con cautela; no se ha podido verificar la publicacion de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint10
- Articulo: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo principal: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Variante recomendada: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
