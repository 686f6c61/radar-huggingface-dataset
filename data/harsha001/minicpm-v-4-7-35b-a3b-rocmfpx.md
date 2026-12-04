# Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFPX es una cuantizacion del modelo multimodal MiniCPM-V-4.7-35B-A3B de OpenBMB, publicada por el usuario Harsha001. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 34.659.889.792 parametros totales, del que solo se activa una fraccion por token (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parametros activos, aunque el dato exacto no esta confirmado en la informacion disponible). El modelo original es vision-lenguaje, pero esta cuantizacion concreta es solo de texto, ya que el fork ROCmFPX todavia no incorpora el proyector visual.

La particularidad de esta publicacion es el formato de cuantizacion: ROCmFPX es un fork de llama.cpp orientado a AMD que introduce tipos de peso de bajo bit (ROCmFP2/4/6/8 y ROCmI4) disenados para Vulkan y HIP/ROCm, con especial atencion al hardware Strix Halo (Ryzen AI Max, gfx1151). Los ficheros van desde 11 GB (2 bits) hasta 34 GB (8 bits), con una recomendacion explicita del autor de empezar por `Q4_0_ROCMFP4` (22 GB) como el 4 bits mas cercano al modelo BF16 original.

Es relevante ahora porque permite ejecutar un modelo MoE de casi 35.000 millones de parametros en hardware AMD de consumo con perdida de calidad medida y documentada (perplejidad y divergencia KL frente a BF16), algo que los tipos estandar de llama.cpp no cubren en esa plataforma. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), base MiniCPM-V 4.7 |
| Parametros totales | 34.659.889.792 (aprox. 34,7 B) |
| Parametros activos | aprox. 3 B (inferido de la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP8 (Q8_0), ROCmFP6 (Q6_0), ROCmFP4 (Q4_0), ROCmI4 (enteros con signo de 4 bits), ROCmFP2 (Q2_0); con variantes AGENT, LEAN, COHERENT, FAST y STRIX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos propietarios del fork ROCmFPX; no compatibles con llama.cpp estandar, LM Studio ni Ollama) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V 4.7-35B-A3B es un transformer con capas de mezcla de expertos (MoE), con 34,7 mil millones de parametros totales y un subconjunto activo por token (denominacion A3B). La model card del autor de la cuantizacion menciona que la configuracion del checkpoint lista una capa MTP (multi-token prediction), pero el checkpoint no incluye pesos MTP, por lo que la cabeza MTP se omite en la conversion a GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original.

El proceso de cuantizacion es el siguiente: conversion a BF16 con `convert_hf_to_gguf.py --no-mtp --outtype bf16` del llama.cpp upstream; generacion de una importance matrix a partir del modelo BF16 con 300 fragmentos de 512 tokens de texto de entrenamiento de WikiText-103; y cuantizacion con `llama-quantize --imatrix` del fork ROCmFPX (commit `fb08d7c`), una ejecucion por tipo. La cuantizacion es solo CPU y determinista: el mismo comando produce ficheros identicos byte a byte en x86 y ARM. Las metricas de calidad (perplejidad y divergencia KL) se midieron en backend CPU (`-dev none --no-op-offload`), ya que los kernels CUDA del fork para estos tipos no son correctos en NVIDIA. En GPU AMD los kernels calculan la misma matematica en distinto orden y algunas rutas cuantizan tambien las activaciones (especialmente la ruta W4A4 opt-in de ROCmI4), por lo que los resultados en hardware AMD pueden ser ligeramente peores.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general (el modelo base es vision-lenguaje, pero esta cuantizacion es solo texto).
- Soporte de tool calling y function calling: las variantes AGENT incluyen enrutamiento especifico para llamadas a herramientas, y la variante COHERENT protege los tensores importantes para tool calls, JSON y codigo.
- Capacidad de agente y razonamiento multi-paso, segun la orientacion de las recetas AGENT del autor.
- Generacion de codigo y estructuras JSON (proteccion explicita en la receta COHERENT).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada en esta cuantizacion (el fork ROCmFPX no incluye el proyector visual); para entrada de imagen hay que usar llama.cpp upstream con cuantizaciones estandar.

## Casos de uso

