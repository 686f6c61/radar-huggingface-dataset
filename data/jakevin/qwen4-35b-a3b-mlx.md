# Jakevin/Qwen4-35B-A3B-MLX

## Resumen

Qwen4-35B-A3B-MLX es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de la familia Qwen. El repositorio lo publica el usuario Jakevin bajo licencia Apache 2.0 y esta pensado para inferencia en hardware Apple Silicon mediante la libreria MLX. El modelo base es de tipo text-generation con soporte conversacional y, segun los metadatos de safetensors, contiene 55.518.002.048 parametros totales, aunque la nomenclatura "35B-A3B" sugiere unos 35.000 millones de parametros con aproximadamente 3.000 millones activos por token.

Esta release concreta aplica una cuantizacion afin mixta (mixed-precision) con group size 64: 40 capas de expertos enrutados a 4 bits, modulos de fondo fijo en 4 bits (16), 8 bits (192) y sin cuantizar (559). El autor documenta un "fallback" porque la calibracion no confirmo el orden final de asignacion de bits, y una exencion de gate ("gate waived by Kevin") con fecha 2026-12-05. Es, por tanto, una variante experimental orientada a velocidad en Mac, no una release oficial de Qwen.

Su relevancia actual es practica: permite ejecutar un MoE de gran tamano en equipos Apple con un pico de memoria MLX de unos 34 GB y un rendimiento medido de 665 tok/s en prefill y 38,51 tok/s en decode. No incluye pesos de vision ni MTP (multi-token prediction) en esta version text-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; formato MLX |
| Parametros totales | 55.518.002.048 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible (prueba de carga hasta 2071 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision, group size 64; 4 bits en expertos enrutados y 16 modulos, 8 bits en 192 modulos, sin cuantizar en 559 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 33,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE: 40 capas de expertos enrutados cuantizadas a 4 bits. El payload de expertos ocupa 18.119.393.280 bytes, exactamente contra un presupuesto compartido del mismo tamano, lo que indica una asignacion de bits ajustada al limite. Los modulos de fondo fijo se reparten por formato de peso almacenado: 16 a 4 bits, 192 a 8 bits y 559 sin cuantizar. La asignacion por capa y las excepciones de forma estan en `d3_allocation.json`.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen4-35B-A3B y no se detallan en esta model card. La innovacion tecnica documentada es el esquema de cuantizacion mixta con calibracion por capas y un historial de validacion cross-backend: J6 obtuvo KL comprimida de 0,011671 y same-top del 95,12%; la regla estricta de mismo peso fallo (`CONTINUE_LAYERWISE`) y el replay por bloques J8 quedo `INCOMPLETE`. El gate se eximio explicitamente, con digests de autorizacion en `release_manifest.json`. Esta version no incluye pesos MTP ni de vision.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Capacidad MoE con enrutamiento por token, lo que reduce el coste de computo por token frente a un denso del mismo tamano.
- Comportamiento de rechazo medido: 72,5% de rechazos ante prompts daninos (145/200) y 1,0% de rechazos ante prompts inofensivos (1/100), en renderizado Jinja GGUF offline.
- Sin soporte de vision en esta release (text-only, sin pesos de vision).
- Sin soporte MTP (multi-token prediction) en esta release.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX con group size 64 y un pico de memoria de 34.079.993.668 bytes, por lo que encaja en Mac con memoria unificada de 36 GB o superior para ejecucion local sin GPU dedicada.
- Prototipado de asistentes conversacionales: el pipeline text-generation y el tag conversational permiten desplegar un chatbot multi-turno con `mlx-lm` en un portatil Apple, sin infraestructura cloud.
- Evaluacion de cuantizaciones MoE: util para investigadores que quieran comparar el impacto de la cuantizacion mixta (4/8/unquantized) frente al BF16 de referencia, usando los KL y PPL documentados (PPL 7,3898, KL 0,075069 frente a referencia GGUF comprimida).
- Generacion de texto por lotes en local: con 665,04 tok/s de prefill y 38,51 tok/s de decode, es adecuado para tareas de resumen o clasificacion en equipos de desarrollo con Apple Silicon.
- Filtrado y moderacion de contenido: el comportamiento de rechazo medido (72,5% en prompts daninos) permite usar el modelo como capa de filtrado, aunque con cautela por el 27,5% de no rechazos.
- Investigacion sobre fallbacks de calibracion: el repositorio documenta un caso real de fallback por calibracion incompleta, util como referencia metodologica para quienes disenan pipelines de cuantizacion.
- Base para fine-tuning o destilacion en MLX: al estar en safetensors y Apache 2.0, se puede adaptar a dominios concretos con LoRA sobre MLX.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor frente a referencias del mismo branch, no benchmarks estandar (MMLU, HumanEval, GSM8K no publicados).

| Metrica | Resultado |
|---|---|
| PPL (referencia GGUF comprimida, held-out) | 7,3898 |
| KL (referencia GGUF comprimida) | 0,075069 |
| Same-top (referencia GGUF comprimida) | 89,14% |
| PPL (BF16 mismo branch, pesos fijos) | 7,3898 |
| KL (BF16 mismo branch) | 0,075001 |
| Same-top (BF16 mismo branch) | 88,90% |
| Prefill | 665,04 tok/s |
| Decode | 38,51 tok/s |
| Primera carga | 4,44 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 6.560.219.136 bytes |
| Rechazos daninos | 72,5% (145/200) |
| Rechazos inofensivos | 1,0% (1/100) |
| Calibracion depth (vs BF16) | PPL 9,8479, KL 0,152836, same-top 83,33% |
| Calibracion uniform (vs BF16) | PPL 9,5049, KL 0,086451, same-top 89,31% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pico MLX de 34.079.993.668 bytes (~31,7 GiB); repositorio de 33,1 GB.
- Hardware objetivo: Apple Silicon con memoria unificada; el pico de 34 GB exige equipos de 36 GB o mas (M2 Max/Ultra, M3 Max/Ultra, M4 Max/Ultra segun configuracion).
- GPU dedicadas (A100, H100, RTX 4090): no aplicable de forma nativa, ya que el formato es MLX; para CUDA habria que usar las variantes GGUF del mismo autor.
- Cabe en consumer GPU: no en el sentido tradicional; en Apple Silicon si, en configuraciones de gama alta.
- Opciones de despliegue: `mlx-lm` (libreria nativa); para otros backends existen variantes GGUF de la familia (llama.cpp, Ollama).
- Latencia y throughput medidos: prefill 665,04 tok/s, decode 38,51 tok/s, primera carga 4,44 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento medido |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-MLX (esta ficha) | 55,5B totales | no disponible | MLX safetensors | Apache 2.0 | PPL 7,3898; 38,51 tok/s decode |
| Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | no disponible | no disponible | MLX | Apache 2.0 | PPL 7,43; 43,7 tok/s texto; vision BF16 |
| Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX | no disponible | no disponible | MLX | Apache 2.0 | PPL 7,70; 46,9 tok/s texto; vision BF16 |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | PPL 7,81; 55,8 tok/s; 19,52 GB |
| Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | no disponible | no disponible | GGUF IQ2_XXS | Apache 2.0 | PPL EN 9,89 / ZH 12,76; 53,2 tok/s; 11,03 GB |

Las alternativas de la misma familia ofrecen mejor equilibrio calidad/velocidad que esta release: la variante Balanced-VL logra PPL 7,43 con vision y 43,7 tok/s, y la GGUF alcanza 55,8 tok/s con PPL 7,81. Esta version MLX text-only queda como opcion archival.

## Limitaciones y advertencias

- Release experimental: el autor documenta un fallback por calibracion no confirmada y una exencion de gate ("gate waived by Kevin"), lo que implica menor garantia de calidad que una release oficial.
- Regla estricta de mismo peso fallida (`CONTINUE_LAYERWISE`) y replay J8 `INCOMPLETE`: la validacion cross-backend no se completo.
- Sin vision ni MTP: esta version es text-only y no incluye pesos de vision ni multi-token prediction.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue.
- Contexto maximo no especificado: solo se prueba carga hasta 2071 tokens; no se debe asumir una ventana larga.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; al ser una cuantizacion, la PPL sube respecto al BF16 (7,39 frente a valores de referencia superiores en calidad).
- Sesgos: no se publica analisis de sesgos; el comportamiento de rechazo (72,5% daninos) sugiere un alineamiento parcial, con 27,5% de prompts daninos no rechazados.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion no oficial conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- Dependencia de MLX: no es portable a CUDA sin conversion; para produccion en GPU NVIDIA usar las variantes GGUF.
- Repositorio con 300 descargas y 0 likes: poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-MLX
- Variante SpeedD3 Balanced VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante SpeedD3 Fast VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Variante SpeedD3 GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante uncensored SpeedD3 GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante 12GB IQ2XXS 192E GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante uncensored Balanced VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante uncensored Fast VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante uncensored GGUF de referencia: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Revision BF16 de origen: `849378c8db0d4537b7c6731738147378729d8920`
- Ficheros de evidencia en el repo: `d3_allocation.json`, `release_manifest.json`, `evaluation_summary.json`
