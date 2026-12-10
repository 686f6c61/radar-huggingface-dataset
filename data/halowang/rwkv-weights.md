# HaloWang/rwkv-weights

## Resumen

RWKV Weights es un repositorio de distribucion de pesos del modelo RWKV7-G1m, una familia de modelos de lenguaje basados en la arquitectura RWKV (Receptance Weighted Key Value), que combina caracteristicas de los transformers con las de las redes neuronales recurrentes. El repositorio lo mantiene el usuario HaloWang y actua como espejo y punto de distribucion de checkpoints oficiales, con un manifiesto que detalla rutas, tamanos en bytes, hashes SHA-256 y disponibilidad en la aplicacion RWKV Chat. La release de chat actual, fechada el 30 de noviembre de 2026, cubre variantes de 1.5B, 2.9B, 7.2B y 13.3B parametros, con 81 archivos publicados y 71 descargas distintas listadas en la app.

El interes del repositorio reside en su enfoque hacia la inferencia en el borde (edge inference): distribuye pesos en multiples backends y formatos, incluyendo llama.cpp GGUF, Qualcomm QNN, MediaTek NP7 y NP9, Core ML, MLX, Palm y WebRWKV. Esta diversidad de formatos permite ejecutar el modelo en telefonos moviles, NPUs de Qualcomm y MediaTek, Apple Silicon y navegador, algo poco habitual en modelos de este tamano.

El checkpoint concreto con pesos safetensors en el repositorio declara 1.527.799.808 parametros (aproximadamente 1,5B), lo que corresponde a la variante mas pequena de la familia G1m. La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (Receptance Weighted Key Value, hibrida recurrente) |
| Parametros totales | 1.527.799.808 (variante 1.5B); familia disponible en 1.5B, 2.9B, 7.2B y 13.3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (llama.cpp), QNN, Core ML, MLX, NP7/NP9, entre otros formatos por backend |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y formatos especificos por backend (QNN, Core ML, MLX, Palm, WebRWKV) |

## Arquitectura y entrenamiento

RWKV7 es la septima iteracion de la familia RWKV, una arquitectura que sustituye la atencion cuadratica de los transformers por una formulacion recurrente con pesos dependientes del tiempo, permitiendo inferencia con coste lineal en la longitud de secuencia y estado constante en memoria. Esto la hace especialmente adecuada para despliegue en dispositivos con recursos limitados y para generacion de secuencias largas sin el crecimiento de KV cache tipico de los transformers.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente describe la release de chat RWKV7-G1m y su empaquetado multi-backend, sin entrar en detalles del proceso de entrenamiento. Tampoco se documentan innovaciones especificas de decodificacion o atencion mas alla de lo implicito en la arquitectura RWKV7.

## Capacidades

- Generacion de texto conversacional: la release se etiqueta como "chat" y "conversational", orientada a dialogos multi-turno.
- Inferencia en el borde: pesos empaquetados para llama.cpp GGUF, Qualcomm QNN, MediaTek NP7/NP9, Core ML, MLX, Palm y WebRWKV.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`, lo que sugiere integracion con APIs compatibles.
- Modelos de vision: la model card menciona manifiestos de vision ademas del manifiesto de chat, aunque no detalla sus capacidades.
- Soporte de modelos pequenos: la aplicacion RWKV Chat conserva modelos compatibles de 0.4B ademas de la familia G1m.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en movil: la variante 1.5B en formato QNN o Core ML puede ejecutarse en telefonos con NPU Qualcomm o Apple Silicon, gestionando dialogos multi-turno sin conexion a la nube gracias a la inferencia local.
- Inferencia en navegador: los pesos WebRWKV permiten desplegar un chatbot directamente en el navegador sin backend, util para demos interactivas o aplicaciones con requisitos estrictos de privacidad.
- Procesamiento en dispositivos MediaTek: los formatos NP7 y NP9 habilitan ejecucion acelerada en SoCs MediaTek, adecuado para fabricantes que integren asistentes de voz o texto en dispositivos de gama media.
- Prototipado rapido con llama.cpp: el formato GGUF permite ejecutar el modelo en CPU y GPU consumer mediante llama.cpp u Ollama, facilitando pruebas de concepto sin infraestructura dedicada.
- Aplicaciones de privacidad diferencial: al ejecutarse localmente en el dispositivo, los datos del usuario no abandonan el terminal, lo que encaja en sectores como salud o finanzas con requisitos regulatorios estrictos.
- Generacion de texto embebida en aplicaciones de escritorio: la variante MLX permite integrar el modelo en apps para macOS con Apple Silicon, aprovechando la memoria unificada para inferencia eficiente.
- Despliegue en entornos con recursos limitados: el modelo de 0.4B retenido en la app permite ejecutar tareas de generacion de texto en hardware de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante 1.5B: aproximadamente 3 GB en FP16, unos 1,5 GB en cuantizacion de 8 bits y alrededor de 1 GB en 4 bits (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada; la orientacion del repositorio es hacia NPUs moviles y Apple Silicon mas que hacia GPU de datacenter.
- Cabe en GPU consumer: la variante 1.5B es viable en GPUs con 4 GB o mas de VRAM; las variantes 7.2B y 13.3B requieren hardware de gama alta o cuantizacion agresiva.
- Opciones de despliegue: llama.cpp (GGUF), Ollama, MLX (Apple Silicon), Core ML (Apple), Qualcomm QNN, MediaTek NP7/NP9, WebRWKV (navegador) y Palm.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| RWKV7-G1m (este) | 1.5B / 2.9B / 7.2B / 13.3B | no disponible | Apache 2.0 | Inferencia en el borde, multi-backend |
| Mamba | no disponible | no disponible | Apache 2.0 | Arquitectura SSM, inferencia lineal |
| Llama 3.2 1B/3B | 1B / 3B | 128K | Llama 3.2 Community License | Transformer denso, edge |
| Qwen2.5 1.5B | 1.5B | 32K | Apache 2.0 | Transformer denso, multilingue |

La comparativa se limita a caracteristicas generales; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. La principal diferencia de RWKV7 frente a los transformers densos es su coste de inferencia lineal y su empaquetado nativo para NPUs moviles, mientras que los transformers comparables suelen ofrecer mayor ecosistema de herramientas y datos de benchmarks publicos.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; como modelo generativo de 1.5B, es previsible una tasa de error superior a modelos mayores.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Idiomas soportados no especificados; la ausencia de datos multilingues sugiere un enfoque predominantemente ingles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos de los backends propietarios (QNN, Core ML) que puedan aplicarse al despliegue.
- El repositorio pesa 1008.2 GB, lo que implica una descarga considerable si se clonan todos los formatos; se recomienda descargar unicamente el backend necesario mediante el manifiesto.
- La fecha de la release (30 de noviembre de 2026) y la fecha de creacion del repositorio (9 de agosto de 2026) son posteriores a la fecha actual de referencia, lo que puede indicar un error en los metadatos o una discrepancia temporal.
- El modelo tiene solo 3 likes y 13.526 descargas, lo que sugiere una comunidad pequena y menor validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HaloWang/rwkv-weights
- Manifiesto de la release de chat (Hugging Face): https://huggingface.co/HaloWang/rwkv-weights/resolve/main/manifests/rwkv7/chat/rwkv7-g1m-20261130-release-03859fc22204.json
- Manifiesto de la release de chat (ModelScope): https://modelscope.cn/models/HaloWang1991/rwkv-weights/resolve/master/manifests/rwkv7/chat/rwkv7-g1m-20261130-release-03859fc22204.json
- Indice de releases: https://huggingface.co/HaloWang/rwkv-weights/blob/main/index.json
