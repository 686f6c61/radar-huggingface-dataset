# mando2222/moss-image

## Resumen

MOSS-Image es un modelo de difusion de texto a imagen basado en flow-matching desarrollado originalmente por OpenMOSS-Team. Esta ficha corresponde al port comunitario de `mando2222`, que adapta el modelo base `OpenMOSS-Team/MOSS-Image-Base` para ejecutarse en hardware Tenstorrent Blackhole p150 mediante la libreria `ttnn` (TT-Metalium), sin depender de tt-metal fuente ni de vLLM.

El modelo combina un DiT (Diffusion Transformer) de aproximadamente 5.000 millones de parametros con arquitectura single-stream in-context de 42 capas, un codificador de texto hibrido Qwen3.5-9B Gated-DeltaNet y un decodificador VAE FLUX.2 small. Se empaqueta como un bundle "thin" de `tt-dit-server` (formato v6) que expone una API HTTP compatible con el endpoint `/v1/images/generations` de OpenAI.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos de difusion de gran tamano en aceleradores Tenstorrent mediante tensor-parallel entre 2 chips Blackhole, logrando aproximadamente 52 s para una imagen 1024x1024 con 50 pasos de denoising, unas 3,8 veces mas rapido que la ruta single-chip en bf16. Es un bring-up experimental de la comunidad, no verificado por Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching DiT (single-stream in-context, 42 capas) + codificador de texto Qwen3.5-9B Gated-DeltaNet hibrido + VAE FLUX.2 small |
| Parametros totales | ~5B (DiT) segun la model card; total del pipeline no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin ventana de contexto de tokens) |
| Tipos de cuantizacion | Solo bf16; no hay build cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | bf16; bundle thin de tt-model (pesos ~26 GB); no disponible el formato exacto de fichero |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de difusion por flow-matching con un backbone DiT de 42 capas y arquitectura single-stream in-context, de aproximadamente 5.000 millones de parametros. El texto se codifica con un encoder hibrido Qwen3.5-9B Gated-DeltaNet, y las imagenes latentes se decodifican con el VAE de FLUX.2 small. El port a Tenstorrent implementa tensor-parallel del DiT sobre una malla `1×2` FABRIC_1D de dos chips Blackhole p150, con una ruta de atencion fusionada qkv-head y una configuracion de programa flash-SDPA.

No se han publicado en la informacion disponible detalles sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo etapas de RLHF o DPO. El port comunitario mantiene los pesos en bf16 y ejecuta en `ttnn==0.80.0`; el VAE se decodifica en dispositivo por defecto (PCC 0.99994 frente al decodificador fp32 de diffusers a 256² y 512², y 1.0000 a 1024² y 1344×768 no cuadrada).

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resoluciones configurables (256², 512², 1024², 1344×768 no cuadrada).
- Control de layout mediante prompts estructurados en JSON propios de MOSS-Image.
- Control reproducible con `seed`, `height`, `width` y `num_inference_steps`.
- API HTTP asincrona con jobs (`/generate`, `/jobs/{id}`, `/images/{id}.png`) y endpoint bloqueante OpenAI-compatible (`/v1/images/generations`).
- Decodificacion VAE en dispositivo (opcionalmente forzable a host fp32 con `MOSS_VAE_DEVICE=0`).
- Ejecucion configurable en 1, 2 o 4 chips Blackhole mediante la variable de entorno `MOSS_MESH`.
- Endpoint `/health` que reporta `mesh_shape` activo.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision de entrada (es un modelo generativo de imagen, no multimodal de entrada).

## Casos de uso

