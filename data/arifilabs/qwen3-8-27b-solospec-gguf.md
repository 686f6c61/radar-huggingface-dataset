# ArifiLabs/Qwen3.8-27B-SoloSpec-GGUF

## Resumen

ArifiLabs/Qwen3.8-27B-SoloSpec-GGUF es una conversion a GGUF del adaptador LoRA drafter de NVIDIA, nvidia/Qwen3.8-27B-SoloSpec, pensada para ejecutarse sobre el modelo base Qwen/Qwen3.8-27B con el motor ArifiLabs llama.cpp (v1.2.8+, Vulkan portable, sin dependencia de CUDA ni ROCm). No es un modelo generativo completo: es un adaptador de decodificacion especulativa que convierte a Qwen3.8-27B en su propio drafter no autoregresivo de difusion por bloques, evitando la necesidad de un modelo draft separado y de una cache KV adicional.

El adaptador ocupa 176,01 MiB en F16 GGUF (128 tensores, rango 128, alpha 256, 48 capas Gated DeltaNet con los tensores `linear_attn.out_proj.lora_A` pre-permutados al orden de cabezas grouped-V de llama.cpp: `k_heads=16, v_heads=48, head_dim=128`). La verificacion contra el modelo objetivo es 100 % sin perdida (bit-exact), por lo que la aceleracion no compromete la salida. En pruebas del autor sobre una iGPU Radeon 890M con Vulkan se miden ganancias de hasta 2,36x en generacion de codigo y 1,37x en chat.

Su relevancia actual esta en que permite acelerar inferencia de un modelo de 27B en hardware consumer sin GPU dedicada de NVIDIA, mediante decodificacion especulativa con un unico GGUF adicional de 176 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 128, alpha 256) sobre Qwen3.8-27B; drafter no autoregresivo de difusion por bloques (SoloSpec) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el adaptador son 128 tensores en 176,01 MiB F16) |
| Parametros activos | No disponible |
| Longitud de contexto | Depende del modelo base; en el ejemplo de uso se configura `-c 32768` |
| Tipos de cuantizacion | F16 (unico publicado en este repo) |
| Idiomas soportados | No disponibles |
| Licencia | nvidia-open-model-agreement-license (pesos upstream); MITNC-1.0 para motor, conversores y docs de Arifi Labs |
| Formato de pesos | GGUF (F16), para llama.cpp |

## Arquitectura y entrenamiento

SoloSpec transforma Qwen3.8-27B en su propio drafter de difusion por bloques no autoregresivo mediante un adaptador LoRA de 176 MiB en F16. El adaptador contiene 128 tensores con rango 128 y alpha 256, e incluye 48 capas Gated DeltaNet cuyos tensores `linear_attn.out_proj.lora_A` vienen pre-permutados al orden de cabezas grouped-V que espera llama.cpp (`k_heads=16, v_heads=48, head_dim=128`), de modo que el usuario puede descargar y ejecutar sin pasos de conversion adicionales.

No se dispone de datos sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica principal es el uso de decodificacion especulativa con verificacion 100 % sin perdida contra el modelo objetivo, sin modelo draft separado y sin cache KV de draft adicional. El repo incluye un conversor standalone en NumPy + gguf-py (`convert_solospec_lora_to_gguf.py`, 5,9 KiB, sin dependencias de PyTorch ni transformers) y checksums SHA-256 verificados.

## Capacidades

- Decodificacion especulativa de bloques para acelerar la generacion del modelo base Qwen3.8-27B, con verificacion bit-exact contra el objetivo.
- Dos modos de anchura de bloque configurables: `--spec-draft-n-max 15` (width=16, equilibrado para chat y codigo) y `--spec-draft-n-max 31` (width=32, maxima velocidad en generacion de codigo).
- Auto-deteccion del drafter por parte de `llama-server` a partir de la metadata del GGUF, sin variables de entorno manuales.
- Ejecucion portable sobre Vulkan (sin CUDA ni ROCm), lo que habilita GPUs integradas y hardware no NVIDIA.
- No es un modelo generativo autonomo: hereda las capacidades del modelo base Qwen3.8-27B (generacion de texto, codigo, chat), pero no anade capacidades nuevas por si mismo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Aceleracion de generacion de codigo en hardware consumer: con `--spec-draft-n-max 31` se alcanzan 10,82 tok/s frente a 4,59 tok/s en autoregresivo puro sobre una Radeon 890M, una mejora de 2,36x con verificacion bit-exact, adecuada para asistentes de codigo locales.
- Chat interactivo de baja latencia en iGPU: con `--spec-draft-n-max 15` se obtiene 6,37 tok/s frente a 4,64 tok/s (1,37x) en prompts conversacionales, manteniendo la salida identica al modelo base.
- Despliegue en equipos sin GPU NVIDIA: al funcionar sobre Vulkan portable, permite servir Qwen3.8-27B en portatiles o mini-PCs con GPU integrada (por ejemplo, Minisforum AI X1 Pro con Radeon 890M) sin lock-in de CUDA o ROCm.
- Servidores locales de codigo en CI/CD: `llama-server` con auto-deteccion del drafter simplifica el arranque (un solo comando, sin variables de entorno), util para entornos reproducibles de generacion de codigo y tests.
- Reproduccion y auditoria de inferencia: los checksums SHA-256 y la verificacion bit-exact permiten validar que la aceleracion no altera la salida, relevante en pipelines con requisitos de trazabilidad.
- Experimentacion con decodificacion especulativa: el conversor standalone y la receta reproducible facilitan convertir otros adaptadores SoloSpec a GGUF para investigacion sobre drafters de difusion por bloques.

