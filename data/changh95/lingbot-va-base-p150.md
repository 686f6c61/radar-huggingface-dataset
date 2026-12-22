# changh95/lingbot-va-base-p150

## Resumen

`changh95/lingbot-va-base-p150` es un paquete de megakernel persistente y modular para el modelo de robotica y world-model LingBot-VA (base `lerobot/lingbot_va_base`), portado a hardware Tenstorrent Blackhole en sus variantes `p150` y QuietBox 2 `p300c`. No es un modelo nuevo: es una implementacion de inferencia de bajo nivel que ejecuta el pipeline completo de video-accion (video-action) mediante programas de dispositivo `ttnn.generic_op` reproducidos desde trazas de Metal.

El sistema consta de cuatro etapas persistentes. La etapa 1 (`LVA_VIDEO_LOOP`) ejecuta un DiT de video Wan2.2-5B de 30 capas con atencion FlashAttention en streaming y CFG en dispositivo; la etapa 2 (`LVA_ACTION_LOOP`) ejecuta un DiT de accion Wan2.2-5B de 30 capas que comparte la misma arena de pesos bfp8 de 4,50 GB y la cache KV de 1,84 GB; las etapas 3 y 4 realizan el commit de keyframes de video y de acciones ejecutadas en la cache KV en anillo de 5 tiles.

