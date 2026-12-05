# Kausp11/querylm-dclm-3.3b

## Resumen

QueryLM 3.3B (DCLM-Edu) es un modelo de lenguaje base de 3.322,3 millones de parametros reportados (5.539,7 millones almacenados, incluyendo embeddings de valor) entrenado desde cero por el autor Kausp11 sobre el corpus web DCLM-Edu. Su particularidad es que durante el preentrenamiento se insertaron bloques de busqueda en el texto: en los puntos donde una consulta externa ayudaria a predecir lo siguiente, el texto de entrenamiento contiene una consulta de busqueda seguida de un pasaje recuperado. El modelo aprendio a escribir las consultas y a utilizar los pasajes, aunque los pasajes nunca fueron objetivo de prediccion.

Se trata de un modelo base (solo preentrenamiento, sin formato de chat). La version ajustada para conversacion es `Kausp11/querylm-dclm-3.3b-sft-search`. La arquitectura es un decoder estilo nanochat de 32 capas, anchura 2.816, 22 cabezas, feed-forward de 11.264 y dimension de cabeza 128, con una longitud de contexto de 4.095 tokens.

La relevancia de este modelo radica en que integra la busqueda como parte del proceso generativo desde el preentrenamiento, en lugar de anadirla a posteriori mediante RAG o tool calling. El llamador controla el recuperador: el modelo emite la consulta y el sistema externo inserta el pasaje, lo que permite usar cualquier indice (BM25, API de busqueda web, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo nanochat (32 capas, anchura 2.816, 22 cabezas, feed-forward 11.264, head dim 128) |
| Parametros totales | 3.322,3 M reportados (5.539,7 M almacenados, incluyendo embeddings de valor) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 shards, repo de 11,1 GB) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de estilo nanochat, con 32 capas, anchura de 2.816, 22 cabezas de atencion de dimension 128 y capa feed-forward de 11.264. El tokenizador es el de SmolLM2 ampliado con cuatro tokens especiales para los bloques de busqueda (`<WEB_QUERY>`, `</WEB_QUERY>`, `<WEB_RESPONSE>`, `</WEB_RESPONSE>`), alcanzando un vocabulario de 49.156 tokens. Se inicializo desde cero y se entreno con Muon para los pesos matriciales (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con un batch de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualizacion), 40 pasos de warmup, fase constante y decaimiento lineal hasta el 5% del pico. El presupuesto total fue de 95.172 actualizaciones, 99.800 millones de tokens procesados (de los cuales 64.000 millones son tokens de documento) y 2,35e21 FLOPs en bf16.

Los datos de preentrenamiento son DCLM-Edu, anotados con bloques de busqueda por un modelo anotador (Gemma 4 E4B-it con un adaptador LoRA). El anotador marca posiciones donde una busqueda ayudaria (probabilidad de insercion de al menos 0,05, separadas al menos 40 caracteres) y escribe una consulta de como maximo 24 tokens. Los pasajes provienen de recuperacion BM25 sobre el corpus web publico Sphere y se acortan mediante limpieza extractiva. Una insercion solo se conserva si el pasaje solapa con el texto posterior del documento (ROUGE-1 F1 de al menos 0,1 contra los siguientes 260 caracteres). La funcion de perdida cubre el texto, la consulta y las etiquetas de consulta; las etiquetas de respuesta y el pasaje no aportan perdida, de modo que el modelo no genera pasajes.

## Capacidades

- Generacion de texto autoregresiva como cualquier modelo causal de lenguaje.
- Escritura de consultas de busqueda: el modelo emite una consulta entre las etiquetas de consulta cuando se le abre un bloque de busqueda.
- Uso de pasajes recuperados: integra el contenido del pasaje insertado por el llamador para continuar la generacion.
- Formato few-shot: el modelo base continua texto y aprende el formato de pregunta-respuesta a partir de ejemplos en el prompt.
- Control del recuperador por parte del llamador: cualquier indice o API de busqueda puede usarse, ya que el modelo solo produce la consulta y consume el pasaje.
- Capacidad de desactivar la busqueda: mediante `bad_words_ids` sobre el token de apertura de consulta, el modelo genera sin buscar.
- Multilingue: no disponible (solo ingles declarado).

## Casos de uso

- Generacion aumentada por recuperacion controlada: el modelo escribe la consulta, el sistema ejecuta la busqueda en un indice BM25 o API web y el modelo continua con el pasaje insertado, permitiendo respuestas fundamentadas en fuentes externas sin reentrenamiento.
- Respuesta a preguntas factuales: con ejemplos few-shot de formato pregunta-respuesta y un recuperador conectado, el modelo puede responder consultas sobre hechos que requieren informacion externa (por ejemplo, capitales, simbolos quimicos, fechas).
- Investigacion sobre busqueda integrada en preentrenamiento: sirve como referencia para estudiar como un modelo aprende a formular consultas y a utilizar pasajes cuando la busqueda forma parte del objetivo de entrenamiento.
- Prototipado de pipelines RAG: al separar explicitamente la generacion de consulta y la recuperacion, facilita la experimentacion con distintos recuperadores sin tocar los pesos del modelo.
- Evaluacion de estrategias de recuperacion: al poder intercambiar el recuperador (BM25, busqueda web, indice vectorial), permite medir el impacto del recuperador en la calidad de la respuesta final.
- Base para ajuste fino: al ser un modelo base con licencia Apache 2.0, puede servir de punto de partida para ajustes supervisados orientados a tareas de busqueda o dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 11 GB solo para pesos (5.539,7 M parametros), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB.
- En cuantizacion de 8 bits: alrededor de 5,5-6 GB de pesos; en 4 bits: alrededor de 3 GB, aunque no se han publicado conversiones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16 en consumer; GPUs de 16 GB (RTX 4080, 4070 Ti Super) viables con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090/3090 en bf16 y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repo incluye `modeling_nanochat.py`); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Busqueda integrada |
|---|---|---|---|---|---|
| QueryLM 3.3B (DCLM-Edu) | 3.322,3 M reportados (5.539,7 M almacenados) | 4.095 | en | Apache 2.0 | Si (preentrenamiento) |
| SmolLM2 (referencia de tokenizador) | no disponible | no disponible | no disponible | no disponible | No |
| Modelos base de ~3B de la misma categoria | no disponible | no disponible | no disponible | no disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Modelo base sin formato de chat: no sigue instrucciones de forma nativa; requiere few-shot o ajuste fino para tareas conversacionales.
- Solo ingles declarado; no hay evidencia de capacidades multilingues.
- Contexto limitado a 4.095 tokens, inferior al de modelos contemporaneos de tamano similar.
- El modelo no genera pasajes: el llamador debe proporcionar el recuperador y los pasajes; la calidad de la respuesta depende del recuperador externo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la busqueda integrada no elimina este riesgo si el pasaje recuperado es irrelevante o incorrecto.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo del repositorio; se recomienda fijar `revision=` a un commit auditado.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El baseline estandar equiparable en computo existe pero no esta publicado, lo que dificulta aislar el efecto de la busqueda integrada.
- Licencia Apache 2.0 permite uso comercial, pero no se han documentado sesgos ni evaluaciones de seguridad.
- La arquitectura nanochat personalizada puede no ser compatible con herramientas estandar de inferencia (vLLM, TGI); verificar antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/querylm-dclm-3.3b
- Version ajustada para chat: https://huggingface.co/Kausp11/querylm-dclm-3.3b-sft-search
- Dataset DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Corpus Sphere: https://github.com/facebookresearch/Sphere
- Paper referenciado (arxiv:2611.26809): https://arxiv.org/abs/2611.26809
