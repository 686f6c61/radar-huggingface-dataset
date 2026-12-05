# Kausp11/querylm-dclm-3.3b-sft-search

## Resumen

QueryLM 3.3B (DCLM-Edu), search fine-tuned, es la variante conversacional del modelo base QueryLM 3.3B desarrollado por el usuario Kausp11. Se trata de un modelo de lenguaje decoder-only de estilo nanochat, preentrenado desde cero sobre texto que incluye bloques de busqueda en linea (una consulta seguida de un pasaje recuperado), de forma que el modelo aprende a escribir consultas y a leer pasajes como parte de la generacion de texto ordinaria. Esta version concreta anade un ajuste supervisado (SFT) sobre conversaciones usuario-asistente, parte de las cuales contienen bloques de busqueda.

El modelo resuelve el problema de integrar recuperacion de informacion (RAG) de forma nativa en el flujo generativo: en lugar de depender de un orquestador externo que decida cuando buscar, el propio modelo emite tokens especiales de consulta cuando lo considera util, el sistema externo ejecuta la busqueda e inserta el pasaje, y el modelo continua la respuesta. La arquitectura es un transformer decoder de 32 capas con anchura 2.816, 22 cabezas, feed-forward de 11.264, dimension de cabeza 128 y una ventana de contexto de 4.095 tokens. Reporta 3.322,3 millones de parametros (5.539,7 millones almacenados, incluyendo value embeddings).

Es relevante ahora porque demuestra un enfoque de busqueda nativa en un modelo de tamano pequeno (3,3B) entrenado desde cero sobre DCLM-Edu, con licencia Apache 2.0 y pesos en safetensors, lo que facilita su inspeccion, reproduccion y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo nanochat: 32 capas, anchura 2.816, 22 cabezas, feed-forward 11.264, head dim 128 |
| Parametros totales | 3.322,3M reportados (5.539,7M almacenados, incluyendo value embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,1 GB), requiere `trust_remote_code=True` con `modeling_nanochat.py` |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de estilo nanochat con 32 capas, anchura 2.816, 22 cabezas de atencion con dimension 128 y capa feed-forward de 11.264. El tokenizador es el de SmolLM2 ampliado con cuatro tokens especiales (`<WEB_QUERY>` id 49152, `</WEB_QUERY>` id 49153, `<WEB_RESPONSE>` id 49154, `</WEB_RESPONSE>` id 49155), resultando en un vocabulario de 49.156 tokens. El modelo incorpora value embeddings, lo que explica la diferencia entre los 3.322,3M reportados y los 5.539,7M almacenados.

El preentrenamiento se realizo sobre DCLM-Edu anotado con bloques de busqueda mediante un modelo anotador (Gemma 4 E4B-it con adaptador LoRA). El anotador marca posiciones donde una busqueda seria util (probabilidad de insercion de al menos 0,05 y separacion minima de 40 caracteres) y escribe una consulta de como maximo 24 tokens. Los pasajes provienen de recuperacion BM25 sobre el corpus web publico Sphere y se acortan con limpieza extractiva; una insercion se conserva solo si el pasaje solapa con el texto posterior del documento (ROUGE-1 F1 de al menos 0,1 contra los siguientes 260 caracteres). El optimizador fue Muon para pesos matriciales (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con lotes de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualizacion), 40 pasos de calentamiento y decaimiento lineal hasta el 5% del pico.

El ajuste supervisado empleo aproximadamente 53.000 conversaciones usuario-asistente: un 64% para habilidades generales de chat (subconjuntos de SmolTalk), un 15% para tool calling (subconjuntos de SmolTalk2) sin busqueda, y un 21% de conversaciones SmolTalk cuyos turnos de asistente fueron anotados con bloques de busqueda por el mismo pipeline del preentrenamiento (38.436 bloques en 9.713 conversaciones). En total, 35,2M tokens empaquetados en secuencias de 4.096 tokens, con perdida sobre el texto del asistente, las consultas y el fin de turno; los tags de respuesta y el pasaje no contribuyen a la perdida, de modo que el modelo no genera pasajes, sino que los recibe del llamador.

## Capacidades

