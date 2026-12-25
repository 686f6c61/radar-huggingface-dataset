# changh95/lawam-base-p150

## Resumen
lawam-base-p150 es un paquete de megakernels persistentes y modulares para ejecutar el modelo LaWAM (World-Action Model para robotica) sobre aceleradores Tenstorrent Blackhole, en las variantes p150 y QuietBox 2 p300c. Lo publica el usuario changh95 y deriva del modelo base jialei02/lawam-pretrain-lerobot, cuyos pesos no se incluyen en el repositorio: se descargan desde Hugging Face Hub en tiempo de ejecucion.

El modelo combina un backbone de vision-lenguaje Qwen3-VL-2B (solo las 16 primeras capas del LM mas el encoder ViT de 24 capas y los mergers DeepStack), un encoder DINOv3 ViT-B/16 y un modulo de prediccion de latentes (LAMDecoderV2 con AdaLN) para generar la siguiente "frame" latente, seguido de un AlternateVLDiT de 16 capas que ejecuta N pasos de Euler para producir acciones de robot. Todo se implementa con programas de dispositivo `ttnn.generic_op` reproducidos a partir de trazas de Metal, con pesos en `bfloat8_b`.

Es relevante porque demuestra inferencia de un world-action model de robotica en un chip Tenstorrent Blackhole con latencias de policy por debajo de 20 ms en bucle cerrado: en la demo sobre LIBERO-Spatial obtiene 20/20 episodios con exito (100 %, IC de Wilson al 95 % [83.9 %, 100 %]) y una latencia de policy con mediana de 18.98 ms. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular de megakernels persistentes sobre Tenstorrent Blackhole: ViT Qwen3-VL-2B (24L) + 16 capas LM de Qwen3-VL-2B + DINOv3 ViT-B/16 (11 capas activas, n=-2) + LAMDecoderV2 AdaLN de 12 capas + AlternateVLDiT de 16 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta buckets de prompt de 224, 256, 288 y 320 tokens) |
| Tipos de cuantizacion | `bfloat8_b` (8 bancos) en ViT, LM, DINOv3 y DiT; mezcla de fidelidad `HiFi2`/`LoFi` y `HiFi4` en estadisticas, mascaras y QFormer |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible en el repositorio (0.0 GB); los pesos se descargan en tiempo de ejecucion desde jialei02/lawam-pretrain-lerobot |

## Arquitectura y entrenamiento
La inferencia se divide en seis kernels persistentes: `VisionMK` (Qwen3-VL-2B ViT de 24 capas con mergers DeepStack en los bloques 5, 11, 17 y 23; 2 camaras x 256 parches a 128 x 2048 en 4.06 ms, 2.16x de aceleracion), `PrefixMK` (16 primeras capas del LM de Qwen3-VL-2B mas RMSNorm final; 3.61 ms a 239.9 GB/s), `DINOv3MK` (DINOv3 ViT-B/16 con 11 capas activas y plegado de LayerScale; 1.20 ms), `LAMDecoderMK` (QFormer de 16 tiles con doble buffer y LAMDecoderV2 de 12 capas con AdaLN de 6 filas en paralelo; 1.75 ms), `DiTPrepMK` (proyeccion `enc_vlm` de 2048 a 768 con normalizacion y K/V de capas de cross-attention; 0.21 ms) y `DiTLoopMK` (AlternateVLDiT de 16 capas con N pasos de Euler en tiempo de ejecucion; 6.08 ms con N=10, 336.5 GB/s y PCC extremo a extremo de 0.9999). El digests del codigo fuente del kernel es `9e5335d39a386179`.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica principal es la compilacion de trazas de Metal en programas `ttnn.generic_op` persistentes, con relays horizontales sin contencion `NOC_1`, cross-attention paralela residente en L1, arbol de estadisticas de LayerNorm de 4 vias y GELU de Horner con `VectorMode::R`. El grid de trabajadores es escalable (`11x10` tensix por defecto o `12x10` con ethernet) y varios parametros son compilados (2 camaras, buckets de prompt, 16 capas LM, 11 capas DINO, 12 capas LAM, 16 capas DiT, horizonte de accion 8, fidelidad `HiFi2`) frente a otros ajustables en tiempo de ejecucion (`num_steps` de 1 a 16, `dt`, `embodiment_id` de 0 a 31, `prompt_bucket` y `seed`).