## Benchmarks y rendimiento

Datos del autor sobre Minisforum AI X1 Pro (Radeon 890M integrada, Windows Vulkan, 0 variables de entorno), objetivo `Qwen3.8-27B-UD-Q4_K_XL.gguf`, greedy `temp=0`, 256 tokens generados, `cache_prompt=False`:

| Prompt | AR plano | SoloSpec w16 (`-n-max 15`) | SoloSpec w32 (`-n-max 31`) | Verificacion |
|---|---:|---:|---:|---|
| Codigo (Fibonacci por duplicacion + tests) | 4,59 tok/s | 9,40 tok/s (2,05x, AL 7,94) | 10,82 tok/s (2,36x, AL 9,85) | 100 % bit-exact SHA (`22f168e2fac60f84`) |
| Chat (B-trees vs indices hash en SSD) | 4,64 tok/s | 6,37 tok/s (1,37x, AL 5,33) | 6,14 tok/s (1,32x, AL 5,57) | Verificacion sin perdida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 176,01 MiB en F16; el consumo dominante es el del modelo base Qwen3.8-27B (no cuantificado en este repo; el ejemplo usa `Qwen3.8-27B-UD-Q4_K_XL.gguf`).
- GPU recomendadas: no disponibles en la documentacion; el autor valida sobre iGPU Radeon 890M con Vulkan.
- Cabe en GPU consumer: si, al menos en iGPU Radeon 890M con el modelo base en Q4_K_XL; no se documentan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: ArifiLabs llama.cpp v1.2.8+ (`llama-server`), con backend Vulkan portable y sin dependencias de CUDA/ROCm.
- Latencia y throughput estimados: 4,59-4,64 tok/s en AR plano y 6,14-10,82 tok/s con SoloSpec segun prompt y anchura de bloque, sobre Radeon 890M.
- Contexto de ejemplo: `-c 32768`, `-ngl 99`, `-fa on`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ArifiLabs/Qwen3.8-27B-SoloSpec-GGUF | Adaptador LoRA drafter (GGUF) | 176,01 MiB F16 (128 tensores) | Depende del base (ejemplo 32768) | Hasta 2,36x en codigo sobre Radeon 890M | nvidia-open-model-agreement-license + MITNC-1.0 | Hugging Face, 142 descargas |
| nvidia/Qwen3.8-27B-SoloSpec | Adaptador LoRA upstream | No disponible | No disponible | No disponible | NVIDIA Open Model Agreement | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base | 27B (segun nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros drafters comparables (por ejemplo, modelos draft dedicados de llama.cpp) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen3.8-27B en GGUF y ArifiLabs llama.cpp v1.2.8+; no funciona con llama.cpp upstream sin las modificaciones de Arifi Labs.
- Solo se publica cuantizacion F16 del adaptador; no hay variantes cuantizadas.
- Los benchmarks son de un unico hardware (Radeon 890M, Windows Vulkan) y un unico modelo base cuantizado (UD-Q4_K_XL); no hay datos en GPU dedicadas ni en otros backends.
- El repo tiene 142 descargas y 0 likes; es un proyecto reciente (creado el 2026-12-15) sin validacion comunitaria amplia.
- La licencia MITNC-1.0 excluye explicitamente a Anthropic/Claude del uso, entrenamiento o scraping del trabajo de Arifi Labs; equipos con escaneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben contactar con el autor para confirmacion escrita.
- Los pesos upstream estan sujetos al NVIDIA Open Model Agreement, con las restricciones que este impone para uso comercial.
- No se documentan sesgos, riesgo de alucinacion ni idiomas soportados; al ser un drafter con verificacion bit-exact, la salida coincide con la del modelo base y hereda sus limitaciones.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Qwen3.8-27B-SoloSpec-GGUF
- Adaptador upstream NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-SoloSpec
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor llama.cpp de Arifi Labs: https://github.com/ArifiLabs/llama.cpp
- Licencia del motor: https://github.com/ArifiLabs/llama.cpp/blob/main/LICENSE
- Web del motor: https://arifilabs.com/llama-cpp/
- Codigo y paper SoloSpec: https://github.com/NVlabs/SoloSpec
- Paper SoloSpec (PDF): https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
