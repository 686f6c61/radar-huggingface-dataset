# changh95/g05-base-p150

## Resumen

`changh95/g05-base-p150` es un paquete de megakernel persistente y modular para el modelo de robotica OpenGalaxea G0.5, portado a hardware Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`) mediante el stack `ttnn` / `tt-metal`. Lo desarrolla el usuario `changh95` como port de `lerobot/g05_base`, orientado a inferencia de baja latencia en un unico chip Blackhole.

El modelo es un VLA (vision-language-action) de tipo flow-matching: un vision tower Qwen3.5 de 24 capas, un VLM hibrido Qwen3.5 de 24 capas (18 capas de atencion lineal GatedDeltaNet y 6 de atencion completa) y un expert de acciones flow-matching de 24 capas. El repo no contiene pesos: solo trazas y programas de dispositivo compilados para Blackhole, y descarga los pesos de `lerobot/g05_base` en tiempo de ejecucion.

Su relevancia esta en la latencia de extremo a extremo: en una demo cerrada en MuJoCo `libero_spatial` con un chip Blackhole, la politica alcanza una mediana de 56,24 ms por paso de accion con una tasa de exito de 20/20 (100 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA multimodal hibrida: vision tower Qwen3.5 (24 capas) + VLM Qwen3.5 hibrido (18 capas GatedDeltaNet + 6 capas de atencion completa) + expert de acciones flow-matching (24 capas) |
| Parametros totales | no disponible (los pesos se descargan de `lerobot/g05_base`; el repo pesa 0,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como tokens de texto; el presupuesto de prompt se gestiona por buckets: `prompt_bucket` en {64, 96, 128} con `P = 128 + bucket` = {192, 224, 256} |
| Tipos de cuantizacion | bfp8 (arenas block-striped), bf16 (merger MLP), FP32 (estado recurrente y AdaRMS) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no aplica en este repo (paquete de kernel/trazas); los pesos se descargan de `lerobot/g05_base` |

## Arquitectura y entrenamiento

El paquete organiza la inferencia en tres etapas persistentes ejecutadas como programas de dispositivo `ttnn.generic_op` reproducidos desde trazas de Metal. La etapa `G05_VISION` ejecuta un vision tower Qwen3.5 de 24 capas sobre parches de 256x256 (256 parches por camara, `H=1024`, 16 cabezas, RoPE axial 2D, FlashAttn de una pasada con `N=8`, GELU-tanh de Horner), seguido de un repack espacial 2x2 (64 tokens por camara) y un merger MLP 4096 -> 4096 -> 2048 con GELU exacta en bf16. La etapa `G05_PREFIX` ejecuta un MLP de propiocepcion (20 -> 2048 -> 2048), un gather de embeddings multimodales (texto, vision y propiocepcion) y un VLM Qwen3.5 hibrido de 24 capas con `H=2048` y `MLP=6144`: 18 capas GatedDeltaNet (`H=16`, `HD=128`, conv1d causal depthwise, SiLU, L2-norm, regla delta con gate en chunks de 32 y estado recurrente FP32 `[128,128]` residente en L1) y 6 capas de atencion completa en las capas {3, 7, 11, 15, 19, 23} (`H_Q=8`, `H_KV=2`, `HD=256`, Q-gate, QK-norm, M-RoPE parcial 64/256), con 6 caches KV persistentes. La etapa `G05_EXPERT` ejecuta el expert de acciones flow-matching de 24 capas (`chunk_size=32 -> RT=1`, `H=1024`, `MLP=4096`, `H_Q=8`, `H_KV=2`, `HD=256`, 18 capas self-attention y 6 cross+self, SwiGLU, AdaRMS en FP32 exacta) durante `N` pasos Euler en tiempo de ejecucion (1..16) con mascara `action_dim_is_pad`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. El modelo base es `lerobot/g05_base` y el paper asociado es arXiv:2509.00576. Como innovacion destacable, el port usa megakernels persistentes con estado recurrente en L1, multicast desde Hub para los buffers `CB_XN/CB_CTX/CB_HDOWN/CB_RSTD` y un grid de workers escalable de 11x10 (tensix) o 12x10 (eth).

## Capacidades

- Generacion de acciones roboticas de chunk 32 con flow-matching y `N` pasos Euler configurables entre 1 y 16.
- Percepcion visual multimodal con hasta 3 camaras RGB (`num_cameras` 1..3, por defecto 2).
- Fusion de texto, vision y estado propioceptivo (`state` de 7 u 8 valores float) en un unico prefijo multimodal.
- Atencion hibrida: 18 capas de atencion lineal GatedDeltaNet combinadas con 6 capas de atencion completa con cache KV persistente.
- Comprension de instrucciones en lenguaje natural (el `prompt` se pasa como tokens con M-RoPE parcial).
- Ejecucion en bucle cerrado de politicas VLA sobre simulador MuJoCo (`libero_spatial`) y control en tiempo real.
- No dispone de tool calling, function calling, modo thinking ni capacidades de audio segun la informacion disponible.

## Casos de uso

- Manipulacion robotica en bucle cerrado en simulacion: el modelo consume imagenes de camara, instruccion y estado propioceptivo y devuelve un chunk de 32 acciones; con una mediana de 56,24 ms por llamada permite control a ~18 Hz sobre un chip Blackhole.
- Evaluacion de politicas VLA en LIBERO: el paquete incluye una demo cerrada con 20/20 de exito en `libero_spatial`, util como referencia reproducible para comparar ports de hardware.
- Despliegue en hardware Tenstorrent: el grid escalable 11x10 y los parametros de runtime (`num_steps`, `dt`, `prompt_bucket`) permiten ajustar latencia sin recompilar, ideal para servidores FastAPI de inferencia robotica.
- Servicio HTTP de prediccion: el repo incluye un servidor FastAPI (`code/server/app.py`) con endpoints `/health`, `/info` y `/predict`, util para integrar la politica en un stack de control externo.
- Investigacion en arquitecturas hibridas: al exponer capas GatedDeltaNet y de atencion completa con caches KV persistentes, sirve para estudiar el equilibrio entre atencion lineal y completa en tareas visuomotoras.
- Prototipado de control con pasos Euler reducidos: con `num_steps=1` la latencia baja a 26,80 ms (preset `c2_l64_s32_n1`), adecuado para bucles de control de alta frecuencia o barrido de hiperparametros.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exito en LIBERO-Spatial (cierre de bucle, 1 chip Blackhole) | 20/20 (100,0 %), IC Wilson 95 % [83,9 %, 100,0 %] |
| Latencia mediana de politica (demo) | 56,24 ms (p10 56,21 ms, p90 56,27 ms, 217 llamadas) |
| Preset `c2_l64_s32_n1` | mediana 26,80 ms (p10 26,79, p90 26,87) |
| Preset `c2_l96_s32_n1` | mediana 28,48 ms (p10 28,40, p90 28,57) |
| Preset `c2_l128_s32_n1` | mediana 30,22 ms (p10 30,18, p90 30,26) |
| Preset `c2_l64_s32_n5` | mediana 39,88 ms (p10 39,84, p90 40,01) |
| Preset `c2_l96_s32_n5` | mediana 41,62 ms (p10 41,48, p90 41,73) |
| Preset `c2_l128_s32_n5` | mediana 43,55 ms (p10 43,48, p90 43,62) |
| Preset `c2_l64_s32_n10` | mediana 56,22 ms (p10 56,17, p90 56,36) |
| Preset `c2_l96_s32_n10` | mediana 58,05 ms (p10 57,98, p90 58,10) |
| Preset `c2_l128_s32_n10` | mediana 60,14 ms (p10 60,10, p90 60,18) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`); no es un paquete para GPU.
- VRAM estimada para inferencia: no disponible; los pesos se descargan de `lerobot/g05_base` en tiempo de ejecucion y no se especifica su tamano.
- GPU recomendadas: no aplica; el paquete esta compilado para `ttnn` / `tt-metal` y no se ha validado en GPU consumer ni de datacenter.
- Opciones de despliegue: servidor FastAPI incluido (`python code/server/app.py --weights lerobot/g05_libero --port 20000`) sobre el entorno `tt-lerobot`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 26,80 a 60,14 ms por paso segun preset (`num_steps` 1, 5 o 10 y bucket de prompt 64, 96 o 128) en un chip con grid 11x10.
- Requiere compilacion previa de trazas de Metal: los parametros de `worker_grid`, `num_cameras`, `prompt_bucket`, `action_row_bucket`, `mm_fidelity` y `att_fidelity` quedan fijados en el binario.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `changh95/g05-base-p150` | VLA flow-matching en Blackhole | no disponible | buckets de prompt {192, 224, 256} | 20/20 en LIBERO-Spatial; 56,24 ms medianos | other | Paquete de kernel en HF; pesos en `lerobot/g05_base` |
| `lerobot/g05_base` | VLA flow-matching (modelo base) | no disponible | no disponible | no disponible | no disponible | Pesos en HF |
| `lerobot/g05_libero` | VLA flow-matching afinado para LIBERO | no disponible | no disponible | 20/20 en la demo del port | no disponible | Pesos en HF |

