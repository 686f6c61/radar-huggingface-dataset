# fastforks/resplat

## Resumen

ReSplat es un modelo de reconstruccion 3D feed-forward basado en 3D Gaussian splatting, publicado por Xu et al. (2025) y empaquetado para inferencia en el repositorio `fastforks/resplat` de Hugging Face. A partir de varias imagenes de una misma escena (con poses y calibracion para multi-view stereo, o sin poses en el modo general), el modelo predice mapas de profundidad, confianza y un conjunto de gaussianas 3D en el sistema de coordenadas mundial de la entrada, exportables a PLY.

La arquitectura combina la red de profundidad multi-vista de DepthSplat (volumen de coste con caracteristicas DINOv2) con un point transformer kNN que genera gaussianas latentes con grado 3 de armonicos esfericos, seguidas de pasos recurrentes de refinamiento que renderizan las vistas de entrada, comparan con las imagenes originales (caracteristicas ResNet-18 mas color) y actualizan cada gaussiana mediante un segundo point transformer.

El repositorio no aloja pesos: actua como model card y descriptor de variantes, descargando los checkpoints originales del autor (`haofeixu/resplat`) y verificandolos por SHA-256. Es relevante porque ofrece dos variantes con licencias distintas (una no comercial y otra MIT), backends optimizados (`portable` y `kernels`) con aceleraciones de hasta 4,8x, y capacidad de procesar entradas de hasta 3000x4000 en una GPU de consumo de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Feed-forward 3D Gaussian splatting con refinamiento recurrente; red de profundidad multi-vista (volumen de coste + DINOv2) y point transformer kNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada: 8 vistas x 512 x 640 como configuracion estandar) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); exportacion a ONNX/TensorRT solo para cabezas parciales |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Mixta: codigo MIT; `resplat-base-re10k` CC-BY-NC-4.0 (no comercial); `resplat-small-dl3dv` MIT (uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch); salida exportable a `.ply` |

## Arquitectura y entrenamiento

ReSplat es un sistema feed-forward de reconstruccion 3D que no requiere optimizacion por escena. Toma varias imagenes de una escena y, mediante la red de profundidad multi-vista de DepthSplat (volumen de coste construido sobre caracteristicas DINOv2), estima profundidad por vista. Un point transformer kNN predice gaussianas latentes con grado 3 de armonicos esfericos (SH degree 3). Despues, varios pasos de refinamiento recurrente renderizan las vistas de entrada, comparan la renderizacion con las imagenes originales usando caracteristicas de ResNet-18 y color, y actualizan todas las gaussianas con un segundo point transformer. La salida incluye la profundidad de cada vista y las gaussianas en el marco mundial de la entrada (`result.gaussians`, `.save("scene.ply")`).

En cuanto a datos, el checkpoint `resplat-small-dl3dv` se entrena sobre DL3DV-10K, un conjunto de escenas reales multi-vista para vision 3D, con inicializacion de profundidad de DepthSplat / Depth Anything V2 Small. El checkpoint `resplat-base-re10k` usa RealEstate10K y su rama monocula se inicializa desde Depth Anything V2 Base. No se detalla en la informacion disponible el numero de tokens, la composicion completa del dataset ni si hubo RLHF o DPO (no aplica a un modelo de vision). Como innovacion destacable, la model card menciona dos backends (`portable` y `kernels`) que aceleran la inferencia entre 3,0x y 4,8x respecto al original, y una ruta de compilacion con `torch.compile` y TensorRT (esta ultima solo para las cabezas de inicializacion y refinamiento, no para el modelo completo).

## Capacidades

- Reconstruccion 3D multi-vista a partir de imagenes con poses y calibracion (multi-view stereo) o sin poses en modo general.
- Prediccion de mapas de profundidad por vista, mapas de confianza y gaussianas 3D exportables a PLY.
- Estimacion de poses de camara y puntos 3D cuando el modelo los predice.
- Refinamiento recurrente de gaussianas mediante renderizacion y comparacion con las vistas de entrada.
- Soporte de entradas de cualquier tamaño H x W >= 1, con redimensionado o padding interno; probado hasta 3000x4000 en fp16.
- Aceleracion mediante backends `portable` y `kernels`, y compilacion con `torch.compile` (cabezas) o TensorRT (cabezas, fp16).
- No dispone de capacidades de generacion de texto, tool calling, agentes ni multilingues: es un modelo puramente de vision 3D.

## Casos de uso

