# LatrixLabs/obs-splat

## Resumen

ObsSplat es un modelo unificado de superresolución espacio-temporal continua de vídeo, desarrollado por LatrixLabs y publicado bajo licencia Apache 2.0. Está orientado a grabaciones de cámara del mundo real y combina superresolución espacial (×2, ×4, ×6 u ×8) con interpolación temporal arbitraria (×1, ×2, ×4 u ×8) en un único pase. Su artefacto principal, `obssplat.safetensors`, ocupa 80.977.916 bytes (77,23 MiB) y contiene 967 tensores FP32.

Con 20,21 millones de parámetros, es un modelo muy compacto en comparación con las alternativas basadas en transformers de vídeo, lo que permite ejecutarlo en GPU de consumo (RTX 3090, RTX 4090, RTX 5090) y también en CPU. La innovación central es el llamado "splatting" gaussiano: dado un vídeo de baja resolución, el modelo predice trayectorias subpíxel continuas para cada píxel y proyecta los colores observados sobre la rejilla de alta resolución en geometría FP32 estricta, añadiendo después un refinado residual aprendido.

Es relevante ahora porque ofrece una solución de un solo modelo para tareas que tradicionalmente requerían dos o tres pipelines separados (upscaling, interpolación de fotogramas y restauración), con adaptadores LoRA de ~6,7 MB para adaptación de dominio sin sobrecoste en inferencia.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RAFT optical flow + encoder RVRT-128 con alineación IART + cabezas de trayectoria B-spline continua y visibilidad + Gaussian splatting FP32 y set fusion + decoder FiLM S2D + cabeza de escala continua aprendida (> ×4) + condicionamiento global de exposición |
| Parámetros totales | 20,21 M (967 tensores FP32) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantización | no disponible (entrenamiento e inferencia en FP32/BF16 según política de precisión del autor) |
| Idiomas soportados | no disponible (modelo de visión; no depende de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors v1 autodescriptivo (`format="obssplat"`, `format_version="1"`) |
| Tamaño del artefacto | 80.977.916 bytes / 77,23 MiB |
| SHA-256 | `763b6d82bf82c78ec9df4a08ccf6b4e95ef1f1767ed495e1779fff94671695cf` |
| Pipeline | video-to-video |
| Librería | obs-splat |

## Arquitectura y entrenamiento

La arquitectura es un pipeline híbrido de visión por computador. El flujo óptico se estima con una red de tipo RAFT y se codifica con un encoder RVRT-128 con alineación IART. A partir de ahí, el modelo predice trayectorias continuas mediante splines B y un mapa de visibilidad, y proyecta ("splat") los colores observados en la rejilla de destino de alta resolución. La fusión se realiza con set fusion y un decoder FiLM S2D (spatial-to-depth). Para escalas superiores a ×4, se emplea una cabeza de escala continua aprendida, y hay condicionamiento global de exposición para compensar variaciones de iluminación entre fotogramas.

La política de precisión es estricta: FP32 IEEE (con TF32 desactivado) para la búsqueda de flujo, las trayectorias, el splatting, los RGB base y de salida y las pérdidas; BF16 con acumulación en FP32 para las convoluciones y la atención pesadas. El entrenamiento se realizó sobre un dataset privado del autor; ninguno de los vídeos de evaluación (GoPro test, Adobe240 test y valid, Vid4, BSD, FANVID) forma parte del mismo. No se especifica el número de tokens ni el detalle de composición del dataset, ni si hubo RLHF/DPO (no aplica a este tipo de modelo). Se documenta soporte de fine-tuning LoRA con rango configurable (por ejemplo, rango 16) y ~6,7 MB de adaptadores.

## Capacidades

- Superresolución espacial de vídeo a escalas ×2, ×4, ×6 y ×8.
- Interpolación temporal continua a ×1, ×2, ×4 y ×8, con output en tiempo arbitrario.
- Restauración de vídeo: deblurring, recuperación de artefactos de compresión y reducción de ruido nocturno.
- Condicionamiento global de exposición para escenas con cambios de iluminación.
- Superresolución espacio-temporal continua (no casos de uso separados).
- Adaptación de dominio mediante LoRA sin sobrecoste de inferencia.
- Detección automática de cortes de escena (`--scene-cut`, activada por defecto con `--time-scale > 1`) para evitar artefactos de interpolación entre planos.
- Procesamiento tiled para resoluciones altas (por ejemplo, 720p → 1440p).
- Inferencia en GPU NVIDIA (sm_80, sm_86, sm_89, sm_90a, sm_120) y en CPU (ARM64 y x86-64).

## Casos de uso

- Restauración de grabaciones de cámara de seguridad: el modelo recupera detalle en vídeos de baja resolución y con ruido nocturno; el autor reporta ganancias de hasta +2,21 dB en PSNR-Y en grabaciones nocturnas respecto a pesos entrenados en limpio.
- Interpolación suave de fotogramas en dashcam y vídeo de drone: con `--time-scale 4` o 8 se generan fotogramas intermedios entre capturas de baja tasa, manteniendo coherencia temporal gracias a las trayectorias B-spline y al mapa de visibilidad.
- Upscaling de material de archivo para edición: escalas ×2, ×4, ×6 u ×8 en un solo pase, con `--scene-cut` activado para vídeos con múltiples planos, evitando artefactos entre cortes.
- Recuperación de artefactos de compresión en vídeo web o difusión: el modelo está entrenado para restaurar vídeo degradado del mundo real, con ganancias de hasta +3,64 dB en vídeo con desenfoque de exposición (`exp7`).
- Pipeline de producción en tiempo casi real: en RTX 4090 se alcanzan 151,2 FPS en ×4 con 8× tiempo (320×180 → 1280×720) y 117,0 FPS en ×8 con 2× tiempo (240×135 → 1920×1080), suficiente para procesar vídeo en directo o por lotes.
- Adaptación a dominios específicos con LoRA: un cliente puede afinar un adaptador de ~6,7 MB sobre su propio dataset (por ejemplo, cámaras de un fabricante concreto) y aplicarlo en inferencia sin penalización de velocidad.
- Procesado en dispositivos sin GPU disponible: el modelo corre en CPU con 3,84 FPS en Grace ARM64 (32 núcleos) y 2,61 FPS en Ryzen 9 9900X en ×4/×1, y 2,71 / 2,14 FPS en modo tiled.

## Benchmarks y rendimiento

Resultados de calidad (PSNR-Y):

| Dataset / protocolo | PSNR-Y (C/A) |
|---|---|
| GoPro (Tabla 1 RMS) | 33,63 / 32,92 dB |
| Adobe240 (Tabla 1 RMS) | 33,56 / 32,84 dB |
| Vid4 | 27,04 dB |
| `exp7` (desenfoque de exposición, ×4) | hasta +3,64 dB sobre pesos entrenados en limpio |
| Vídeo nocturno (×4) | hasta +2,21 dB sobre pesos entrenados en limpio |

Rendimiento end-to-end host-to-host (uint8 RGB in → uint8 RGB out, geometría FP32 IEEE):

| Carga de trabajo | GH200 (sm_90a) | RTX 5090 (sm_120) | RTX 4090 (sm_89) | A100 (sm_80) | RTX 3090 (sm_86) | Grace ARM64 (32c) | Ryzen 9 9900X (12c) |
|---|---:|---:|---:|---:|---:|---:|---:|
| ×4, 8× tiempo (320×180 → 1280×720) | 355,9 FPS | 230,2 FPS | 151,2 FPS | 145,7 FPS | 72,3 FPS | — | — |
| ×4, 4× tiempo (224×128 → 896×512) | — | — | — | — | — | 16,41 FPS | 11,52 FPS |
| ×4, 1× tiempo (320×180 → 1280×720 GPU / 224×128 → 896×512 CPU) | 61,5 FPS | 50,5 FPS | 33,8 FPS | 30,6 FPS | 16,2 FPS | 3,84 FPS | 2,61 FPS |
| ×8, 2× tiempo (240×135 → 1920×1080 GPU / 160×96 → 1280×768 CPU) | 215,3 FPS | 172,0 FPS | 117,0 FPS | 93,0 FPS | 58,8 FPS | 17,63 FPS | 12,68 FPS |
| ×2, 1× tiempo tiled (720p → 1440p GPU / 464×180 → 928×360 CPU) | 5,19 FPS | 3,86 FPS | 2,42 FPS | 2,43 FPS | 1,16 FPS | 2,71 FPS | 2,14 FPS |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto FP32 ocupa 77,23 MiB, y con activaciones en BF16/FP32 el consumo cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: GH200, RTX 5090, RTX 4090, A100, RTX 3090; también soporta sm_80 y sm_120.
- Cabe en GPU de consumo: sí, con resultados publicados en RTX 3090 y RTX 4090.
- CPU: Grace ARM64 (32 núcleos) y Ryzen 9 9900X (12 núcleos) con 2–17 FPS según carga y resolución.
- Opciones de despliegue: paquete Python `obs-splat` (`pip install obs-splat`), CLI `obssplat` y API Python `obssplat.upscale_video`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (el modelo es de vídeo, no de texto).
- Latencia y throughput: ver tabla de la sección anterior; en RTX 4090 se alcanzan 151,2 FPS en ×4 con 8× tiempo y 33,8 FPS en ×4 con 1× tiempo.
- Memoria en disco: 77,23 MiB para el modelo base más ~6,7 MB por adaptador LoRA.

## Comparativa con modelos similares

No hay comparativas oficiales con otros modelos en la información proporcionada. Los modelos de referencia de la categoría (RVRT, RAFT, BasicVSR++) aparecen mencionados como componentes o como candidatos de evaluación, pero no se ofrecen cifras comparativas de usuario. Se indica "no disponible" para la comparativa detallada de parámetros, contexto y rendimiento frente a alternativas.

| Modelo | Parámetros | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| ObsSplat | 20,21 M | Apache 2.0 | Hugging Face + GitHub | Superresolución espacio-temporal unificada |
| Alternativas de la categoría | no disponible | no disponible | no disponible | No se proporcionan datos comparativos |

## Limitaciones y advertencias

- Desenfoque de movimiento extremo u oclusiones graves más allá de la ventana temporal local pueden suavizar detalles finos (incluido texto pequeño) y producir caracteres o matrículas incorrectas con alta confianza en vídeos con compresión fuerte o ruido nocturno.
- En vídeos con múltiples planos es necesario activar `--scene-cut` (activado por defecto con `--time-scale > 1`) para evitar artefactos de interpolación entre cortes.
- El dataset de entrenamiento es privado; no se detalla su composición ni el número de ejemplos, lo que limita el análisis de sesgos de dominio.
- No se documentan evaluaciones de sesgo ni de robustez fuera de los datasets indicados.
- Modelo específico de vídeo: no soporta texto, idiomas, tool calling ni agentes.
- Licencia Apache 2.0: uso comercial permitido con obligación de atribución y de conservar el aviso de licencia; no hay restricciones adicionales documentadas.
- La precisión estricta FP32 IEEE (TF32 desactivado) en la geometría implica que activar TF32 externamente puede alterar los resultados respecto a los publicados.

## Enlaces

- Hugging Face: https://huggingface.co/LatrixLabs/obs-splat
- Repositorio GitHub: https://github.com/latrixlabs/obs-splat
- Licencia: https://github.com/latrixlabs/obs-splat/blob/main/LICENSE
- Cita BibTeX (en la model card):
  ```
  @software{kultur2026obssplat,
    author  = {K{\"u}lt{\"u}r, Hamza Yi{\u{g}}it and Sat{\i}lm{\i}{\c{s}}, Talha and G{\"u}ler, {\.I}smail},
    title   = {{ObsSplat}: continuous space-time video super-resolution for real-world footage},
    year    = {2026},
    version = {0.1.0},
    url     = {https://github.com/latrixlabs/obs-splat}
  }
  ```
