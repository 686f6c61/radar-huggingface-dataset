# HaloWang/rwkv-weights

## Resumen

Repositorio de pesos del modelo RWKV7-G1n, una familia de modelos de lenguaje de la arquitectura RWKV (Receptance Weighted Key Value), una alternativa a los transformers tradicionales que combina paralelizacion durante el entrenamiento con inferencia de estado recurrente en tiempo lineal. El repositorio lo mantiene HaloWang y distribuye checkpoints de la release de chat de diciembre de 2026 en cuatro tamanos: 1.5B, 2.9B, 7.2B y 13.3B, con un total de 68 ficheros.

La relevancia de esta distribucion radica en su orientacion a inferencia en el borde (edge inference): los pesos se publican en multiples formatos y backends (GGUF para llama.cpp, QNN de Qualcomm, NP7 y NP9 de MediaTek, Core ML, MLX, Palm y WebRWKV), lo que permite ejecutar los modelos en dispositivos moviles, SoCs y navegadores sin depender de GPU de centro de datos. El repositorio incluye manifiestos con ruta, tamano en bytes, SHA-256 y disponibilidad por aplicacion para cada fichero.

Los metadatos del Hub indican 1.527.799.808 parametros en pesos completos para el checkpoint de referencia y un tamano de repositorio de 1211.5 GB, coherente con el alojamiento de decenas de variantes cuantizadas y formatos de los cuatro tamanos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV (RWKV7 / G1n), red neuronal recurrente con formulacion lineal de atencion |
| Parametros totales | 1.5B, 2.9B, 7.2B y 13.3B segun checkpoint; 1.527.799.808 en los metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en detalle; se distribuyen variantes GGUF y formatos nativos por backend (QNN, Core ML, MLX, NP7/NP9) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, QNN, Core ML, MLX, Palm, WebRWKV y formatos nativos RWKV |

## Arquitectura y entrenamiento

RWKV es una arquitectura recurrente disenada para sustituir la atencion cuadratica de los transformers por una formulacion de estado que escala linealmente con la longitud de la secuencia. En entrenamiento se puede paralelizar como un transformer, y en inferencia mantiene un estado recurrente de tamano constante, lo que reduce el coste de memoria por token y hace viable la ejecucion en dispositivos con recursos limitados. La generacion G1n corresponde a la version 7 de la familia, segun las etiquetas del repositorio.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se detallan innovaciones especificas de la release G1n mas alla de la propia arquitectura RWKV7 y del soporte multi-backend para inferencia en el borde.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` y release de chat G1n).
- Inferencia en el borde en dispositivos moviles y SoCs mediante QNN (Qualcomm), NP7/NP9 (MediaTek), Core ML (Apple) y MLX.
- Ejecucion en navegador mediante WebRWKV.
- Ejecucion con llama.cpp a traves de los ficheros GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Manifiestos de vision mencionados en el indice de release, aunque sin detalle de capacidades.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en movil: los checkpoints de 1.5B y 2.9B en formato QNN, Core ML o MLX permiten integrar un chatbot local en aplicaciones iOS y Android sin conexion a servidor, aprovechando el coste lineal de la arquitectura RWKV en secuencias largas.
- Inferencia en navegador: la variante WebRWKV posibilita ejecutar el modelo en el cliente web para tareas de resumen o clasificacion de texto sin enviar datos a un backend.
- Procesamiento en SoCs de Qualcomm y MediaTek: los 39 ficheros QNN y las variantes NP7/NP9 estan pensados para aceleracion en NPU de dispositivos moviles, utiles en aplicaciones de accesibilidad o dictado offline.
- Despliegue en servidor con llama.cpp: los GGUF permiten servir el modelo de 7.2B o 13.3B en infraestructura propia con CPU o GPU consumer, usando el ecosistema llama.cpp.
- Prototipado de investigacion en arquitecturas recurrentes: el repositorio ofrece pesos de cuatro tamanos para comparar escalado y comportamiento de RWKV7 frente a transformers en tareas de lenguaje.
- Aplicaciones de bajo consumo en dispositivos empotrados: el estado recurrente de tamano constante reduce la memoria necesaria frente a la cache KV de un transformer, lo que facilita despliegues con presupuesto de RAM ajustado.
- Evaluacion comparativa de backends: los manifiestos con SHA-256 y disponibilidad por aplicacion permiten reproducir y auditar despliegues en distintos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia orientativa, un modelo de 1.5B en cuantizacion de 4 bits ocupa del orden de 1 GB de pesos, y uno de 13.3B del orden de 7-8 GB, pero el repositorio no publica cifras oficiales.
- GPU recomendadas: no disponible. El repositorio esta orientado a aceleradores de movil (Qualcomm QNN, MediaTek NP7/NP9) y Apple (Core ML, MLX), ademas de llama.cpp.
- Compatibilidad con GPU consumer: no confirmada en la informacion proporcionada; los GGUF de llama.cpp permiten ejecucion en CPU y GPU consumer en funcion del tamano.
- Opciones de despliegue: llama.cpp (GGUF), Qualcomm QNN, MediaTek NP7 y NP9, Core ML, MLX, Palm y WebRWKV.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RWKV7-G1n (este repo) | 1.5B / 2.9B / 7.2B / 13.3B | no disponible | Apache 2.0 | Hugging Face y ModelScope, multiples backends |
| Modelos transformer de 1.5B-13B (p. ej. familias Llama o Qwen) | rango similar | no disponible | variable | amplia, pero sin soporte nativo QNN/NP7/NP9 |
| Alternativas recurrentes tipo Mamba | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad de backends.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible.
- La longitud de contexto no esta especificada; no debe asumirse una ventana concreta sin consultar la documentacion de RWKV7.
- El repositorio pesa 1211.5 GB y contiene 68 ficheros de la release G1n mas checkpoints de 0.4B; la descarga completa no es practica y conviene seleccionar solo el checkpoint y backend necesarios.
- La disponibilidad de cada variante depende del modelo, backend y dispositivo segun la aplicacion RWKV Chat; no todos los ficheros estan disponibles en todas las plataformas.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos, pero los pesos derivados de terceros o las herramientas de cada backend pueden tener condiciones adicionales.
- Los metadatos del Hub indican 1.527.799.808 parametros para el checkpoint de referencia, lo que no coincide con las cifras redondeadas de la model card; conviene verificar el fichero concreto antes de planificar recursos.
- El pipeline no esta definido en el Hub, por lo que la integracion requiere usar la libreria `rwkv` o los runtimes de cada backend.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HaloWang/rwkv-weights
- Manifiesto de la release G1n en Hugging Face: https://huggingface.co/HaloWang/rwkv-weights/resolve/main/manifests/rwkv7/chat/rwkv7-g1n-20261212-release-95120d100c4a.json
- Manifiesto de la release G1n en ModelScope: https://modelscope.cn/models/HaloWang1991/rwkv-weights/resolve/master/manifests/rwkv7/chat/rwkv7-g1n-20261212-release-95120d100c4a.json
