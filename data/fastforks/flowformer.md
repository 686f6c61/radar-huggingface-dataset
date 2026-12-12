# fastforks/flowformer

## Resumen

FlowFormer Small es un modelo de estimación de flujo óptico (optical flow) presentado en ECCV 2022, empaquetado por el proyecto fastforks para su uso con inferencia en float32 y backend portable. El modelo original fue desarrollado por los autores de FlowFormer (drinkingcoder) y este repositorio de fastforks actúa únicamente como model card: no aloja pesos, sino que descarga los checkpoints originales del autor y los verifica mediante SHA-256. El pipeline declarado es image-to-image y la tarea es "flow": recibe dos imágenes RGB consecutivas y produce un campo de movimiento por píxel (dx, dy).

La relevancia de este empaquetado radica en que expone los checkpoints Small del paper original con una capa de verificación de integridad y mediciones de rendimiento reproducibles sobre hardware consumer (RTX 5060 Ti 16 GB), algo poco habitual en modelos de flujo óptico. Se ofrecen tres variantes de pesos según la etapa de entrenamiento: chairs, sintel y things.

Arquitectónicamente combina features convolucionales, un transformer de coste latente (latent cost-memory transformer) y decodificación recurrente del flujo. El tamaño del modelo no se especifica en la información disponible. La licencia es "other" con nombre "see-model-card", y el uso comercial se declara permitido para las tres variantes según la evidencia de licencia del código original (Apache-2.0 AND BSD-3-Clause AND WTFPL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + transformer de coste latente (cost-memory) + decodificacion recurrente del flujo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada H x W >= 64, padding a multiplo de 8) |
| Tipos de cuantizacion | no disponible (inferencia en float32; se reportan pruebas en fp16) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | other / see-model-card (codigo: Apache-2.0 AND BSD-3-Clause AND WTFPL; uso comercial declarado: si) |
| Formato de pesos | .pth (PyTorch); no se alojan en el repo, se descargan desde enlaces del autor |

## Arquitectura y entrenamiento

FlowFormer Small sigue la arquitectura del paper ECCV 2022: extracción de features convolucionales de las dos imágenes de entrada, construcción de un volumen de coste y un transformer de memoria de coste latente que razona sobre correspondencias globales, seguido de un decodificador recurrente que refina el flujo de forma iterativa. El repositorio fastforks envuelve los checkpoints del autor con inferencia en float32 y dos backends: `portable` y `kernels`.

Los pesos corresponden a las etapas de entrenamiento del autor: FlyingChairs (Freiburg) y Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa), con variantes específicas para chairs, things y sintel. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset más allá de estas fuentes, ni si hubo etapas de RLHF/DPO (no aplicable a un modelo de visión). La innovación destacable es el uso del transformer de coste latente para agregar correspondencias de largo alcance antes del decodificador recurrente.

## Capacidades

- Estimación de flujo óptico denso entre dos imágenes RGB consecutivas, con salida por píxel (dx, dy en píxeles).
- Entrada de tamaño arbitrario H x W siempre que sea >= 64 y se rellene a múltiplo de 8.
- Tres variantes de pesos especializadas por dominio de entrenamiento: chairs, sintel y things.
- Backends `portable` y `kernels`, con verificación de integridad SHA-256 de los pesos descargados.
- Compatibilidad con `torch.compile` y exportación a ONNX + TensorRT (con limitaciones de memoria a resoluciones altas).
- No soporta tool calling, agentes, generación de texto, código, matemáticas ni capacidades multilingües: es un modelo puramente visual de image-to-image.

## Casos de uso

- Estimación de movimiento en vídeo: dadas dos frames consecutivos, el modelo devuelve el campo de flujo denso, útil para estabilización, interpolación o análisis de escena.
- Interpolación de frames y slow-motion: el flujo calculado entre frames permite sintetizar frames intermedios en postproducción o pipelines de vídeo.
- Odometría visual y robótica: el flujo por píxel alimenta estimadores de movimiento de cámara en robots o drones con hardware consumer (cabe en una RTX 5060 Ti 16 GB a 1024x1024).
- Segmentación guiada por movimiento: el flujo se usa como señal auxiliar para separar objetos en movimiento del fondo en tareas de visión por computador.
- Análisis de escenas deportivas o de tráfico: el flujo denso permite medir velocidad y dirección de objetos en secuencias de vídeo.
- Preprocesado para modelos de vídeo generativo: el flujo estimado sirve como condición de movimiento en pipelines de difusión de vídeo.
- Evaluación comparativa de algoritmos de flujo óptico: las variantes chairs/sintel/things permiten reproducir experimentos sobre los benchmarks estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (EPE, Fl-all) en la información disponible. Sí se reportan mediciones de velocidad y memoria en hardware concreto:

| Modelo | Entrada | Tiempo portable | Tiempo kernels | Memoria pico (MiB, alloc/reserved) portable |
|---|---|---|---|---|
| flowformer-small-chairs | 1080x1920 | 4006 ms | 3951 ms | 8780 / 8960 |
| flowformer-small-sintel | 1080x1920 | 4003 ms | 3958 ms | 8780 / 8960 |
| flowformer-small-things | 1080x1920 | 4003 ms | 3950 ms | 8780 / 8960 |
| flowformer-small-chairs | 375x1242 | 338 ms | 326 ms | 744 / 838 |
| flowformer-small-sintel | 375x1242 | 336 ms | 322 ms | 1404 / 1698 |
| flowformer-small-things | 375x1242 | 337 ms | 322 ms | 1404 / 1698 |

Con `torch.compile` a 375x1242 se obtienen 250 ms; con TensorRT fp16, 202 ms. A 1080x1920 la compilación TensorRT falla por requerir unos 20 GB de memoria. El arranque (load) tarda entre 1,18 y 1,59 s en los backends portable/kernels, y la primera llamada entre 0,55 y 0,58 s.

## Requisitos de hardware

- VRAM estimada: a 1024x1024 en fp16, pico de 11,2 GiB asignados y 12,3 GiB reservados (probado en RTX 5060 Ti 16 GB).
- A 1080x1920 el consumo pico es de unos 8,6 GiB asignados / 8,8 GiB reservados en portable y kernels.
- A 375x1242 el consumo baja a 744-1404 MiB asignados según la variante.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia reportado); para 1080x1920 se necesita al menos ~9 GiB libres. No se reportan pruebas en A100/H100.
- Cabe en GPU consumer de 16 GB a resoluciones de hasta 1024x1024; a 1080x1920 requiere holgura de memoria.
- Opciones de despliegue: backends `portable` y `kernels` del paquete fastforks, `torch.compile`, ONNX + TensorRT (fp16). No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a este modelo).
- Latencia: ~4 s por par de frames a 1080x1920; ~0,34 s a 375x1242; ~0,20 s con TensorRT a 375x1242.
- Throughput: no disponible de forma explícita; a partir de la latencia, del orden de 0,25 pares/s a 1080x1920 y ~3 pares/s a 375x1242.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowFormer Small (este) | no disponible | H x W >= 64, probado hasta 1024x1024 | ~4 s a 1080x1920; ~0,2-0,34 s a 375x1242 | other / see-model-card (uso comercial declarado) | Hugging Face (card) + pesos del autor |
| RAFT | no disponible en la informacion | no disponible | no disponible | BSD-3-Clause (referenciada en LICENSE-RAFT) | Codigo original |
| GMA | no disponible en la informacion | no disponible | no disponible | referenciada en LICENSE-GMA | Codigo original |

No se dispone de datos de precisión comparativos en la información proporcionada; la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la descarga depende de enlaces de Google Drive del autor, con riesgo de disponibilidad futura.
- La licencia de los pesos no está declarada de forma separada por los autores; el uso comercial se asume a partir de la licencia del código (Apache-2.0 AND BSD-3-Clause AND WTFPL), lo que conviene verificar antes de producción.
- A 1080x1920 el modelo consume ~8,8 GiB y la compilación TensorRT falla por falta de memoria (~20 GB requeridos).
- La inferencia es en float32; no se documentan cuantizaciones ni versiones int8/fp16 empaquetadas.
- Modelo puramente visual: no procesa texto, no soporta agentes ni tool calling.
- Tier "experimental" según la propia card: no se garantiza estabilidad de API ni de resultados.
- No se reportan métricas de precisión (EPE, Fl-all) en la información disponible, por lo que no es posible validar la calidad del flujo sin evaluación propia.
- El tamaño del modelo y el número de parámetros no se especifican.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/flowformer
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Codigo original FlowFormer: https://github.com/drinkingcoder/FlowFormer-Official
- Evidencia de licencia: https://github.com/drinkingcoder/FlowFormer-Official/blob/6ba7ea82b45394d3a7a25808399695427c9febd8/README.md#license
- Pesos flowformer-small-chairs: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1EpmZu6fOZBE0az-UaEmSMVi0pGHVEuQE
- Pesos flowformer-small-sintel: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1EpmZu6fOZBE0az-UaEmSMVi0pGHVEuQE
- Pesos flowformer-small-things: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1EpmZu6fOZBE0az-UaEmSMVi0pGHVEuQE