Su relevancia radica en que demuestra inferencia de un world-model de robotica de ~5B parametros en un unico chip Blackhole con latencias de decenas a cientos de milisegundos por chunk de 16 acciones, con un 100% de exito (20/20) en el benchmark cerrado LIBERO-Long. El repositorio no contiene pesos: estos se descargan en tiempo de ejecucion desde `lerobot/lingbot_va_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos DiT Wan2.2-5B de 30 capas (video y accion) con flow matching, ejecutados como megakernel persistente sobre Tenstorrent Blackhole |
| Parametros totales | No disponible de forma explicita (los DiT son de escala 5B cada uno, segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atencion `attn_window=30`; cache KV en anillo de 80 tiles; 64 slots de texto colapsado |
| Tipos de cuantizacion | Pesos en bfp8 (arena de 4,50 GB); residuales L1 en fp32; fidelidad configurable HiFi2/HiFi3 para MM y atencion |
| Idiomas soportados | No disponible (instrucciones en lenguaje natural via UMT5-XXL) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible en el repo (tamano 0,0 GB); los pesos se descargan de `lerobot/lingbot_va_base` en tiempo de ejecucion |

## Arquitectura y entrenamiento

El modelo subyacente, LingBot-VA, es un world-model de video-accion (video-action model) basado en dos DiT de Wan2.2-5B de 30 capas. El DiT de video tiene `H=3072`, `F=14336` y 24 cabezas de 128 dimensiones; el DiT de accion comparte exactamente la misma arena de pesos bfp8 y la cache KV. La generacion usa FlowMatch (flow matching) con pasos de denoising configurables en tiempo de ejecucion (1..25 para video y 1..50 para accion) y guidance scale CFG entre 1,0 y 10,0.

El port a Blackhole implementa innovaciones de bajo nivel: programas de dispositivo `ttnn.generic_op` persistentes reproducidos desde trazas de Metal, LayerNorm/RMSNorm(3072) con arbol de 8 reductores en dos niveles, multicast de bloques K de 16 tiles con doble buffer, RoPE 3D complejo exacto `[even|odd]`, FlashAttention con KV en streaming de hasta 80 tiles, cross-attention de texto colapsado de 64 slots, GELU-tanh por Horner y bucle Euler de FlowMatch con CFG en dispositivo. El commit de video y accion usa `update_cache=2` y una cache FIFO intercalada de 5 tiles con 15 chunks. No se dispone de datos de entrenamiento, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de video y prediccion de acciones para robotica manipulativa (pipeline `robotics`).
- Control cerrado de bucle (closed-loop) con chunks de 16 acciones (4 frames x 4 acciones por frame).
- Condicionamiento por instruccion en lenguaje natural mediante texto cacheado con UMT5-XXL.
- Entrada de dos camaras RGB (agentview y wrist), redimensionadas de 256x256 a 128x128.
- Denoising configurable por pasos de FlowMatch con guidance scale CFG ajustable.
- Cache KV persistente en anillo con ventana de atencion de 30 y commit de keyframes y acciones ejecutadas.
- Inferencia en un unico chip Tenstorrent Blackhole (`p150` o `p300c`) via FastAPI.
- No se documentan capacidades de tool calling, agentes multi-paso ni thinking mode.

## Casos de uso

- Evaluacion de politicas en simulacion LIBERO-Long: el paquete ejecuta el bucle cerrado sobre MuJoCo `libero_10` con un 100% de exito (20/20) y una latencia mediana de 565,29 ms por chunk de 16 acciones, adecuado para validar politicas de manipulacion en simulacion.
- Robotica manipulativa en tiempo real: con 35,33 ms por accion en el preset `v5_a10`, el modelo puede cerrar el bucle de control a frecuencia de decenas de hercios en un chip, lo que permite controlar brazos manipuladores con dos camaras.
- Prototipado de world-models de video-accion: los presets de latencia (desde 97,55 ms en `v1_a1` hasta 1.699,50 ms en `v20_a50`) permiten explorar el compromiso entre calidad de generacion y latencia sin recompilar.
- Despliegue en hardware Tenstorrent: el servidor FastAPI (`code/server/app.py`) expone `/predict`, `/health` e `/info`, util para integrar el modelo en pipelines de robotica sobre aceleradores Blackhole.
- Investigacion en inferencia de bajo nivel: el codigo de megakernel persistente con `ttnn.generic_op`, trazas de Metal y arena de pesos compartida sirve como referencia para portar modelos de difusion a hardware Tenstorrent.
- Generacion de datos sinteticos de video-accion: el DiT de video puede generar rollouts condicionados por instruccion para aumentar datasets de entrenamiento de politicas roboticas.
- Benchmarking de fidelidad numerica: los parametros `LVA_MM_FID` y `LVA_ATT_FID` (HiFi2/HiFi3) permiten medir el impacto de la precision en la calidad de las predicciones.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| LIBERO-Long (`libero_10`) success rate | 20/20 (100,0%), IC 95% Wilson [83,9%, 100,0%] |
| Latencia de politica (mediana) | 565,29 ms / chunk de 16 acciones (35,33 ms / accion, `v=5, a=10`) |
| Latencia p10 / p90 | 448,20 ms / 645,24 ms (363 llamadas en bucle cerrado) |
| Preset `v1_a1_denoise` | 97,55 ms (p10 97,49, p90 97,67) |
| Preset `v4_a8_denoise` | 329,58 ms (p10 329,54, p90 329,63) |
| Preset `v5_a10_denoise` | 401,68 ms (p10 401,64, p90 401,75) |
| Preset `v5_a10_full_chunk` | 460,45 ms (p10 460,40, p90 460,56) |
| Preset `v10_a20_denoise` | 762,70 ms (p10 762,61, p90 762,79) |
| Preset `v10_a20_full_chunk` | 821,40 ms (p10 821,30, p90 821,54) |
| Preset `v20_a50_denoise` | 1.640,93 ms (p10 1.640,71, p90 1.641,08) |
| Preset `v20_a50_full_chunk` | 1.699,50 ms (p10 1.699,42, p90 1.702,09) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete esta disenado para un unico chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`), con arena de pesos bfp8 de 4,50 GB y cache KV de 1,84 GB.
- GPU recomendadas: no aplica; el despliegue es sobre Tenstorrent Blackhole, no sobre GPU NVIDIA.
- Cabe en GPU de consumo: no disponible; el port es especifico de Tenstorrent.
- Opciones de despliegue: `tt-lerobot` con `scripts/tt_env.sh 1chip 0` y servidor FastAPI (`code/server/app.py --weights lerobot/lingbot_va_libero_long --port 20000`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 97,55 ms (`v1_a1_denoise`) y 1.699,50 ms (`v20_a50_full_chunk`) por chunk en un chip con grid escalable `11x10`; 35,33 ms por accion en el preset de demo.
- Rejilla de trabajadores compilada: `11x10` (tensix escalable) o `12x10` (eth).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/lingbot-va-base-p150` | DiT Wan2.2-5B x2 (escala 5B) | Ventana atencion 30, cache 80 tiles | LIBERO-Long 20/20 (100%) | Apache-2.0 | HF (port Tenstorrent) |
| `lerobot/lingbot_va_base` | DiT Wan2.2-5B x2 (escala 5B) | No disponible | No disponible | No disponible | HF (modelo base) |
| `lerobot/lingbot_va_libero_long` | No disponible | No disponible | No disponible | No disponible | HF (pesos de demo) |

No se dispone de datos de benchmarks de los modelos base para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamano 0,0 GB); requiere descargar `lerobot/lingbot_va_base` en tiempo de ejecucion desde Hugging Face Hub.
- Depende de hardware Tenstorrent Blackhole y de la libreria `tt-lerobot`; no es portable a GPU sin un port adicional.
- La evaluacion publicada se limita a LIBERO-Long en simulacion MuJoCo; no hay evidencia de rendimiento en robot fisico ni en otros entornos.
- La ventana de atencion (`attn_window=30`) y la cache KV en anillo de 80 tiles limitan la longitud de historial; no se documenta comportamiento fuera de ese rango.
- No se informa de sesgos, tasas de alucinacion ni cobertura de idiomas; las instrucciones en lenguaje natural dependen de UMT5-XXL sin datos de evaluacion multilingue.
- Los parametros compilados (geometria de frames, numero de camaras, fidelidad) requieren recompilar la traza si se cambian; solo los parametros de ejecucion (pasos, guidance, seed) son ajustables sin recompilar.
- La licencia Apache-2.0 se aplica al paquete de codigo; la licencia de los pesos base debe verificarse en `lerobot/lingbot_va_base` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/lingbot-va-base-p150
- Modelo base: https://huggingface.co/lerobot/lingbot_va_base
- Pesos de demo LIBERO-Long: https://huggingface.co/lerobot/lingbot_va_libero_long
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Paper / repositorio original: https://github.com/Robbyant/lingbot-va
- Demo de video: https://huggingface.co/changh95/lingbot-va-base-p150/resolve/main/demo/lingbot_va_libero_10.mp4
- Manifiesto de demo: https://huggingface.co/changh95/lingbot-va-base-p150/blob/main/demo/manifest.json
