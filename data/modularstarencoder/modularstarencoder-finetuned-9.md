# modularStarEncoder/ModularStarEncoder-finetuned-9

## Resumen

ModularStarEncoder-finetuned-9 (MoSE, "Retrieval at layer 9") es un modelo de extraccion de caracteristicas derivado de un checkpoint de recuperacion de codigo y texto de 36 capas. Lo desarrolla el usuario modularStarEncoder y se distribuye en Hugging Face bajo licencia bigcode-openrail-m. El modelo exporta solo los primeros 9 bloques transformer y la cabeza de proyeccion 1 del checkpoint completo, y omite el LayerNorm final del backbone para coincidir con el estado intermedio correspondiente.

El modelo produce un unico embedding de 1.024 dimensiones por entrada y esta especializado en recuperacion texto-codigo y codigo-codigo. Con 302.700.033 parametros y un tamano de repositorio de 1,2 GB, ofrece una alternativa compacta frente al checkpoint completo de 1.061.894.145 parametros, manteniendo el mismo formato de entrada y pooling para poder comparar salidas entre capas (4, 9, 18, 27 y 36).

Es relevante para equipos que construyen sistemas de recuperacion, indices vectoriales o motores de busqueda de codigo con restricciones de memoria o latencia, ya que permite intercambiar la profundidad del modelo (9 capas frente a 36) sin cambiar el pipeline de tokenizacion ni la logica de similitud por coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (9 bloques) con cabeza de proyeccion y pooling con mascara; hidden width 1.024, intermediate width 12.288 |
| Parametros totales | 302.700.033 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (reserva la ultima posicion para el token cls) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 9 bloques con anchura oculta de 1.024 y anchura intermedia de 12.288, extraido del checkpoint ModularStarEncoder-finetuned de 36 capas. Omite el LayerNorm final del backbone para reproducir exactamente el estado intermedio de la capa 9. La proyeccion de los estados de token se realiza antes del mean pooling, y el pooling se aplica desde el ultimo token `<sep>` valido hasta el token `<cls>` inclusive. Despues, cada vector agrupado se divide por el maximo entre 1 y su norma L2.

La entrada utiliza un tokenizador de recuperacion propio con IDs especiales PAD=0, SEP=49152, CLS=49153 y MASK=49154, con padding por la izquierda. El formato de prompt es `<sep>Represent this code description for retrieving supporting snippets of code:<sep>DESCRIPTION<cls>` para consultas de texto y `<sep>Represent this LANGUAGE code snippet for retrieval:<sep>CODE<cls>` para candidatos de codigo, con el nombre del lenguaje en minusculas. El finetuning se realizo sobre el dataset modularStarEncoder/SynthCoNL-neardedup. El modelo card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO; no hay informacion disponible sobre tecnicas como decodificacion especulativa o attention lineal.

## Capacidades

- Extraccion de embeddings de 1.024 dimensiones por entrada para recuperacion de informacion.
- Recuperacion texto-codigo: dada una descripcion en lenguaje natural, rankea fragmentos de codigo por similitud coseno.
- Recuperacion codigo-codigo: permite buscar implementaciones en un lenguaje a partir de fragmentos en otro.
- Procesamiento por lotes con padding y truncado hasta 2.047 tokens mas el token cls final.
- Soporte de pooling enmascarado (`pooling_mask`) para seleccionar el tramo de texto a agregar, necesario si el contenido incluye un literal `<sep>` o si se usan `inputs_embeds`.
- Inspeccion del backbone con `output_hidden_states=True` mediante `out.raw_hidden_states`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, agentes, vision ni audio: es exclusivamente un modelo de feature-extraction.

## Casos de uso

