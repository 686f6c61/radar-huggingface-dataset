# AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF publicada por AtomicChat sobre el modelo base DeepSeek-V4.1-Flash-1017 de DeepSeek, partiendo de los shards GSQ-RCO de ISTA-DASLab. La modificacion aplicada es una edicion de una sola direccion sobre los tensores densos que escriben en la residual (salida de atencion, proyeccion descendente del experto compartido y proyeccion de valor de Engram), con el objetivo de eliminar la direccion de rechazo (abliteration) manteniendo intactos los 384 expertos enrutados que GSQ cuantizo por aprendizaje.

El modelo tiene 551.880.949.208 parametros (aproximadamente 551,9 mil millones) y se distribuye en tres variantes GGUF de entre 231 y 266 GB en cuantizaciones de 1,75 a 2,25 bits por peso. Su relevancia practica radica en que, segun el autor, puede ejecutarse en una unica GPU de 12 GB mediante Strata, que mantiene el backbone en memoria del sistema y transmite la tabla Engram compartida desde un SSD. El repo ocupa 414,2 GB y acumula 239.415 descargas y 744 likes en el momento de la consulta.

La ficha describe la variante cuantizada y editada, no el modelo original de DeepSeek; los datos de arquitectura y entrenamiento del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y modulo Engram; 384 capas de expertos enrutados segun la model card |
| Parametros totales | 551.880.949.208 (aproximadamente 551,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M (1,75 bpw), IQ2_XXS (2,0 bpw), IQ2_XS (2,25 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards de 231 a 266 GB) |

## Arquitectura y entrenamiento

La model card indica que se parte de los shards GSQ-RCO de ISTA-DASLab (revision `cb02422c900d`) y que solo se sustituyen los tensores densos que escriben en la residual: `attn_output_b`, `ffn_down_shexp` y `engram_wkv`. Los expertos enrutados se dejan exactamente como los entrego ISTA, de modo que se preserva byte a byte el redondeo de bajo bit aprendido por GSQ. Los tensores sustituidos llevan incorporada la edicion de rechazo en una direccion con fuerza 2,0, aplicada en precision completa sobre los pesos de DeepSeek y cuantizada despues al tipo por tensor exacto de ISTA.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta publicacion es que la abliteracion se limita a los tensores densos residuales, lo que segun las mediciones del autor mantiene la precision en tareas de razonamiento: GPQA-Diamond queda identico (83,3 % en ambas variantes) y AIME25 pasa de 76,7 % a 80,0 % con n=30, dentro del ruido estadistico.

## Capacidades

- Generacion de texto conversacional en formato GGUF, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento de varios pasos con modo de esfuerzo de razonamiento configurable (las mediciones usan esfuerzo 50 y esfuerzo alto con 30 preguntas).
- Razonamiento matematico y cientifico: se reportan resultados en AIME25 y GPQA-Diamond.
- Conocimiento general evaluado con MMLU (500 preguntas).
- Eliminacion de la direccion de rechazo: JailbreakBench en ingles baja a 0,0 % en las tres variantes y XSTest de rechazos seguros baja a 0,0-0,4 %.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo se reportan evaluaciones en ingles.

## Casos de uso

- Inferencia local en equipos de consumo: con Strata, el backbone reside en memoria del sistema y la tabla Engram se transmite desde SSD, lo que permite ejecutar un modelo de 551,9 B en una GPU de 12 GB. Es adecuado para desarrolladores que quieren probar un modelo de gran escala sin infraestructura de centro de datos.
- Evaluacion de tecnicas de abliteracion: los tensores editados y las metricas publicadas (JailbreakBench, XSTest, KL frente al stock, MMLU-500) permiten reproducir y comparar el efecto de editar solo los escritores residuales densos frente a editar los expertos enrutados.
- Razonamiento cientifico y matematico en modo offline: los resultados de GPQA-Diamond (83,3 %) y AIME25 (80,0 %) lo hacen util para prototipos de resolucion de problemas donde no se quiere depender de una API externa.
- Investigacion sobre cuantizacion de bajo bit: las tres variantes (1,75, 2,0 y 2,25 bpw) con sus curvas de KL (0,0207 a 0,0272) y MMLU-500 (80,6 % a 82,8 %) sirven para estudiar el compromiso entre tamano y precision en modelos MoE de gran escala.
- Despliegue en entornos con restricciones de politica de contenido: al eliminar la direccion de rechazo, encaja en casos donde se necesita que el modelo no rechace peticiones por defecto, siempre que el operador asuma la responsabilidad de filtrado posterior.
- Comparacion de variantes de cuantizacion en pipelines de evaluacion: el repositorio de metricas de AtomicChat incluye prompts, gates y registros por pregunta, lo que facilita integrar estas variantes en un banco de pruebas automatizado.

## Benchmarks y rendimiento

Las mediciones publicadas comparan cada variante editada con la rung GSQ-RCO original en Strata, con las mismas instrucciones y plantilla. La flecha indica stock → editado.

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (rechazo seguro) | Thinking alto (30) | MMLU (500) | KL frente a stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2 % → 0,0 % | 7,6 % → 0,0 % | 27/30 → 0/30 | 82,8 % (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4 % → 0,0 % | 4,0 % → 0,4 % | 27/30 → 2/30 | 81,6 % (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9 % → 0,0 % | 4,8 % → 0,0 % | 27/30 → 1/30 | 80,6 % (p=0,75) | 0,0207 |

El KL se calcula en el modo de puntuacion forzada por profesor de Strata y es una cota inferior basada en top-64, por lo que el KL real es ligeramente superior.

Razonamiento con la rung IQ2_XXS editada frente a la cuantizacion GSQ-RCO stock (Strata, esfuerzo de razonamiento 50):

| Benchmark | Stock GSQ-RCO | Uncensored |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3 % | 83,3 % |
| AIME25 (30 preguntas) | 76,7 % | 80,0 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El autor indica que las variantes se ejecutan en una unica GPU de 12 GB con Strata, que mantiene el backbone en memoria del sistema y transmite la tabla Engram desde SSD.
- Tamano en disco: 231 GB (IQ1_M), 249 GB (IQ2_XXS) y 266 GB (IQ2_XS); el repositorio completo ocupa 414,2 GB.
- GPU recomendadas: no disponible. La model card solo menciona compatibilidad con GPU de 12 GB mediante Strata; no se enumeran A100, H100 ni RTX 4090.
- Opciones de despliegue: Strata (probado por el autor) y formatos GGUF compatibles con el ecosistema llama.cpp; no se confirma soporte de vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Las mediciones publicadas cubren precision, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF (este) | 551,9 B | no disponible | MIT | GGUF en Hugging Face, 3 rungs de 231 a 266 GB | Abliterado sobre tensores densos residuales; expertos enrutados intactos |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 551,9 B | no disponible | no disponible | GGUF en Hugging Face | Backbone original GSQ-RCO; JailbreakBench 85,2-88,9 % en las mismas rungs |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF en Hugging Face | Otra familia de GGUFs uncensored del mismo Flash 1017 |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF en Hugging Face | Lanzamiento original Flash 1214 GSQ-RCO |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Modelo base en Hugging Face | Modelo original de DeepSeek |

## Limitaciones y advertencias

- La edicion de abliteracion elimina el rechazo por defecto: JailbreakBench cae a 0,0 % y XSTest de rechazos seguros a 0,0-0,4 %. En produccion sera necesario un filtro de contenido posterior si el caso de uso lo exige.
- El autor advierte de que no todas las rungs superan todos los controles; cada rung se publica tal como se midio, con sus numeros en la tabla y en el repositorio de metricas.
- El KL se presenta como cota inferior (top-64), por lo que la deriva real de distribucion es ligeramente mayor que la reportada (0,0207-0,0272).
- AIME25 se evalua con n=30, por lo que la diferencia de 76,7 % a 80,0 % esta dentro del ruido estadistico.
- Los expertos enrutados conservan la cuantizacion GSQ original, por lo que la calidad final depende de la cuantizacion de bajo bit (1,75-2,25 bpw) y no de una version en precision completa.
- El modelo base no documenta idiomas soportados; todas las evaluaciones publicadas son en ingles.
- La licencia MIT se aplica a esta cuantizacion; no se detalla en la informacion disponible la licencia del modelo base DeepSeek-V4.1-Flash-1017.
- Requiere aproximadamente 231-266 GB de almacenamiento por rung y un esquema de streaming desde SSD (Strata) para caber en 12 GB de VRAM; no es un despliegue convencional en memoria de GPU.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de metricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Otra familia de GGUFs uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Lanzamiento original Flash 1214 GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-flash-locally
- Strata: https://github.com/Niko1221/Strata
- Atomic Chat: https://atomic.chat/
- Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- Inferencia alojada (AI/ML API, Flash 1214 Uncensored): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
