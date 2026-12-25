# eumesmobernas/Breadchonk-Nano-95B-v3-DownBoost-37G-Radiance

## Resumen

Breadchonk-Nano-95B-v3-DownBoost-37G-Radiance es una cuantizacion asimetrica de 37,04 GiB en formato `.rad` del modelo `chleba/breadchonk-nano-95b` (v3.0), un fine-tune sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos. La publica el usuario `eumesmobernas` y esta pensada para inferencia local en equipos con 16 GB de VRAM AMD (RX 9070 XT, RDNA4) y 32 GB de RAM DDR5, sin recurrir a swap.

El valor diferencial de esta build es el tratamiento asimetrico de las capas MoE: el tronco denso y los expertos compartidos se mantienen en INT8, mientras que 16 de las 28 capas `ffn_down_exps` suben a `u3`/`u4` calibradas con EXPCALIB y todas las `ffn_gate_up_exps` se mantienen en `u2`. Segun los datos del autor, esto reduce la perplexidad frente a la build stock `IQ2R-XL` y acelera la generacion de codigo en tareas de ingenieria, con una huella cargada de 33,93 GiB en modo solo texto y cero swap.

Es relevante ahora porque demuestra que es posible ejecutar un modelo MoE de 95B con ventana de contexto de 320K en una GPU consumer AMD de 16 GB mediante tiering de expertos entre VRAM y RAM del host, usando el motor Radiance v2.13.0 con ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con activacion ReLU² y MTP acoplado |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | 320K (con KV FP8) |
| Tipos de cuantizacion | Asimetrica: tronco denso y expertos compartidos en INT8; `ffn_down_exps` en `u3`/`u4` calibrada EXPCALIB (16 de 28 capas); `ffn_gate_up_exps` y MTP en `u2` GPTQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia "other" con enlace a LICENSE.md) |
| Formato de pesos | `.rad` (Radiance), con `.recipe` y config YAML de servidor incluidos |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE con activacion ReLU² en los expertos y un modulo MTP (Multi-Token Prediction) acoplado. El fine-tune `chleba/breadchonk-nano-95b` v3.0 introduce, segun la model card, un JEPA temporal step-PRM y DPO para evitar derivas ("derailment DPO"), lo que se traduce en menos bucles de razonamiento.

Esta build concreta no reentrena: reagrupa pesos cuantizados de dos fuentes previas de `danielcherubini` (las builds `IQ2R-XL` y `IQ3R-S` calibradas con EXPCALIB) y los combina con el tronco denso en INT8 del propio `chleba/breadchonk-nano-95b`. La innovacion tecnica es la cuantizacion asimetrica: al ser ReLU² una activacion que genera picos de valores atipicos en la salida de `ffn_down_exps` hacia el flujo residual, mientras que la entrada de `ffn_gate_up_exps` pasa por RMSNorm suave, el autor asigna mas bits (`u3`/`u4`) a las capas de bajada de las capas de entrada (`blk.5-16`) y de salida (`blk.45-66`), y mantiene `u2` en las de subida. El proceso de ensamblado se realiza en CPU en aproximadamente 37 segundos mediante un parche que habilita `--reuse` multiple en `rad-convert`.

## Capacidades

- Generacion de texto autoregresiva en ingles con modos de razonamiento configurables (`reasoning-effort`: low, medium, minimal, xhigh/max).
- Razonamiento multi-paso con presupuesto de tokens de pensamiento limitable (`thinking-token-budget: 6144` sugerido) y mitigacion de bucles de pensamiento mediante el fine-tune.
- Generacion de codigo con resultados medidos en benchmarks de ingenieria (Go, Python).
- Prediccion multi-token (MTP) acoplada para acelerar el decoding.
- Soporte de contexto muy largo: hasta 320K tokens con KV cache en FP8.
- Capacidad multimodal opcional: torre de vision Pixtral en BF16 (3,11 GiB) que, segun el autor, solo conviene cargar con 48-64 GB de RAM; en 32 GB recomienda mantener solo texto (`mm-max-patches: 0`).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Inferencia local de un modelo de 95B en una unica GPU AMD RX 9070 XT de 16 GB: el tiering de expertos entre VRAM y RAM del host permite cargar 33,93 GiB con cero swap, algo que builds cuantizadas mas agresivas no logran sin sacrificar calidad.
- Asistentes de programacion para repositorios completos: con 320K de contexto y resultados medidos de 100/100 en `deep-eng-v1` sobre 7 repositorios Go y Python, es adecuado para tareas de depuracion (`-race`), refactorizacion y revision de codigo en un servidor de desarrollo.
- Generacion de codigo en pipelines de ingenieria con presupuesto controlado: el modo `reasoning-effort: low` y `thinking-token-budget: 6144` reducen el consumo de tokens (hasta -49,6% en los datos del autor frente a la build stock) manteniendo la tasa de exito.
- Prototipado de agentes de largo horizonte en equipos de trabajo sin acceso a cluster: el contexto de 320K permite mantener el historial completo de una tarea larga sin truncamientos.
- Evaluacion de modelos MoE con MTP en plataformas RDNA4/ROCm: la ficha incluye receta reproducible, patch de conversor y logs, apto para investigadores que comparan estrategias de cuantizacion asimetrica.
- Despliegue de servidor de texto local con Radiance (config YAML incluida): para equipos con 32 GB de RAM y GPU AMD consumer, sirve como backend de chat o completado sobre intranet sin dependencia de la nube.
- Experimentacion con la torre de vision Pixtral en maquinas con 48-64 GB de RAM: escenarios de vision-lenguaje con `mm-max-patches: 1536` y torre en RAM.

