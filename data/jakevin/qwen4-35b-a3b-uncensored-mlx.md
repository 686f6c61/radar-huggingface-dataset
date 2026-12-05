# Jakevin/Qwen4-35B-A3B-uncensored-MLX

## Resumen

Qwen4-35B-A3B-uncensored-MLX es una publicacion derivada del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, adaptada por el usuario Jakevin para su ejecucion en Apple Silicon mediante el framework MLX. Se distribuye cuantizada en precision mixta (afin de 4 bits para los expertos enrutados, con modulos en 8 bits y sin cuantizar), lo que reduce el peso del repositorio a 33,1 GB frente a los aproximadamente 111 GB que ocuparia la version BF16 completa.

La caracteristica principal de esta variante es la eliminacion del comportamiento de rechazo (uncensoring) mediante una intervencion sobre las direcciones residuales del modelo base, aplicada con direccion 20 y alpha 1,5. Segun la model card, esta tecnica reduce la tasa de rechazos ante peticiones daninas hasta un 8,5 % (17 de 200), aunque tambien puede disminuir los rechazos ante peticiones inseguras, por lo que el autor advierte de la necesidad de incorporar una capa de seguridad externa.

El modelo esta pensado para inferencia local en equipos Mac con chip de la serie M y memoria unificada suficiente. La model card documenta un rendimiento de 664 tok/s en prefill y 38,56 tok/s en decodificacion, con un pico de memoria MLX de 34,08 GB. Se trata de una publicacion con muy poca traccion (10 descargas, 0 likes) y con un proceso de validacion interno incompleto segun los propios registros del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas con expertos enrutados |
| Parametros totales | 55.518.002.048 (segun safetensors) |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B); no disponible el desglose exacto |
| Longitud de contexto | no disponible (la model card menciona decodificacion incremental hasta 2060 tokens en la prueba de humo) |
| Tipos de cuantizacion | MLX affine de precision mixta, group size 64: expertos enrutados a 4 bits, 16 modulos a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 33,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: 40 capas con expertos enrutados, de las cuales el payload de expertos ocupa 18.119.393.280 bytes, coincidiendo exactamente con el presupuesto compartido declarado. La variante publicada emplea cuantizacion afin de MLX con tamano de grupo 64 y asignacion de precision mixta por modulo: los expertos enrutados se almacenan a 4 bits, mientras que 192 modulos fijos usan 8 bits y 559 permanecen sin cuantizar. La asignacion por capa y las excepciones de forma se documentan en el fichero `d3_allocation.json`.

