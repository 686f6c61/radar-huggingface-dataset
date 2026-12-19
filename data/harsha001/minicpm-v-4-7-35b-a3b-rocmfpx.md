# Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFPX es una cuantizacion GGUF del modelo multimodal MiniCPM-V-4.7-35B-A3B de OpenBMB, realizada por Harsha001 con el formato propietario ROCmFPX (tipos de peso de bajo bit orientados a AMD: ROCmFP2/4/6/8 y ROCmI4). El modelo base es un MoE (Mixture of Experts) de 35B parametros totales, de los cuales aproximadamente 3B estan activos por token, con arquitectura transformer y una cabeza de prediccion multi-token (MTP) que el checkpoint original no incluye en pesos.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas de 4 y 6 bits validadas especificamente para GPU AMD (Strix Halo, `gfx1151`, y RX 7900, `gfx1100`), con metricas de calidad medidas frente al modelo BF16 (perplejidad 6,1663 en WikiText-2, 40 fragmentos de 512 tokens). El archivo recomendado, `Q4_0_ROCMFP4`, ocupa 22 GB con una perplejidad de 6,2530 y una divergencia KL de 0,0344 respecto a BF16.

Una limitacion importante es que estos archivos solo cargan en el fork ROCmFPX de llama.cpp (no funcionan en llama.cpp estandar, LM Studio ni Ollama) y son exclusivamente de texto: el fork aun no incluye el proyector de vision del modelo original, por lo que no admiten entrada de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con cabeza MTP no incluida en el checkpoint |
| Parametros totales | 34.659.889.792 (~34,66B) |
| Parametros activos | No disponible (el nombre del modelo indica A3B, ~3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX: ROCmFP2, ROCmFP4, ROCmFP6, ROCmFP8, ROCmI4 (enteros con signo de 4 bits); archivos publicados en Q8_0, Q6_K (tipo ROCmFPX Q6_0), Q4_0 (ROCmFP4 y ROCmI4) y Q2_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (solo compatible con el fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-35B-A3B es un modelo de lenguaje con arquitectura MoE de 34,66B parametros totales. La model card del cuantizador indica que el configuracion lista una capa MTP (multi-token prediction) pero el checkpoint no incluye sus pesos, por lo que la cabeza MTP se omite durante la conversion a GGUF (`convert_hf_to_gguf.py --no-mtp --outtype bf16`). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion emplea una matriz de importancia (imatrix) generada a partir del modelo BF16 con 300 fragmentos de 512 tokens de WikiText-103 (conjunto de entrenamiento), seguida de `llama-quantize --imatrix` del fork ROCmFPX (commit `fb08d7c`), una ejecucion por tipo de cuantizacion. Las metricas de perplejidad y divergencia KL se midieron en backend CPU (`-dev none --no-op-offload`) porque los kernels CUDA del fork para estos tipos no son correctos en NVIDIA. La cuantizacion es determinista y solo CPU: el mismo comando produce archivos identicos byte a byte en x86 y ARM. Algunas recetas incluyen enrutamiento especifico para llamadas a herramientas y JSON (sufijo `AGENT`), y la variante `COHERENT` protege tensores importantes para tool calls, JSON y codigo.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`).
- Razonamiento y generacion de codigo, con variantes cuantizadas que preservan tensores criticos para JSON y llamadas a herramientas (`COHERENT`, `AGENT`).
- Soporte de tool calling / function calling: las recetas `AGENT` y `COHERENT` estan disenadas para mantener el enrutamiento de tool calls y la salida JSON.
- Capacidades de agente y razonamiento multi-paso: el sufijo `AGENT` indica enrutamiento optimizado para este caso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el modelo base es vision-language, pero estos archivos GGUF son solo texto porque el fork ROCmFPX no incluye el proyector de vision.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local sobre GPU AMD: el archivo `Q4_0_ROCMFP4_COHERENT` (19 GB) protege los tensores relevantes para tool calls, JSON y codigo, por lo que es adecuado para agentes que editan archivos y ejecutan comandos en un entorno de desarrollo con Strix Halo o RX 7900.
- Atencion al cliente automatizada en texto: con 22 GB (`Q4_0_ROCMFP4`) el modelo cabe en una GPU de 24-32 GB y puede gestionar conversaciones multi-turno; la perplejidad de 6,2530 frente a 6,1663 del BF16 indica una degradacion minima.
- Generacion de codigo en pipelines de CI/CD: la variante `Q8_0_ROCMFPX_AGENT` (34 GB, KLD 0,0087, 96,16% de coincidencia en el siguiente token) es la mas cercana al BF16 y sirve para tareas donde la fidelidad es critica, como revision de codigo o generacion de tests.
- Despliegue en equipos con memoria unificada (Strix Halo, Ryzen AI Max): el archivo `Q4_0_ROCMFP4_STRIX` (18 GB) esta ajustado para `gfx1151` y permite ejecutar un MoE de 35B en un portatil o mini-PC con 64-128 GB de RAM compartida.
- Enrutamiento de herramientas y salida JSON estructurada: las recetas `AGENT` y `COHERENT` estan optimizadas para mantener el formato de tool calls, utiles en integraciones con APIs y orquestadores de agentes.
- Prototipado de bajo consumo: el archivo `Q2_0_ROCMFPX` (11 GB) permite probar el modelo en GPUs de 12-16 GB, aunque con una perdida de calidad clara (perplejidad 8,3989, KLD 0,5395, 72,42% de coincidencia).
- Evaluacion comparativa de cuantizaciones: las tablas de perplejidad, KLD y coincidencia de token permiten elegir el compromiso tamano/calidad adecuado para cada presupuesto de VRAM.

## Benchmarks y rendimiento

Metricas medidas por el autor frente al modelo BF16 (65 GB, perplejidad 6,1663) en WikiText-2 test, 40 fragmentos de 512 tokens, backend CPU. KLD es la divergencia KL media de la distribucion de tokens respecto a BF16 (menor es mejor); "Same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token que BF16.

| Archivo | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| `Q8_0_ROCMFPX_AGENT` | 34 GB | 6,1528 | 0,0087 | 96,16% |
| `Q6_K_ROCMFPX_AGENT_LEAN` | 27 GB | 6,1383 | 0,0128 | 95,34% |
| `Q4_0_ROCMFP4` (recomendado) | 22 GB | 6,2530 | 0,0344 | 92,54% |
| `Q4_0_ROCMFP4_COHERENT` | 19 GB | 6,3375 | 0,0597 | 89,81% |
| `Q4_0_ROCMFP4_FAST` | 18 GB | 6,3100 | 0,0691 | 89,33% |
| `Q4_0_ROCMFP4_STRIX` | 18 GB | 6,3571 | 0,0689 | 89,03% |
| `Q4_0_ROCMI4` | 18 GB | 6,1835 | 0,0654 | 89,78% |
| `Q2_0_ROCMFPX` | 11 GB | 8,3989 | 0,5395 | 72,42% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun archivo: 11 GB (`Q2_0_ROCMFPX`), 18-19 GB (variantes `Q4_0` y `Q4_0_ROCMI4`), 22 GB (`Q4_0_ROCMFP4`), 27 GB (`Q6_K_AGENT_LEAN`), 34 GB (`Q8_0_ROCMFPX_AGENT`). Hay que sumar el espacio de la cache KV, no cuantificado.
- GPU recomendadas: AMD Strix Halo / Ryzen AI Max (`gfx1151`) y RX 7900 (`gfx1100`), segun la model card. Las variantes `STRIX` y `ROCMI4` estan ajustadas especificamente para Strix Halo.
- Compatibilidad con GPU NVIDIA: los kernels CUDA del fork ROCmFPX para estos tipos no son correctos en NVIDIA, por lo que no se recomienda su uso en esas GPU.
- Consumer GPU: los archivos de 18-22 GB caben en GPU de 24 GB (por ejemplo, RX 7900 XTX) y en equipos con memoria unificada de 64-128 GB (Strix Halo). El archivo de 11 GB cabe en GPU de 12-16 GB.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), usando `llama-server` con `-ngl 999 -fa on --jinja`. No funciona en llama.cpp estandar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: las metricas de calidad se midieron en CPU; en GPU AMD los kernels calculan la misma matematica en distinto orden y algunas rutas cuantizan activaciones (especialmente ROCmI4 W4A4), por lo que los resultados pueden ser ligeramente peores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B (BF16, OpenBMB) | 34,66B totales | No disponible | Apache-2.0 | Hugging Face (original) | 65 GB, vision-language completo, perplejidad 6,1663 |
| MiniCPM-V-4.7-35B-A3B-ROCmFPX (esta ficha) | 34,66B totales | No disponible | Apache-2.0 | Hugging Face (GGUF ROCmFPX) | Solo texto, requiere fork ROCmFPX, 11-34 GB segun cuantizacion |
| Cuantizaciones GGUF estandar de MiniCPM-V-4.7 (llama.cpp upstream) | 34,66B totales | No disponible | Apache-2.0 | Hugging Face | Compatibles con llama.cpp, LM Studio y Ollama; admiten vision |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: aunque el modelo base es vision-language, el fork ROCmFPX no incluye el proyector de vision, por lo que no se pueden pasar imagenes. Para entrada de imagenes hay que usar llama.cpp upstream con cuantizaciones estandar.
- Compatibilidad restringida: los archivos solo cargan en el fork ROCmFPX de llama.cpp; llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos de peso.
- Los kernels CUDA del fork no son correctos en NVIDIA; el uso previsto es AMD (Vulkan o HIP/ROCm).
- Las metricas de calidad se midieron en CPU; en GPU AMD los resultados pueden ser ligeramente peores, especialmente en la ruta ROCmI4 W4A4.
- El archivo `Q2_0_ROCMFPX` presenta una perdida de calidad clara (perplejidad 8,3989, KLD 0,5395, 72,42% de coincidencia): no es recomendable para produccion.
- El archivo `Q6_K_ROCMFPX_AGENT_LEAN` usa el tipo ROCmFPX `Q6_0_ROCMFPX`, no un `Q6_K` estandar de llama.cpp, y necesita el mismo fork.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la documentacion proporcionada.
- Licencia Apache-2.0, igual que el modelo base; el credito del modelo corresponde a OpenBMB.
- El autor advierte que otro modelo publicado (DeepSeek-V4.1-Flash-1214 para Strix Halo) aun no se ha probado en GPU Strix Halo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (mencionado en la model card): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
