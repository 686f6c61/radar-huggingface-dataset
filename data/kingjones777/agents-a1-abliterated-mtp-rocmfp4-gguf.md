# kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

Agents-A1-Abliterated-MTP-ROCmFP4-GGUF es un repositorio de cuantizaciones GGUF del modelo Agents-A1 de InternScience (35B-A3B, Mixture of Experts), en su variante abliterada de huihui-ai y con un bloque de Multi-Token Prediction (MTP) injertado a partir del trabajo de SC117. El autor del repositorio, kingjones777, aporta el injerto del bloque MTP, la escalera de cuantizacion ROCmFP4/ROCmFPX, el empaquetado dual HIP/Vulkan y las mediciones sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, Strix Halo).

El problema que resuelve es concreto: el checkpoint original `InternScience/Agents-A1` no incluye capa MTP, por lo que ninguna build abliterada podia usar decodificacion especulativa. Aqui el bloque MTP se injerta en BF16 antes de cuantizar y alcanza una tasa de aceptacion de 0,963 (longitud media aceptada de 3,44 sobre 4), lo que supone un +19,0 % en Vulkan y un +20,0 % en ROCm.

Es relevante ahora porque ofrece un MoE de 35,5 B parametros totales ejecutable en un equipo AMD de 128 GB de memoria unificada, con hasta 131.072 tokens de contexto y velocidades medidas de 1703,8 tok/s en preprocesado de prompt y 86,7 tok/s en generacion. Tiene dos advertencias importantes: el modelo es "uncensored" (abliterado) y, con el modo thinking activado, devuelve campo `content` vacio en la mayoria de prompts no de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer con bloque MTP; capas recurrentes y shared experts segun la model card |
| Parametros totales | 35.505.251.456 (~35,5 B) |
| Parametros activos | 3 B (denominacion 35B-A3B del autor) |
| Longitud de contexto | Hasta 131.072 tokens (flag `--context 131072` en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 4,25-4,5 bits; ROCmFPX 6,5 bits y 8,25 bits; Q4_0; Q6_K; Q8_0; BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Ficheros publicados (el repo ocupa 122,2 GB):

| Fichero | Bits/peso medio | Tamano |
|---|---:|---:|
| `Agents-A1-Uncensored-MTP-Q4_0_ROCMFP4_STRIX_LEAN.gguf` | 4,32 | 19,19 GB |
| `Agents-A1-Uncensored-MTPq8-Q4_0_ROCMFP4_STRIX_LEAN.gguf` | 4,42 | 19,63 GB |
| `Agents-A1-Uncensored-MTP-Q4_0_ROCMFP4_COHERENT.gguf` | 4,58 | 20,32 GB |
| `Agents-A1-Uncensored-MTP-Q6_0_ROCMFPX_LEAN.gguf` | 6,52 | 28,92 GB |
| `Agents-A1-Uncensored-MTP-Q6_0_ROCMFPX_AGENT.gguf` | 7,47 | 33,16 GB |
| `mmproj-Agents-A1-Abliterated-BF16.gguf` | BF16 | 0,9 GB |

Los routers permanecen en FP32 en todas las variantes. ROCmFP4 es un formato de 4 bits pensado para GPU AMD: 4,25 bits por peso con una escala por cada 32 pesos y 4,5 bits por peso con dos escalas por cada 32 pesos. Hugging Face no reconoce todavia esos tipos de tensor, por lo que la etiqueta automatica del Hub puede mostrar cifras distintas.

## Arquitectura y entrenamiento

Modelo de mezcla de expertos de 35,5 B parametros totales con 3 B activos por token, etiquetado como `moe` en el repositorio y con capas recurrentes, shared experts y routers en FP32. El autor no documenta la arquitectura interna completa del checkpoint original; se limita a indicar que la variante abliterada procede de huihui-ai y que el bloque MTP se extrae de la build APEX de SC117. Sobre el entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay datos en la informacion disponible.

Las innovaciones tecnicas son de ingenieria de infraestructura, no de preentrenamiento. El bloque MTP se injerta a precision BF16 sobre el checkpoint original, que no incluye capa MTP, y despues se cuantiza el conjunto completo. Los ficheros son de doble backend: el mismo binario de Super Roc sirve tanto por HIP (ROCm) como por Vulkan, seleccionando el backend en tiempo de ejecucion con un flag en vez de recompilar. Adicionalmente, la cuantizacion ROCmFP4/ROCmFPX se aplica de forma diferenciada por tipo de tensor (senales de expertos, atencion, cabezal de draft integrado, capas recurrentes, shared experts, head de salida y embedding de entrada).

## Capacidades

- Generacion de texto conversacional en un pipeline `text-generation` con tag `conversational`.
- Codigo: el autor reporta una medicion especifica de generacion de codigo (123,5 tok/s de media sobre 6 prompts).
- Razonamiento con modo thinking togglable mediante `chat_template_kwargs.enable_thinking`, desactivado por defecto en el comando recomendado (`--think off`).
- Decodificacion especulativa con el bloque MTP integrado: tasa de aceptacion 0,963 y longitud media aceptada de 3,44 sobre 4.
- Capacidad multimodal de imagen mediante el proyector `mmproj-Agents-A1-Abliterated-BF16.gguf` (el autor indica que la comprobacion de imagen paso con el drafter cargado en la release 0.22.8).
- Comportamiento "uncensored" (los filtros de rechazo fueron abliterados sobre el modelo base).
- Idiomas soportados: no disponible.
- Soporte de tool calling y agentes multi-paso: no documentado en la informacion disponible, aunque el nombre del modelo base y la configuracion `--context 131072` sugieren un uso previsto en tareas de agente; no hay confirmacion explicita en la ficha.

## Casos de uso

- Inferencia local de un MoE de 35 B en un AMD Strix Halo de 128 GB: con los ficheros Q4_0 ROCmFP4 (19-20 GB) el modelo cabe holgadamente en memoria unificada y deja espacio para el contexto de 131.072 tokens. Es el escenario para el que se empaqueta este repositorio.
- Generacion de codigo en estacion de trabajo: el autor reporta 123,5 tok/s en generacion de codigo con el drafter MTP activo, lo que permite autocompletado interactivo en editor sobre una iGPU sin GPU discreta.
- Servicio OpenAI-compatible local (`--served-model-name agents-a1`) con Super Roc: permite conectar clientes y frameworks existentes contra `127.0.0.1:8080` sin adaptadores adicionales.
- Despliegue de un asistente sin filtros de contenido: al estar abliterado, es apto para evaluacion de modelos, investigacion sobre alineacion o tareas creativas con contenido sensible, siempre dentro del marco legal aplicable.
- Analisis de imagenes con texto largo: combinando `--mmproj mmproj-Agents-A1-Abliterated-BF16.gguf` con la ventana de 131.072 tokens se pueden pasar documentos escaneados o capturas extensas junto a prompts largos.
- Despliegue en GPU AMD RDNA 3, RDNA 3.5 y RDNA 4 mediante la build de vista previa `amd-preview-1`: valido para equipos con menos memoria que pueden descargar parte de las capas a memoria de sistema, aceptando una velocidad menor.
- Experimentacion con cuantizacion de 4 bits no estandar: el repositorio sirve como referencia reproducible para medir ROCmFP4 frente a Q6_0 ROCmFPX en el mismo MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica mediciones de rendimiento en su motor Super Roc (release 0.22.8, 2026-12-13), sobre Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4:

| Medicion | Fichero MTPq8 con drafter | Fichero anterior sin drafter |
|---|---:|---:|
| Preprocesado de prompt, 1566 tokens | 1703,8 tok/s | 1808,1 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 86,7 tok/s | 75,9 tok/s |
| Generacion de codigo, 6 prompts, hasta 256 tokens, media | 123,5 tok/s | no disponible |

Mejora atribuida al bloque MTP: +19,0 % en Vulkan y +20,0 % en ROCm, con tasa de aceptacion de 0,963 y longitud media aceptada de 3,44 de 4.

## Requisitos de hardware

- VRAM/memoria: entre 19,2 GB (Q4_0 ROCmFP4 STRIX_LEAN, 4,32 bits/peso) y 33,2 GB (Q6_0 ROCmFPX AGENT, 7,47 bits/peso). El proyector multimodal anade 0,9 GB en BF16.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) con memoria unificada de 128 GB, plataforma sobre la que estan medidas las velocidades.
- Compatibilidad adicional: vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas todavia.
- GPU NVIDIA: la ficha no menciona soporte CUDA para esta build dual HIP/Vulkan; no disponible.
- Opciones de despliegue: Super Roc 0.22.8 (motor del autor, backends HIP y Vulkan en un mismo binario). Otros motores GGUF (llama.cpp, Ollama, vLLM, TGI) no estan documentados como soportados para ROCmFP4/ROCmFPX en esta informacion.
- Latencia y throughput: 1703,8 tok/s en prompt de 1566 tokens y 86,7 tok/s de generacion con drafter; 123,5 tok/s en generacion de codigo.
- Si una GPU tiene menos memoria que el modelo, se pueden mantener algunas capas en memoria de sistema a costa de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Agents-A1-Abliterated-MTP (este repo) | 35,5 B totales / 3 B activos | 131.072 | 1703,8 tok/s prompt, 86,7 tok/s generacion (Strix Halo) | Apache 2.0 | GGUF (ROCmFP4/ROCmFPX, Q4_0, Q6_K, Q8_0) |
| InternScience/Agents-A1 | 35,5 B totales / 3 B activos | no disponible | no disponible | no disponible en este documento | safetensors (checkpoint original, sin capa MTP) |
| huihui-ai/Huihui-Agents-A1-abliterated-GGUF | 35,5 B totales / 3 B activos | no disponible | no disponible | no disponible en este documento | GGUF, sin bloque MTP injertado |
| SC117/Agents-A1-Uncensored-MTP-APEX-GGUF | 35,5 B totales / 3 B activos | no disponible | no disponible | no disponible en este documento | GGUF con MTP, orientado a otras plataformas |

