# LatrixLabs/obs-splat

## Resumen

ObsSplat es un modelo de superresolucion de video espacio-temporal continua desarrollado por LatrixLabs. Con 20,21 millones de parametros, resuelve un problema doble: aumentar la resolucion espacial de un video (x2, x4, x6 o x8) y, simultaneamente, interpolar fotogramas temporalmente (x1, x2, x4 u x8) en cualquier instante arbitrario de salida. A diferencia de los enfoques clasicos de superresolucion que operan sobre una rejilla fija de pixeles, ObsSplat predice trayectorias subpixel continuas para cada pixel de entrada y proyecta (splat) los colores observados sobre la rejilla de alta resolucion en geometria FP32 estricta, anadiendo despues un refinamiento residual aprendido.

El modelo esta disenado especificamente para metraje de camara del mundo real: grabaciones de vigilancia, drones, dashcams, camaras de mano y material de archivo con desenfoque de movimiento, ruido nocturno y artefactos de compresion. Su arquitectura combina flujo optico RAFT, un codificador RVRT-128 con alineacion IART, cabezas de trayectoria continua B-spline y visibilidad, splatting gaussiano en FP32, decodificador FiLM S2D y una cabeza de escala continua aprendida para factores superiores a x4.

Es relevante ahora porque ofrece un unico artefacto de 77,23 MiB con licencia Apache 2.0 que cubre restauracion, escalado e interpolacion en un solo pase, con soporte de adaptacion de dominio mediante LoRA de ~6,7 MB sin coste de inferencia, y con throughput medido en GPU de consumo como la RTX 4090 (151,2 FPS en x4 con 8x temporal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: flujo optico RAFT + codificador RVRT-128 con alineacion IART + cabezas de trayectoria continua B-spline y visibilidad + splatting gaussiano FP32 y set fusion + decodificador FiLM S2D + cabeza de escala continua aprendida + acondicionamiento global de exposicion |
| Parametros totales | 20,21 M (967 tensores FP32 en `obssplat.safetensors`, 80.977.916 bytes / 77,23 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision por video, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en FP32 estricto; convoluciones y atencion en BF16 con acumulacion FP32) |
| Idiomas soportados | No disponible (modelo de video, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors v1 autodescriptivo (`format="obssplat"`, `format_version="1"`), SHA-256 `763b6d82bf82c78ec9df4a08ccf6b4e95ef1f1767ed495e1779fff94671695cf` |

## Arquitectura y entrenamiento

ObsSplat sigue un diseno de superresolucion espacio-temporal continua. El flujo optico RAFT estima el movimiento entre fotogramas; el codificador RVRT-128 con alineacion IART extrae caracteristicas alineadas temporalmente; las cabezas de trayectoria B-spline y visibilidad predicen trayectorias subpixel continuas para cada pixel de entrada. Esas trayectorias se usan para proyectar los colores observados sobre la rejilla de alta resolucion mediante splatting gaussiano y set fusion en geometria IEEE FP32 estricta (TF32 deshabilitado). Finalmente, un decodificador FiLM S2D aplica un refinamiento residual aprendido, con una cabeza de escala continua para factores superiores a x4 y acondicionamiento global de exposicion. Las convoluciones y la atencion pesadas se ejecutan en BF16 con acumulacion FP32.

El modelo fue entrenado sobre un dataset privado del autor; ninguno de los videos de evaluacion (GoPro test, Adobe240 test y valid, Vid4, BSD, FANVID) forma parte del conjunto de entrenamiento. No se especifica en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision). Como innovacion destacable, el modelo soporta adaptacion de dominio mediante LoRA con adaptadores de ~6,7 MB y sin coste de inferencia adicional, y ofrece una politica de precision mixta que mantiene FP32 estricto en las etapas geometricas criticas (flujo, trayectorias, splatting, RGB base y salidas).

## Capacidades

- Superresolucion espacial de video con factores x2, x4, x6 y x8.
- Interpolacion temporal de fotogramas con factores x1, x2, x4 y x8, en instantes de salida arbitrarios.
- Restauracion de video: reduccion de desenfoque de movimiento, recuperacion de artefactos de compresion y mejora de metraje nocturno.
- Splatting gaussiano en FP32 estricto para geometria subpixel precisa.
- Acondicionamiento global de exposicion para escenas con iluminacion variable.
- Adaptacion de dominio mediante LoRA (rango configurable, por ejemplo rank 16) con cero overhead en inferencia.
- Deteccion de cortes de escena (`--scene-cut`), activada automaticamente cuando el factor temporal es mayor que 1, para evitar artefactos de interpolacion entre planos.
- Procesamiento por tiles para resoluciones altas (por ejemplo, 720p a 1440p).
- Independiente del idioma: opera sobre video, no sobre texto.

## Casos de uso

- Restauracion de grabaciones de vigilancia: el modelo puede mejorar metraje de camaras de seguridad de baja resolucion y con ruido nocturno, aplicando x4 espacial y x2 temporal para obtener video mas legible; los datos publicados muestran ganancias de hasta +2,21 dB en metraje nocturno sobre pesos entrenados con datos limpios.
- Escalado de video de drones y dashcams: con throughput de 151,2 FPS en RTX 4090 para x4 con 8x temporal sobre 320x180 a 1280x720, es adecuado para procesar lotes de grabaciones aereas o de trafico con desenfoque de movimiento.
- Interpolacion de fotogramas para video de archivo: la interpolacion temporal x8 permite convertir material de baja cadencia (por ejemplo, 15 fps) a 120 fps para archivo o reedicion, con deteccion automatica de cortes de escena para evitar artefactos en montajes multi-plano.
- Recuperacion de artefactos de compresion: el modelo puede aplicarse a video comprimido con bitrate bajo para recuperar detalle fino y reducir bloqueo, integrandose en pipelines de postproduccion o transcodificacion.
- Procesamiento de video en CPU para entornos sin GPU: con 16,41 FPS en Grace ARM64 (32 nucleos) y 11,52 FPS en Ryzen 9 9900X (12 nucleos) para x4 con 4x temporal sobre 224x128 a 896x512, es viable para procesamiento offline en servidores sin acelerador.
- Adaptacion a dominios especificos con LoRA: un equipo puede entrenar adaptadores de ~6,7 MB sobre su propio metraje (por ejemplo, camaras industriales o endoscopios) sin modificar los pesos base ni anadir coste de inferencia.
- Mejora de video para entrenamiento de modelos de vision: el escalado x8 con 2x temporal permite generar datos sinteticos de mayor resolucion a partir de grabaciones de baja calidad, util para aumentar datasets de deteccion o segmentacion.

## Benchmarks y rendimiento

Resultados de PSNR-Y en protocolo limpio (RMS Table 1):

| Dataset | PSNR-Y (C/A) |
|---|---|
| GoPro | 33,63 / 32,92 dB |
| Adobe240 | 33,56 / 32,84 dB |
| Vid4 | 27,04 dB |

Ganancias en metraje real degradado a x4 sobre pesos entrenados con datos limpios:

| Escenario | Ganancia |
|---|---|
| Desenfoque de exposicion (`exp7`) | +3,64 dB |
| Metraje nocturno de camara | +2,21 dB |

Throughput extremo a extremo host-to-host (`uint8` RGB entrada a `uint8` RGB salida, geometria IEEE FP32 estricta):

| Carga de trabajo | GH200 | RTX 5090 | RTX 4090 | A100 | RTX 3090 | Grace ARM64 (32c) | Ryzen 9 9900X (12c) |
|---|---:|---:|---:|---:|---:|---:|---:|
| x4, 8x temporal (320x180 a 1280x720) | 355,9 FPS | 230,2 FPS | 151,2 FPS | 145,7 FPS | 72,3 FPS | — | — |
| x4, 4x temporal (224x128 a 896x512) | — | — | — | — | — | 16,41 FPS | 11,52 FPS |
| x4, 1x temporal (320x180 a 1280x720 GPU / 224x128 a 896x512 CPU) | 61,5 FPS | 50,5 FPS | 33,8 FPS | 30,6 FPS | 16,2 FPS | 3,84 FPS | 2,61 FPS |
| x8, 2x temporal (240x135 a 1920x1080 GPU / 160x96 a 1280x768 CPU) | 215,3 FPS | 172,0 FPS | 117,0 FPS | 93,0 FPS | 58,8 FPS | 17,63 FPS | 12,68 FPS |
| x2, 1x temporal con tiles | 5,19 FPS (720p a 1440p) | 3,86 FPS (720p a 1440p) | 2,42 FPS (720p a 1440p) | 2,43 FPS (720p a 1440p) | 1,16 FPS (720p a 1440p) | 2,71 FPS (464x180 a 928x360) | 2,14 FPS (464x180 a 928x360) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto pesa 77,23 MiB en FP32 y el modelo tiene 20,21 M de parametros, por lo que cabe holgadamente en cualquier GPU de consumo moderna incluso con buffers intermedios de video.
- GPU recomendadas: GH200, RTX 5090, RTX 4090, A100, RTX 3090; el modelo escala bien en todas ellas segun la tabla de throughput.
- Cabe en GPU de consumo: si, con rendimiento medido en RTX 4090 (151,2 FPS en x4 con 8x temporal) y RTX 3090 (72,3 FPS en la misma carga).
- Opciones de despliegue: paquete Python `obs-splat` con CLI (`obssplat download`, `obssplat upscale`, `obssplat finetune`) y API Python (`obsplat.load_model`, `obsplat.upscale_video`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: ver tabla de benchmarks; en CPU, 16,41 FPS en Grace ARM64 y 11,52 FPS en Ryzen 9 9900X para x4 con 4x temporal sobre 224x128 a 896x512.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros modelos de superresolucion espacio-temporal. Los datos de referencia incluidos por el autor son los benchmarks PSNR-Y sobre GoPro, Adobe240 y Vid4, pero sin valores de modelos competidores para contrastar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ObsSplat | 20,21 M | No aplica (video) | PSNR-Y 33,63 dB en GoPro; 151,2 FPS en RTX 4090 (x4, 8x temporal) | Apache 2.0 | Hugging Face y GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El desenfoque de movimiento extremo o las oclusiones severas fuera de la ventana temporal local pueden suavizar texto y detalles finos.
- La compresion fuerte y el ruido nocturno pueden provocar caracteres o matriculas erroneas con alta confianza en texto pequeno.
- En videos con multiples planos es necesario activar `--scene-cut` (se activa automaticamente cuando el factor temporal es mayor que 1) para evitar artefactos de interpolacion entre cortes.
- El modelo fue entrenado sobre un dataset privado no publicado; no se detalla su composicion ni su cobertura de dominios.
- No se dispone de informacion sobre sesgos, evaluacion multilingue ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El modelo no es de lenguaje: no soporta generacion de texto, tool calling ni agentes; cualquier uso en esos ambitos requeriria combinarlo con otro modelo.
- No se han publicado datos de cuantizacion ni de despliegue en formatos como GGUF u ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/LatrixLabs/obs-splat
- Repositorio GitHub: https://github.com/latrixlabs/obs-splat
- Licencia: https://github.com/latrixlabs/obs-splat/blob/main/LICENSE
- Banner (modo oscuro): https://raw.githubusercontent.com/latrixlabs/obs-splat/main/docs/_static/brand/banner-dark.svg
- Banner (modo claro): https://raw.githubusercontent.com/latrixlabs/obs-splat/main/docs/_static/brand/banner-light.svg
