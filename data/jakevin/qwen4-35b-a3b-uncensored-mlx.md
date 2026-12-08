# Jakevin/Qwen4-35B-A3B-uncensored-MLX

## Resumen

Qwen4-35B-A3B-uncensored-MLX es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de la familia Qwen. El repositorio lo publica el usuario Jakevin, no el equipo oficial de Qwen, y aplica una intervencion de "descensura" sobre los pesos BF16 de origen mediante un overlay de direccion residual (direccion 20, alpha 1.5). El objetivo declarado es reducir la tasa de rechazos del modelo, incluyendo rechazos a peticiones inseguras, por lo que se trata de una variante orientada a usos donde el filtrado por alineamiento resulta un obstaculo.

El modelo conserva el esquema MoE con aproximadamente 55.500 millones de parametros totales y un subconjunto de parametros activos por token (la nomenclatura A3B sugiere del orden de 3.000 millones activos, aunque el dato exacto no se detalla en la informacion disponible). La publicacion es text-only: no incluye pesos de vision ni MTP. La cuantizacion es MLX affine de precision mixta con group size 64: 40 capas de expertos enrutados a 4 bits, con modulos de fondo fijo repartidos entre 16 modulos a 4 bits, 192 a 8 bits y 559 sin cuantizar.

Es relevante ahora porque demuestra un flujo de trabajo de cuantizacion mixta por capas sobre MLX con validacion KL frente a la referencia BF16, y porque documenta explicitamente el compromiso entre tamano, velocidad de decodificacion y fidelidad respecto al modelo original. El repo ocupa 33,1 GB y acumula 358 descargas en dos dias desde su creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), cuantizacion MLX affine de precision mixta, group size 64 |
| Parametros totales | 55.518.002.048 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible (la prueba de carga llega a 2060 tokens de contexto) |
| Tipos de cuantizacion | MLX affine mixta: expertos enrutados a 4 bits (40 capas); 16 modulos de fondo a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 40 capas de expertos enrutados. Esta publicacion no entrena el modelo desde cero: parte de la revision BF16 `849378c8db0d4537b7c6731738147378729d8920` y aplica una cuantizacion MLX de precision mixta. Los expertos enrutados se almacenan a 4 bits con un presupuesto de 18.119.393.280 bytes, identico al presupuesto compartido declarado, y las excepciones de forma y asignacion por capa se documentan en `d3_allocation.json`. La asignacion original D3 no estaba disponible, de ahi el fallback de expertos uniforme a 4 bits.