- Reconstruccion de escenas reales para investigacion en vision 3D: el modelo genera gaussianas 3D y profundidades a partir de 8 vistas de 512x640 en menos de un segundo con el backend `kernels` (`resplat-small-dl3dv`, 184 ms), lo que permite iterar rapidamente en experimentos de novel view synthesis.
- Digitalizacion de interiores a partir de fotografias: con el checkpoint `resplat-base-re10k`, entrenado sobre RealEstate10K, se pueden reconstruir habitaciones y exportar `scene.ply` para visores web o motores de render.
- Puesta a punto de pipelines de multi-view stereo: las salidas de profundidad y confianza por vista permiten evaluar y depurar la calidad de la reconstruccion antes de pasar a metodos de optimizacion por escena.
- Prototipado de estimacion de poses de camara y puntos 3D en entornos sin poses conocidas, usando el modo unposed del modelo.
- Generacion de activos 3D para prototipos en estudios pequenos: con el checkpoint `resplat-small-dl3dv` (licencia MIT) es posible integrar la reconstruccion en herramientas internas con uso comercial.
- Evaluacion de hardware de consumo: al caber en una RTX 5060 Ti de 16 GB con entradas de hasta 3000x4000 (7,8 GiB de pico en `resplat-base-re10k` y 5,9 GiB en `resplat-small-dl3dv`), sirve para validar flujos de captura y reconstruccion en estaciones de trabajo con GPU de gama media.
- Despliegue en servidores de inferencia con backends optimizados: el backend `kernels` reduce el tiempo de 8x512x640 de 2834 ms (original) a 719 ms en `resplat-base-re10k`, y la ruta TensorRT permite compilar las cabezas de gaussianas para reducir latencia en produccion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (PSNR, SSIM, LPIPS, MMLU, etc.). Los unicos datos numericos son de velocidad y memoria, resumidos a continuacion.

### Multivista, sintetico (8x512x640)

| Modelo | Tiempo original fp32 (ms) | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Aceleracion kernels vs portable | Memoria pico original (MiB alloc/res) | Memoria pico portable (MiB alloc/res) | Memoria pico kernels (MiB alloc/res) |
|---|---|---|---|---|---|---|---|---|---|
| `resplat-base-re10k` | OOM | 2834 | 2449 | 719 | 3,9x | 3,4x | 10902 / 13684 | 4041 / 5034 | 3004 / 3604 |
| `resplat-small-dl3dv` | 942 | 557 | 882 | 184 | 3,0x | 4,8x | 5623 / 5858 | 1195 / 1340 | 1053 / 1208 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `resplat-base-re10k` | 5,22 | 0,39 (480x640) | 0,66 (480x640) | 3,69 | 2,39 (480x640) | 1,29 (480x640) |
| `resplat-small-dl3dv` | 3,18 | 0,37 (256x448) | 0,63 (480x640) | 2,67 | 1,53 (256x448) | 0,77 (480x640) |

### `torch.compile` y TensorRT (datos parciales)

- `resplat-base-re10k`, 480x640: portable 2376 ms, compile 7098 ms, kernels 659 ms; TensorRT falla porque el modelo completo no se puede exportar (el pruning de gaussianas del renderer lee conteos dependientes de datos con `.tolist()`, lo que provoca `GuardOnDataDependentSymNode` en `torch.export`).
- `resplat-base-re10k`, 8x512x640: portable 2449 ms, compile 1798 ms, TensorRT 2392 ms (solo cabezas de inicializacion y refinamiento), kernels 719 ms; preparacion: compile 171 s, ONNX + engine 29,0 s; pico portable 4041 / 5034 MiB, compile 4770 / 5494 MiB, kernels 3004 / 3604 MiB, TensorRT 5381 / 6860 MiB.
- `resplat-base-re10k`, 256x256: TensorRT 1028 ms (cabezas con profundidad y renderizado eager), pico TensorRT 2173 / 2988 MiB.
- `resplat-small-dl3dv`, 480x640: portable 782 ms, compile 1538 ms, API publica de TensorRT no disponible, kernels 164 ms; preparacion: compile 243 s; pico portable 1103 / 1238 MiB, compile 4995 / 5138 MiB, kernels 974 / 1106 MiB.

## Requisitos de hardware

