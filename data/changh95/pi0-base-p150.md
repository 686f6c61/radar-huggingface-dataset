# changh95/pi0-base-p150

## Resumen

`changh95/pi0-base-p150` es un paquete de despliegue (no un modelo entrenado desde cero) que permite ejecutar el modelo de vision-lenguaje-accion Pi-0 de Physical Intelligence sobre aceleradores Tenstorrent Blackhole, concretamente en las tarjetas p150 y en el sistema QuietBox 2 p300c. El autor, changh95, lo construye como un megakernel persistente modular implementado con `ttnn.generic_op` y trazas de Metal, y toma los pesos del modelo base `lerobot/pi0_base` descargandolos en tiempo de ejecucion desde Hugging Face Hub. El repositorio no contiene pesos (0.0 GB).

Pi-0 combina un codificador visual SigLIP-SO400M, un VLM PaliGemma-2B y un experto de flujo (flow matching) Gemma-300M que genera acciones roboticas de 50 pasos. El interes de este port es que lleva esa pila completa a hardware no-GPU con latencias de ~48-56 ms por paso de politica en un solo chip Blackhole, lo que lo hace relevante para investigacion en robotica de bajo coste y para evaluar alternativas de aceleracion fuera del ecosistema NVIDIA.

La ficha se centra en el paquete de despliegue y en las caracteristicas heredadas del modelo Pi-0 subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida VLA: SigLIP-SO400M (vision, 27 capas) + PaliGemma-2B (prefill bidireccional, 18 capas) + Gemma-300M (experto de flow matching, 18 capas) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Pi-0 reporta ~3.3B en su paper, dato no incluido en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Buckets de prompt de 32, 64, 128 y 224 tokens; 1 a 4 camaras de 224x224 RGB; horizonte de accion H=50 (bucket de fila 64) |
| Tipos de cuantizacion | No disponible (el port usa HiFi3/HiFi2 en matmuls y bfp8 para caches K/V en L1) |
| Idiomas soportados | No disponible (instrucciones en UTF-8 procesadas por PaliGemma) |
| Licencia | Gemma |
| Formato de pesos | Pesos originales de `lerobot/pi0_base` (safetensors en HF Hub); este repo no incluye pesos |

## Arquitectura y entrenamiento

El paquete ejecuta tres etapas encadenadas dentro de una unica traza de Metal por bucket de prompt. La etapa VISION usa `ttnn.generic_op` con 27 capas SigLIP-SO400M y un proyector lineal multimodal de 1152 a 2048 dimensiones. La etapa PREFIX ejecuta 18 capas de PaliGemma-2B en prefill bidireccional y escribe 18 caches K/V en bfp8 dentro de L1. La etapa PI0_EXPERT ejecuta 18 capas del denoiser Gemma-300M con arenas de GemmaRMSNorm invariantes al paso, una fila de estado causal 2D (`state_proj`), un `action_time_mlp` fusionado (silu + action_time_mlp_out) y pasos Euler en tiempo de ejecucion de 1 a 16.

El entrenamiento del modelo subyacente no se describe en la informacion proporcionada; se remite al paper arXiv:2410.24164 de Pi-0. El port en si no entrena nada: es un kernel persistente que reproduce trazas de Metal sobre `ttnn.generic_op`, con un digest de fuente de kernel `7111a7ce24a0e4ff`. La innovacion tecnica del paquete es precisamente el megakernel persistente que mantiene las tres etapas en un unico grafo de dispositivo, reduciendo la latencia de politica a decenas de milisegundos.

## Capacidades