El proceso de derivacion incluye una intervencion de edicion de pesos sobre las direcciones residuales (direccion 20, alpha 1,5) aplicada sobre la revision BF16 de origen `849378c8db0d4537b7c6731738147378729d8920`, con el objetivo de reducir rechazos. La model card reporta metricas de fidelidad frente al modelo de referencia: KL comprimida de 0,011671 y coincidencia same-top del 95,12 % en la prueba J6, con un intervalo de confianza al 90 % para la NLL pareada de [-0,00760, +0,00018]. No obstante, la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y la repeticion por bloques J8 quedo marcada como `INCOMPLETE`; la compuerta de validacion fue eximida por el autor. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Esta release es exclusivamente de texto: no incluye pesos de vision ni de MTP (multi-token prediction), segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio esta vacio.
- Modo thinking: no disponible en la informacion proporcionada.
- Comportamiento reducido de rechazo ante peticiones daninas (8,5 % de rechazos en la evaluacion del autor).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta empaquetado en MLX con cuantizacion mixta y un pico de memoria de 34,08 GB, por lo que encaja en equipos con memoria unificada de 48 GB o superior para prototipado y desarrollo sin GPU dedicada.
- Generacion de texto creativo y escritura asistida: al haberse reducido el comportamiento de rechazo, resulta util en tareas de ficcion, guiones o contenido donde el modelo base podria declinar peticiones, siempre con revision humana.
- Experimentacion en investigacion sobre alineacion y edicion de pesos: la model card documenta la intervencion sobre direcciones residuales, las metricas KL y same-top, y los ficheros de manifiesto, lo que permite reproducir y auditar el proceso de derivacion.
- Procesamiento por lotes de texto en local: el rendimiento de prefill de 664 tok/s y decodificacion de 38,56 tok/s permite tareas de resumen o clasificacion sobre corpus moderados en un solo equipo Mac.
- Evaluacion comparativa de cuantizacion: la asignacion mixta (4 bits en expertos, 8 bits y sin cuantizar en modulos fijos) sirve como caso de estudio para medir la perdida de calidad frente a BF16 con las metricas publicadas (PPL 7,4414, KL 0,072199).
- Base para despliegues con capa de seguridad propia: dado el aviso explicito del autor, es adecuado en entornos donde se envuelva el modelo con filtros de entrada y salida, por ejemplo en un servicio interno de generacion de texto con moderacion externa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (held-out, referencia GGUF comprimida) | 7,4414 |
| KL (held-out, referencia GGUF comprimida) | 0,078156 |
| Same-top (referencia GGUF comprimida) | 88,35 % |
| KL (held-out, expertos BF16 misma rama, pesos fijos) | 0,072199 |
| Same-top (expertos BF16 misma rama) | 89,20 % |
| KL comprimida J6 | 0,011671 |
| Same-top J6 | 95,12 % |
| Rechazos ante peticiones daninas | 8,5 % (17/200) |
| Rechazos ante peticiones inofensivas | 2,0 % (2/100) |
| Prefill | 664,00 tok/s |
| Decodificacion | 38,56 tok/s |
| Primera carga | 5,21 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 4.797.300.736 bytes |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el pico medido por MLX es de 34,08 GB, mas 4,8 GB de RSS; se recomienda un equipo con al menos 48 GB de memoria unificada para dejar margen al sistema y al contexto.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3 y M4, preferiblemente variantes Pro, Max o Ultra); el formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 48 GB o mas; no es compatible con tarjetas graficas dedicadas convencionales mediante MLX.
- Opciones de despliegue: libreria MLX (`mlx_lm`), con carga desde safetensors; no se distribuyen pesos GGUF en este repositorio, aunque la evaluacion se hizo contra una referencia GGUF comprimida.
- Latencia y throughput: prefill de 664 tok/s y decodificacion de 38,56 tok/s medidos en el hardware del autor (no especificado); primera carga de 5,21 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX (este) | 55,5 B totales, ~3 B activos | no disponible | MLX mixta (4/8 bits) | Apache 2.0 | Hugging Face, 10 descargas |
| Qwen4-35B-A3B (base BF16) | 35 B nominales, ~3 B activos | no disponible | BF16 | Apache 2.0 (segun este derivado) | Referenciado por revision `849378c8db0d4537b7c6731738147378729d8920` |
| Referencia GGUF comprimida del autor | no disponible | no disponible | GGUF comprimida | no disponible | Usada solo como referencia de evaluacion (`base-M1-wt2test-c20.bin`) |

No se dispone de datos suficientes sobre modelos alternativos comparables (parametros, contexto y benchmarks) en la informacion proporcionada para establecer una comparativa completa.

## Limitaciones y advertencias

- El proceso de uncensoring reduce los rechazos ante peticiones daninas hasta un 8,5 %, y el propio autor advierte de que la intervencion puede disminuir los rechazos ante peticiones inseguras; es imprescindible una capa de seguridad externa en produccion.
- La validacion interna quedo incompleta: la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`), la repeticion por bloques J8 quedo `INCOMPLETE` y la compuerta fue eximida manualmente por el autor, lo que reduce la garantia de fidelidad frente al modelo base.
- La comparacion de cambio de rechazo frente al MLX original esta marcada como `INCOMPLETE` por falta de resumenes pareados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perplejidad de 7,4414 en held-out sugiere una degradacion respecto al modelo de referencia que debe evaluarse por caso de uso.
- Limitaciones de contexto e idioma: no se documentan la ventana de contexto ni los idiomas soportados; la prueba de humo solo alcanza 2060 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base y las implicaciones de la edicion de pesos deben verificarse por separado.
- Es una release solo de texto: no incluye pesos de vision ni de MTP, por lo que no puede usarse para tareas multimodales.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni safetensors estandar para GPU NVIDIA en este repositorio.
- Traccion muy baja (10 descargas, 0 likes) y publicacion reciente: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Fichero de asignacion por capa: `d3_allocation.json` (en el repositorio)
- Manifiesto de release: `release_manifest.json` (en el repositorio)
- Resumen de evaluacion: `evaluation_summary.json` (en el repositorio)
- Revision BF16 de origen: `849378c8db0d4537b7c6731738147378729d8920` (referenciada en la model card)
