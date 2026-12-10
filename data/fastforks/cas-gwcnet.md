# fastforks/cas-gwcnet

## Resumen

Cas-GwcNet es un modelo de estimación de disparidad estéreo (stereo matching) que implementa la arquitectura Cascade Stereo propuesta por Gu et al. en 2020, empaquetado por el proyecto fastforks para su uso con su librería homónima. El modelo toma un par de imágenes rectificadas (izquierda y derecha) y produce un mapa de disparidad en píxeles de la vista izquierda, que puede convertirse en profundidad con los parámetros de calibración de la cámara. No es un modelo de lenguaje: es una red convolucional 3D especializada en visión por computador.

La relevancia de este repositorio reside en su empaquetado, no en el modelo en sí. fastforks distribuye únicamente la model card y los metadatos; los pesos se descargan de los enlaces originales del autor y se verifican contra hashes SHA-256. Ofrece dos backends (`portable` y `kernels`) con optimizaciones de memoria y velocidad documentadas, además de métricas de latencia y consumo de VRAM medidas en una RTX 5060 Ti de 16 GB.

Existen dos variantes: `cas-gwcnet-c-sceneflow` (volúmenes por concatenación) y `cas-gwcnet-gc-sceneflow` (group-wise correlation + concatenación). Ambas se entrenaron sobre Freiburg SceneFlow y están pensadas para investigación en estereoscopía y estimación de profundidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con cascade cost volume y hourglasses 3D (estilo GwcNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada HxW variable) |
| Tipos de cuantizacion | fp32, fp16 (soportados en los backends documentados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Código MIT; pesos sin licencia explícita del autor (uso comercial asumido, verificar) |
| Formato de pesos | `.ckpt` (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

Cas-GwcNet sigue la propuesta de Cascade Stereo (Gu et al., 2020): un volumen de coste en cascada en dos etapas. La primera etapa evalúa 48 hipótesis de disparidad y la segunda refina con 24 hipótesis estrechadas alrededor del resultado previo. Sobre ese volumen se aplican hourglasses 3D al estilo GwcNet, con dos variantes de construcción del volumen: concatenación pura (`c`) o group-wise correlation más concatenación (`gc`). La salida es un mapa de disparidad de la vista izquierda.

El entrenamiento se realizó sobre el dataset Freiburg SceneFlow, que agrupa FlyingThings3D, Driving y Monkaa. No se documenta en la información disponible el número de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de refinamiento con RLHF/DPO (no aplica a este tipo de modelo). La innovación técnica principal es el esquema de cascada, que reduce el coste computacional del volumen 3D al restringir el rango de disparidad en la segunda etapa, y el empaquetado de fastforks, que añade kernels optimizados y verificación de integridad de pesos.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad tras conversión con parámetros de calibración.
- Procesamiento de resoluciones variables: `cas-gwcnet-c-sceneflow` requiere HxW >= 225 y padding a múltiplo de 32; `cas-gwcnet-gc-sceneflow` acepta HxW >= 32.
- Soporte de precisión fp16 y fp32.
- Backends `portable` (PyTorch puro) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT (TensorRT marcado como "public API unavailable" en la tabla).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y nubes de puntos: a partir del mapa de disparidad y los parámetros intrínsecos/extrínsecos de la cámara se obtiene profundidad métrica, útil para pipelines de fotogrametría y modelado 3D.
- Robótica móvil y navegación: percepción de profundidad en tiempo real con pares estéreo; el backend `kernels` procesa 720x1280 en 135,5 ms (c-sceneflow) o 213,7 ms (gc-sceneflow), adecuado para bucles de control a 5-7 Hz.
- Vehículos autónomos y ADAS: detección de obstáculos y estimación de distancia en escenas de conducción, dado que el modelo se entrenó sobre la porción Driving de SceneFlow.
- Drones y cartografía aérea: procesamiento de pares estéreo de alta resolución; el modelo soporta hasta 1988x2880 con 8,2-9,4 GiB de VRAM en fp16.
- Inspección industrial y metrología: medición de profundidad en piezas o superficies con pares estéreo calibrados, aprovechando la densidad del mapa de disparidad.
- Realidad aumentada y captura volumétrica: generación de mapas de profundidad por frame para oclusión y composición en escenas capturadas con cámaras estéreo.
- Investigación en estereoscopía: línea base reproducible para comparar variantes `c` vs `gc` y backends `portable` vs `kernels` con métricas de latencia y memoria documentadas.

## Benchmarks y rendimiento

Rendimiento en Middlebury 2014 half, 994x1482 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Original fp32 (ms) | Original fp16 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Pico memoria kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| `cas-gwcnet-c-sceneflow` | 656 | 389 | 327 | 225 | 1,5x | 1725 / 1930 |
| `cas-gwcnet-gc-sceneflow` | 862 | 567 | 472 | 358 | 1,3x | 2272 / 2514 |

Rendimiento a tamaños fijos (tiempo ms / memoria pico alloc/reserved en MiB):

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|---|
| `cas-gwcnet-c-sceneflow` | portable | 61,3 / 465 / 738 | 195,5 / 1386 / 2160 | 452,8 / 3046 / 4720 | OOM |
| `cas-gwcnet-c-sceneflow` | kernels | 44,8 / 442 / 568 | 135,5 / 1242 / 1586 | 316,1 / 2692 / 3408 | OOM |
| `cas-gwcnet-gc-sceneflow` | portable | 86,7 / 533 / 1166 | 281,6 / 1588 / 3308 | 647,4 / 3494 / 7262 | OOM |
| `cas-gwcnet-gc-sceneflow` | kernels | 66,9 / 510 / 956 | 213,7 / 1449 / 2606 | 493,8 / 3147 / 5634 | OOM |

`torch.compile` reduce el tiempo portable a 295 ms (c-sceneflow) y 383 ms (gc-sceneflow) a 994x1482, con una compilación en frío de 61,7 s y 63,7 s respectivamente. TensorRT no está disponible vía API pública. Los resultados de precisión (accuracy) sobre ETH3D y otros datasets aparecen truncados en la información proporcionada, por lo que no se pueden reproducir aquí de forma completa.

## Requisitos de hardware

- VRAM estimada: 1,7-2,3 GiB en 994x1482 con backend `kernels`; 8,2-9,4 GiB en 1988x2880 fp16; 3,0-3,5 GiB en 1080x1920.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida de referencia), RTX 4090, A100, H100 para resoluciones altas o lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para resoluciones típicas; 16 GB para 1988x2880.
- Despliegue: librería `fastforks` (backends `portable` y `kernels`), PyTorch, `torch.compile`, exportación ONNX (TensorRT no disponible por API pública).
- Latencia: 44,8-66,9 ms a 480x640; 135,5-213,7 ms a 720x1280; 316,1-493,8 ms a 1080x1920 (backend `kernels`).
- Las imágenes de 12 MP (3000x4000) provocan OOM en la RTX 5060 Ti 16 GB con ambos modelos.

## Comparativa con modelos similares

| Modelo | Tipo | Cascada | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cas-GwcNet (este) | CNN estéreo | Sí (48→24) | HxW variable, padding 32 | Código MIT, pesos sin licencia explícita | Hugging Face (card) + enlaces del autor |
| GwcNet (base) | CNN estéreo | No | HxW variable | MIT | GitHub alibaba/cascade-stereo |
| PSMNet | CNN estéreo | No | HxW variable | MIT | Repos públicos |
| RAFT-Stereo | CNN recurrente | No | HxW variable | BSD-3 (verificar) | Repos públicos |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a arquitectura y licencia.

## Limitaciones y advertencias

- Requiere pares de imágenes rectificadas; sin rectificación previa la disparidad no es válida.
- El modelo está entrenado sobre SceneFlow (sintético); puede degradarse en dominios reales no representados (interiores, escenas nocturnas, superficies sin textura).
- OOM documentado en imágenes de 12 MP en GPU de 16 GB.
- La licencia de los pesos no está declarada explícitamente por el autor; el repositorio asume MIT a partir de la licencia del código. Verificar antes de uso comercial.
- El repositorio no aloja pesos: la descarga depende de enlaces externos del autor y de la verificación SHA-256.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; las etiquetas think no aplican.
- Sesgos y alucinaciones en el sentido de los LLM no aplican; el riesgo equivalente es la producción de mapas de disparidad erróneos en regiones ocluidas o sin textura.
- Resultados de accuracy truncados en la información disponible; no se pueden citar cifras completas sobre ETH3D u otros datasets.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/cas-gwcnet
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original: https://github.com/alibaba/cascade-stereo (commit `2ae7da65515c`)
- README original CasStereoNet: https://github.com/alibaba/cascade-stereo/blob/2ae7da65515c82025383a0fbee8d6fe063dc7101/CasStereoNet/README.md
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `casgwcnet-c-2.ckpt`: https://virutalbuy-public.oss-cn-hangzhou.aliyuncs.com/share/cascade-stereo/CasStereoNet/gwcnet-c/casgwcnet-c-2.ckpt
- Pesos `casgwcnet.ckpt`: https://virutalbuy-public.oss-cn-hangzhou.aliyuncs.com/share/cascade-stereo/CasStereoNet/gwcnet/casgwcnet.ckpt
