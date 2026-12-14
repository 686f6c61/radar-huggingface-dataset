# fastforks/locotrack

## Resumen

LocoTrack es un modelo de seguimiento de puntos (point tracking) en vídeo desarrollado por Cho et al. y publicado en ECCV 2024. Resuelve el problema de "tracking any point" de forma offline: dado un vídeo completo y un conjunto de puntos de consulta en coordenadas (t, x, y), devuelve la posición de cada punto en todos los fotogramas junto con una probabilidad de visibilidad. Es relevante para tareas de análisis de vídeo donde se requiere correspondencia densa de puntos a lo largo del tiempo, como estimación de movimiento, seguimiento de objetos y reconstrucción.

La arquitectura es un transformer con atención ALiBi que combina un codificador ResNet, volúmenes de coste (cost volumes) y correlación 4D local. El repositorio `fastforks/locotrack` es únicamente una model card: no aloja pesos, sino que documenta cómo descargar los pesos originales de los autores y verificarlos mediante SHA-256. Existen dos variantes, `locotrack-b` y `locotrack-s`, ambas bajo licencia Apache-2.0.

El modelo está pensado para uso experimental (tier: experimental) y se distribuye a través de la librería `fastforks`, con backends `portable` y `kernels`. No es un modelo de lenguaje: su pipeline es `keypoint-detection` y sus entradas son vídeos, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion ALiBi, codificador ResNet, cost volumes y correlacion 4D local (estilo TAPIR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa video completo de forma offline; resolucion de entrada H x W >= 32, multiple de 32) |
| Tipos de cuantizacion | fp16 y fp32 (segun benchmarks); no se documentan otras |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | checkpoints PyTorch (`.ckpt`); no se distribuyen en este repo |

## Arquitectura y entrenamiento

LocoTrack sigue un diseno tipo TAPIR con correlacion 4D local. Un ResNet codifica cada fotograma de 256 x 256 en tres resoluciones. Dos volúmenes de coste contra las caracteristicas de la consulta proporcionan la posicion inicial, la visibilidad y la incertidumbre. A continuacion, cuatro etapas de refinamiento correlacionan el vecindario 7 x 7 de cada punto de seguimiento con el soporte 7 x 7 de su consulta (correlacion 4D codificada por convoluciones pequenas). Finalmente, un transformer con atencion ALiBi sobre los fotogramas de cada pista corrige la pista completa de una vez, lo que permite un seguimiento offline coherente en todo el vídeo.

Segun la model card, el entrenamiento se realizo sobre las secuencias sinteticas panning Kubric MOVi-E (publicadas como `hamacojr/LocoTrack-panning-MOVi-E`). No se detalla el numero de tokens ni la composicion completa del dataset, ni si hubo RLHF/DPO (no aplica en un modelo de vision). La innovacion destacable es el uso de correlacion 4D local combinada con atencion ALiBi sobre la pista completa, que corrige globalmente las trayectorias en lugar de fotograma a fotograma.

## Capacidades

- Seguimiento de puntos (tracking any point) sobre un vídeo completo de forma offline.
- Entrada: vídeo (fotogramas en orden) y puntos de consulta `(t, x, y)`.
- Salida: posicion de cada consulta en cada fotograma y probabilidad de visibilidad (`tracks`, `visibility`).
- Resolucion de entrada arbitraria con H x W >= 32, rellenada a multiple de 32.
- Backends `portable` y `kernels` para inferencia.
- Soporte de `torch.compile` y TensorRT (fp16) segun benchmarks.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- Sin modo thinking, vision general ni audio: es exclusivamente un modelo de seguimiento de puntos.

## Casos de uso

- Analisis de movimiento en vídeo: dado un vídeo y puntos de interes, LocoTrack devuelve sus trayectorias en todos los fotogramas, util para estudiar desplazamientos y trayectorias de objetos.
- Seguimiento de objetos para post-produccion: se marcan puntos clave en un fotograma y el modelo los sigue a lo largo del clip, gracias a su procesamiento offline del vídeo completo.
- Estimacion de correspondencias para reconstruccion 3D: las pistas densas y su visibilidad sirven como entrada a pipelines de estructura a partir del movimiento.
- Robotica y vision artificial: seguimiento de puntos de referencia en secuencias de camara para estimacion de pose o seguimiento visual.
- Analisis deportivo: seguimiento de articulaciones o puntos del cuerpo en vídeos de entrenamiento para calcular trayectorias y velocidades.
- Investigacion en vision por computador: evaluacion de metodos TAP sobre datasets publicos con protocolo TAP-Vid, usando las variantes `locotrack-b` y `locotrack-s`.
- Procesamiento por lotes de vídeo: con TensorRT y fp16 se alcanzan latencias de 5,66-6,12 ms por lote fijo de 8 fotogramas y 16 consultas, adecuado para pipelines de alto rendimiento.