- Asistente conversacional local en hardware AMD: con el fichero `Q4_0_ROCMFP4` (22 GB) se puede servir un modelo MoE de 34,7 B en una maquina con GPU AMD de gran memoria (por ejemplo Strix Halo) usando `llama-server` del fork, con calidad cercana a BF16 (KLD 0,0344).
- Automatizacion de agentes con tool calling: la variante `Q8_0_ROCMFPX_AGENT` (34 GB) incorpora enrutamiento para llamadas a herramientas y es la mas cercana al BF16 (96,16 % de coincidencia en el siguiente token), adecuada para pipelines de agentes donde la fidelidad importa mas que el tamano.
- Generacion de JSON y codigo en produccion: la variante `Q4_0_ROCMFP4_COHERENT` (19 GB) protege los tensores criticos para tool calls, JSON y codigo, lo que la hace apropiada para integraciones que parsean salidas estructuradas.
- Despliegue en equipos con memoria limitada: el fichero `Q2_0_ROCMFPX` (11 GB) permite ejecutar el modelo en configuraciones con poca VRAM, asumiendo una perdida clara de calidad (KLD 0,5395, 72,42 % de coincidencia).
- Prototipado e investigacion en ROCm: el fork permite medir el comportamiento de tipos de bajo bit en gfx1151 o gfx1100, util para estudiar el impacto de la cuantizacion en modelos MoE.
- Sustitucion de APIs en entornos sin conectividad: al ser un GGUF local con licencia Apache-2.0, se puede desplegar en infraestructura propia sin dependencia de servicios externos.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion medidas contra el modelo BF16 (65 GB, perplejidad 6,1663) sobre WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribucion de tokens respecto a BF16 (menor es mejor) y "Same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token que BF16.

| Fichero | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| Q8_0_ROCMFPX_AGENT | 34 GB | 6,1528 | 0,0087 | 96,16 % |
| Q6_K_ROCMFPX_AGENT_LEAN | 27 GB | 6,1383 | 0,0128 | 95,34 % |
| Q4_0_ROCMFP4 | 22 GB | 6,2530 | 0,0344 | 92,54 % |
| Q4_0_ROCMFP4_COHERENT | 19 GB | 6,3375 | 0,0597 | 89,81 % |
| Q4_0_ROCMFP4_FAST | 18 GB | 6,3100 | 0,0691 | 89,33 % |
| Q4_0_ROCMFP4_STRIX | 18 GB | 6,3571 | 0,0689 | 89,03 % |
| Q4_0_ROCMI4 | 18 GB | 6,1835 | 0,0654 | 89,78 % |
| Q2_0_ROCMFPX | 11 GB | 8,3989 | 0,5395 | 72,42 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun fichero: 11 GB (Q2_0_ROCMFPX), 18-19 GB (variantes Q4_0 ROCmFP4/I4), 22 GB (Q4_0_ROCMFP4), 27 GB (Q6_K AGENT_LEAN), 34 GB (Q8_0 AGENT).
- GPU objetivo: AMD Strix Halo (Ryzen AI Max, gfx1151) y RX 7900 (gfx1100) mediante HIP/ROCm o Vulkan. El fork tambien compila con `-DGGML_VULKAN=ON`.
- GPU NVIDIA: los kernels CUDA del fork para estos tipos no son correctos, por lo que no se recomienda su uso en NVIDIA con estos ficheros.
- Cabe en GPU de consumo AMD de gran memoria (Strix Halo); no es compatible con llama.cpp estandar, LM Studio ni Ollama.
- Despliegue: `llama-server` del fork ROCmFPX, compilado con `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (o `gfx1100`) o con Vulkan. Ejemplo: `build/bin/llama-server -m <fichero>.gguf -ngl 999 -fa on --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que la ruta ROCmI4 W4A4 requiere un flag de compilacion opt-in y solo esta disponible en HIP/ROCm (sin shaders Vulkan).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-ROCmFPX (esta ficha) | 34,7 B (MoE, aprox. 3 B activos) | no disponible | GGUF ROCmFPX (solo fork) | Apache-2.0 | Hugging Face, 661 descargas |
| MiniCPM-V-4.7-35B-A3B (base, OpenBMB) | 34,7 B (MoE) | no disponible | safetensors y GGUF estandar | Apache-2.0 | Hugging Face (openbmb) |
| Cuantizaciones GGUF estandar de llama.cpp del mismo base | 34,7 B (MoE) | no disponible | GGUF estandar (Q4_K_M, Q5_K_M, etc.) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoria; la comparacion se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo texto: el proyector visual no esta incluido en el fork ROCmFPX, por lo que no se puede usar para entrada de imagen. Para vision hay que recurrir a llama.cpp upstream con cuantizaciones estandar.
- Compatibilidad restringida: los ficheros solo cargan en el fork ROCmFPX; llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos.
- Los kernels CUDA del fork no son correctos en NVIDIA; el uso esta pensado para AMD (HIP/ROCm o Vulkan).
- Las metricas de calidad se midieron en CPU; en GPU AMD los resultados pueden ser ligeramente peores, especialmente en la ruta W4A4 de ROCmI4.
- El fichero Q2_0_ROCMFPX presenta una perdida de calidad clara (KLD 0,5395, 72,42 % de coincidencia con BF16); no es adecuado para tareas que requieran fidelidad.
- La nomenclatura Q6_K del fichero de 6 bits es solo para que Hugging Face lo liste como 6 bits; sus pesos son del tipo ROCmFPX Q6_0, no un Q6_K estandar.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los heredados del modelo base OpenBMB.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y sus condiciones deben respetarse igualmente.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Repositorio del fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