No se dispone de datos de benchmarks de texto ni de parametros para otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repo no contiene pesos: sin acceso a `lerobot/g05_base` o `lerobot/g05_libero` en el Hub, el paquete no es funcional.
- Dependencia total de hardware Tenstorrent Blackhole y del stack `ttnn` / `tt-metal`; no hay ruta de ejecucion en GPU ni CPU documentada.
- Los parametros compilados (`worker_grid`, `num_cameras`, `prompt_bucket`, `action_row_bucket`, `mm_fidelity`, `att_fidelity`) exigen recompilar trazas si se cambian.
- La licencia es `other` y no se detallan sus terminos; debe revisarse antes de cualquier uso comercial.
- No se especifican idiomas soportados ni sesgos conocidos; el modelo se ha evaluado unicamente en `libero_spatial` segun la informacion disponible.
- El rendimiento reportado (20/20) corresponde a un unico entorno de simulacion MuJoCo; no hay evidencia de generalizacion a robot real ni a otras tareas LIBERO.
- La fidelidad numerica se controla con `mm_fidelity` y `att_fidelity` en {HiFi2, HiFi3} (por defecto HiFi2), lo que introduce un compromiso entre precision y latencia.
- Riesgo de alucinacion en instrucciones de lenguaje natural: no se han publicado evaluaciones de robustez semantica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/g05-base-p150
- Modelo base: https://huggingface.co/lerobot/g05_base
- Pesos de la demo LIBERO: https://huggingface.co/lerobot/g05_libero
- Paper: https://arxiv.org/abs/2509.00576
- Port `tt-lerobot`: https://github.com/changh95/tt-lerobot
- Video de la demo: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/g05_libero_spatial.mp4
- Manifest de la demo: https://huggingface.co/changh95/g05-base-p150/blob/main/demo/manifest.json
