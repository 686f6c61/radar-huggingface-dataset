# Kausp11/querylm-dclm-1.4b

## Resumen

QueryLM 1.4B (DCLM-Edu) es un modelo de lenguaje base desarrollado por Kausp11, entrenado desde cero sobre texto web del corpus DCLM-Edu en el que se insertaron bloques de busqueda durante el preentrenamiento. En los puntos donde una consulta externa ayudaria a predecir el texto siguiente, el corpus de entrenamiento contiene una consulta de busqueda seguida de un pasaje recuperado. El modelo aprendio a formular las consultas y a utilizar los pasajes, aunque los pasajes nunca fueron objetivo de prediccion: los aporta el llamador en tiempo de inferencia.

Tecnicamente es un decoder estilo nanochat de 24 capas, anchura 2.048, 16 cabezas, feed-forward de 8.192 y dimension de cabeza 128, con una longitud de contexto de 4.095 tokens. El autor reporta 1.409,6M de parametros, aunque el repositorio almacena 2.619,1M en safetensors (la diferencia corresponde a los value embeddings). El vocabulario es el del tokenizador de SmolLM2 ampliado con cuatro tokens especiales para los bloques de busqueda, hasta 49.156 entradas.

La relevancia del modelo es metodologica: demuestra a escala reducida como un modelo puede aprender a decidir cuando buscar, que consulta formular y como integrar el pasaje recuperado en la generacion, con un coste de preentrenamiento de 44,0B tokens procesados (28,2B tokens de documento) y 4,51e20 FLOPs. Se distribuye bajo licencia Apache 2.0 y requiere `trust_remote_code=True` porque el repositorio incluye su propio `modeling_nanochat.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo nanochat (24 capas, anchura 2.048, 16 cabezas, FFN 8.192, head dim 128) |
| Parametros totales | 1.409,6M reportados (2.619,1M almacenados, incluyendo value embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards), tokenizador de SmolLM2 ampliado a 49.156 tokens |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat (commit upstream `92d63d4`), un decoder transformer denso con 24 capas, anchura 2.048, 16 cabezas de atencion con dimension 128 y feed-forward de 8.192. El tokenizador parte del de SmolLM2 y anade cuatro tokens especiales: `<WEB_QUERY>` (id 49152), `</WEB_QUERY>` (49153), `<WEB_RESPONSE>` (49154) y `</WEB_RESPONSE>` (49155). El preentrenamiento se realizo desde cero con el optimizador Muon para pesos matriciales (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con batches de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualizacion), 40 pasos de warmup, LR constante y decaimiento lineal hasta el 5% del pico. El presupuesto total fue de 41.936 actualizaciones, 44,0B tokens procesados (28,2B de documento) y 4,51e20 FLOPs en bf16.

La innovacion clave es la anotacion del corpus con bloques de busqueda. Un modelo anotador (Gemma 4 E4B-it con un adaptador LoRA) marca posiciones donde una busqueda ayudaria (probabilidad de insercion de al menos 0,05, separacion minima de 40 caracteres) y redacta una consulta de hasta 24 tokens. Los pasajes provienen de recuperacion BM25 sobre el corpus web publico Sphere, con limpieza extractiva, y solo se conserva una insercion si el pasaje solapa con el texto posterior (ROUGE-1 F1 de al menos 0,1 contra los siguientes 260 caracteres). La perdida cubre el texto, la consulta y las etiquetas de consulta; las etiquetas de respuesta y el pasaje no contribuyen a la perdida, de modo que el modelo no genera pasajes, solo los consume.

## Capacidades

- Generacion de texto causal en ingles, utilizable como modelo de lenguaje convencional sin busqueda.
- Formulacion de consultas de busqueda: el modelo abre un bloque `<WEB_QUERY>`, escribe la consulta y cierra con `</WEB_QUERY>`.
- Integracion de pasajes recuperados: dado un bloque `<WEB_RESPONSE>...</WEB_RESPONSE>` insertado por el llamador, el modelo continua la generacion condicionada al pasaje.
- Aprendizaje en contexto mediante few-shot: el formato pregunta-respuesta se establece con ejemplos en el prompt, ya que es un modelo base sin formato de chat.
- Control de la busqueda en inferencia: se puede desactivar la generacion de consultas con `bad_words_ids` sobre el token de apertura.
- No soporta tool calling generico, agentes multi-paso ni vision; sus unicas capacidades especiales son los bloques de busqueda y el uso de pasajes.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Respuesta a preguntas con recuperacion aumentada (RAG) controlada por el modelo: en lugar de recuperar siempre antes de generar, se deja que el modelo decida cuando emitir una consulta, se ejecuta el retriever sobre el indice propio y se reinyecta el pasaje. Es adecuado porque el entrenamiento enseno exactamente ese bucle.
- Investigacion sobre politicas de busqueda: sirve como banco de pruebas a escala 1.4B para estudiar cuando un modelo decide buscar, que consultas formula y como usa el pasaje, comparandolo con la baseline estandar del autor.
- Generacion de consultas para motores de busqueda: el modelo puede producir consultas cortas (hasta 24 tokens) a partir de contexto textual, reutilizables en pipelines de busqueda web o indices BM25.
- Experimentos de destilacion y ablacion: su tamano y su receta documentada (optimizadores, schedule, datos) permiten reproducir y modificar el setup en una sola GPU de gama alta.
- Prototipado de asistentes con conocimiento externo: con un retriever ligero (BM25 o API de busqueda) se puede montar un asistente de dominio que solo consulta cuando el contexto no basta.
- Docencia y formacion: el script de la model card ilustra de forma minima y ejecutable el ciclo consulta-recuperacion-respuesta, util para explicar RAG con busqueda aprendida.
- Evaluacion de retrievers: al fijar el modelo y variar el retriever, se puede medir el impacto de la calidad de los pasajes en la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la salida de un script de ejemplo (consulta "capital of Australia", respuesta "Canberra") que, segun el propio autor, demuestra la mecanica y no la precision del modelo. El autor menciona una baseline estandar con el mismo computo, pero no esta publicada en este conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,2 GB solo para pesos (2.619,1M parametros almacenados), mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para contextos cortos.
- En cuantizacion de 8 bits cabria en torno a 3 GB de pesos; en 4 bits, alrededor de 1,5 GB, aunque no se documentan cuantizaciones oficiales ni se garantiza compatibilidad con llama.cpp por el `custom_code`.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para bfloat16; A100 o H100 no son necesarias para inferencia, solo para reentrenamiento.
- Despliegue: `transformers` con `trust_remote_code=True` es la via documentada; vLLM, TGI, llama.cpp u Ollama no estan verificados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor ejecuto el ejemplo en CPU con bfloat16 y torch 2.8.0 / transformers 4.56.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QueryLM 1.4B (DCLM-Edu) | 1.409,6M reportados (2.619,1M almacenados) | 4.095 | Preentrenamiento con bloques de busqueda aprendidos | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| Baseline estandar del autor (mismo computo) | Misma arquitectura | 4.095 | Texto plano sin bloques de busqueda | No disponible | No publicada en este conjunto |
| QueryLM 1.4B SFT (variante chat) | Misma base | 4.095 | Fine-tuning conversacional con busqueda | Apache 2.0 | Hugging Face (`Kausp11/querylm-dclm-1.4b-sft-search`) |

No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con modelos de tamano similar; la comparativa se limita a la familia del propio autor.

## Limitaciones y advertencias

- Es un modelo base sin formato de chat: sin ejemplos few-shot no sigue instrucciones de forma fiable.
- Solo ingles; el rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- Contexto corto (4.095 tokens), insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion: el modelo puede generar consultas o respuestas incorrectas, y los pasajes los aporta el llamador, por lo que la calidad final depende del retriever.
- El modelo no genera pasajes: si no se inserta un bloque de respuesta, la utilidad de la busqueda se pierde.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo del repositorio; conviene fijar `revision=` a un commit revisado.
- No hay cuantizaciones oficiales ni soporte verificado en motores de inferencia de alto rendimiento.
- El corpus de anotacion depende de un modelo anotador (Gemma 4 E4B-it con LoRA) y de BM25 sobre Sphere, lo que puede introducir sesgos en el tipo de consultas y pasajes aprendidos.
- La discrepancia entre parametros reportados (1.409,6M) y almacenados (2.619,1M) debe tenerse en cuenta al estimar memoria.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/querylm-dclm-1.4b
- Variante SFT: https://huggingface.co/Kausp11/querylm-dclm-1.4b-sft-search
- Dataset DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Corpus Sphere: https://github.com/facebookresearch/Sphere
- Paper referenciado en los tags: arxiv:2611.26809 (no verificado en la informacion disponible)