Sobre los pesos BF16 se aplico un overlay de "descensura" con direccion residual 20 y alpha 1.5. El autor advierte que la intervencion puede reducir rechazos, incluidos los de peticiones inseguras. La validacion de la cuantizacion se hizo por divergencia KL frente a la referencia: KL comprimida de 0,011671, same-top del 95,12% y NLL pareada en crudo con intervalo de confianza del 90% de [-0,00760, +0,00018]. Los tres criterios originales v3 pasaron, pero la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y el replay de bloques J8 quedo `INCOMPLETE`; el autor indica que la compuerta fue eximida manualmente el 2026-12-05. Los digests de autorizacion y evidencia estan en `release_manifest.json`. No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo heredados del modelo base Qwen4, sin evaluacion especifica publicada en esta variante.
- Capacidades multilingues del modelo base, aunque los idiomas soportados no se listan en la informacion disponible.
- No incluye vision: esta release es text-only y no incorpora pesos de vision.
- No incluye MTP (multi-token prediction) en esta release; las variantes GGUF de la familia si lo incorporan.
- Tasa de rechazo reducida por el overlay de descensura: 8,5% de rechazos en peticiones daninas (17/200) y 2,0% en peticiones inofensivas (2/100), medidos con renderizado Jinja offline sobre GGUF.
- Compatibilidad con `mlx-lm` para inferencia en Apple Silicon.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varia la tasa de rechazo (8,5% en peticiones daninas frente a un modelo alineado) y analizar el efecto del overlay residual, util para calibrar capas de seguridad propias.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas donde los rechazos del modelo alineado interrumpen el flujo; el contexto conversacional y la licencia Apache 2.0 facilitan su integracion.
- Prototipado local en Apple Silicon: con 33,1 GB en formato MLX y un pico de memoria MLX de 34.079.993.668 bytes, cabe en equipos con memoria unificada de 48 GB o superior, lo que permite iterar sin GPU dedicada.
- Evaluacion de cuantizacion mixta: sirve como caso de estudio de cuantizacion por capas con validacion KL (0,072199 frente a BF16, same-top 89,20%), replicable para otros modelos MoE.
- Red teaming y pruebas de robustez: la reduccion de rechazos lo hace adecuado para generar respuestas que un modelo alineado bloquearia, siempre dentro de un entorno controlado y con supervision.
- Analisis de texto a gran escala en local: con 38,56 tok/s de decodificacion y 664 tok/s de prefill, es viable para procesar lotes de documentos en un Mac de gama alta sin enviar datos a la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (referencia GGUF retenida) | 7,4414 |
| KL comprimida (referencia GGUF) | 0,078156 |
| Same-top (referencia GGUF) | 88,35% |
| KL completa frente a expertos BF16 | 0,072199 |
| Same-top frente a BF16 | 89,20% |
| Rechazos en peticiones daninas | 8,5% (17/200) |
| Rechazos en peticiones inofensivas | 2,0% (2/100) |
| Prefill | 664,00 tok/s |
| Decodificacion | 38,56 tok/s |
| Primera carga | 5,21 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 4.797.300.736 bytes |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 34 GB de pico en MLX, segun el dato medido de 34.079.993.668 bytes; el repo ocupa 33,1 GB en disco.
- Hardware recomendado: Apple Silicon con memoria unificada de 48 GB o mas (M2 Max, M3 Max, M4 Max, M2/M3 Ultra). No es compatible con CUDA de forma nativa al estar en formato MLX.
- No cabe en GPUs de consumo con 8, 12 o 16 GB. Para esos entornos, la familia ofrece la variante GGUF IQ2XXS de 11,03 GB para llama.cpp.
- Despliegue: `mlx-lm` es la via principal. Para otras plataformas, usar las variantes GGUF de la misma familia con llama.cpp u Ollama.
- Rendimiento medido: 664 tok/s de prefill y 38,56 tok/s de decodificacion en el hardware del autor (no especificado). La primera carga tarda 5,21 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX (esta ficha) | 55,5B totales | no disponible | 7,4414 | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX | 55,5B totales | no disponible | 7,52 | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX | 55,5B totales | no disponible | 7,79 | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 55,5B totales | no disponible | 7,79 | Apache 2.0 | GGUF |

Dentro de la misma familia, esta release destaca por su PPL de 7,4414, inferior a las variantes SpeedD3 (7,52 y 7,79) y cercana a la referencia GGUF Q8_0 (7,28), a costa de un mayor tamano (33,1 GB frente a 27,64-30,53 GB de las VL). Las variantes SpeedD3 ofrecen decodificacion mas rapida (43,8-47,0 tok/s) y vision en BF16. No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La intervencion de descensura reduce rechazos ante peticiones inseguras; el propio autor recomienda aplicar una capa de seguridad adecuada y evaluar el comportamiento para cada aplicacion.
- Riesgo de alucinacion no cuantificado en esta release; no hay evaluaciones de veracidad publicadas.
- La compuerta de calidad fue eximida manualmente y la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`); el replay de bloques J8 quedo incompleto. La validacion es, por tanto, parcial.
- La asignacion original D3 no estaba disponible y se uso un fallback uniforme a 4 bits para los expertos enrutados, lo que puede introducir degradacion no caracterizada por capa.
- Release text-only: sin vision ni MTP, a diferencia de otras variantes de la familia.
- Solo funciona de forma nativa con MLX; requiere Apple Silicon o conversion a otro formato.
- Idiomas soportados y longitud de contexto no declarados; la prueba de carga solo alcanza 2060 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo descensurado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Variante SpeedD3 Balanced VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante SpeedD3 Fast VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante GGUF uncensored SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF 12 GB (192E): https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante GGUF de referencia Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Revision BF16 de origen: `849378c8db0d4537b7c6731738147378729d8920` (referenciada en la model card)
