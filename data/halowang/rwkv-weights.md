# HaloWang/rwkv-weights

## Resumen

RWKV Weights es un repositorio de pesos del modelo RWKV7-G1m, una familia de modelos de lenguaje basados en la arquitectura RWKV (Receptance Weighted Key Value), una alternativa a los transformers tradicionales que combina caracteristicas de atencion y de redes recurrentes. El repositorio lo mantiene el usuario HaloWang y distribuye los checkpoints de la release Chat de RWKV7-G1m publicada el 30 de noviembre de 2026, que cubre tamanos de 1.5B, 2.9B, 7.2B y 13.3B parametros ademas de modelos compatibles de 0.4B.

El interes principal del repositorio reside en su orientacion a inferencia en el borde (edge inference): incluye pesos empaquetados para multiples backends y aceleradores, como llama.cpp en formato GGUF, Qualcomm QNN, MediaTek NP7 y NP9, Core ML, MLX, Palm y WebRWKV. Esto permite ejecutar el modelo en dispositivos moviles, NPUs de smartphone y navegadores, algo poco habitual en modelos de este tamano.

El repositorio es notablemente grande (909.2 GB) porque aloja las mismas ponderaciones en multiples formatos y cuantizaciones para distintos backends. La release contiene 58 ficheros y la aplicacion RWKV Chat lista 55 descargas distintas de G1m. El modelo base declarado en safetensors tiene 1.527.799.808 parametros, correspondiente al checkpoint de 1.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV (Receptance Weighted Key Value), variante RWKV7 |
| Parametros totales | 1.527.799.808 (checkpoint 1.5B); la familia incluye 0.4B, 2.9B, 7.2B y 13.3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los GGUF de llama.cpp implican cuantizaciones habituales, pero no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp), formatos propietarios para QNN, NP7/NP9, Core ML, MLX, Palm y WebRWKV |

## Arquitectura y entrenamiento

RWKV7 es la septima iteracion de la arquitectura RWKV, un diseno hibrido que sustituye la atencion cuadratica de los transformers por un mecanismo recurrente con formulacion paralelizable durante el entrenamiento. Esto permite un coste de inferencia lineal con la longitud de secuencia y un estado recurrente de tamano constante, lo que reduce la memoria necesaria en contextos largos y facilita el despliegue en dispositivos con recursos limitados.

El repositorio no proporciona detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card unicamente describe la organizacion de la release, los backends soportados y los manifiestos con rutas, tamanos en bytes y hashes SHA-256 de cada fichero. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de lo implicito en la propia arquitectura RWKV.

## Capacidades

- Generacion de texto conversacional: el repositorio se etiqueta como "conversational" y la release se denomina Chat, orientada a dialogos multi-turno.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.
- Capacidades especiales: inferencia en el borde en NPUs moviles (Qualcomm, MediaTek), Core ML, MLX y navegador mediante WebRWKV; los manifiestos de vision se mencionan en el indice de release, lo que sugiere variantes multimodales, aunque no se detallan.

## Casos de uso

- Asistente conversacional en movil: los pesos para Qualcomm QNN y MediaTek NP7/NP9 permiten ejecutar el modelo en la NPU de un smartphone, gestionando dialogos multi-turno sin conexion a la nube.
- Aplicaciones de escritorio en macOS: los pesos Core ML y MLX habilitan inferencia local en equipos Apple Silicon, util para asistentes integrados en el sistema operativo.
- Chat en navegador: los pesos WebRWKV permiten desplegar un asistente conversacional directamente en el navegador sin backend, con la privacidad que ello implica.
- Prototipado rapido con llama.cpp: los GGUF de llama.cpp facilitan probar el modelo en CPU y GPU de consumo mediante herramientas estandar del ecosistema.
- Dispositivos empotrados y wearables: el checkpoint de 0.4B y las variantes para Palm apuntan a entornos con memoria muy restringida, como asistentes de voz o interfaces de wearables.
- Investigacion en arquitecturas no transformer: el repositorio sirve como referencia para estudiar el rendimiento de RWKV7 frente a transformers en tareas conversacionales con presupuestos de memoria fijos.
- Evaluacion de inferencia en el borde: los multiples backends permiten comparar latencia y consumo energetico de un mismo modelo en NPU, GPU y CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el checkpoint de 1.5B: aproximadamente 3 GB en FP16, alrededor de 1.5 GB en cuantizacion de 8 bits y cerca de 0.8-1 GB en 4 bits (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si para el checkpoint de 1.5B en cuantizaciones de 4-8 bits; los checkpoints de 7.2B y 13.3B requeriran cuantizacion agresiva o GPUs con mas memoria.
- Opciones de despliegue: llama.cpp (GGUF), Qualcomm QNN, MediaTek NP7/NP9, Core ML, MLX, Palm y WebRWKV.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1m (este) | 1.5B (familia hasta 13.3B) | no disponible | RWKV7 | Apache 2.0 | Hugging Face y ModelScope, multiples backends |
| Mamba-based (p. ej. Falcon-Mamba) | variable | variable | SSM | variable | Hugging Face |
| Transformers pequenos (p. ej. Llama 3.2 1B) | 1.2B | 128K | Transformer | licencia comunitaria | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinacion ni evaluaciones de seguridad.
- No se especifican los idiomas soportados, lo que impide garantizar calidad fuera del idioma o idiomas de entrenamiento.
- La longitud de contexto no esta declarada; no debe asumirse una ventana concreta.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los pesos derivados y de los backends de terceros (QNN, Core ML, MLX) antes de uso comercial.
- El repositorio pesa 909.2 GB, lo que exige planificar la descarga selectiva de ficheros mediante los manifiestos.
- El modelo tiene solo 3 likes y 8743 descargas, por lo que la validacion comunitaria es limitada.
- La fecha de creacion (2026-08-09) y la de actualizacion (2026-12-07) son posteriores a la fecha actual de referencia; conviene confirmar la vigencia de los checkpoints antes de desplegarlos.

## Enlaces

- Hugging Face: https://huggingface.co/HaloWang/rwkv-weights
- Manifiesto de la release en Hugging Face: https://huggingface.co/HaloWang/rwkv-weights/resolve/main/manifests/rwkv7/chat/rwkv7-g1m-20261130-release-d209e53eb6af.json
- Manifiesto de la release en ModelScope: https://modelscope.cn/models/HaloWang1991/rwkv-weights/resolve/master/manifests/rwkv7/chat/rwkv7-g1m-20261130-release-d209e53eb6af.json
- Indice de releases: ./index.json (relativo al repositorio)