- VRAM estimada para inferencia: concretamente, la model card mide 4041 MiB asignados (5034 MiB reservados) con el backend `portable` y 3004 MiB asignados (3604 MiB reservados) con `kernels` para `resplat-base-re10k` en 8x512x640, y 1195 / 1340 MiB y 1053 / 1208 MiB respectivamente para `resplat-small-dl3dv`. En entradas grandes (3000x4000, fp16) el pico sube a 7,8 GiB asignados (11,2 GiB reservados) en `resplat-base-re10k` y 5,9 GiB asignados (7,0 GiB reservados) en `resplat-small-dl3dv`.
- GPU recomendadas: la model card cita una RTX 5060 Ti de 16 GB para las pruebas de 3000x4000. Para el modelo original en fp32, `resplat-base-re10k` en 8x512x640 agota memoria (OOM), por lo que se recomienda el backend `portable` o `kernels` en tarjetas de 8-16 GB. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4-6 GB de VRAM para los backends optimizados en entradas estandar; 16 GB permiten entradas de hasta 3000x4000 en fp16.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`, con kernels en `fastforks/kernel-libs`), `torch.compile` (solo cabezas de gaussianas) y TensorRT fp16 en las cabezas de inicializacion y refinamiento (el modelo completo no es exportable). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 8x512x640 en aproximadamente 719 ms (`resplat-base-re10k`, kernels) o 184 ms (`resplat-small-dl3dv`, kernels); carga de pesos en 0,66 s y 0,63 s respectivamente con el backend `kernels`; primera llamada en 1,29 s y 0,77 s. El coste de compilacion con `torch.compile` es de 171 s y 243 s (en frio) respectivamente, y la construccion ONNX + engine TensorRT de 29,0 s para `resplat-base-re10k` a 8x512x640.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `resplat-base-re10k` | no disponible | Multi-vista con poses, 256x256 en entrenamiento | Profundidad, confianza, gaussianas | 8 vistas x 512 x 640 estandar | CC-BY-NC-4.0 (no comercial) | Pesos en `haofeixu/resplat`, wrapper en `fastforks/resplat` |
| `resplat-small-dl3dv` | no disponible | Multi-vista con poses, 256x448 en entrenamiento | Profundidad, confianza, gaussianas | 8 vistas x 512 x 640 estandar | MIT (comercial) | Pesos en `haofeixu/resplat`, wrapper en `fastforks/resplat` |
| TripoSR | no disponible | Una sola imagen | Malla (mesh) | no aplica | no disponible | Mencionado en la model card como referencia de tarea de una imagen |

La model card menciona TripoSR unicamente como contraste de tarea (reconstruccion de malla desde una imagen frente a reconstruccion multi-vista con gaussianas de ReSplat). No se proporcionan datos de parametros, contexto ni rendimiento de modelos comparables adicionales.

## Limitaciones y advertencias

- Repositorio sin pesos: `fastforks/resplat` solo contiene la model card y el descriptor de variantes; los pesos se descargan de `haofeixu/resplat` y se verifican por SHA-256, por lo que la disponibilidad depende del repositorio del autor.
- Licencia mixta con restricciones: `resplat-base-re10k` esta bajo CC-BY-NC-4.0 porque su rama monocula deriva de Depth Anything V2 Base, y no puede usarse comercialmente. Solo `resplat-small-dl3dv` (MIT) admite uso comercial.
- Datos de entrenamiento: DL3DV-10K tiene una licencia de investigacion no comercial; conviene revisar los terminos antes de cualquier uso mas alla de la investigacion.
- Calidad no acreditada: no se publican metricas de calidad de reconstruccion (PSNR, SSIM, LPIPS), por lo que no es posible comparar objetivamente su fidelidad frente a otros metodos.
- Exportacion limitada: el modelo completo no se puede exportar a TensorRT debido al pruning de gaussianas con conteos dependientes de datos (`.tolist()` y `GuardOnDataDependentSymNode` en `torch.export`); solo las cabezas de inicializacion y refinamiento son compilables.
- Entradas grandes: con `resplat-base-re10k` y 3000x4000 en fp16 se alcanzan 11,2 GiB reservados, lo que descarta GPUs de 8 GB para ese regimen.
- Nivel experimental: la model card etiqueta la tarea como "experimental" y la libreria `fastforks` como wrapper de terceros; la validacion en produccion corre por cuenta del usuario.
- Idioma: al ser un modelo de vision sin componente textual, no aplica evaluacion multilingue; no se dispone de informacion sobre sesgos o alucinaciones en el sentido habitual de los modelos de lenguaje.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/resplat
- Pesos del autor: https://huggingface.co/haofeixu/resplat
- Revision de pesos citada: https://huggingface.co/haofeixu/resplat/tree/c69ad72a49b8358ac46599cf74468090425ed9c7
- Codigo original ReSplat: https://github.com/cvg/resplat (commit `cae7ddc`)
- Licencia original: https://github.com/cvg/resplat/blob/cae7ddc/LICENSE
- Model zoo original: https://github.com/cvg/resplat/blob/cae7ddc/MODEL_ZOO.md
- Codigo del wrapper fastforks: https://github.com/kleinicke/fastforks
- Descriptor de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/resplat/card.toml
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