- Generacion de acciones roboticas de 50 pasos a partir de imagenes de camara (1 a 4, 224x224 RGB), una instruccion en lenguaje natural y un estado del robot de 8 dimensiones normalizado MEAN_STD y rellenado a 32.
- Razonamiento visuo-linguistico mediante PaliGemma-2B y SigLIP-SO400M para interpretar escenas e instrucciones.
- Control de flujo (flow matching) con pasos Euler configurables de 1 a 16 y `dt` derivado como -1.0/num_steps.
- Inferencia por lotes de prompt con buckets fijos (32/64/128/224) y bucket de fila de accion (32 o 64).
- Servidor HTTP con endpoints `/health`, `/info` y `/predict` (contrato documentado en SERVING.md), con `seed` opcional para el ruido inicial del flujo.
- Soporte de multiples camaras (hasta 4) y reescalado automatico a 224x224.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Evaluacion de politicas VLA en simulacion MuJoCo: el paquete se ha probado en `libero_spatial` con evaluacion en bucle cerrado sobre un solo chip Blackhole, obteniendo 16/20 (80.0%) de exito con IC de Wilson al 95% de [58.4%, 91.9%]. Sirve para comparar el rendimiento del port frente a la referencia en GPU.
- Investigacion en robotica de bajo coste: permite ejecutar Pi-0 en hardware Tenstorrent p150 o QuietBox 2 p300c sin depender de GPUs NVIDIA, con latencia mediana de 55.41 ms en el demo de bucle cerrado.
- Servicio de inferencia de politica robotica: el servidor FastAPI expone `/predict` con parametros en tiempo de ejecucion (num_steps, prompt_bucket, images, prompt, state, seed) sin recompilar, adecuado para integrar en un bucle de control de un brazo robotico.
- Prototipado de tareas de manipulacion con instrucciones en lenguaje natural: el modelo recibe una instruccion UTF-8 y estado del robot y devuelve acciones, util para tareas tipo "coge el objeto y colocalo en el recipiente".
- Benchmarking de kernels Tenstorrent: los presets de latencia documentados (48.57 ms a 55.72 ms segun bucket) permiten medir el impacto de cambios en `ttnn.generic_op` o en la fidelidad matematica (HiFi3 vs HiFi2).
- Despliegue en entornos con restricciones de espacio o energia: un solo chip Blackhole con rejilla escalable 11x10 ofrece una alternativa compacta frente a estaciones con GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exito en `libero_spatial` (bucle cerrado, 1 chip) | 16/20 (80.0%), IC 95% [58.4%, 91.9%] |
| Latencia mediana de politica (demo) | 55.41 ms (p10 55.16 ms, p90 55.75 ms, 352 llamadas) |
| Preset `c2_l32_s64` | 54.01 ms (p10 53.92, p90 54.09) |
| Preset `c2_l64_s64` | 54.09 ms (p10 54.01, p90 54.17) |
| Preset `c2_l128_s64` | 55.06 ms (p10 54.97, p90 55.14) |
| Preset `c2_l224_s64` | 55.72 ms (p10 55.65, p90 55.79) |
| Preset `c2_l32_s32` | 48.80 ms (p10 48.74, p90 48.91) |
| Preset `c2_l64_s32` | 48.57 ms (p10 48.48, p90 48.66) |
| Preset `c2_l128_s32` | 49.37 ms (p10 49.25, p90 49.48) |
| Preset `c2_l224_s32` | 52.87 ms (p10 52.80, p90 52.95) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el destino es hardware Tenstorrent, no GPU.
- GPU recomendadas: no aplica; el paquete esta pensado para Tenstorrent Blackhole p150 y QuietBox 2 p300c.
- Cabe en consumer GPU: no disponible; no se documenta soporte en GPUs de consumo.
- Opciones de despliegue: servidor FastAPI incluido en el repositorio `changh95/tt-lerobot` (`code/server/app.py --weights lerobot/pi0_libero_finetuned_v044 --port 20000`), con entorno `scripts/tt_env.sh 1chip 0`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 48.57 a 55.72 ms segun preset en un chip Blackhole con rejilla 11x10; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/pi0-base-p150` | Port VLA en Tenstorrent | No disponible (base Pi-0 ~3.3B segun paper, no confirmado aqui) | Buckets 32-224 tokens | Gemma | HF Hub, repo sin pesos |
| `lerobot/pi0_base` | VLA Pi-0 original | No disponible en esta ficha | No disponible | Gemma | HF Hub |
| `lerobot/pi0_libero_finetuned_v044` | Pi-0 afinado en LIBERO | No disponible en esta ficha | No disponible | Gemma | HF Hub |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas como OpenVLA, Octo o RT-2.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0.0 GB): las ponderaciones se descargan en tiempo de ejecucion desde `lerobot/pi0_base`, por lo que la reproducibilidad depende de la disponibilidad de ese repositorio.
- La licencia es Gemma, con las restricciones de uso comercial y de redistribucion que impone dicha licencia; conviene revisar los terminos antes de uso en produccion.
- El port esta acoplado a hardware Tenstorrent Blackhole (p150/p300c) y a la pila `ttnn`/`tt-metal`; los parametros compilados (worker_grid, num_cameras, prompt_bucket, action_row_bucket, math_fidelity) requieren recompilar la traza si cambian.
- El horizonte de accion esta limitado a H=50 (bucket de fila 64) y el prompt a 224 tokens como maximo; instrucciones mas largas no estan soportadas.
- El estado del robot se limita a 8 dimensiones normalizadas MEAN_STD; robots con espacio de estado distinto requieren adaptacion.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones multilingues; el modelo esta orientado a instrucciones en el idioma de entrenamiento de PaliGemma, no confirmado en la informacion disponible.
- El unico resultado de evaluacion publicado es en `libero_spatial` con 20 episodios, muestra pequena; el IC 95% [58.4%, 91.9%] refleja esa incertidumbre.
- No hay datos de consumo de memoria, temperatura ni estabilidad en ejecuciones prolongadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/pi0-base-p150
- Modelo base Pi-0: https://huggingface.co/lerobot/pi0_base
- Pesos afinados para el demo: https://huggingface.co/lerobot/pi0_libero_finetuned_v044
- Paper Pi-0 (arXiv:2410.24164): https://arxiv.org/abs/2410.24164
- Port tt-lerobot: https://github.com/changh95/tt-lerobot
- Demo LIBERO-Spatial (video): https://huggingface.co/changh95/pi0-base-p150/resolve/main/demo/pi0_libero_spatial.mp4
- Manifiesto del demo: `demo/manifest.json` y `demo/README.md` dentro del repositorio
- Documentacion de servicio y presets: `SERVING.md` y `PERF_PRESETS.md` dentro del repositorio
