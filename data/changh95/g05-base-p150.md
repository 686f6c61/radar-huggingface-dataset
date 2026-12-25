# changh95/g05-base-p150

## Resumen

`changh95/g05-base-p150` es un paquete de megakernel persistente y modular para el modelo de robotica y vision-lenguaje-accion (VLA) OpenGalaxea G0.5, publicado por el usuario changh95 sobre la arquitectura Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`). El repositorio no contiene pesos: actua como port y compilador de trazas de Metal/ttnn que ejecuta el modelo base `lerobot/g05_base` directamente sobre hardware de Tenstorrent, descargando los pesos desde el Hub en tiempo de ejecucion.

El modelo subyacente es un VLA multimodal que combina un tower de vision Qwen3.5 de 24 capas, un backbone hibrido Qwen3.5 con 24 capas (18 de atencion lineal GatedDeltaNet y 6 de atencion completa) y un "expert" de acciones basado en flow matching con `chunk_size=32`. El paquete descompone la inferencia en tres etapas persistentes (`G05_VISION`, `G05_PREFIX` y `G05_EXPERT`) con buffers L1 residentes, lo que reduce el coste de captura de trazas y permite latencias de 14-28 ms en un unico chip Blackhole.

Su relevancia es doble: por un lado demuestra la viabilidad de ejecutar modelos VLA de tamano medio en aceleradores Tenstorrent con latencias compatibles con control en tiempo real (mediana de 26,71 ms de politica en una evaluacion cerrada en `libero_spatial` con 95,0 % de exito); por otro, sirve como referencia tecnica de como portar un VLM transformer hibrido a `ttnn.generic_op` con megakernels persistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA multimodal: tower de vision Qwen3.5 24L + backbone VLM hibrido Qwen3.5 24L (18 capas GatedDeltaNet de atencion lineal + 6 capas de atencion completa) + expert de acciones con flow matching 24L |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (presupuesto de prompt compilado en buckets de 64/96/128 tokens no-imagen, con P de 192/224/256 tokens totales) |
| Tipos de cuantizacion | bfp8 (arenas bloqueadas) y FP32 para estado recurrente y AdaRMS; HiFi2/HiFi3 como niveles de fidelidad configurable en `mm_fidelity` y `att_fidelity` |
| Idiomas soportados | no disponible (prompts en lenguaje natural; no se declara cobertura multilingue) |
| Licencia | other |
| Formato de pesos | no disponible en este repo (los pesos se cargan en runtime desde `lerobot/g05_base` / `lerobot/g05_libero`); trazas compiladas de Metal/ttnn |

Detalles de configuracion del tower de vision: entrada 256x256, 256 parches por camara, `H=1024`, 16 cabezas, RoPE axial 2D, FlashAttn en una pasada con `N=8`, repack espacial 2x2 a 64 tokens por camara y merger MLP 4096->4096->2048. Backbone VLM: `H=2048`, `MLP=6144`, GatedDeltaNet con `H=16`, `HD=128`, convolucion causal depthwise, chunk-32 y estado recurrente FP32 `[128,128]` en L1; las capas de atencion completa en `{3,7,11,15,19,23}` con `H_Q=8`, `H_KV=2`, `HD=256`, Q-gate, QK-norm y M-RoPE parcial 64/256. Expert de acciones: `H=1024`, `MLP=4096`, `H_Q=8`, `H_KV=2`, `HD=256`, 18 capas self-attention y 6 capas cross+self, AdaRMS en FP32, SwiGLU y `num_steps` configurable entre 1 y 16.

## Arquitectura y entrenamiento

El modelo base es OpenGalaxea G0.5 (paper arXiv:2509.00576), un VLA con backbone hibrido Qwen3.5 que mezcla atencion lineal GatedDeltaNet (delta rule con compuertas, convolucion causal depthwise y normalizacion L2) con capas de atencion completa intercaladas, lo que reduce el coste cuadratico en contexto largo manteniendo capacidad de recuperacion fina. El tower de vision es un Qwen3.5 Vision Tower de 24 capas con RoPE axial 2D y FlashAttn; tras el tower se aplica un repack espacial 2x2 y un merger MLP. La cabeza de accion es un expert con flow matching de 24 capas, con parametros AdaRMS exactos en FP32 y enmascarado `action_dim_is_pad`, que genera chunks de 32 acciones mediante un integrador Euler con `num_steps` pasos configurables y `dt` ajustable.

El paquete `g05-base-p150` no entrena el modelo: compila programas persistentes `ttnn.generic_op` reproducidos desde trazas de Metal, divididos en tres stages. El stage de vision ejecuta el tower Qwen3.5 Vision de forma batcheada (256 parches por camara), repackea y aplica el merger MLP (4,49 ms). El stage de prefijo ejecuta en dispositivo el MLP de propiocepcion (20->2048->2048), el gather de embeddings multimodales (texto, vision, propiocepcion) y las 24 capas del VLM hibrido, generando 6 caches KV persistentes. El stage de expert ejecuta el modelo de flow matching con buffers L1 residentes y multicast de Hub entre workers. No se documenta el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de acciones roboticas continuas mediante flow matching, con `chunk_size=32` y enmascarado de dimensiones de accion.
- Percepcion visual multimodal: hasta 3 camaras RGB por frame (configuracion por defecto 2) con repack espacial y merger MLP.
- Comprension de instrucciones en lenguaje natural como prompt de condicionamiento.
- Fusion de propiocepcion (vector de estado de 7 u 8 dimensiones) con texto e imagenes en el mismo espacio de embeddings.
- Razonamiento multimodal de trayectoria larga dentro del presupuesto de 192-256 tokens (no-imagen + imagen).
- Control reactivo en bucle cerrado con latencias de 14-28 ms por paso de politica en un unico chip Blackhole.
- Integracion como servidor HTTP (`/health`, `/info`, `/predict`) mediante FastAPI.
- Soporte de trazas persistentes con seleccion de bucket por peticion sin recompilacion.

## Casos de uso

- Evaluacion en bucle cerrado en simulacion MuJoCo/LIBERO: el paquete ya incluye un demo cerrado en `libero_spatial` con 95,0 % de exito y latencia de politica de 26,71 ms mediana, reutilizable como banco de pruebas de politicas VLA sobre Blackhole.
- Control de brazos roboticos en tiempo real: con latencias de 14 ms (n=1) a 28 ms (n=10) por chunk de 32 acciones, es viable el control a 30-50 Hz en un solo chip, sin servidor GPU intermedio.
- Posicionamiento de camaras y vision estereo en robot: el tower de vision admite 1-3 camaras; combinado con el repack 2x2 es adecuado para tareas de manipulacion con vista fija y de muneca.
- Integracion en lineas de montaje con Tenstorrent: dado que usa `ttnn` y `tt-metal` y no requiere GPU NVIDIA, encaja en despliegues edge con QuietBox 2 (`p300c`) o granjas Blackhole.
- Servicio HTTP de inferencia para orquestacion multi-robot: el servidor FastAPI con contrato `/predict` permite fan-out de peticiones desde un planificador central.
- Prototipado de investigacion en VLA sobre atencion lineal: el codigo fuente `tt-lerobot` y las trazas permiten modificar presets (fidelidades, `num_steps`, `dt`, buckets) para estudiar latencia frente a calidad.
- Educacion y formacion tecnica: como port de referencia muestra como bajar un backbone hibrido Qwen con GatedDeltaNet a `ttnn.generic_op` con megakernels persistentes y arenas bfp8.

## Benchmarks y rendimiento

Evaluacion cerrada en `libero_spatial` (1 chip Blackhole, rejilla de 11x10 workers):

| Metrica | Valor |
|---|---|
| Tasa de exito | 19/20 (95,0 %) |
| Intervalo de confianza Wilson 95 % | [76,4 %, 99,1 %] |
| Latencia mediana de politica | 26,71 ms |
| Latencia p10 / p90 de politica | 26,66 ms / 26,77 ms |
| Latencia E2E mediana | 28,45 ms |
| Llamadas en bucle cerrado | 230 |

Latencia por preset (Token Blackhole, rejilla 11x10):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `c2_l64_s32_n1` | 14,02 ms | 14,00 ms | 14,08 ms |
| `c2_l96_s32_n1` | 14,84 ms | 14,78 ms | 14,88 ms |
| `c2_l128_s32_n1` | 15,25 ms | 15,22 ms | 15,30 ms |
| `c2_l64_s32_n5` | 19,58 ms | 19,54 ms | 19,67 ms |
| `c2_l96_s32_n5` | 20,42 ms | 20,36 ms | 20,48 ms |
| `c2_l128_s32_n5` | 20,94 ms | 20,87 ms | 21,02 ms |
| `c2_l64_s32_n10` | 26,55 ms | 26,51 ms | 26,62 ms |
| `c2_l96_s32_n10` | 27,40 ms | 27,35 ms | 27,46 ms |
| `c2_l128_s32_n10` | 28,03 ms | 27,98 ms | 28,08 ms |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole en configuracion `p150` o QuietBox 2 `p300c`; el demo se ejecuta en 1 chip Blackhole.
- Rejilla de workers compilada: `11x10` (scalable, por defecto) o `12x10` (ethernet).
- VRAM estimada: no disponible; la memoria relevante es la SRAM L1 del chip (estado recurrente `[128,128]` FP32, buffers bfp8 y 6 caches KV persistentes en L1/DRAM del dispositivo).
- GPU recomendadas: no aplica; este paquete esta especializado en Tenstorrent y no contiene kernels para CUDA/ROCm. Para GPU se usaria el modelo base `lerobot/g05_base` (no incluido aqui).
- Opciones de despliegue: servidor FastAPI propio (`code/server/app.py --weights lerobot/g05_libero --port 20000`), con entorno `scripts/tt_env.sh 1chip 0`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias de 14-28 ms por preset segun `num_steps` y `prompt_bucket`; throughput exacto no disponible. El stage de merger MLP consume 4,49 ms.
- Numero de pasos del integrador: configurable entre 1 y 16 en runtime sin recaptura de trazas.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `changh95/g05-base-p150` | Port VLA con megakernel | Qwen3.5 hibrido (18 GatedDeltaNet + 6 Full Attn) + expert flow matching | no disponible (P=192-256 tokens por bucket) | other | Tenstorrent Blackhole |
| `lerobot/g05_base` | VLA base (pesos) | Qwen3.5 hibrido + expert flow matching | no disponible | no disponible | GPU/CPU estandar |
| `lerobot/g05_libero` | Checkpoint LIBERO del G0.5 | idem | no disponible | no disponible | GPU/CPU estandar |

No se dispone de datos de comparacion con otros VLA open source (por ejemplo pi0, OpenVLA o GR00T) en la informacion proporcionada; no se pueden dar cifras comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos; solo trazas y programas compilados. Cualquier uso requiere descargar `lerobot/g05_base` o `lerobot/g05_libero` desde el Hub en runtime.
- Dependencia fuerte de hardware Tenstorrent Blackhole; no es ejecutable en GPU NVIDIA ni AMD tal cual.
- La licencia es "other", sin texto de licencia incluido en la informacion disponible: hay que revisar los terminos antes de uso comercial.
- Presupuesto de prompt muy acotado (bucket maximo de 128 tokens no-imagen, P<=256): no apto para instrucciones largas ni razonamiento textual extenso.
- Numero de camaras y bucket de prompt fijados en compilacion (1-3 camaras, buckets {64, 96, 128}); cambiarlos exige recompilar.
- El evaluador LIBERO-Spatial usa 20 episodios; el intervalo de confianza Wilson es [76,4 %, 99,1 %], por lo que la estimacion tiene varianza alta.
- Riesgo de alucinacion en la generacion de estrategias de accion no cuantificado en la informacion disponible.
- No se reporta composicion del dataset de entrenamiento, sesgos conocidos ni analisis de robustez fuera de distribucion.
- Si se usa en produccion, hay que validar la estabilidad del integrador Euler con `num_steps` bajos (n=1 a n=5) frente a n=10, y el impacto de `dt` en la precision de trayectoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/g05-base-p150
- Modelo base: https://huggingface.co/lerobot/g05_base
- Pesos de demo LIBERO: https://huggingface.co/lerobot/g05_libero
- Port `tt-lerobot`: https://github.com/changh95/tt-lerobot
- Paper: https://arxiv.org/abs/2509.00576
- Demo en video: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/g05_libero_spatial.mp4
- Poster del demo: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/g05_libero_spatial_poster.png
- Metadatos del demo: https://huggingface.co/changh95/g05-base-p150/blob/main/demo/manifest.json
- Documentacion de serving: https://huggingface.co/changh95/g05-base-p150/blob/main/SERVING.md
- Presets de rendimiento: https://huggingface.co/changh95/g05-base-p150/blob/main/PERF_PRESETS.md
