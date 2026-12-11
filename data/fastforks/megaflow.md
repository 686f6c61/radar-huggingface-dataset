# fastforks/megaflow

## Resumen

MegaFlow es un modelo de estimación de flujo óptico de gran desplazamiento en régimen zero-shot, presentado por Zhang, Wang, Pollefeys y Xu en ECCV 2026. El modelo estima el movimiento por píxel entre dos fotogramas consecutivos de un vídeo, devolviendo un campo de flujo (dx, dy en píxeles) para cada píxel de la primera imagen. La implementación aquí descrita es un port realizado por fastforks del código original de cvg/megaflow, que no aloja pesos propios sino que descarga los pesos publicados por los autores y los verifica mediante SHA-256.

Arquitectónicamente, MegaFlow combina un backbone de vídeo basado en DINOv2 ViT-L/14 con 24 bloques de atención alternante (atención de fotograma / atención global, tomada del agregador de VGGT), una cabeza DPT que fusiona cuatro de sus capas con una CNN ResNet34 en características de 128 canales, una correlación global con softmax que produce el flujo inicial y refinamientos estilo RAFT sobre correlaciones locales 9x9 de las características 1/4 de la CNN con upsampling convexo 4x.

El modelo es relevante para tareas de motion estimation en visión por computador, con resultados zero-shot state-of-the-art reportados en Sintel, KITTI y Spring según el paper. La ficha de fastforks está marcada como "experimental" y expone únicamente el checkpoint de flujo de dos fotogramas, con backends `portable` y `kernels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vídeo híbrido: DINOv2 ViT-L/14 + 24 bloques de atención alternante (frame / global, agregador de VGGT) + cabeza DPT con ResNet34 + correlación global softmax + refinamiento RAFT-style |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa pares de fotogramas; tamaño de entrada arbitrario H x W >= 64, padding a múltiplo de 8) |
| Tipos de cuantizacion | fp32, fp16 (default en GPU); no se documentan cuantizaciones enteras |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors (`megaflow-flow.safetensors`) |

## Arquitectura y entrenamiento

MegaFlow sigue un diseño de dos etapas. La primera extrae características mediante un backbone de vídeo: los fotogramas se redimensionan a anchura 952 y pasan por un DINOv2 ViT-L/14 seguido de 24 bloques de atención alternante entre atención de fotograma y atención global, reutilizando el agregador de VGGT. Una cabeza DPT fusiona cuatro capas del backbone con una CNN ResNet34 para producir características de 128 canales. La segunda etapa calcula una correlación global con softmax para obtener el flujo inicial y aplica actualizaciones estilo RAFT sobre correlaciones locales 9x9 de las características 1/4 de la CNN, con upsampling convexo 4x para la resolución final.

El entrenamiento utiliza los conjuntos de datos listados en la model card: FlyingChairs (Freiburg), TartanAir, Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa), MPI Sintel optical flow, KITTI stereo / optical flow 2012 / 2015 y el benchmark HCI HD1K. La receta sigue la del repositorio upstream: primero FlyingChairs, FlyingThings3D y TartanAir, y después una mezcla con Sintel, KITTI 2015 y HD1K. No se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO (no aplica a un modelo de visión). La innovación técnica principal es la combinación de atención de vídeo de gran alcance con correlaciones locales refinadas, que permite capturar desplazamientos grandes manteniendo precisión subpíxel.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas consecutivos (RGB), devolviendo dx, dy por píxel.
- Manejo de desplazamientos grandes gracias a la correlación global softmax sobre características de vídeo.
- Refinamiento iterativo local estilo RAFT para precisión fina.
- Entrada de tamaño arbitrario con H x W >= 64, con padding automático a múltiplo de 8.
- Ejecución en fp16 por defecto en GPU, con paridad numérica verificada frente al código original (mean |diff| <= 0.003, p99 <= 0.008 en GPU fp16; max |diff| <= 0.002 en CPU fp32).
- Backends `portable` y `kernels` (kernels CUDA optimizados), con soporte de `torch.compile` y TensorRT.
- No soporta tool calling, agentes, multi-step reasoning ni capacidades multilingües (no es un modelo de lenguaje).
- No expone clips multi-fotograma (atención temporal sobre más de dos frames), ni checkpoints de point tracking o chairs-things.

## Casos de uso

- Estimación de movimiento en postproducción y VFX: el modelo calcula el flujo entre fotogramas consecutivos para estabilización, retiming o interpolación de movimiento, aprovechando su manejo de desplazamientos grandes en planos con cámara rápida.
- Interpolación de fotogramas en pipelines de vídeo: a partir del flujo denso entre dos frames se pueden sintetizar frames intermedios; la resolución arbitraria (probado hasta 1080x1920) y el modo fp16 lo hacen viable en GPUs de consumo.
- Odometría visual y robótica: el flujo por píxel entre pares de imágenes alimenta estimadores de movimiento de cámara o de objetos en sistemas embebidos con GPU, con latencias de ~0,7-1,1 s por par a 1080x1920.
- Análisis de movimiento en vídeo deportivo o biomédico: seguimiento denso de articulaciones o trayectorias de objetos, con la ventaja de ser zero-shot sobre dominios no vistos.
- Preprocesado para segmentación y tracking: el campo de flujo sirve como entrada auxiliar para modelos de segmentación temporal o para propagar máscaras entre frames.
- Evaluación comparativa de algoritmos de flujo óptico: el modelo sirve como referencia zero-shot en benchmarks como Sintel, KITTI y Spring, con paridad numérica verificada frente al código original.
- Prototipado en investigación con `torch.compile` o TensorRT: los backends optimizados permiten reducir la latencia a 677-735 ms por par a 1080x1920, adecuado para experimentos iterativos.

## Benchmarks y rendimiento

Resultados de precisión en KITTI 2015 train (frames _10 -> _11 a tamaño completo, EPE = error medio de punto final, Fl-all = porcentaje de píxeles con error > 3 px y > 5 % de la magnitud GT). Nota: el modelo fue entrenado con imágenes públicas de este dataset, por lo que no es un resultado zero-shot.

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `megaflow` | KITTI 2015 train, EPE / Fl-all % | 1.714 / 6.68 | 1.727 / 6.75 | 1.715 / 6.69 | 1.714 / 6.68 | 1.714 / 6.69 |

Rendimiento y memoria a 1080x1920 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable | Memoria pico (MiB alloc/reserved) original | Portable | Kernels |
|---|---|---|---|---|---|---|---|---|---|
| `megaflow` | – | 1588 ms | 1116 ms | 735 ms | 2.2x | 1.5x | 8230 / 8786 | 2629 / 2766 | 2639 / 2866 |

Carga y primera llamada (375x1242):

| Modelo | Carga (s) original | Portable | Kernels | Primera llamada (s) original | Portable | Kernels |
|---|---|---|---|---|---|---|
| `megaflow` | 9.56 | 1.96 | 7.10 | 6.77 | 0.76 | 0.67 |

`torch.compile` y TensorRT a 1080x1920:

| Modelo | Portable | Compile | TensorRT (fp16) | Kernels | Preparación compile (cold) | ONNX + engine build | Memoria pico (MiB) portable / compile / kernels / TensorRT |
|---|---|---|---|---|---|---|---|
| `megaflow` | 1116 ms | 917 ms | 677 ms | 735 ms | 102 s | 214 s | 2629/2766 · 2611/2886 · 2639/2866 · 9265/9300 |

Paridad numérica con el código original: CPU fp32 max |diff| <= 0.002; GPU fp16 (portable y kernels) mean |diff| <= 0.003 y p99 <= 0.008.

## Requisitos de hardware

- VRAM estimada: ~2,6 GiB pico en portable/kernels a 1080x1920 en fp16; ~8,2 GiB en el código original fp32. Con TensorRT la memoria pico sube a ~9,3 GiB por el motor y torch.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia medida (sm_120); cualquier GPU con >= 4 GiB para fp16 a resolución moderada. Para 1080x1920 con margen, se recomienda >= 8 GiB.
- Cabe en GPU de consumo: sí, con 16 GiB de VRAM se ejecuta a 1080x1920 con 3,0 GiB pico asignados en portable fp16.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA de fastforks), `torch.compile`, TensorRT (exportación ONNX + engine). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión).
- Latencia y throughput: 735 ms por par a 1080x1920 con kernels y 677 ms con TensorRT fp16; 1116 ms con portable. Primera llamada: 0,67-0,76 s en portable/kernels a 375x1242. Carga del modelo: 1,96 s (portable) a 9,56 s (original).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MegaFlow (fastforks) | Flujo óptico zero-shot, transformer de vídeo | no disponible | Pares de frames, H x W >= 64, probado a 1080x1920 | KITTI 2015 EPE 1.714 / Fl-all 6.68 | Apache-2.0 | Pesos en Kristen-Z/MegaFlow; port en fastforks |
| RAFT | Flujo óptico, CNN + correlación | no disponible en la información | Pares de frames | no disponible en la información | BSD-3 (upstream) | Ampliamente disponible |
| FlowFormer | Flujo óptico, transformer | no disponible en la información | Pares de frames | no disponible en la información | no disponible | Repositorio público |

No se dispone de datos comparativos de benchmarks frente a RAFT o FlowFormer en la información proporcionada; la model card solo reporta resultados frente al código original de MegaFlow.

## Limitaciones y advertencias

- Solo procesa pares de fotogramas: no expone los clips multi-fotograma del upstream (atención temporal sobre más de dos frames) ni los checkpoints de point tracking o chairs-things.
- El resultado en KITTI 2015 no es zero-shot: el modelo fue entrenado con imágenes públicas de ese dataset, por lo que las cifras no deben interpretarse como generalización a dominios no vistos.
- Marcado como "experimental" por el port: la API y los backends pueden cambiar.
- El repositorio de fastforks no aloja pesos; depende de los enlaces de los autores y de la verificación SHA-256, lo que introduce un punto de fallo externo.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido de texto; sin embargo, el flujo puede ser impreciso en oclusiones, superficies sin textura o movimientos muy grandes fuera de la distribución de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que es un paquete de investigación y recomienda revisar las cadenas de licencia del código original antes de otros usos.
- El rendimiento medido se limita a una RTX 5060 Ti 16 GB (sm_120); en otras arquitecturas los tiempos pueden variar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/megaflow
- Pesos de los autores: https://huggingface.co/Kristen-Z/MegaFlow
- Código del port fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original: https://github.com/cvg/megaflow (commit `2328f8bb2690`)
- Benchmarks del port: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML con hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/flow/models/megaflow/card.toml
- Evidencia de licencia: https://huggingface.co/Kristen-Z/MegaFlow/blob/b4c5c33800b8fa88e047d2eb70ae74b0feca606d/README.md