- Busqueda semantica de codigo en repositorios internos: indexar funciones y clases con el modelo y recuperar los fragmentos mas similares a una consulta en lenguaje natural, como "sumar dos enteros y devolver su suma", ordenando por similitud coseno.
- Recomendacion de implementaciones entre lenguajes: dado un fragmento de codigo en Java, localizar implementaciones equivalentes en Python precalculando los vectores de los candidatos y reutilizandolos en consultas sucesivas.
- Asistencia a desarrolladores en editores e IDEs: generar embeddings de baja latencia (9 capas, 302M de parametros) para autocompletar busquedas de ejemplos y snippets relevantes mientras se escribe.
- Deteccion de duplicados y codigo reutilizable: agrupar funciones semanticamente equivalentes comparando cosine similarity entre vectores de 1.024 dimensiones, independientemente del lenguaje.
- Construccion de indices vectoriales ligeros: al caber en memoria GPU de consumo y permitir cuantizacion posterior, el modelo exporta vectores compactos reutilizables para colecciones grandes codificadas por lotes.
- Recuperacion aumentada (RAG) sobre documentacion tecnica y bases de codigo: el formato de prompt con separador permite mezclar consultas descriptivas y fragmentos de codigo en la misma coleccion.
- Evaluacion comparativa de capas intermedias: al compartir tokenizador, pooling y dimension de salida con los checkpoints de capas 4, 18, 27 y 36, sirve para elegir el punto de corte con mejor relacion calidad-coste.
- Clasificacion o filtrado previo a la recuperacion: usar los embeddings como features para un clasificador ligero que descarte candidatos irrelevantes antes de un ranking mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en float32 segun los 302,7 millones de parametros; alrededor de 0,7 GB en float16 o bfloat16; no se especifican cuantizaciones oficiales para versiones de 4 o 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precision reducida; en entornos de servidor, A100, H100 o L4 son aptas y el modelo cabe con amplio margen.
- Cabe en GPU de consumo: si, por ejemplo NVIDIA RTX 4090, RTX 3090, RTX 4080 o cualquier tarjeta con 4 GB o mas; en CPU tambien es viable con lotes pequenos.
- Opciones de despliegue: `transformers` (probado por el autor con Python 3.12, PyTorch 2.6.0 y Transformers 4.57.6) con `trust_remote_code=True` y `attn_implementation="sdpa"`. El export safetensors es compatible con frameworks que lean este formato, pero no hay referencias publicadas de vLLM, llama.cpp, Ollama o TGI para este modelo concreto; vLLM y TGI no estan orientados a feature-extraction, aunque frameworks como Text Embeddings Inference pueden servir este tipo de modelos si soportan el codigo remoto. No consta publicacion de GGUF ni de versiones cuantizadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Capas | Parametros | Dimension de salida | Contexto | Licencia | Salida |
|---|---|---|---|---|---|---|
| ModularStarEncoder-finetuned-9 | 9 | 302.700.033 | 1.024 | 2.048 tokens | bigcode-openrail-m | 1 vector (capa 9) |
| ModularStarEncoder-finetuned-4 | 4 | 163.663.873 | 1.024 | 2.048 tokens | bigcode-openrail-m | 1 vector (capa 4) |
| ModularStarEncoder-finetuned-18 | 18 | 552.965.121 | 1.024 | 2.048 tokens | bigcode-openrail-m | 1 vector (capa 18) |
| ModularStarEncoder-finetuned | 36 | 1.061.894.145 | 1.024 | 2.048 tokens | bigcode-openrail-m | 5 vectores (capas 4, 9, 18, 27 y 36) |

No se proporcionan datos de rendimiento comparativo entre estos checkpoints ni frente a alternativas externas como CodeBERT o UniXcoder; la comparativa se limita a tamano, profundidad y capacidad de salida segun el propio modelo card.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: el codigo del modelo (`modularStarEncoder.py`) y la configuracion (`config.py`) se descargan del repositorio del Hub, por lo que deben revisarse antes de habilitarlo en produccion.
- El dif del tokenizador no inserta el prompt ni el token `<cls>` final de forma automatica: cualquier error en la construccion de la cadena de entrada degrada la calidad de los embeddings.
- Si el contenido incluye el literal `<sep>`, es obligatorio pasar una `pooling_mask` de dos dimensiones para seleccionar el tramo correcto; lo mismo aplica al usar `inputs_embeds`.
- Las comparaciones de similitud deben hacerse siempre entre vectores obtenidos de la misma capa de salida y la misma revision del modelo; mezclar capacidades o revisiones invalida el ranking.
- No se especifican los idiomas soportados en los metadatos del Hub; el formato de consulta asume fundamentalmente ingles y nombres de lenguaje en minusculas, por lo que no se recomienda asumir soporte multilingue.
- Riesgo de alucinacion y sesgos: el modelo no genera texto, pero los embeddings pueden heredar sesgos del dataset SynthCoNL-neardedup y producir recuperaciones erroneas o sesgadas; no se documentan evaluaciones de sesgo ni de robustez adversarial.
- La licencia bigcode-openrail-m impone obligaciones adicionales a la distribucion de software (incluida la posibilidad de restricciones de uso en produccion segun la politica de uso aceptable de BigCode); debe revisarse antes de uso comercial.
- Al ser un modelo de recuperacion entrenado para texto y codigo, no es apto para tareas de generacion, clasificacion general sin adaptacion, ni atencion al cliente conversacional.
- No hay benchmarks publicados, por lo que la eleccion frente a otras capas o modelos externos no puede basarse en datos de calidad disponibles en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9
- Checkpoint finetuned completo (5 salidas): https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Checkpoint base pretraining (36 capas): https://huggingface.co/modularStarEncoder/ModularStarEncoder
- Checkpoint capa 4: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4
- Checkpoint capa 18: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18
- Checkpoint capa 27: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27
- Codigo del modelo: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9/blob/main/modularStarEncoder.py
- Configuracion: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9/blob/main/config.py
- Dataset de finetuning: modularStarEncoder/SynthCoNL-neardedup (dataset referenciado en los metadatos del Hub)
- Paper referenciado en metadatos: arXiv 2307.16885 (https://arxiv.org/abs/2307.16885)
- Paper referenciado en metadatos: arXiv 2503.03008 (https://arxiv.org/abs/2503.03008)
- Revision probada por el autor: 0104a73110db833fe4632249f4a06d1da859ab64
