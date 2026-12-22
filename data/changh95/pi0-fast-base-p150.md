# changh95/pi0-fast-base-p150

## Resumen

`changh95/pi0-fast-base-p150` es un paquete de megakernels persistentes y modulares para ejecutar Pi-0-FAST (un modelo vision-lenguaje-accion, VLA, para robotica) sobre aceleradores Tenstorrent Blackhole, concretamente en los chips `p150` y en la placa QuietBox 2 `p300c`. Lo publica el usuario `changh95` como port del modelo base `lerobot/pi0fast-base` al stack nativo de Tenstorrent (`ttnn` / `tt-metal`), no como una nueva versión de los pesos.

El repositorio no contiene los pesos: estos se descargan en tiempo de ejecución desde `lerobot/pi0fast-base` (o desde el checkpoint afinado `lerobot/pi0fast-libero`). Lo que aporta el paquete es la infraestructura de ejecución: tres programas de dispositivo persistentes (`VISION`, `PREFIX` y `FAST_DECODE`) construidos con `ttnn.generic_op` y reproducidos desde trazas de Metal, que cubren desde la codificación visual con SigLIP-SO400M hasta la decodificación autoregresiva con tokenizador FAST y detokenizador DCT.

Su relevancia es práctica: demuestra inferencia cerrada en bucle de un VLA sobre hardware Tenstorrent con latencias medidas (unos 38 ms de prefill y 8,3-8,9 ms por token de decodificación en un chip Blackhole) y un 95,0% de éxito en 20 episodios del simulador LIBERO-Spatial. Está orientado a desarrolladores de robotica que quieran portar o evaluar políticas VLA en hardware no NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en PaliGemma-2B: vision encoder SigLIP-SO400M de 27 capas (ancho 1152) + proyector multimodal + backbone de lenguaje Gemma-2B de 18 capas con decodificacion autoregresiva mediante tokenizador FAST |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base se denomina PaliGemma-2B en la model card, sin cifra exacta de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prefill por buckets de prompt de 32, 64, 128 o 224 tokens (mas BOS); hasta 256 tokens de decodificacion (`MAX_DECODE_TILES=8`) |
| Tipos de cuantizacion | No disponible como cuantizacion de pesos; el runtime usa precision mixta en el grafo: HiFi2/HiFi3 en matmuls y atencion, caches K/V en bfp8 y bf16, y `lm_head` en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | No disponible (los pesos se descargan en tiempo de ejecucion desde el Hugging Face Hub; el repo tiene 0,0 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Pi-0-FAST, una politica VLA que combina un codificador visual SigLIP-SO400M de 27 capas con un backbone de lenguaje Gemma-2B de 18 capas y genera acciones como tokens discretos mediante el tokenizador FAST (Frequency-space Action Sequence Tokenization), con detokenizacion DCT. El paquete de `changh95` no reentrena el modelo: implementa tres megakernels persistentes sobre `ttnn.generic_op` replayed desde trazas de Metal:

- `VISION`: 27 capas SigLIP-SO400M (ancho 1152, matmuls y atencion en HiFi3, LayerNorms plegadas) mas el proyector multimodal.
- `PREFIX`: embedding de lenguaje y prefill completo de las 18 capas de PaliGemma-2B (`PE_RUN_LAST_MLP=1`, 320 operaciones, incluida la capa 17 con `o_proj + RMS2 + GeGLU + down + final RMSNorm`), escribiendo las 18 caches K/V en bfp8 a buffers fijos de DRAM y extrayendo el estado oculto del BOS a `out_hidden`.
- `FAST_DECODE`: decodificacion de un token sobre 18 capas con cache K/V (`D_T=64, H_Q=8, H_KV=1, DH_T=8, MLP_T=512`, HiFi3, streaming directo de 8 bancos y flash attention en 7 trozos sobre `[prefix_kv (bfp8) | decode_kv (bf16)]`), seguida de argmax fp32 sobre el vocabulario FAST hasta el token de parada `|` y detokenizacion DCT.

La geometria de Gemma, el numero de camaras, el perfil de despacho (`tensix` 11x10 escalable o `eth` 12x10 no escalable), el bucket de prompt y la fidelidad matematica se fijan en tiempo de compilacion de la traza. No se proporcionan datos sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO; esa informacion corresponde al modelo base `lerobot/pi0fast-base` y al articulo arXiv:2501.09747, no a este repositorio.

## Capacidades

- Generacion autoregresiva de acciones roboticas como secuencias de tokens FAST a partir de observaciones visuales y de un prompt de tarea.
- Percepcion visual multimodal: hasta 3 camaras de entrada (`PI0_FAST_NUM_IMAGES`), cada una de 224x224 RGB.
- Integracion de estado propioceptivo: el vector `state` se discretiza y se inserta en el prompt.
- Control en bucle cerrado: el servidor FastAPI expone `/predict` para llamadas repetidas por paso de control.
- Decodificacion configurable: `temperature` a 0,0 (greedy) o mayor que 0,0, y `max_decoding_steps` entre 1 y 256 con parada temprana en `|`.
- Ejecucion en hardware Tenstorrent: un chip Blackhole con rejilla escalable de 11x10 o 12x10.
- Soporte de buckets de prompt (32, 64, 128, 224) para ajustar la latencia de prefill.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modos de razonamiento extendido.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO-Spatial: el modelo ya viene validado con el checkpoint `lerobot/pi0fast-libero` y alcanza 19/20 episodios (95,0%) en MuJoCo con `MUJOCO_GL=egl`. Se usaria como politica de control en bucle cerrado enviando imagenes y prompt a `/predict` en cada paso.
- Evaluacion de hardware alternativo a NVIDIA en robotica: sirve para medir latencia real de un VLA sobre Tenstorrent Blackhole sin reescribir la politica, gracias a los megakernels persistentes y a los presets de rendimiento documentados.
- Control de brazo robotico con una o dos camaras: el parametro `num_cameras` (1, 2 o 3) permite adaptar la entrada visual al montaje fisico sin recompilar los kernels, siempre que se elija en tiempo de construccion de la traza.
- Servicio de inferencia local de baja latencia: el servidor FastAPI con contrato HTTP `/predict` permite integrar la politica en un bucle de control con latencias medianas de 309,75 ms por llamada (p10 252,01 ms, p90 371,88 ms) en el demo de LIBERO.
- Investigacion en tokenizacion de acciones: el pipeline FAST con detokenizador DCT y argmax fp32 sobre el vocabulario FAST es reutilizable para experimentos de representacion de acciones discretas.
- Prototipado de politicas VLA con estado propioceptivo: el campo `state` permite inyectar senales de encoders o joints discretizadas en el prompt, util en tareas de pick-and-place.
- Benchmarking de fidelidad numerica en aceleradores: los ajustes `PE_MM_FID`, `DEC_MM_FID` y `ATT_FID` (HiFi2/HiFi3) permiten estudiar el compromiso entre precision y latencia en matmuls y atencion.

## Benchmarks y rendimiento

Resultados publicados en la model card para el demo de LIBERO-Spatial (1 chip Blackhole, rejilla 11x10):

| Metrica | Valor |
|---|---|
| Tasa de exito (LIBERO-Spatial) | 19/20 (95,0%), IC Wilson al 95% [76,4%, 99,1%] |
| Llamadas en bucle cerrado | 235 |
| Latencia mediana de politica | 309,75 ms |
| Latencia p10 / p90 | 252,01 ms / 371,88 ms |

Latencias por preset (1 chip Blackhole, rejilla 11x10):

| Preset | Prefill VISION+PREFIX (mediana) | FAST_DECODE 1 token (mediana) | Chunk completo de 35 tokens (mediana) |
|---|---|---|---|
| `c2_l32` | 38,06 ms | 8,33 ms | 334,30 ms |
| `c2_l64` | 38,25 ms | 8,86 ms | 337,51 ms |
| `c2_l128` | 38,95 ms | 8,38 ms | 324,89 ms |
| `c2_l224` | 39,70 ms | 8,52 ms | 325,00 ms |

No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole `p150` o una placa QuietBox 2 `p300c`; el demo se ejecuta con 1 chip y rejilla escalable de 11x10 (perfil `tensix`) o 12x10 no escalable (perfil `eth`).
- VRAM: no disponible. El modelo no se ejecuta en GPU NVIDIA; los pesos se descargan en tiempo de ejecucion desde el Hugging Face Hub y se cargan en la memoria del dispositivo Blackhole.
- GPU recomendadas: no aplica; este paquete es especifico de Tenstorrent. No hay soporte documentado para A100, H100 ni RTX 4090.
- Despliegue: servidor FastAPI incluido en `tt-lerobot` (`python code/server/app.py --weights lerobot/pi0fast-libero --port 20000`), con endpoints `/health`, `/info` y `/predict`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 38,06-39,70 ms segun bucket; 8,33-8,86 ms por token de decodificacion; chunk de 35 tokens en 324,89-337,51 ms; politica completa con mediana de 309,75 ms en el demo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `changh95/pi0-fast-base-p150` | Port VLA para Tenstorrent Blackhole | No disponible (base PaliGemma-2B) | Prompt 32-224 tokens; decodificacion hasta 256 tokens | 95,0% en LIBERO-Spatial (19/20); 309,75 ms medianos por llamada | Gemma | Hugging Face (repo de 0,0 GB, pesos en runtime) |
| `lerobot/pi0fast-base` | VLA base (Pi-0-FAST) | No disponible | No disponible | No disponible | Gemma (segun el port) | Hugging Face |
| `lerobot/pi0fast-libero` | VLA afinado para LIBERO | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros VLA (p. ej. OpenVLA) | VLA | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole: no es ejecutable en GPU NVIDIA ni en CPU con los artefactos de este repositorio.
- Los pesos no estan incluidos en el repositorio (0,0 GB); requieren descarga desde el Hugging Face Hub en tiempo de ejecucion, con la dependencia de red y de versiones que ello implica.
- Varios parametros estan fijados en tiempo de compilacion de la traza (`num_cameras`, `dispatch_profile`, `prompt_bucket`, geometria de Gemma, `max_decode_tiles`, fidelidad matematica); cambiarlos exige recompilar.
- El limite de 224 tokens de prompt mas BOS restringe la longitud de las instrucciones de tarea.
- La evaluacion publicada se limita a 20 episodios en LIBERO-Spatial; no hay evidencia de generalizacion a otros entornos, robots fisicos ni tareas fuera de ese benchmark.
- La licencia Gemma impone condiciones de uso comercial y de redistribucion que deben revisarse antes de desplegar en produccion.
- No se documentan sesgos, idiomas soportados ni tasas de alucinacion; al ser un modelo de accion y no de texto libre, el riesgo principal es el fallo de la politica en entornos no vistos.
- El digest del codigo de kernel (`683782a3262073a2`) indica que el paquete esta ligado a una version concreta de los kernels; cambios en `tt-metal` o `ttnn` pueden romper la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/pi0-fast-base-p150
- Modelo base: https://huggingface.co/lerobot/pi0fast-base
- Checkpoint afinado para LIBERO: https://huggingface.co/lerobot/pi0fast-libero
- Articulo: https://arxiv.org/abs/2501.09747
- Port tt-lerobot: https://github.com/changh95/tt-lerobot
- Demo en video: https://huggingface.co/changh95/pi0-fast-base-p150/resolve/main/demo/pi0_fast_libero_spatial.mp4
- Manifiesto del demo: https://huggingface.co/changh95/pi0-fast-base-p150/blob/main/demo/manifest.json
