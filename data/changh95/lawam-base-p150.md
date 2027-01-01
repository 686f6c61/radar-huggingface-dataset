# changh95/lawam-base-p150

## Resumen
LaWAM (Lawam) es un modelo mundial-de-acción (world-action model, WAM) para robótica que combina representaciones visuales y de lenguaje con un decodificador de latentes y un Diffusion Transformer para predecir acciones. Esta ficha trata de la variante `changh95/lawam-base-p150`, un paquete de megakernels persistentes y modulares para el acelerador Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`), compilado con `ttnn.generic_op` y trazas Metal. No es una re-empaquetación de pesos: el repositorio apunta a `jialei02/lawam-pretrain-lerobot`, desde donde se descargan los pesos en tiempo de ejecución.

La relevancia ahora (enero de 2027) es que demuestra inferencia de política robótica de extremo a extremo en una única Blackhole con latencia de política de 18,98 ms en mediana y 100% de éxito (20/20) en el benchmark cerrado LIBERO-Spatial. El paquete se basa en Qwen3-VL-2B, DINOv3 ViT-B/16 y un AlternateVLDiT de 16 capas, con precisión de bajo bit (`bfloat8_b`) y un grafo de megakernels con hasta 16 pasos Euler en tiempo de ejecución sin recompilación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model híbrido: Qwen3-VL-2B (ViT 24 capas + primeros 16 capas del LM), DINOv3 ViT-B/16, QFormer, LAMDecoderV2 AdaLN de 12 capas y AlternateVLDiT de 16 capas con pasos Euler |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto; `prompt_buckets` compilados de 224, 256, 288 y 320 tokens |
| Tipos de cuantizacion | `bfloat8_b` con banca 8; fidelidad mixta `HiFi2` (con `LoFi` en MLP/merger y `HiFi4` en estadísticas/máscaras/QFormer) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No empaquetados en este repo; pesos cargados en tiempo de ejecución desde `jialei02/lawam-pretrain-lerobot` (el repo ocupa 1,0 GB, en su mayoría binarios de kernel y contenedor) |

## Arquitectura y entrenamiento
El paquete `lawam-base-p150` implementa seis megakernels persistentes reproductores de trazas Metal: `VisionMK` (ViT de Qwen3-VL-2B con fusiones DeepStack en bloques 5, 11, 17 y 23, 2 cámaras × 256 parches, 4,06 ms), `PrefixMK` (16 primeras capas del LM más RMSNorm final, 3,61 ms), `DINOv3MK` (11 capas activas con `n=-2`, 1,20 ms), `LAMDecoderMK` (QFormer de 16 tiles con doble buffer y AdaLN paralelo a 6 filas, 1,75 ms), `DiTPrepMK` (proyección `enc_vlm` de 2048 a 768 más todas las K/V de 8 capas cruzadas, 0,21 ms) y `DiTLoopMK` (16 capas AlternateVLDiT con `N` pasos Euler, atención cruzada paralela a 2 vías residente en L1 y árbol de estadísticas paralelo a 4 vías, 6,08 ms con `N=10`, 336,5 GB/s, PCC E2E 0,9999).

Los parámetros compilados quedan fijados en la traza: rejilla de trabajadores `11×10`, dos cámaras (`agentview` y `wrist`), 16 capas de LM, 11 de DINOv3, 12 de decodificador LAM y 16 de DiT, horizonte de acción de 8 tokens. Los parámetros en ejecución ajustan `num_steps` (1 a 16), `dt`, `embodiment_id` (0 a 31), `prompt_bucket`, `seed` y las 2 imágenes RGB más el texto de la tarea. No se dispone de datos sobre el conjunto de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades
- Política de visio-lenguaje-acción en bucle cerrado: recibe dos fotogramas RGB y un texto de tarea y produce tokens de acción con horizonte 8.
- Razonamiento visual multi-cámara: codificación con Qwen3-VL-2B y DINOv3 ViT-B/16.
- Predicción de latentes futuras mediante un Diffusion Transformer de 16 capas con `N` pasos Euler configurable en tiempo de ejecución.
- Acondicionamiento por `embodiment_id` (32 configuraciones en DRAM) para generalizar a distintos robots.
- Integración con `ttnn` y `tt-metal` en chips Tenstorrent Blackhole (`p150`, `p300c`), sin recompilación para `num_steps`, `seed` y bucket de prompt (en parte).
- Soporte de servicio HTTP con `POST /predict` y contenedor OCI (`tt-model/lawam-base-p150:50e3aeb698a3`).
- No hay evidencia en la información disponible de tool calling, capacidades de agente general ni multilingüismo textual.

## Casos de uso
- Manipulación robótica en bucle cerrado (por ejemplo, LIBERO-Spatial): la velocidad de 18,98 ms de mediana en una Blackhole permite control a más de 50 Hz con latencias p90 de 20,05 ms.
- Robots de dos brazos con cámara de agente y de muñeca: el preset compilado asume 2 cámaras × 256 parches, adecuado para cabezales y manos.
- Generalización entre robots: `embodiment_id` en 0..31 permite un mismo binario servir a distintas plataformas sin recompilar.
- Evaluación en simulación MuJoCo (`MUJOCO_GL=egl`) con la rejilla de trabajo `11×10`, útil para validar políticas antes de desplegar en hardware.
- Despliegue en entornos de recurso energético limitado: una sola Blackhole y un contenedor OCI con arranque en frío de 22,31 s y RTT HTTP de 20,13 ms.
- Aplicaciones industriales de tipo "pick and place" con prompt textual: el modelo acepta una cadena de tarea y condiciona la acción, sirviendo como política de bajo nivel para un orquestador.
- Investigación en world models: generación de latentes futuras (`h_{t+1} [256, 768]`) para planificación y denoising difusivo con pasos ajustables (`N` de 1 a 16).

## Benchmarks y rendimiento
Evaluación cerrada LIBERO-Spatial (pesos `jialei02/lawam-libero-sft-lerobot`) sobre 1 Blackhole:

| Métrica | Valor |
|---|---|
| Tasa de éxito | 20/20 (100,0%), IC Wilson 95% [83,9%, 100,0%] |
| Latencia mediana de política | 18,98 ms (p10 18,54 ms, p90 20,03 ms) |
| Latencia E2E mediana | 18,98 ms (p10 18,54 ms, p90 20,05 ms) |
| Llamadas en bucle cerrado | 267 |

Latencia de reproducción por preset (1 Blackhole, rejilla `11×10`):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| bucket=224, N=1 | 11,45 ms | 11,42 ms | 11,48 ms |
| bucket=224, N=4 | 13,24 ms | 13,22 ms | 13,26 ms |
| bucket=224, N=10 | 16,83 ms | 16,81 ms | 16,84 ms |
| bucket=256, N=10 | 17,07 ms | 17,03 ms | 17,09 ms |
| bucket=288, N=10 | 17,20 ms | 17,17 ms | 17,23 ms |
| bucket=320, N=10 | 17,46 ms | 17,43 ms | 17,50 ms |

Desglose de megakernels (N=10): Vision 4,06 ms (2,16x más rápido), Prefix 3,61 ms (239,9 GB/s), DINOv3 1,20 ms, LAMDecoder 1,75 ms, DiTPrep 0,21 ms y DiTLoop 6,08 ms (336,5 GB/s, PCC E2E 0,9999). No hay datos de MMLU, HumanEval ni GSM8K, que no aplican a este paquete y no se han publicado.

## Requisitos de hardware
- Acelerador objetivo: Tenstorrent Blackhole `p150` o QuietBox 2 `p300c`; no se indica VRAM en el sentido de GPU convencional.
- Rejilla compilada: `11×10` escalable o `12×10` (ethernet), fija en la traza Metal.
- Memoria de pesos: alojados en DRAM arena con 32 `embodiment_id`; el repo ocupa 1,0 GB y los pesos se descargan en tiempo de ejecución.
- No cabe en GPU consumer convencional: depende de `ttnn` y `tt-metal`, no de CUDA.
- Despliegue: contenedor OCI `tt-model/lawam-base-p150:50e3aeb698a3`, servidor HTTP con `POST /predict`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia: arranque en frío y captura de traza Metal en 22,31 s; 17,28 ms de dispositivo y 20,13 ms de RTT HTTP en la prueba de humo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| `changh95/lawam-base-p150` | WAM portado a Blackhole | buckets 224–320; acción 8 | MIT | HF, contenedor OCI |
| `jialei02/lawam-pretrain-lerobot` | Modelo base, pesos | No disponible | No disponible | HF |
| `jialei02/lawam-libero-sft-lerobot` | SFT para LIBERO | No disponible | No disponible | HF |
| Alternativas fuera del stack Tenstorrent (p. ej. políticas robóticas en GPU) | No disponible en la información | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Paquete dependiente de hardware: solo Tenstorrent Blackhole (`p150`/`p300c`); no se documenta ejecución en CUDA ni en CPU.
- Los parámetros `worker_grid`, `num_cameras`, `prompt_buckets`, capas de LM, DINOv3, LAM y DiT están fijados en la compilación; cambiar la arquitectura requiere recompilar.
- El bucket de prompt está acotado a 224–320 tokens; entradas más largas o más cortas deben encajar en un bucket.
- Los pesos viven en `jialei02/lawam-pretrain-lerobot`; este repo es un contenedor de kernels y dependencias.
- El modelo se ha validado en LIBERO-Spatial con 20 episodios; la cobertura estadística es limitada (intervalo de confianza amplio).
- Riesgo de alucinación y sesgos de los modelos base (Qwen3-VL-2B, DINOv3) no evaluados en la información disponible.
- Licencia MIT declarada para este repo; licencias de los pesos base y del SFT no se detallan aquí.
- Sin soporte documentado de tool calling, agentes generales ni idiomas múltiples.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/changh95/lawam-base-p150
- Modelo base de pesos: https://huggingface.co/jialei02/lawam-pretrain-lerobot
- Pesos del demo LIBERO: https://huggingface.co/jialei02/lawam-libero-sft-lerobot
- Artículo: https://arxiv.org/abs/2606.15768
- Código del port: https://github.com/changh95/tt-lerobot
- Demo en vídeo: https://huggingface.co/changh95/lawam-base-p150/resolve/main/demo/lawam_libero_spatial.mp4
- Poster: https://huggingface.co/changh95/lawam-base-p150/resolve/main/demo/lawam_libero_spatial_poster.png
- Manifiesto y métricas: `demo/manifest.json`, `demo/README.md`, `smoke_result.json` en el repo