## Benchmarks y rendimiento

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), segun la model card:

| Modelo | Entrada | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `locotrack-b` | 480x854 | 203 | 189 | 109 | 1,9x | 535 / 596 |
| `locotrack-s` | 480x854 | 193 | 180 | 151 | 1,3x | 759 / 842 |
| `locotrack-b` | 8x480x854 | 42,6 (fp32) | 27,2 | 17,4 | 2,3x | 241 / 278 |
| `locotrack-s` | 8x480x854 | 39,6 (fp32) | 25,3 | 15,5 | 2,3x | 229 / 280 |

Con `torch.compile` y TensorRT (fp16) se alcanzan 82,6 ms y 65,8 ms respectivamente para `locotrack-b` a 480x854, y 9,16 ms y 6,12 ms para lotes fijos de 8 fotogramas y 16 consultas. No se han publicado resultados de benchmarks de precision (TAP-Vid) completos en la informacion disponible; la model card menciona el protocolo TAP-Vid pero el texto esta truncado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,4-5,9 GiB de pico para entradas de 3000x4000 en fp16 (ambas variantes); 229-280 MiB para lotes de 8x480x854.
- GPU probada: RTX 5060 Ti 16 GB (sm_120). Cabe en GPU de consumo con al menos 6 GiB para resoluciones moderadas; para 3000x4000 se necesitan unos 6 GiB.
- GPU recomendadas: RTX 5060 Ti 16 GB o superior; A100/H100 no se documentan pero son compatibles por ser CUDA/PyTorch.
- Despliegue: libreria `fastforks` con backends `portable` y `kernels`; soporte de `torch.compile` y TensorRT (via ONNX).
- Latencia: 15,5-17,4 ms por lote de 8x480x854 con backend `kernels`; 5,66-6,12 ms con TensorRT fp16 en lote fijo.
- Tiempo de carga: 0,06-1,13 s segun variante y backend; primera llamada 0,65-0,87 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocoTrack (este) | no disponible | Video completo, H x W >= 32 | TAPIR-like con correlacion 4D y ALiBi | Apache-2.0 | Pesos via autores, card en HF |
| TAPIR | no disponible | Video, puntos de consulta | Tracking any point | no disponible | no disponible |
| AllTracker | no disponible | Video | Tracking any point | no disponible | no disponible |

No se dispone de datos comparativos de precision ni de parametros de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental (tier: experimental); no recomendado para produccion sin validacion previa.
- El repositorio no aloja pesos: requiere descargar los checkpoints de los autores y verificar el SHA-256.
- Entrenado unicamente con datos sinteticos (Kubric MOVi-E), lo que puede limitar la generalizacion a video real.
- Sin capacidades linguisticas, de razonamiento ni de agente; no es un modelo de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que es un paquete de uso de investigacion y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- Riesgo de fallo en oclusiones o movimientos rapidos no representados en el dataset sintetico.
- La informacion de benchmarks de precision esta truncada; no se pueden verificar metricas TAP-Vid.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/locotrack
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Codigo original: https://github.com/KU-CVLAB/LocoTrack (commit `3385a233a270`)
- Pesos `locotrack_base.ckpt`: https://huggingface.co/datasets/hamacojr/LocoTrack-pytorch-weights/resolve/a8754d0edfd9e53713dcb31ee21734aac8b727cf/locotrack_base.ckpt
- Pesos `locotrack_small.ckpt`: https://huggingface.co/datasets/hamacojr/LocoTrack-pytorch-weights/resolve/a8754d0edfd9e53713dcb31ee21734aac8b727cf/locotrack_small.ckpt
- Dataset de entrenamiento: https://huggingface.co/datasets/hamacojr/LocoTrack-panning-MOVi-E
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- card.toml: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/tracking/models/locotrack/card.toml
