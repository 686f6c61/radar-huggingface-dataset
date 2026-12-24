# mlboydaisuke/MoGe-2-LiteRT

## Resumen
MoGe-2-LiteRT es una conversion a LiteRT (`.tflite`) del modelo MoGe-2 de estimacion de geometria monocula, desarrollado originalmente por Microsoft Research (presentado en CVPR 2025 como oral). El checkpoint convertido parte de `Ruicheng/moge-2-vits-normal`, que emplea un backbone DINOv2 ViT-S de aproximadamente 35 millones de parametros. La conversion la ha realizado el usuario `mlboydaisuke` y el repositorio ocupa 0,1 GB, con un unico grafo FP32 de 136 MB.

El modelo resuelve el problema de la reconstruccion 3D a partir de una sola imagen RGB: en una unica pasada genera un mapa de puntos afines, normales de superficie, una mascara de confianza y un factor de escala metrica. Su relevancia actual radica en que todo el grafo (836 operaciones) es compatible de forma nativa con el acelerador GPU de LiteRT (ML Drift), sin fallback a CPU ni operaciones Flex, lo que permite ejecutar estimacion de profundidad y nubes de puntos 3D en un movil Android.

La ficha documenta la version cuantizada/convertida publicada en Hugging Face, no el modelo original de PyTorch, y advierte de un cambio de licencia del checkpoint base ocurrido el 11 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-S (backbone DINOv2) con decodificador ConvStack para mapa de puntos, normales y mascara |
| Parametros totales | ~35 M (heredados del checkpoint base `Ruicheng/moge-2-vits-normal`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | Grafo FP32 (sin cuantizacion explicita en el archivo publicado) |
| Idiomas soportados | No disponible (modelo de vision, sin interfaz textual) |
| Licencia | MIT (con caveats en el checkpoint base, ver limitaciones) |
| Formato de pesos | `.tflite` (LiteRT, un unico grafo `moge.tflite` de 136 MB) |

## Arquitectura y entrenamiento
MoGe-2 emplea un backbone DINOv2 ViT-S (vision transformer de tamano small) acoplado a un decodificador ConvStack que produce cuatro salidas: `points` (mapa de puntos afines con remapa exponencial `[xy·exp(z), exp(z)]`), `normal` (normales de superficie normalizadas L2), `mask` (mascara de confianza sigmoide, valida por encima de 0,5) y `scale` (factor de escala metrica). La entrada es una imagen RGB de `[1, 3, 448, 448]` en formato NCHW normalizada a `[0, 1]`, con la normalizacion ImageNet aplicada dentro del grafo.

La conversion a LiteRT se realizo con `ai-edge-torch` conservando el formato NCHW para no degradar la precision de la atencion del ViT. Fue necesario aplicar nueve reescrituras del grafo (bake de LayerScale, descomposicion de qkv fusionado, bake de posiciones, sustitucion de ConvTranspose por bilineal + 1x1, entre otras) hasta lograr que las 836 operaciones fueran nativas de GPU. La correlacion de salida frente a la referencia de PyTorch es aproximadamente 1,0. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

## Capacidades
- Estimacion de profundidad monocula en una unica pasada (`points` afines con remapa exponencial).
- Prediccion de normales de superficie normalizadas (L2).
- Generacion de nube de puntos 3D rotable a partir de una sola imagen RGB.
- Mascara de confianza por pixel para filtrar predicciones no validas (umbral 0,5).
- Factor de escala metrica para convertir la prediccion affine a unidades fisicas.
- Ejecucion totalmente en GPU LiteRT (`CompiledModel`, acelerador GPU ML Drift) sin fallback a CPU.
- Inferencia on-device en Android a traves del SDK LiteRT.
- No dispone de capacidades de texto, tool calling, agentes, razonamiento multi-step ni multilingues al ser un modelo puramente de vision.

## Casos de uso
- Escaneo 3D desde el movil: la app Android captura una imagen RGB, ejecuta `moge.tflite` en GPU y renderiza una nube de puntos rotable para compartir una vista 3D de un objeto o escena.
- Realidad aumentada: el mapa de normales y el mapa de profundidad permiten insertar objetos virtuales apoyados sobre superficies reales con orientacion correcta.
- Reconstruccion de interiores para inventario: a partir de una foto de una habitacion, estimar la geometria (normales y profundidad) y el factor de escala para generar un modelo 3D aproximado del espacio.
- Mejora de fotografia computacional: usar la mascara de confianza y las normales para aplicar desenfoque selectivo por profundidad o relighting en postproceso on-device.
- Robotica o drones de bajo consumo: inferencia local a ~522 ms por fotograma en Pixel 8a sin conexion a la nube para evitar latencia y fuga de datos.
- Prototipado de captura 3D sin servidor: equipos que necesitan validar pipelines de reconstruccion 3D en un telefono antes de invertir en GPUs de servidor.
- Demo educativa de geometria monocula: usar las cuatro salidas (puntos, normales, mascara, escala) para explicar conceptos de vision 3D con codigo Kotlin de ejemplo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es el tiempo de inferencia: aproximadamente 522 ms por fotograma en un Pixel 8a con GPU Mali-G615 usando el acelerador GPU de LiteRT (`CompiledModel`).

## Requisitos de hardware
- VRAM/tamano en memoria: el grafo publicado es FP32 con 136 MB de pesos; el repo ocupa 0,1 GB. No se ha publicado la memoria pico de ejecucion en GPU.
- GPU recomendadas (entorno escritorio): no disponibles; el artefacto esta destinado a Android con LiteRT.
- GPU en movil: verificado en Pixel 8a (Mali-G615) con ~522 ms por fotograma; el grafo es 100% compatible con GPU LiteRT, sin operaciones CPU.
- Cabe en GPU consumer: si mediante LiteRT (Android); no se ha publicado una ruta de despliegue en GPU de escritorio para este `.tflite`.
- Opciones de despliegue: LiteRT `CompiledModel` con `Accelerator.GPU` (Kotlin/Android, muestra en `google-ai-edge/litert-samples`). No se ha publicado despliegue mediante vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es de texto.
- Latencia estimada: ~522 ms por fotograma en Pixel 8a. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MoGe-2-LiteRT (este repo) | ~35 M | ViT-S DINOv2, `.tflite` | No aplica | ~522 ms/frame en Pixel 8a | MIT (base CC BY-NC-SA 4.0) | Hugging Face |
| Ruicheng/moge-2-vits-normal (checkpoint base) | ~35 M | ViT-S DINOv2, PyTorch | No aplica | No disponible en esta ficha | CC BY-NC-SA 4.0 (cambiado el 11-12-2026) | Hugging Face |
| Modelos alternativos de depth-estimation | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados de benchmarks publicados para comparar numericamente con alternativas como Depth Anything, MiDaS o similares en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia ambigua: el repo declara MIT, pero el checkpoint base `Ruicheng/moge-2-vits-normal` fue relicenciado a CC BY-NC-SA 4.0 el 11 de diciembre de 2026 (uso no comercial); los autores indican que no pueden pronunciarse sobre copias descargadas antes. Antes de un uso comercial conviene revisar la cadena de licencias.
- Procede de un formato conversion: las mejoras o cambios en el modelo original de Microsoft Research no se trasladaran automaticamente a este `.tflite` hasta que se reconvierta.
- No es un modelo de texto: no hay soporte multilingue, tool calling ni agentes; el uso esperado es vision.
- La salida `points` es un mapa affine, no metrico; hay que aplicar `scale` para obtener unidades fisicas y existe riesgo de error en la estimacion de escala.
- La mascara de confianza puede invalidar regiones (por debajo de 0,5) en escenas con poca textura, reflejos o luces especulares.
- La entrada es fija a 448x448 NCHW; imagenes de otra resolucion deben redimensionarse.
- Riesgo de alucinacion geometrica en superficies planas ambiguas o con oclusiones fuertes: la prediccion de normales puede ser inconsistente.
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks (no aplican a esta modalidad).
- Modelo con muy bajo uso en el repo (18 descargas, 0 likes) en el momento de la ultima actualizacion; falta validacion de terceros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/MoGe-2-LiteRT
- Checkpoint base: https://huggingface.co/Ruicheng/moge-2-vits-normal
- Repositorio MoGe de Microsoft: https://github.com/microsoft/MoGe
- LiteRT: https://ai.google.dev/edge/litert
- ai-edge-torch: https://github.com/google-ai-edge/ai-edge-torch
- Muestra Android de LiteRT: https://github.com/google-ai-edge/litert-samples
- Issue sobre cambio de licencia: https://github.com/microsoft/MoGe/issues/183
- Licencia MIT del proyecto MoGe: https://github.com/microsoft/MoGe/blob/main/LICENSE
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Peticiones on-device del autor: https://github.com/john-rocky/on-device-requests