No hay en la informacion proporcionada benchmarks comparativos entre estas cuatro variantes mas alla del control-arm sin drafter que reporta el propio autor.

## Limitaciones y advertencias

- Modo thinking problematico: con el razonamiento activado, el modelo devuelve campo `content` vacio en la mayoria de prompts que no sean de codigo, porque no deja de razonar dentro de un presupuesto de tokens razonable. El checkpoint upstream sin abliterar falla exactamente igual. El autor recomienda fijar `enable_thinking: false`.
- Modelo abliterado y "uncensored": se han eliminado los filtros de rechazo, por lo que puede producir contenido sensible sin aviso. No es adecuado para productos finales expuestos a usuarios sin capa de moderacion propia.
- Riesgo de alucinacion: no se publican mediciones de factualidad, veracidad ni benchmarks de alucinacion en esta informacion. Al ser un checkpoint modificado y cuantizado a 4 bits, el riesgo no es medible con los datos aportados.
- Licencia: Apache 2.0, permisiva y compatible con uso comercial, pero la responsabilidad sobre el contenido generado por la variante abliterada recae en el desplegador.
- Idiomas: la informacion no documenta que idiomas soporta.
- Compatibilidad de formatos: ROCmFP4 y ROCmFPX no son reconocidos por Hugging Face ni, presumiblemente, por motores GGUF genericos; el uso practico parece restringido a Super Roc.
- Cuantizacion agresiva a 4,25-4,58 bits/peso: aunque los routers permanecen en FP32, no hay evaluciones de perdida de calidad respecto al BF16.
- Vista previa en otras GPU AMD: no hay cifras de rendimiento ni garantia de funcionamiento en RDNA 3, 3.5 y 4; el autor pide reportes en el issue #4 del repositorio del motor.
- El repositorio pesa 122,2 GB: es necesario descargar solo el fichero GGUF que se vaya a usar, no el conjunto completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue para reportes de compatibilidad en GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Modelo base: https://huggingface.co/InternScience/Agents-A1
- Abliteracion de origen: https://huggingface.co/huihui-ai/Huihui-Agents-A1-abliterated-GGUF
- Bloque MTP de origen: https://huggingface.co/SC117/Agents-A1-Uncensored-MTP-APEX-GGUF
- Perfil del autor de la abliteracion: https://huggingface.co/huihui-ai