## Capacidades
- Control de robotica de extremo a extremo: consume dos imagenes RGB (camara `agentview` y `wrist`) y una cadena de tarea, y devuelve una accion con horizonte de 8 tokens.
- Prediccion de latentes visuales (world model): genera la siguiente frame latente `h_{t+1}` de 256 x 768 mediante LAMDecoderV2.
- Vision multimodal: encoder Qwen3-VL-2B ViT con mergers DeepStack y encoder DINOv3 ViT-B/16 para representaciones densas.
- Generacion de acciones por difusion: AlternateVLDiT de 16 capas ejecutando N pasos de Euler configurables (por defecto 10).
- Condicionamiento multilingue o por instrucciones de texto, limitado a lo que admita el backbone Qwen3-VL-2B; los idiomas concretos no estan disponibles.
- Modo determinista: el ruido de difusion se controla con `seed`.
- Multi-embodiment: `embodiment_id` seleccionable en tiempo de ejecucion entre 0 y 31 (por defecto 25).
- Despliegue en servidor HTTP con FastAPI (`/health`, `/info`, `/predict`).
- No se documentan capacidades de tool calling, uso de agentes generales, audio ni thinking mode.

## Casos de uso
- Manipulacion robotica en simulacion: el paquete permite ejecutar el policy LaWAM en bucle cerrado sobre MuJoCo con `MUJOCO_GL=egl`, como demuestra la evaluacion sobre LIBERO-Spatial con 100 % de exito y 18.98 ms de latencia mediana.
- Control de brazo robotico en tareas espaciales: dado que usa dos camaras (agentview y wrist) y un horizonte de accion de 8 tokens, encaja en tareas de pick-and-place y apilamiento con requisitos de tiempo real por debajo de 20 ms.
- Investigacion en world-action models: permite validar arquitecturas hibridas VLM + DiT de difusion en hardware no GPU, con metricas por kernel y ancho de banda reportadas (por ejemplo 336.5 GB/s en el bucle DiT).
- Benchmarking de tenstorrent: el repositorio sirve como referencia reproducible para medir megakernels persistentes `ttnn.generic_op` con latencias p10/p90 por bucket de prompt.
- Prototipado de integracion en pipelines de robotica: el servidor FastAPI con `/predict` expone imagenes y prompt como peticion HTTP, lo que facilita conectar un simulador o un middleware de control.
- Experimentacion con difusion en tiempo real: con `num_steps` ajustable de 1 a 16 sin recompilar, permite trazar la curva de precision frente a latencia (11.45 ms con N=1 hasta 16.83 ms con N=10 en bucket 224).
- Despliegue en la nube o en servidores de investigacion con el port tt-lerobot, que permite alternar el grid de trabajadores entre `11x10` (tensix) y `12x10` (ethernet).

## Benchmarks y rendimiento

Evaluacion de bucle cerrado en LIBERO-Spatial (MuJoCo, 1 chip Blackhole, grid `11x10`):

| Metrica | Valor |
|---|---|
| Episodios de exito | 20 / 20 (100.0 %) |
| Intervalo de Wilson al 95 % | [83.9 %, 100.0 %] |
| Latencia mediana del policy | 18.98 ms |
| Latencia p10 / p90 | 18.54 ms / 20.03 ms |
| Llamadas en bucle cerrado | 267 |
| Latencia extremo a extremo mediana | 18.98 ms (p10 18.54 ms, p90 20.05 ms) |

Latencia por preset (1 chip Blackhole, grid `11 x 10`, mediana de replay en ms):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `bucket=224, N=1` | 11.45 | 11.42 | 11.48 |
| `bucket=224, N=4` | 13.24 | 13.22 | 13.26 |
| `bucket=224, N=10` | 16.83 | 16.81 | 16.84 |
| `bucket=256, N=1` | 11.68 | 11.65 | 11.70 |
| `bucket=256, N=4` | 13.48 | 13.47 | 13.50 |
| `bucket=256, N=10` | 17.07 | 17.03 | 17.09 |
| `bucket=288, N=1` | 11.83 | 11.79 | 11.86 |
| `bucket=288, N=4` | 13.64 | 13.62 | 13.65 |
| `bucket=288, N=10` | 17.20 | 17.17 | 17.23 |
| `bucket=320, N=1` | 12.07 | 12.01 | 12.09 |
| `bucket=320, N=4` | 13.89 | 13.86 | 13.92 |
| `bucket=320, N=10` | 17.46 | 17.43 | 17.50 |

