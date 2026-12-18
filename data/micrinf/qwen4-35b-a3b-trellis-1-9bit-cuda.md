# Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-1.9bit-Cuda es una cuantizacion extrema del modelo MoE Qwen/Qwen4-35B-A3B realizada por Micrinf, orientada a ejecucion local en GPU NVIDIA. Emplea el formato propietario Trellis del runtime Micrinf, con pesos expertos codificados a 1.0 y 1.25 bits y pesos densos de 384 bits, lo que reduce el cuerpo de pesos del modelo a 9.8 GB (el repo completo ocupa 34.2 GB por la tabla n-gram de 21.1 GB y otros artefactos auxiliares).

La relevancia de esta edicion radica en que permite ejecutar un modelo MoE de 35B parametros totales en GPUs consumer de gama media-baja: el motor CUDA de Micrinf puede operar en modo Offload sobre una RTX 3080 de 10 GB con 16 GB de RAM de sistema, o en modo Resident sobre Jetson AGX Thor. La cuantizacion es agresiva (1.9 bits nominales), por lo que el propio autor publica evaluaciones KLD-11 frente a BF16 para cuantificar la perdida de fidelidad distribucional.

El modelo solo declara soporte para coreano e ingles, requiere Micrinf v0.3.4 o superior y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con cuantizacion Trellis por niveles |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 1.9 bits nominales: expertos a 1.0 y 1.25 bits, pesos densos a 384 bits, proyecciones hyper-connection convertidas a INT8 (grupo 128) en carga |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Trellis propietario de Micrinf (`d4p-rows4/`, `dense-remote.safetensors`, tabla n-gram, MTP, `embed-c8b/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B, un modelo MoE de 35B parametros totales con aproximadamente 3B activos por token. No se ha realizado ningun entrenamiento adicional: la edicion Trellis solo recomprime los pesos del modelo base. La asignacion de bits, escalas, signos, hashing y orden de filas coincide con la edicion Mac 1.9bit-Mac; la unica diferencia es el codebook, que en la version CUDA usa el codebook `mul1` con escalado por tasa de bits.

Tecnicamente, el runtime ejecuta los pesos no expertos directamente desde sus codigos en la GPU mediante kernels densos directos, mientras que los pesos expertos residen en un almacen (`d4p-rows4/`, 7.80 GB) que puede permanecer en RAM del sistema en modo Offload o completo en VRAM en modo Resident. El modelo incluye cabeceras de salida `korean` y `global` en un mismo fichero, una tabla n-gram Trellis de 8 bits de 21.1 GB (+2.2 GB de tier residente), un modulo MTP (multi-token prediction) de 0.46 GB y embeddings en SSD (`embed-c8b/`, 0.51 GB). El tag `speculative-decoding` sugiere soporte de decodificacion especulativa mediante el modulo MTP, aunque no se detalla el mecanismo en la informacion disponible.

## Capacidades

- Generacion de texto en coreano e ingles exclusivamente.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, sujetos a la degradacion introducida por la cuantizacion a 1.9 bits.
- Soporte de decodificacion especulativa mediante el modulo MTP incluido en el repo.
- API local compatible con OpenAI y Anthropic a traves del runtime Micrinf, lo que permite conectar herramientas de programacion.
- Ejecucion en dos modos: Resident (modelo completo en memoria, Jetson AGX Thor) y Offload (expertos en RAM del sistema, expertos mas usados en VRAM, RTX 30xx o superior).
- No se declara soporte explicito de tool calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de programacion local en estaciones de trabajo con RTX 3080 10 GB: el modo Offload permite cargar el modelo con 16 GB de RAM de sistema y exponer una API compatible con OpenAI/Anthropic para integrarse en editores como VS Code o Neovim mediante plugins de autocompletado y chat.
- Despliegue en dispositivos edge con Jetson AGX Thor: el modo Resident mantiene el modelo completo en memoria, adecuado para robots o sistemas embebidos que requieran inferencia local sin conexion a internet.
- Procesamiento de texto en coreano e ingles en entornos con requisitos de privacidad: al ejecutarse integramente en local, el modelo es apto para analisis de documentos confidenciales sin enviar datos a servicios en la nube.
- Prototipado rapido de aplicaciones LLM en hardware modesto: los 9.8 GB de pesos base y el formato Trellis permiten experimentar con un MoE de 35B en GPUs donde un BF16 equivalente (aproximadamente 70 GB) seria inviable.
- Generacion de codigo en pipelines de desarrollo con restricciones de memoria: la API local compatible con Anthropic facilita integrar el modelo en flujos tipo Claude Code o similares, siempre que el caso de uso tolere la perdida de calidad de la cuantizacion 1.9 bits.
- Evaluacion comparativa de tecnicas de cuantizacion: el propio repo publica metricas KLD-11 frente a BF16, lo que lo convierte en una referencia util para investigadores que estudien el compromiso entre tamano y fidelidad en cuantizacion extrema de MoE.
- Inferencia en entornos con RAM de sistema limitada pero GPU consumer: el reparto entre VRAM y RAM del modo Offload permite servir el modelo en maquinas de 10 GB de VRAM y 16 GB de RAM, configuracion comun en equipos de desarrollo.

## Benchmarks y rendimiento

El autor publica evaluaciones KLD-11 (382 documentos en 11 dominios, comparacion de la distribucion next-token frente a vLLM BF16 con top-63 tokens) para la cabecera `global`:

| Modelo | Pesos base | KLD-11 global (menor es mejor) | Top-1 agreement |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9.8 GB | 0.4079 | 77.8% |
| Micrinf 1.9bit-Cuda (este modelo) | 9.8 GB | 0.3540 | 80.0% |
| Micrinf 1.9bit-Mac | 9.8 GB | 0.3421 | 79.8% |
| Unsloth UD-IQ1_M | 10.8 GB | 0.3543 | 79.8% |
| Unsloth UD-IQ2_XXS | 11.9 GB | 0.2834 | 81.8% |
| Micrinf 2.5bit-Cuda | 12.6 GB | 0.1943 | 85.1% |
| Micrinf 2.5bit-Mac | 12.6 GB | 0.1991 | 85.1% |
| ISTA GSQ-RCO IQ2_S | 12.90 GB | 0.2837 | 81.5% |
| Unsloth UD-IQ2_XS | 13.0 GB | 0.2410 | 83.4% |
| ISTA GSQ-RCO IQ3_XXS | 15.05 GB | 0.1883 | 85.6% |
| Unsloth UD-Q2_K_XL | 16.2 GB | 0.1474 | 87.0% |
| Micrinf 3.8bit-Cuda | 20.2 GB | 0.0875 | 91.0% |
| Micrinf 3.8bit-Mac | 20.2 GB | 0.0915 | 90.8% |
| Unsloth UD-IQ4_XS | 20.5 GB | 0.0978 | 89.9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9.8 GB de pesos base; en modo Resident el modelo completo debe caber en memoria (Jetson AGX Thor). En modo Offload, los expertos mas usados se cargan en VRAM y el resto en RAM del sistema.
- GPU recomendadas: NVIDIA Jetson AGX Thor (modo Resident) y RTX 30xx o superior (modo Offload).
- Configuracion minima declarada: RTX 3080 de 10 GB en modo Offload con 16 GB o mas de RAM de sistema.
- No cabe en GPUs consumer de gama baja con menos de 10 GB de VRAM.
- Opciones de despliegue: exclusivamente el runtime Micrinf v0.3.4 o superior (motor CUDA para Linux), que expone API local compatible con OpenAI y Anthropic. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD-11 global | Licencia | Formato |
|---|---|---|---|---|---|
| Micrinf 1.9bit-Cuda (este modelo) | 35B MoE (~3B activos) | no disponible | 0.3540 | Apache 2.0 | Trellis (Micrinf) |
| Micrinf 1.9bit-Mac | 35B MoE (~3B activos) | no disponible | 0.3421 | Apache 2.0 | Trellis (Micrinf) |
| Unsloth UD-IQ1_S | 35B MoE (~3B activos) | no disponible | 0.4079 | Apache 2.0 | GGUF |
| Unsloth UD-IQ1_M | 35B MoE (~3B activos) | no disponible | 0.3543 | Apache 2.0 | GGUF |
| Micrinf 2.5bit-Cuda | 35B MoE (~3B activos) | no disponible | 0.1943 | Apache 2.0 | Trellis (Micrinf) |

La edicion 1.9bit-Cuda ofrece una fidelidad ligeramente superior a Unsloth UD-IQ1_M con el mismo tamano de pesos base (9.8 GB) y supera claramente a UD-IQ1_S. Frente a UD-IQ2_XXS (11.9 GB) pierde en fidelidad pero ahorra 2.1 GB de pesos. La edicion Mac 1.9bit-Mac obtiene un KLD marginalmente mejor (0.3421 frente a 0.3540) con el mismo tamano, aunque esta edicion CUDA esta optimizada para GPUs NVIDIA.

## Limitaciones y advertencias

- Cuantizacion extremadamente agresiva (1.9 bits nominales): el KLD-11 de 0.3540 y el 80.0% de top-1 agreement implican una desviacion notable respecto a BF16, con riesgo elevado de alucinaciones y errores en tareas sensibles a la precision (matematicas, codigo complejo).
- Soporte linguistico limitado a coreano e ingles; no se declara rendimiento en castellano ni en otros idiomas.
- Dependencia total del runtime Micrinf v0.3.4 o superior: no es compatible con vLLM, llama.cpp, Ollama ni otros motores estandar, lo que limita la portabilidad y el ecosistema de herramientas.
- El repo completo ocupa 34.2 GB por la tabla n-gram de 21.1 GB, muy superior a los 9.8 GB de pesos base; hay que planificar el espacio en disco en consecuencia.
- Requiere GPU NVIDIA RTX 30xx o superior o Jetson AGX Thor; no hay soporte para AMD, Apple Silicon (existe una edicion Mac separada) ni CPU.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial, pero el formato Trellis y el runtime Micrinf son propietarios y su licencia de uso no se detalla en la informacion disponible.
- No se han publicado benchmarks estandar de calidad (MMLU, HumanEval, GSM8K), solo metricas de fidelidad distribucional KLD-11.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto muy reciente o poco adoptado; conviene validar su estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Micrinf (GitHub): https://github.com/Micrinf/micrinf
- Documentacion CUDA de Micrinf: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Edicion Mac 1.9bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Edicion CUDA 2.5bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Edicion CUDA 3.8bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
