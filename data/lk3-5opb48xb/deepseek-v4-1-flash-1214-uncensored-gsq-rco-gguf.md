# lk3-5opb48xb/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario lk3-5opb48xb y atribuida en la model card a AtomicChat como entidad cuantizadora. El modelo base es un Mixture of Experts (MoE) multimodal de DeepSeek con aproximadamente 748.500 millones de parámetros totales en los metadatos del Hub, orientado a tareas de conversación, razonamiento y entrada imagen-texto (pipeline `image-text-to-text`).

La ficha resulta relevante porque documenta una variante "uncensored" (sin las capas de rechazo del modelo original) distribuida en cuantizaciones de muy baja precisión (IQ1_M, IQ2_XXS y Q2_K-Fast) mediante el esquema propietario GSQ-RCO con precisión mixta e imatrix, pensado para reducir el peso de un modelo de ~748B a entre 231 y 304 GB en disco. Incluye además un proyector visual BF16 opcional y un módulo de decodificación especulativa DSpark.

La licencia declarada es MIT y el repositorio ocupa 222,9 GB. No se dispone de información sobre idiomas soportados, longitud de contexto oficial ni benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, transformer; detalles internos no disponibles |
| Parametros totales | 748.494.643.824 (~748,5B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, Q2_K-Fast (esquema GSQ-RCO con precision mixta e imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por cuantizacion), proyector visual BF16 GGUF (972 MB), modulo DSpark GGUF |
| Tamano del repositorio | 222,9 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria | gguf / llama.cpp |
| Cuantizado por | AtomicChat |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de DeepSeek (etiqueta `moe` y prefijo `deepseek_v41`), con 748.494.643.824 parametros totales segun los metadatos del Hub. No se proporcionan en la informacion disponible detalles sobre el numero de expertos, los parametros activos por token, la longitud de contexto nativa, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica de esta publicacion es la cuantizacion. Se emplea el esquema GSQ-RCO (precision mixta con imatrix) para comprimir el modelo original a tres niveles: IQ1_M (231,47 GB, 81,957% de acuerdo top-1 y KL media de 0,308283), IQ2_XXS (248,99 GB, 85,202% de acuerdo top-1 y KL media de 0,213498) y Q2_K-Fast (303,70 GB, 89,611% de acuerdo top-1 y KL media de 0,101363). Las mediciones se realizaron frente al modelo de referencia Flash 1214 sobre 12 ventanas de 4.096 tokens de texto multilingue. Se distribuyen tambien un proyector visual BF16 (972 MB) para entrada de imagen y un modulo DSpark para decodificacion especulativa. La variante "uncensored" implica la eliminacion o relajacion de las capas de rechazo del modelo original, aunque no se documenta el procedimiento exacto.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`, `atomic-chat`).
- Razonamiento y respuesta a instrucciones, con soporte de plantilla Jinja (`--jinja` en llama-server).
- Entrada multimodal imagen-texto mediante el proyector visual BF16 opcional (`--mmproj`).
- Ejecucion local con llama.cpp y llama-server, con soporte de `-ngl`, `-fa` (flash attention) y `-np` (paralelismo de prompts).
- Decodificacion especulativa mediante el modulo DSpark opcional.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones sensibles (segun la denominacion del autor; no se documenta el alcance).
- Capacidades multilingues: el benchmark de cuantizacion menciona texto multilingue, pero no se enumeran los idiomas soportados.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo MoE de gran escala en infraestructura propia: con IQ2_XXS (248,99 GB) se puede servir el modelo en un nodo con ocho GPU de 80 GB (configuracion A100 probada por AtomicChat) usando llama-server, lo que permite mantener los datos en el entorno sin depender de una API externa.
- Analisis de documentos e imagenes en local: el proyector visual BF16 (972 MB) habilita el pipeline `image-text-to-text`, util para extraer informacion de capturas, diagramas o documentos escaneados en entornos con requisitos de privacidad.
- Experimentacion con modelos sin filtros de rechazo: la variante "uncensored" es adecuada para investigacion sobre seguridad, evaluacion de sesgos o generacion creativa sin restricciones, siempre que se asuma el riesgo asociado.
- Generacion de codigo y asistencia tecnica conversacional: el pipeline conversacional y la plantilla Jinja permiten integrarlo en un servidor HTTP local (llama-server en el puerto 8956) como backend compatible con clientes de chat.
- Evaluacion comparativa de cuantizaciones: las metricas de acuerdo top-1 y KL media frente al modelo de referencia permiten elegir el equilibrio entre calidad y espacio en disco (IQ1_M frente a Q2_K-Fast) para cada despliegue.
- Aceleracion de inferencia con decodificacion especulativa: el modulo DSpark permite reducir la latencia en generacion autoregresiva cuando el hardware lo soporta.
- Despliegue en entornos aislados (air-gapped): al distribuirse en GGUF con sumas de verificacion SHA-256, es posible verificar la integridad de los pesos antes de cargarlos en infraestructura sin acceso a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son las metricas de fidelidad de cuantizacion frente al modelo de referencia:

| Cuantizacion | Tamano (7 shards) | Acuerdo top-1 | KL media |
|---|---:|---:|---:|
| IQ1_M | 231,47 GB | 81,957% | 0,308283 |
| IQ2_XXS | 248,99 GB | 85,202% | 0,213498 |
| Q2_K-Fast | 303,70 GB | 89,611% | 0,101363 |

Mediciones sobre 12 ventanas de 4.096 tokens de texto multilingue, comparando cada build con el modelo de referencia Flash 1214.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano de los shards, IQ1_M requiere al menos ~231 GB de memoria total (VRAM o VRAM + RAM), IQ2_XXS ~249 GB y Q2_K-Fast ~304 GB, mas el proyector visual (972 MB) si se usa imagen.
- GPU recomendadas: AtomicChat probo el build original en ocho GPU A100 de 80 GB (640 GB de VRAM agregada). No se documentan otras configuraciones.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 de 24 GB, etc.) salvo con offload masivo a RAM del sistema y penalizacion severa de velocidad; no se proporcionan datos de rendimiento en ese escenario.
- Opciones de despliegue: llama.cpp / llama-server (probado), Atomic Chat (cliente recomendado por el autor), y por extension cualquier runtime compatible con GGUF (Ollama, etc., no verificado en la informacion).
- Parametros de ejecucion del ejemplo: `-ngl 99 -fa on -c 8192 -np 1 --jinja --host 127.0.0.1 --port 8956`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | ~748,5B totales (MoE) | no disponible | MIT | GGUF, 3 cuantizaciones | Variante uncensored, cuantizada por AtomicChat |
| DeepSeek-V4.1-Flash-1214 (modelo base) | ~748,5B totales (MoE) | no disponible | no disponible en la informacion | Checkpoint original en Hugging Face | Referencia de calidad; pesos completos |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | ~748,5B totales (MoE) | no disponible | no disponible en la informacion | GGUF | Version no uncensored del mismo esquema GSQ-RCO |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible en la informacion | GGUF | Variante uncensored de la version 1017 |

No se dispone de datos de benchmarks para comparar el rendimiento real frente a estas alternativas; la comparativa se limita a disponibilidad, licencia y formato.

## Limitaciones y advertencias

- La cuantizacion IQ1_M pierde aproximadamente un 18% de acuerdo top-1 frente al modelo de referencia (81,957%), con KL media de 0,308283; puede degradar tareas de razonamiento y precision.
- La variante "uncensored" elimina o relaja las capas de rechazo del modelo original: puede generar contenido sensible, sesgado o inapropiado, y no es adecuada para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; los modelos MoE de gran escala suelen alucinar en dominios poco representados en los datos de entrenamiento.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto nativa, lo que dificulta planificar despliegues multilingues o de contexto largo.
- Las pruebas de entrada de imagen se realizaron sobre el build AD-MXFP4, no sobre las cuantizaciones GSQ-RCO (que solo se probaron con texto); el soporte multimodal en IQ1_M/IQ2_XXS/Q2_K-Fast no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (lk3-5opb48xb) no coincide con AtomicChat, que figura como cuantizador en la model card; conviene verificar la procedencia de los pesos y las sumas SHA-256 antes de usarlos en produccion.
- La licencia MIT se declara en la model card y en el repositorio, pero no se especifica la licencia del modelo base DeepSeek-V4.1-Flash-1214 en la informacion proporcionada; verificar compatibilidad para uso comercial.
- Requiere infraestructura de gran escala (cientos de GB de memoria); no es viable en estaciones de trabajo convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lk3-5opb48xb/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint del modelo base (revision): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Repositorio de referencia de AtomicChat (mismo esquema GSQ-RCO): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Variante uncensored 1017: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Layouts RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Guia de ejecucion local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Perfil en X de Atomic Chat: https://x.com/atomic_chat_hq
- API de AIMLAPI: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- llama.cpp (revision usada en las pruebas): https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
- Proyector visual BF16: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/resolve/main/mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf
- Modulo DSpark (decodificacion especulativa): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/resolve/main/DeepSeek-V4.1-Flash-1214-DSpark.gguf
- Sumas SHA-256: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Metricas de cuantizacion: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/ba936ab8c9ed1702ff31a9425c25d002c1fb5de1/metrics.json
- Licencia MIT: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/LICENSE
