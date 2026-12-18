# johnlockejrr/Dark-Frost-35B-ht4-HGN

## Resumen

Dark-Frost-35B-ht4-HGN es una cuantizacion en formato nativo Halogen (`.hgn`) del modelo Blackfrost-AI/Dark-Frost-35B, un derivado experimental de Qwen/Qwen4-35B-A3B (MoE de 35B parametros totales y 3B activos, con 1M de contexto). El pack ha sido generado por el usuario johnlockejrr mediante la herramienta `bf16-to-hgn 0.1.0` en perfil HT4 con codebook `pk16` (trellis-coded a 4 bits por peso), pensado para ejecutarse en `halogen-flash-server` sobre AMD Strix Halo (`gfx1151`).

El modelo base Dark-Frost-35B es un ajuste experimental de capa 1 (PLE-tuned) sobre Qwen4-35B-A3B, orientado a trabajo de ciberseguridad autorizado, OSINT e inteligencia de amenazas, con un perfil de rechazo reducido respecto a su hermano Cyber-Frost-35B. El pack incluye checkpoint principal, tabla n-gram para la capa PLE, drafter v2 para decodificacion especulativa y torre de vision opcional.

Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de 1M en hardware AMD integrado (Ryzen AI / Radeon) mediante un stack de inferencia especifico (Halogen), a costa de perder compatibilidad con Transformers, vLLM y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mezcla de expertos), `qwen4_moe` |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens (segun model card del base) |
| Tipos de cuantizacion | HT4 (4 bits/peso, trellis-coded, codebook id 3 `pk16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF, etc.) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token, contexto nativo de 1M tokens, torre de vision y MTP (multi-token prediction) intactos. Sobre esa base, Blackfrost-AI aplico un ajuste experimental de "Layer-1 PLE" (capa de lookup n-gram) de aproximadamente 21M de parametros; el resto de componentes (expertos enrutados, MTP, vision, shards n-gram) permanecen byte-identicos al stock segun la model card del base.

La conversion a Halogen HT4 se realizo con `bf16-to-hgn 0.1.0` (CUDA) usando la politica `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El trunk y los expertos enrutados se codifican con trellis a 4 bits/peso; la tabla n-gram (20,5 GB) se lee a traves de cache de fichero y no se mantiene completamente residente. El pack incorpora un drafter v2 (510 MB) para decodificacion especulativa estilo MTP, distinto del DFlash2 BF16 de Cyber-Frost (que solo funciona en stacks Basalt/SGLang/vLLM). No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento multi-paso; la model card recomienda `reasoning_effort="xhigh"`.
- Capacidades de codigo y matematicas heredadas de Qwen4-35B-A3B (no se detallan benchmarks especificos en este pack).
- Vision: torre de vision opcional (`qwen4-35b-a3b-vision.hgn`, 893 MB, requiere halogen 0.22.2+).
- Decodificacion especulativa mediante drafter v2 (requiere halogen 0.22.4+).
- Perfil de rechazo reducido orientado a tareas de ciberseguridad autorizada, OSINT e inteligencia de amenazas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling y modo agente: no disponible de forma explicita en la model card.

## Casos de uso

- Analisis de amenazas y OSINT: el modelo esta ajustado para trabajo de inteligencia de amenazas con un perfil de rechazo bajo (94,81% de no-rechazo en la suite de 443 del autor base), adecuado para resumir informes, correlacionar indicadores y redactar hipotesis en flujos de investigacion autorizados.
- Asistencia en respuesta a incidentes: con 1M de contexto puede ingerir logs extensos, dumps de configuracion o transcripciones de triaje y mantener coherencia entre turnos sin truncar.
- Ejecucion local en hardware AMD Strix Halo: el pack esta disenado para `halogen-flash-server` sobre `gfx1151`, permitiendo inferencia privada en Ryzen AI / Radeon sin depender de GPU NVIDIA ni de la nube.
- Analisis de documentos largos con vision: la torre de vision opcional permite procesar capturas, diagramas de red o PDFs escaneados junto con texto en el mismo contexto de 1M tokens.
- Prototipado de agentes de ciberseguridad: el drafter v2 acelera la generacion en bucles multi-paso, util en tareas de reconocimiento iterativo o generacion de reglas de deteccion.
- Investigacion sobre cuantizacion trellis-coded: el pack sirve como referencia reproducible (hashes SHA-256 publicados, manifiesto de conversion) para estudiar el impacto de HT4/pk16 frente a BF16 en un MoE de 35B.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al modelo base BF16 (Blackfrost-AI/Dark-Frost-35B) y no han sido re-medidos sobre este pack HGN, segun indica la propia model card.

| Benchmark | Resultado (base BF16) | Notas |
|---|---|---|
| STEM-922 | 89,70% (827/922) | Supera al stock Qwen4-35B-A3B segun el autor |
| Suite de no-rechazo (443) | 94,81% | 5,19% de rechazo |
| Cyber-10 | 10/10 | Suite de ciberseguridad del autor |

No se han publicado resultados de benchmarks especificos para este pack Halogen HT4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint principal ocupa 18,4 GB en disco; la tabla n-gram 20,5 GB se lee por cache de fichero (no residente completa); drafter v2 510 MB; torre de vision 893 MB. El repo total pesa 40,3 GB.
- GPU objetivo: AMD Strix Halo (`gfx1151`), es decir, Ryzen AI Max / Radeon integrada con ROCm.
- Compatibilidad con GPU NVIDIA (A100, H100, RTX 4090): no disponible; el formato `.hgn` esta orientado al stack Halogen sobre ROCm.
- Cabe en GPU de consumo: si, en equipos Strix Halo con memoria unificada; no se especifican requisitos para GPUs de consumo NVIDIA.
- Opciones de despliegue: exclusivamente `halogen-flash-server` (0.22.0+; drafter v2 requiere 0.22.4+; vision requiere 0.22.2+). No carga en Transformers, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dark-Frost-35B-ht4-HGN (este) | 35B MoE / 3B activos | 1M | Halogen `.hgn` HT4 | Apache-2.0 | Solo halogen-flash-server, AMD Strix Halo |
| Blackfrost-AI/Dark-Frost-35B | 35B MoE / 3B activos | 1M | BF16 safetensors | Apache-2.0 | Modelo base, PLE-tuned experimental |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B MoE / 3B activos | 1M | Halogen HT4 | Apache-2.0 | Mismo layout HT4/pk16, sin ajuste PLE de Dark-Frost |
| Qwen/Qwen4-35B-A3B | 35B MoE / 3B activos | 1M | safetensors | Apache-2.0 | Modelo stock de referencia |

## Limitaciones y advertencias

- El ajuste Layer-1 PLE es de nivel investigacion ("research-grade"); la propia model card advierte de su caracter experimental.
- El perfil de rechazo reducido (5,19% en la suite del autor) implica mayor probabilidad de generar contenido sensible; requiere controles de politica a nivel de aplicacion y uso exclusivamente legal y autorizado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un MoE de 3B activos con contexto muy largo, conviene validar salidas en tareas criticas.
- El formato `.hgn` no es portable: no funciona en Transformers, vLLM, llama.cpp ni Ollama, lo que limita su integracion en pipelines estandar.
- Dependencia de versiones concretas de `halogen-flash-server` (0.22.0+, 0.22.4+ para drafter v2, 0.22.2+ para vision).
- Idiomas soportados no documentados en este pack.
- El drafter v2 es incompatible con stacks Basalt/SGLang/vLLM; el DFlash2 BF16 de Cyber-Frost no sirve para este modelo.
- Licencia Apache-2.0 permite uso comercial, pero el caracter experimental y el ajuste de rechazo reducido trasladan al desplegador la responsabilidad sobre el uso.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/johnlockejrr/Dark-Frost-35B-ht4-HGN
- Modelo base Dark-Frost-35B: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Hermano Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo stock Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack HT4 de referencia (peonist): https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Servidor de inferencia Halogen: https://github.com/peonist-ai/halogen-flash-server
- Apoyo al autor del pack: https://ko-fi.com/johnlockejrr