- Generacion de ilustraciones bajo demanda: el modelo produce imagenes 1024x1024 en ~52 s en configuracion 2-chips, adecuado para pipelines de generacion por lotes en entornos de investigacion.
- Prototipado de assets graficos en entornos con hardware Tenstorrent: permite validar flujos de difusion en Blackhole sin depender de GPU convencionales.
- Investigacion sobre portabilidad de modelos de difusion: sirve como referencia para estudiar el rendimiento de tensor-parallel y flash-SDPA en mallas FABRIC_1D.
- Generacion controlada por layout: usando prompts JSON estructurados de MOSS-Image se pueden encajar elementos en posiciones determinadas, util para maquetacion automatizada.
- Evaluacion comparativa de calidad numérica: la PCC frente a referencia (0.99735 end-to-end a 256²/4 pasos) permite verificar fidelidad de port en pipelines de CI.
- Servicio interno de generacion de imagenes via API HTTP compatible con OpenAI: integrable con clientes existentes que apuntan a `/v1/images/generations`.
- Reproduccion determinista de imagenes fijando `seed`, util para auditoria y comparacion de configuraciones (1x1, 1x2, 1x4).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PCC end-to-end vs referencia CPU (256², 4 pasos) | 0,99735 |
| PCC `last_hidden_state` del text encoder vs HF | 0,9997 |
| PCC forward completo 42 capas del DiT vs referencia | 0,99986 |
| PCC VAE dispositivo vs host fp32 (256² y 512²) | 0,99994 |
| PCC VAE dispositivo vs host fp32 (1024² y 1344×768) | 1,0000 |
| Latencia 256² / 4 pasos (single chip) | ~25 s |
| Latencia 1024² / 50 pasos (single chip) | ~235 s |
| Latencia warm serve, 256² / 4 pasos | ~12,5 s |
| Decode VAE 1024² (dispositivo vs host) | ~1,4 s vs ~6,6 s |
| Aceleracion 2-chip vs single-chip bf16 | ~3,8x |
| Aceleracion vs port de referencia original | ~4,5x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: 2 tarjetas Tenstorrent Blackhole p150 en malla `1×2` FABRIC_1D; configurable a 1 chip o 4 chips (`MOSS_MESH=1x1`, `1x2`, `1x4`).
- Firmware y driver de Blackhole requeridos; SFPI se autoaprovisiona en el primer serve (requiere red una vez). En hosts aireados hay que preinstalar `<ttnn>/runtime/sfpi`.
- VRAM: no aplica (no es GPU); los pesos en bf16 ocupan ~26 GB y se almacenan en la cache hermética del bundle.
- No cabe en GPU consumer (A100, H100, RTX 4090): el despliegue es exclusivamente sobre Tenstorrent Blackhole.
- Opciones de despliegue: `tt-model pull mando2222/moss-image` y `tt-model serve mando2222/moss-image` (ASGI/uvicorn en :8000). No soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~52 s para 1024²/50 pasos en 2 chips (configuracion por defecto); ~235 s para 1024²/50 pasos en 1 chip; ~25 s para 256²/4 pasos en 1 chip.
- Requires `ttnn==0.80.0`; no hace falta instalar tt-metal en el host.

## Comparativa con modelos similares

| Modelo | Parametros (backbone) | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image (port TTNN) | ~5B DiT + Qwen3.5-9B encoder | Resoluciones hasta 1344×768 | PCC 0,99735 vs ref; ~52 s/1024² en 2 chips | Apache 2.0 | Hugging Face (`mando2222/moss-image`) |
| OpenMOSS-Team/MOSS-Image-Base | ~5B DiT + Qwen3.5-9B encoder | igual | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| FLUX.2 small (VAE reutilizado) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye benchmarks ni especificaciones detalladas de los modelos alternativos para una comparacion numerica rigurosa.

## Limitaciones y advertencias

- Estado experimental: bring-up comunitario, no verificado por Tenstorrent; el empaquetado `tt-model package-thin` (v6) es BETA aguas arriba.
- Solo bf16; no existe build cuantizado, lo que incrementa el consumo de memoria del bundle (~26 GB) y limita el despliegue a entornos con capacidad suficiente.
- La primera ejecucion requiere red para descargar SFPI y los pesos; en entornos aislados hay que preaprovisionar ambos.
- El arranque de una malla requiere resetear los dies (`tt-smi -r <dies>`) para evitar fallos en el handshake ethernet; `run.sh` no realiza el reset automaticamente.
- Los resultados de rendimiento publicados son para una configuracion concreta (Blackhole p150 node4, `ttnn==0.80.0`, bf16); pueden variar segun topologia y carga.
- Riesgo de alucinacion visual: como modelo de difusion, no hay garantia de fidelidad literal al prompt mas alla de la evaluacion cualitativa.
- No hay informacion sobre sesgos, cobertura idiomatica del prompt ni restricciones especificas de contenido.
- Licencia Apache 2.0 declarada, pero la disponibilidad de uso comercial del port comunitario depende de la licencia y condiciones del modelo base `OpenMOSS-Team/MOSS-Image-Base`, no detalladas en la informacion disponible.
- No es un modelo de lenguaje: no ofrece tool calling, agentes ni razonamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mando2222/moss-image
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio del gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- API_SPEC.md y detalles adicionales: pestana Discussions del repositorio del modelo en Hugging Face (referenciado en la model card).
