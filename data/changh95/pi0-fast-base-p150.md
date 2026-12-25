# changh95/pi0-fast-base-p150

## Resumen

`pi0-fast-base-p150` es un paquete de inferencia para el modelo de robotica Pi-0-FAST (un VLA, vision-language-action, basado en PaliGemma) optimizado especificamente para el acelerador Tenstorrent Blackhole, en sus variantes `p150` y QuietBox 2 `p300c`. No es un modelo de pesos nuevos: es un port de bajo nivel que implementa el grafo de Pi-0-FAST mediante megakernels persistentes construidos con `ttnn.generic_op` y trazas de Metal, de modo que todo el pipeline (vision, prefill y decodificacion autoregresiva) se ejecuta con un unico replay persistente en un chip Blackhole.

El modelo subyacente, `lerobot/pi0fast-base`, combina un encoder visual SigLIP-SO400M de 27 capas (anchura 1152) con un backbone de lenguaje PaliGemma-2B de 18 capas y un tokenizador FAST que discretiza acciones roboticas en tokens. El port reduce la latencia de politica hasta unos 190 ms de extremo a extremo en un bucle cerrado de MuJoCo LIBERO-Spatial, con un 95,0 % (19/20) de exito, y cada token de decodificacion cuesta 4,93–4,94 ms.

Su relevancia es doble: por un lado demuestra que un VLA de ~2,5–3 mil millones de parametros puede ejecutarse en hardware no-GPU (ASIC de Tenstorrent) con latencias compatibles con control robotico en tiempo casi real; por otro, sirve como referencia reproducible de ingenieria de megakernels persistentes y gestion manual de cache K/V en L1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: encoder visual SigLIP-SO400M (27 capas, anchura 1152) + backbone de lenguaje PaliGemma-2B (18 capas, D_T=64, H_Q=8, H_KV=1, DH_T=8, MLP_T=512) con salida autoregresiva sobre tokenizador FAST |
| Parametros totales | no disponible en la ficha del port; el backbone de lenguaje declarado es Gemma-2B y el encoder es SigLIP-SO400M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | buckets de prompt compilados de 32, 64, 128 y 224 tokens; max_decode_tiles = 8 (hasta 256 tokens de decodificacion); `max_decoding_steps` configurable entre 1 y 256, por defecto 96 |
| Tipos de cuantizacion | `bfp8` para caches K/V y streaming de pesos en el megakernel; `bf16` para la cabeza HiFi4 `FastVocabLMHead`; fidelidades matematicas HiFi2/HiFi3 configurables (VISION=3, PREFIX=2/3, DECODE=3/3) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (`license: gemma`) |
| Formato de pesos | no se empaquetan pesos en el repo; se descargan en tiempo de ejecucion desde Hugging Face Hub (`lerobot/pi0fast-base`, `lerobot/pi0fast-libero`). El artefacto del repo son trazas/bins de Metal y programas `ttnn.generic_op` |

## Arquitectura y entrenamiento

La parte de modelo corresponde a Pi-0-FAST (paper arXiv:2501.09747): un VLA que recibe imagenes de camara, un prompt textual y un vector de estado propioceptivo, y emite una secuencia de tokens FAST que se decodifica en una accion continua. El port lo descompone en tres programas persistentes de dispositivo: VISION (27 capas SigLIP-SO400M con `ROW_MOP` + `k_steps`, alimentador de pesos `trid` a profundidad 4, FlashAttention por lotes de 2 filas, intermediarios `bfp8` y LayerNorms plegadas, mas el proyector multimodal), PREFIX (embedding de lenguaje y prefill completo de 18 capas de PaliGemma-2B con `PE_RUN_LAST_MLP=1`, `W_VATTN` en una sola pasada no troceada y escritura directa de las 18 caches K/V en L1 permanente, ~78 KB por core) y FAST_DECODE (bucle autoregresivo de 18 capas sin barreras globales, con topologia dinamica de 1 columna por banco de DRAM que sostiene 428,7 GB/s, streaming continuo de pesos `bfp8` con `trid` a profundidad 8, RMSNorm solapada con prefetch de `pre_kv` en L1, cabeza de vocabulario `bf16` HiFi4 en dispositivo y argmax voraz IEEE-754 con salida temprana al token EOS `|`).