- Generacion de texto causal en ingles, con formato conversacional de texto plano (`System:`, `User:`, `Assistant:`, turnos separados por linea en blanco).
- Busqueda nativa: el modelo emite bloques `<WEB_QUERY>...</WEB_QUERY>` cuando lo estima util; el sistema externo ejecuta la recuperacion e inserta `<WEB_RESPONSE>...</WEB_RESPONSE>` con el pasaje.
- Tool calling / function calling: entrenado con subconjuntos de SmolTalk2 orientados a llamadas a herramientas.
- Razonamiento multi-turno y de varios pasos dentro de la ventana de contexto de 4.095 tokens.
- Lectura de pasajes recuperados e integracion de la informacion en la respuesta.
- Capacidad de desactivar la busqueda mediante `bad_words_ids` sobre el token de apertura de consulta.
- Generacion determinista disponible con `do_sample=False` (decodificacion greedy).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Atencion al cliente automatizada con base de conocimiento: el modelo puede emitir una consulta, el sistema ejecuta BM25 o una API de busqueda sobre la documentacion interna, inserta el pasaje y el modelo responde con la informacion recuperada, todo dentro de la ventana de 4.095 tokens.
- Asistentes de documentacion tecnica: integrado en un pipeline RAG, el modelo decide cuando necesita consultar el indice y redacta la respuesta citando el pasaje insertado, reduciendo la necesidad de un orquestador externo que fuerce la recuperacion.
- Generacion de codigo asistida con busqueda de API: el modelo puede consultar fragmentos de documentacion de librerias antes de generar codigo, aprovechando la capacidad de tool calling adquirida en el SFT.
- Prototipado de agentes de investigacion: al escribir consultas de forma autonoma, sirve como nucleo de un agente que alterna busqueda y sintesis en varios turnos, con la ventaja de su tamano reducido para iterar rapidamente.
- Despliegue en entornos con recursos limitados: con 3,3B parametros y pesos en bfloat16 (repo de 11,1 GB), cabe en GPUs de consumo de gama alta y permite experimentar con RAG nativo sin infraestructura de gran escala.
- Investigacion sobre busqueda nativa: al estar entrenado desde cero con bloques de busqueda, es una base para estudiar como los modelos pequenos aprenden a decidir cuando buscar y como leen los pasajes recuperados.
- Sistemas de preguntas y respuestas sobre corpus cerrados: con un recuperador BM25 sobre un corpus propio, el modelo puede responder preguntas factuales insertando pasajes relevantes en el flujo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 11 GB solo para pesos (5.539,7M parametros almacenados), mas overhead de activaciones y cache KV; en la practica, se recomienda al menos 16 GB.
- En cuantizacion de 8 bits, la huella de pesos se reduce a unos 5,5-6 GB; en 4 bits, a unos 3 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bfloat16 sin problemas; GPUs de 16 GB pueden funcionar con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 12-16 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repo incluye `modeling_nanochat.py`); no se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI, por lo que la integracion con estos motores requeriria trabajo adicional.
- Latencia y throughput: no disponibles; el ejemplo de la model card se ejecuto en CPU con bfloat16, torch 2.8.0 y transformers 4.56.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Busqueda nativa | Disponibilidad |
|---|---|---|---|---|---|
| QueryLM 3.3B SFT search (este) | 3,3B reportados (5,5B almacenados) | 4.095 | Apache 2.0 | Si (tokens dedicados) | Hugging Face |
| SmolLM2 1.7B | 1,7B | 8.192 | Apache 2.0 | No | Hugging Face |
| Qwen2.5 3B | 3,1B | 32.768 | Apache 2.0 | No | Hugging Face |
| Llama 3.2 3B | 3,2B | 131.072 | Llama 3.2 Community | No | Hugging Face |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de resultados de benchmarks de QueryLM que permitan comparar rendimiento numerico. La principal diferencia de QueryLM es la busqueda nativa mediante tokens especiales y su entrenamiento desde cero sobre DCLM-Edu con bloques de busqueda, frente a los modelos de la competencia, que requieren orquestacion externa para RAG. En cambio, su ventana de contexto (4.095 tokens) es notablemente inferior a la de los alternativas citadas.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacitacion multilingue.
- Ventana de contexto de 4.095 tokens, muy limitada para conversaciones largas o documentos extensos.
- Riesgo de alucinacion: aunque puede insertar pasajes recuperados, no se han publicado evaluaciones de fidelidad factual; la model card advierte que el ejemplo de salida muestra la mecanica, no la precision del modelo.
- El modelo no genera pasajes: depende de que el llamador ejecute la recuperacion e inserte el bloque `<WEB_RESPONSE>`; una recuperacion deficiente degrada la respuesta.
- Requiere `trust_remote_code=True` para cargar `modeling_nanochat.py`; conviene fijar `revision=` a un commit auditado por motivos de seguridad.
- No hay plantilla de chat: `apply_chat_template` no aplica; el formato es texto plano con prefijos `System:`, `User:` y `Assistant:`.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al entrenarse sobre DCLM-Edu y SmolTalk, puede heredar sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni evaluaciones de robustez en produccion.
- Sin soporte documentado en motores de inferencia optimizados (vLLM, llama.cpp, Ollama, TGI), lo que limita el rendimiento en produccion.
- El modelo base y este ajuste tienen pocas descargas (133) y ningun like, lo que sugiere una validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Kausp11/querylm-dclm-3.3b-sft-search
- Modelo base: https://huggingface.co/Kausp11/querylm-dclm-3.3b
- Dataset de preentrenamiento DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Corpus web Sphere: https://github.com/facebookresearch/Sphere
- Paper referenciado (arxiv:2611.26809): https://arxiv.org/abs/2611.26809