Latencia por kernel dentro del pipeline: `VisionMK` 4.06 ms, `PrefixMK` 3.61 ms (239.9 GB/s), `DINOv3MK` 1.20 ms, `LAMDecoderMK` 1.75 ms, `DiTPrepMK` 0.21 ms, `DiTLoopMK` 6.08 ms con N=10 (336.5 GB/s).

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelos comparables en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: 1 chip Tenstorrent Blackhole en variante p150 o QuietBox 2 p300c; no esta pensado para GPU NVIDIA/AMD.
- VRAM: no disponible (el modelo no usa memoria de GPU, sino DRAM y memoria tensix del chip Blackhole).
- Grid de trabajadores: `11x10` tensix (por defecto) o `12x10` con ethernet escalable.
- No cabe en GPU consumer porque los kernels `ttnn.generic_op` se compilan para la arquitectura Tenstorrent; no se documenta port a CUDA.
- Despliegue: servidor FastAPI del port tt-lerobot (`python code/server/app.py --weights jialei02/lawam-libero-sft-lerobot --port 20000`), con endpoints `/health`, `/info` y `/predict`.
- Latencia de policy: mediana de 18.98 ms en bucle cerrado; replay entre 11.45 ms (bucket 224, N=1) y 17.46 ms (bucket 320, N=10).
- Throughput: no disponible de forma explicita; el ancho de banda medido es 239.9 GB/s en `PrefixMK` y 336.5 GB/s en `DiTLoopMK`.
- Entorno: requiere el repositorio `changh95/tt-lerobot` y el script `scripts/tt_env.sh 1chip 0`.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lawam-base-p150 | World-action model compilado para Tenstorrent | Qwen3-VL-2B (16L LM) + DINOv3 ViT-B/16 + LAMDecoderV2 + AlternateVLDiT 16L | Buckets de prompt 224-320 tokens | LIBERO-Spatial 20/20; 18.98 ms de latencia de policy | MIT | Hugging Face (repo de kernels); pesos en jialei02/lawam-pretrain-lerobot |
| jialei02/lawam-pretrain-lerobot | Modelo base de LaWAM (pretrain) | Arquitectura LaWAM completa | no disponible | no disponible | no disponible | Hugging Face |
| jialei02/lawam-libero-sft-lerobot | Variante SFT de LaWAM para LIBERO | Arquitectura LaWAM completa | no disponible | no disponible | no disponible | Hugging Face |
| Otros world-action models sobre GPU | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Dependencia de hardware propietario: los kernels solo funcionan en Tenstorrent Blackhole (`p150`/`p300c`) con `ttnn` y `tt-metal`; no hay soporte documentado para GPU.
- El repositorio no contiene los pesos (0.0 GB); sin acceso a jialei02/lawam-pretrain-lerobot no se puede ejecutar el modelo.
- Varios parametros son fijos en compilacion (2 camaras, buckets de prompt, numero de capas de LM, DINO, LAM y DiT, horizonte de accion 8, fidelidad `HiFi2`); cambiarlos requiere recompilar las trazas.
- El bucket de prompt maximo documentado es 320 tokens, lo que limita instrucciones largas y conversaciones extensas.
- El评为 de idiomas no esta disponible; el comportamiento multilingue depende del backbone Qwen3-VL-2B y no esta verificado en la ficha.
- La demo de 20/20 se realizo exclusivamente en LIBERO-Spatial en simulacion; no hay resultados publicados en robot real ni en otros entornos de manipulacion.
- Riesgo de alucinacion y sesgos del backbone VLM y del encoder DINOv3: no se documentan analisis de sesgo ni mitigações.
- La prediccion de difusion usa `bfloat8_b`, por lo que la fidelidad numerica es reducida; se reporta un PCC extremo a extremo de 0.9999 en el bucle DiT, pero no hay analisis de sensibilidad a la cuantizacion por tarea.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero conviene revisar las licencias de los modelos base (Qwen3-VL-2B, DINOv3) si se redistribuyen pesos derivados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/changh95/lawam-base-p150
- Modelo base (pesos): https://huggingface.co/jialei02/lawam-pretrain-lerobot
- Pesos de la demo SFT: https://huggingface.co/jialei02/lawam-libero-sft-lerobot
- Paper: https://arxiv.org/abs/2606.15768
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Manifest de la demo: demo/manifest.json (relativo al repositorio)
- Notas de la demo: demo/README.md (relativo al repositorio)
- Guia de servido: SERVING.md (relativo al repositorio)
- Video de demo: https://huggingface.co/changh95/lawam-base-p150/resolve/main/demo/lawam_libero_spatial.mp4