Todo el grafo (VISION+PREFIX+DECODE) se captura en una unica traza de Metal y se reejecuta con replay persistente, lo que elimina la sobrecarga de lanzamiento por capa. El modelo base se distribuye ya entrenado por LeRobot (`lerobot/pi0fast-base`, ajuste fino de `lerobot/pi0fast-libero` para LIBERO); esta ficha no aporta informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni sobre si hubo RLHF o DPO. El digest del codigo del kernel es `84862d19eaed0f1a`.

## Capacidades

- Generacion autoregresiva de tokens de accion para control robotico (tokenizador FAST) a partir de imagenes de camara, prompt textual y estado propioceptivo.
- Percepcion visual mediante SigLIP-SO400M a 224x224 RGB, con soporte de 1, 2 o 3 camaras configurable en compilacion (`PI0_FAST_NUM_IMAGES`).
- Prefill multimodal con cache K/V de 18 capas residente en L1, sin reescritura entre pasos de decodificacion.
- Decodificacion voraz (temperature 0.0) o muestreo con temperature > 0.0; salida temprana al token EOS.
- Ejecucion en un unico chip Tenstorrent Blackhole con rejilla escalable 11x10 (`tensix`) o 12x10 (`eth`).
- Servidor HTTP FastAPI con contrato `/predict` (imagenes, prompt, tokens, state, prompt_bucket, max_decoding_steps, temperature) y endpoints `/health` e `/info`.
- Seleccion automatica del bucket de prompt mas pequeno que encaje (32, 64, 128, 224 tokens).
- No incluye, segun la informacion disponible: tool calling, modo thinking, capacidades de audio, generacion de codigo ni razonamiento textual general.

## Casos de uso

- Control de manipulacion en simulacion LIBERO-Spatial: el paquete incluye un bucle cerrado con MuJoCo (`MUJOCO_GL=egl`) que alcanza 19/20 (95,0 %) de exito con latencia mediana de 188,50 ms por politica, adecuado para validar politicas antes de portarlas a hardware real.
- Prototipado de politicas roboticas sobre hardware no-GPU: permite ejecutar un VLA de ~2–3B en un Blackhole `p150` o `p300c` sin depender de CUDA, reduciendo coste y consumo frente a una GPU dedicada.
- Servicio de inferencia robotica via HTTP: el servidor FastAPI expone `/predict` con imagenes, prompt y estado, de modo que un bucle de control externo puede consultar acciones por red en lugar de embeber el runtime.
- Evaluacion comparativa de aceleradores: los presets de latencia (prefill 20,50–22,06 ms; decodificacion 4,93–4,94 ms/token; chunk de 35 tokens 188,47–189,39 ms) sirven como referencia reproducible para medir el rendimiento de Blackhole frente a GPU en cargas VLA.
- Investigacion en megakernels persistentes: el codigo y las trazas de Metal son un caso de estudio de captura y replay de un grafo completo con caches en L1 y streaming de pesos `bfp8`, replicable para otros modelos.
- Integracion en cadenas de adquisicion de datos y evaluacion offline: con `max_decoding_steps` configurable y seleccion de bucket, se pueden procesar lotes de observaciones con latencias predecibles para etiquetar episodios o depurar politicas.
- Demostraciones en tiempo real de bajo presupuesto: con 190 ms de extremo a extremo en un solo chip, es viable montar demos interactivas de robotica en ferias o laboratorios con hardware compacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento son de tarea y de latencia:

| Metrica | Valor |
|---|---|
| Exito en LIBERO-Spatial (bucle cerrado, MuJoCo) | 19/20 = 95,0 %; IC Wilson al 95 %: [76,4 %, 99,1 %] |
| Latencia mediana de politica | 188,50 ms (p10 149,04 ms, p90 227,43 ms; 245 llamadas) |
| Latencia E2E real mediana | 190,26 ms (p10 151,14 ms, p90 229,59 ms) |
| Prefill VISION+PREFIX (bucket 32 / 64 / 128 / 224) | 20,50 / 20,55 / 21,09 / 22,06 ms |
| Decodificacion por token | 4,94 ms (4,93 ms en bucket 224) |
| Chunk completo de 35 tokens | 188,47 / 188,49 / 188,71 / 189,39 ms |
| Ancho de banda sostenido de DRAM | 428,7 GB/s (1 columna por banco) |

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (`p150`) o QuietBox 2 (`p300c`); no se ejecuta en GPU NVIDIA ni en CPU segun la informacion disponible.
- Memoria: caches K/V `bfp8` de 18 capas residentes en L1 con ~78 KB por core; no se detalla el requisito de DRAM del dispositivo.
- Rejilla de workers: 11x10 escalable (`PI05_DISPATCH=tensix`) o 12x10 no escalable (`eth`).
- Despliegue: runtime `tt-lerobot` (`scripts/tt_env.sh 1chip 0`) y servidor FastAPI `code/server/app.py --weights lerobot/pi0fast-libero --port 20000`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~190 ms por accion de 35 tokens en bucle cerrado; ~4,94 ms por token en decodificacion; prefill de ~20,5–22 ms.
- Los pesos no se incluyen en el repositorio (tamano de repo 0,0 GB) y se descargan en tiempo de ejecucion desde Hugging Face Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/pi0-fast-base-p150` (este) | Backbone Gemma-2B + SigLIP-SO400M; total no disponible | Prompt 32–224 tokens; decodificacion hasta 256 tokens | 95,0 % en LIBERO-Spatial; 188,50 ms por politica en 1 chip Blackhole | Gemma | Hugging Face (repo de port, pesos externos) |
| `lerobot/pi0fast-base` | Mismos componentes; total no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| `lerobot/pi0fast-libero` | Ajuste de `pi0fast-base` para LIBERO | no disponible | no disponible de forma independiente (usado en la demo de este port) | no disponible en la informacion | Hugging Face |
| Alternativas VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB): requiere descargar `lerobot/pi0fast-base` o `lerobot/pi0fast-libero` desde el Hub en tiempo de ejecucion, con la dependencia de red y de versionado que ello implica.
- Dependencia total de hardware Tenstorrent Blackhole y del runtime `tt-lerobot`/`tt-metal`/`ttnn`; no hay soporte documentado para GPU ni CPU.
- Varios parametros quedan fijados en tiempo de compilacion (numero de camaras, perfil de despacho, geometria de Gemma, numero de tiles de decodificacion, fidelidad matematica): cambiarlos exige recompilar la traza, no basta con reconfigurar en tiempo de ejecucion.
- La decodificacion usa argmax voraz por defecto y solo admite temperature > 0 como alternativa; no se documentan tecnicas de muestreo avanzadas.
- El limite de prompt real es de 223 tokens mas BOS, y el bucket se elige entre 32, 64, 128 y 224; prompts mas largos no estan soportados.
- El resultado de 95,0 % corresponde a 20 episodios en simulacion (intervalo de confianza amplio, [76,4 %, 99,1 %]) y no garantiza el mismo rendimiento en robot real ni en otras tareas.
- La licencia es Gemma: existen restricciones de uso comercial y obligaciones de atribucion segun los terminos de dicha licencia; conviene revisarlos antes de uso en produccion.
- No se documentan sesgos, comportamiento multilingue (idiomas no disponibles) ni tasas de alucinacion; al ser un modelo de accion y no de texto libre, el riesgo principal es de accion incorrecta, no de texto inventado.
- El digest del kernel (`84862d19eaed0f1a`) ata el rendimiento reportado a una version concreta del codigo; cambios en `tt-metal` o en las trazas pueden alterar las latencias y la reproducibilidad.

## Enlaces

- Repositorio del port en Hugging Face: https://huggingface.co/changh95/pi0-fast-base-p150
- Modelo base: https://huggingface.co/lerobot/pi0fast-base
- Pesos de la demo LIBERO: https://huggingface.co/lerobot/pi0fast-libero
- Paper de Pi-0-FAST: https://arxiv.org/abs/2501.09747
- Port de codigo `tt-lerobot`: https://github.com/changh95/tt-lerobot
- Demo en video (LIBERO-Spatial): https://huggingface.co/changh95/pi0-fast-base-p150/resolve/main/demo/pi0_fast_libero_spatial.mp4
- Manifiesto de la demo: https://huggingface.co/changh95/pi0-fast-base-p150/resolve/main/demo/manifest.json
