# kindlingai/deepseek-v4.1-flash-exlr8

## Resumen

DeepSeek-V4.1-Flash-1017 · exlr8 es una redistribución cuantizada del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario kindlingai bajo el formato propietario exlr8 v2. El repositorio no entrena ni modifica los pesos originales: los reproduce byte a byte en una nueva disposición de ficheros y añade codificaciones trellis de 4, 3 y 2 bits por peso para los expertos enrutados y compartidos, de modo que un mismo conjunto de pesos sirve para varios perfiles de memoria mediante manifiestos seleccionables.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 40 capas principales más 3 etapas MTP (multi-token prediction), torre de visión y tablas Engram. Los pesos oficiales usan MXFP4 (FP4 E2M1 con escala E8M0 por cada 32 entradas) para expertos enrutados y FP8 E4M3 con escala por bloque 32×32 para el experto compartido. La aportación de este repositorio es doble: por un lado, el troceado por unidades de 128 canales con propietario fijo por rango de tensor-parallel, que permite descargar solo la porción que necesita cada máquina mediante peticiones HTTP range; por otro, las codificaciones trellis `k4`, `k3` y `k2` que reducen el peso de los expertos hasta 163.840 bytes por unidad.

Es relevante ahora porque ataca el problema práctico de servir un MoE de gran tamaño en hardware modesto: el manifiesto `k3` ocupa 425 GB de pesos (222 GB si las tablas Engram se leen de disco) y está dimensionado para dos cajas GB10, mientras que `k4` ocupa 506 GB. El repositorio completo son 839,7 GB y acumula 68.827 descargas, aunque no tiene ningún like registrado. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas principales, 3 etapas MTP (capas 40-42), torre de visión y tablas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (FP4 E2M1, escala E8M0 por 32 entradas), FP8 E4M3 (escala E8M0 por bloque 32×32), trellis 4 bits (k4), trellis 3 bits (k3), trellis 2 bits (k2), BF16 en matrices no cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con disposición exlr8 v2, manifiestos JSON y slices de índice por tensor-parallel (TP 1 a 8) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 capas principales y tres etapas de predicción multi-token (MTP) numeradas 40 a 42. Cada capa contiene expertos enrutados, un experto compartido (experto 384 en las capas principales, experto 128 en las MTP), matrices densas de atención, router, Engram y mHC. El repositorio incluye además una torre de visión con su aligner (`dense/exlr8-extra-vision.safetensors`) y tablas Engram en las capas 1 y 14, troceadas en ficheros independientes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del repositorio es el formato exlr8 v2. Cada proyección de experto se corta en unidades de 128 canales intermedios y cada unidad tiene un propietario fijo para cada tamaño de tensor-parallel: el propietario de la unidad u del experto e en la capa L con TP = N es el rango (18·e + u + L) mod N. Los slices `index-slices/tpN/<store>/rankR.safetensors` listan, por unidad, su offset de bytes y su checksum, lo que permite descarga parcial por HTTP range. Las codificaciones trellis usan el códec pmcgx (trellis por pares: dos pesos comparten un estado de 20 bits y cada uno es suma de dos mitades fp16 de los productos del estado con los dos multiplicadores, redondeada a FP8 E4M3) o mul1 (un peso por estado, capas 10-37 en k3). Todas las codificaciones de una capa comparten su rotación Hadamard 128×128 en ambos lados, sus signos de capa y sus escalas por canal y por bloque, almacenadas en el índice de la capa.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de gran escala con etapas MTP para decodificación multi-token.
- Procesamiento de visión: incluye torre de visión y aligner, por lo que admite entradas de imagen.
- Memoria extendida mediante tablas Engram en las capas 1 y 14, que pueden leerse desde disco para reducir el peso en memoria.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE grande en dos cajas GB10: el manifiesto `k3` ocupa 425 GB de pesos, o 222 GB si las tablas Engram se leen de disco, un tamaño dimensionado explícitamente para dos GB10; se selecciona con `manifests/exlr8-manifest-k3.json`.
- Servicio distribuido con tensor-parallel: los slices de índice existen para TP de 1 a 8 y cada rango descarga solo las unidades que le corresponden mediante peticiones HTTP range, lo que evita replicar los 839,7 GB completos en cada nodo.
- Evaluación comparativa de cuantizaciones: al conservar los ficheros oficiales MXFP4 y FP8 junto a las codificaciones trellis, un mismo checkpoint permite medir la degradación de k4, k3 y k2 frente a `native` sin descargar modelos distintos.
- Inferencia con presupuesto de VRAM ajustado: el manifiesto `k4` (506 GB) carga a 4 bits las capas 0-9 y 38-39 y deja el resto en pesos oficiales, útil cuando se quiere máxima fidelidad en las capas intermedias y compresión en los extremos.
- Investigación sobre códecs trellis: los metadatos de cada fichero trellis nombran su códec (`pmcgx V2 L20 0xCBAC1FED/0xBCA14C51` o `mul1 0x83DCD12D`), lo que facilita reproducir y comparar esquemas de compresión por pares frente a por peso individual.
- Pipeline multimodal: la presencia de `dense/exlr8-extra-vision.safetensors` permite montar tareas de imagen y texto sobre el mismo checkpoint, siempre que el motor gr8 soporte las capas trellis.
- Contribución comunitaria a la cuantización: las capas 8-9 en 2 bits fueron codificadas por voluntarios en quant.kindlingai.dev, un flujo replicable para repartir el coste de compresión de un modelo de este tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso en disco del repositorio completo: 839,7 GB, con todos los stores y manifiestos en una sola descarga.
- Manifiesto `k3`: 425 GB de pesos, o 222 GB si las tablas Engram se leen de disco; dimensionado para dos cajas GB10.
- Manifiesto `k4`: 506 GB de pesos.
- Manifiesto `native`: pesos oficiales completos (MXFP4 para expertos enrutados, FP8 para el compartido).
- Store `k2`: 14 GB de ficheros, solo para expertos enrutados de las capas 8-9 y expertos enrutados y compartidos de las capas 38-39.
- Bytes por unidad de 128 canales: 348.160 en `mxfp4`, 656.000 en `fp8b32`, 327.680 en `k4`, 245.760 en `k3`, 163.840 en `k2`.
- GPU recomendadas: no disponible; el dimensionado mencionado por el autor son cajas GB10, no se citan A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; los volúmenes de 222 a 506 GB apuntan a despliegues multi-nodo.
- Motores de despliegue: el soporte de las capas trellis está en desarrollo en kindlingai/gr8; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 · exlr8 (este) | no disponible | no disponible | MXFP4, FP8, trellis k4/k3/k2 | MIT | Redistribucion con troceado TP e indices por unidad |
| DeepSeek-V4.1-Flash-1017 (oficial) | no disponible | no disponible | MXFP4 y FP8 | no disponible | Pesos de origen; el repo exlr8 los reproduce byte a byte |
| kindlingai/deepseek-v4.1-flash-exlr8-native | no disponible | no disponible | MXFP4 y FP8 en layout exlr8 v2 | MIT | Modelo base declarado de esta ficha, sin codificaciones trellis |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El motor de inferencia para las capas trellis (kindlingai/gr8) está en desarrollo: el repositorio no es utilizable con runtimes estándar hasta que exista soporte completo.
- Ningún manifiesto carga todavía los ficheros de 2 bits de las capas 8-9 y 38-39, aunque estén presentes en el repositorio.
- Las codificaciones trellis son con pérdida; no se han publicado métricas de degradación frente a los pesos `native`.
- El repositorio ocupa 839,7 GB y requiere descarga parcial selectiva; sin el flujo de slices por HTTP range el coste de almacenamiento es alto.
- La model card no declara idiomas soportados, longitud de contexto ni parámetros totales o activos: no es posible dimensionar el contexto ni verificar la ficha del modelo base desde esta información.
- El repositorio registra 0 likes frente a 68.827 descargas, lo que sugiere adopción automatizada sin validación comunitaria visible.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; aplican los del modelo base DeepSeek-V4.1-Flash-1017.
- Licencia MIT declarada, sin restricciones comerciales indicadas en la model card; conviene verificar que la licencia del modelo base oficial sea compatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/deepseek-v4.1-flash-exlr8
- Modelo base declarado: https://huggingface.co/kindlingai/deepseek-v4.1-flash-exlr8-native
- Pesos oficiales: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Especificación del formato exlr8 v2: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Motor de inferencia gr8: https://github.com/kindlingai/gr8
- Plataforma de cuantización comunitaria: quant.kindlingai.dev