## Benchmarks y rendimiento

Datos medidos por el autor en AMD RX 9070 XT (16 GB VRAM) + 32 GB RAM con Radiance v2.13.0:

| Metrica | NemoChonk stock `IQ2R-XL` (34,71 GiB) | Breadchonk `IQ2R-XL` (34,71 GiB) | Esta build (37,04 GiB, solo texto) |
|---|---:|---:|---:|
| Huella cargada / swap | 34,71 GiB / 0 MiB | 34,71 GiB / 0 MiB | 33,93 GiB / 0 MiB (4,0 GiB RAM libre) |
| Perplexidad en hold-out (17 de codigo + WT2) | no disponible | 5,2966 | 5,2793 (-0,33%) |
| `infra-code-v1` (T=1.0, low, 16K) | 100/100 (21.194 tok, 168,1 s) | 100/100 (13.562 tok, 109,5 s) | 100/100 (10.825 tok, 98,8 s, 1,70x mas rapida) |
| `deep-eng-v1` (7 repos Go/Python, `omp`) | 97/100 (6/7, 24,5 min, 165,3K tok) | no disponible | 100/100 (7/7, 13,5 min, 83,3K tok, 1,82x mas rapida, -49,6% tokens) |
| Velocidad de decode | 129,0 t/s | 128,2 t/s | 114,6 t/s (pico 130,9 t/s) |

## Requisitos de hardware

- VRAM: 16 GB recomendados (RX 9070 XT). La huella cargada en modo texto es 33,93 GiB repartida entre VRAM y RAM del host.
- RAM del host: 32 GB DDR5 minimo, con `host-pool-mib: 22528` y `host-headroom-mib: 1024`; resto de 48-64 GB para cargar la torre de vision Pixtral.
- Configuracion obligatoria del motor: `placement: expert_tiered`, `embedding-placement: ram`, `kv-cache-dtype: fp8`, `RADIANCE_CPU_TAIL=0` en CPU de 6 nucleos.
- GPU recomendadas para este build: AMD RX 9070 XT 16 GB (RDNA4) con ROCm; el autor no reporta datos en GPUs NVIDIA ni en otras AMD.
- Motor de despliegue: Radiance v2.13.0 (Codeberg) con ROCm; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento medido: 114,6 t/s de decode medio y 130,9 t/s de pico en la configuracion indicada; temprano o variado segun `reasoning-effort`.
- Carga de ambos modos (texto y vision) excede los 32 GB de RAM segun el autor (aprox. 1,3 GiB de swap), por lo que el modo vision exige 48-64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (`eumesmobernas`) | 95B totales / 7B activos | 320K | `.rad`, 37,04 GiB, asimetrica INT8 + `u2`/`u3`/`u4` | `mistral-5-ecosystem-open-weight-license` | Hugging Face |
| `danielcherubini/NemoChonk-Nano-95B-A7B-Preview-Radiance` `IQ2R-XL` | 95B / 7B | no disponible en la informacion (320K segun config) | `.rad`, 34,71 GiB, 23/28 capas en `u2` en down y gate_up | no disponible | Hugging Face |
| `danielcherubini` `IQ3R-XS` | 95B / 7B | no disponible | `.rad`, 41,10 GiB | no disponible | Hugging Face |
| `chleba/breadchonk-nano-95b` v3.0 | 95B / 7B | no disponible | pesos sin cuantizar (formato no indicado) | no disponible | Hugging Face |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B | no disponible | pesos base | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no hay evaluaciones de sesgo publicadas en la informacion disponible; el modelo solo declara soporte de ingles, por lo que su comportamiento en otros idiomas es incierto.
- Riesgo de alucinacion: aunque el fine-tune con DPO mitiga derivas en razonamiento, la perplexidad en hold-out es 5,28 y no se proporcionan pruebas de veracidad o factualidad; en produccion conviene validar salidas.
- Contexto efectivo: la ventana nominal es 320K con KV FP8, pero las pruebas reportadas usan 16K; no hay datos sobre degradacion en contextos mas largos.
- Licencia: `mistral-5-ecosystem-open-weight-license` exige revisar LICENSE.md antes de uso comercial; la ficha de Hugging Face marca `license: other`.
- Hardware: la build esta optimizada para AMD RX 9070 XT 16 GB + 32 GB RAM con ROCm y el motor Radiance; su uso en NVIDIA o con otros motores no esta soportado documentalmente.
- Limitacion de la torre de vision: cargarla con 32 GB de RAM provoca swap, por lo que en ese perfil la multimodalidad no esta disponible.
- Dependencias frágiles: la configuracion requiere ajustes concretos de sampling (`temp 1.0`, `top-p 1.0`, `min-p 0.005`), parches del motor y `RADIANCE_CPU_TAIL=0`; fuera de esa combinacion el rendimiento puede caerse.
- El modelo es una cuantizacion experimental de un fine-tune sobre un base "Preview", no un modelo oficial Mistral; riesgos de disponibilidad a largo plazo y falta de garantias de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/eumesmobernas/Breadchonk-Nano-95B-v3-DownBoost-37G-Radiance
- Base fine-tune: https://huggingface.co/chleba/breadchonk-nano-95b
- Base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Builds cuantizadas de referencia: https://huggingface.co/danielcherubini/NemoChonk-Nano-95B-A7B-Preview-Radiance
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Recetas y logs de reproduccion: https://github.com/bernardolsp/rx-9070-xt-local-ai/tree/main/patches/custom-quants
