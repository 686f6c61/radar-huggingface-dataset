# katana-video/websr

## Resumen
WebSR es una coleccion de pesos de superresolucion para la libreria JavaScript `@websr/websr`, que permite hacer upscaling de imagenes y video en tiempo real directamente en el navegador mediante WebGPU. El repositorio lo publica katana-video y actua como espejo de los pesos canonicos alojados en el repositorio de GitHub del proyecto y servidos por jsDelivr. Los modelos que contiene son los mismos que se ejecutan en produccion en free.upscaler.video.

El problema que resuelve es el coste computacional y de ancho de banda de aplicar superresolucion neuronal en el cliente: en lugar de enviar fotogramas a un servidor, WebSR ejecuta redes ligeras (desde 1,4k parametros hasta UNets de 17 MB) sobre la GPU del dispositivo via WebGPU. Incluye tanto CNNs minimas para dispositivos de gama baja como UNets destiladas de Real-ESRGAN x4v3 para navegadores con presupuesto de ancho de banda limitado.

La relevancia actual radica en su enfoque de destilacion y calibracion por video: los modelos `gan-*` adaptan sus pesos a partir de un thumbnail de 32x32 del contenido, calculando un vector `alpha` una sola vez por video y reutilizandolo en cada fotograma. Los dos UNets se distribuyen tambien en formato ONNX (float32, opset 18) para su uso fuera del navegador con onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNNs ligeras y UNets destiladas de Real-ESRGAN x4v3, con red de compuerta (gate) para calibracion por contenido |
| Parametros totales | Desde ~1,4k (cnn-xs) hasta UNets de 16,4-17,2 MB de pesos (gan-s, gan-m); recuento exacto de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision image-to-image) |
| Tipos de cuantizacion | Pesos binarios propios para WebGPU con f16 donde este soportado; ONNX en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.bin` propietario de WebSR y ONNX (opset 18, float32) para gan-s y gan-m |

## Arquitectura y entrenamiento
El repositorio agrupa siete variantes con dos familias arquitectonicas. Las `websr/cnn-*` son CNNs convolucionales de 2x de factor de escala: `cnn-xs` (~1,4k parametros, 5,8 KB), `cnn-s` (arquitectura Anime4K CNN-L con pesos entrenados por WebSR, 35 KB), `cnn-m` (CNN de 16 canales, 125 KB) y `cnn-l` (CNN de 28 canales, 364 KB). Las `websr/gan-s` y `websr/gan-m` son UNets destiladas de Real-ESRGAN x4v3 (17,2 MB y 16,4 MB respectivamente), pensadas para inferencia en navegador con ancho de banda acotado. Tambien se incluye `realesrgan/x4v3` (4,9 MB), el modelo `realesr-general-x4v3` original a 4x reempaquetado para WebSR.

La innovacion tecnica principal es el mecanismo de calibracion por video: una red de compuerta observa un thumbnail de 32x32 (media por areas equivalente a `adaptive_avg_pool2d(x, 32)`) y produce `alpha`, un conjunto de pesos de mezcla (4 bancos para gan-s, 2 para gan-m). El upscaler combina sus pesos de cuello de botella con `alpha` dentro del grafo y opera despues como una CNN convencional. En video, `alpha` se calcula una vez a partir de hasta 64 fotogramas y se reutiliza en todos los fotogramas para mantener coherencia temporal. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens (no aplica) ni sobre el uso de RLHF o DPO.

## Capacidades
- Superresolucion de imagen con factor 2x en todas las variantes `websr/*` y factor 4x en `realesrgan/x4v3`.
- Upscaling de video en tiempo real en el navegador mediante WebGPU.
- Calibracion por video para coherencia temporal del aspecto entre fotogramas.
- Adaptacion al contenido mediante red de compuerta y vector `alpha`.
- Procesamiento de tamanos arbitrarios, incluidas dimensiones impares (probado de 2x3 a 720x1280 en ONNX).
- Inferencia fuera del navegador via ONNX Runtime en Python, C++ o aplicaciones nativas.
- Modo imagen unica con `*_auto.onnx` (thumbnail, gate y upscale en un solo grafo) y `*_image.onnx` (una imagen de entrada, una de salida).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso
- Mejora de video en el navegador: integrar `@websr/websr` en un reproductor web para aplicar superresolucion 2x a fotogramas de baja resolucion sin enviar datos al servidor, usando `gan-s` o `gan-m` con calibracion inicial por video.
- Upscaling de imagenes en aplicaciones web: usar `*_auto.onnx` o `*_image.onnx` en una app de retoque para aumentar la resolucion de una imagen fija en una sola pasada.
- Dispositivos de gama baja: desplegar `cnn-xs` (~3 ms por fotograma de 640x360 en Apple M4) en navegadores de moviles o equipos sin GPU dedicada donde las UNets no alcanzan velocidad interactiva.
- Procesamiento por lotes offline: ejecutar los ONNX de `gan-s` y `gan-m` con onnxruntime en Python para aumentar la resolucion de conjuntos de imagenes o secuencias de video en pipelines nativos.
- Restauracion de contenido anime o ilustracion: emplear `cnn-s`, basado en la arquitectura Anime4K CNN-L, para lineas y areas planas tipicas de animacion.
- Integracion en herramientas de edicion: incorporar los pesos en una app de escritorio con backend ONNX para previsualizacion en tiempo real de material de baja resolucion antes del render final.
- Prototipado de efectos en webs de contenido generado por usuarios: aplicar upscaling en el cliente antes de la subida para reducir el ancho de banda necesario, usando `gan-m` (~95 ms por fotograma en M4) cuando la calidad prima sobre la latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la informacion disponible. Los unicos datos de rendimiento son tiempos de inferencia aproximados en un Apple M4 con Chrome y WebGPU, fotograma de 640x360 y f16 donde este soportado:

| Modelo | Tamano de pesos | Tiempo por fotograma (M4, WebGPU) |
|---|---|---|
| `websr/cnn-xs` | 5,8 KB | ~3 ms |
| `websr/cnn-s` | 35 KB | ~8 ms |
| `websr/cnn-m` | 125 KB | ~29 ms |
| `websr/cnn-l` | 364 KB | ~85 ms |
| `websr/gan-s` | 17,2 MB | ~59 ms |
| `websr/gan-m` | 16,4 MB | ~95 ms |
| `realesrgan/x4v3` | 4,9 MB | ~0,8 s |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; los pesos van de 5,8 KB a 17,2 MB, por lo que el consumo de memoria es minimo comparado con modelos de lenguaje.
- GPU recomendadas: cualquier GPU compatible con WebGPU en el navegador; los tiempos publicados corresponden a un Apple M4. Para ONNX nativo, se puede ejecutar en CPU o en GPU via onnxruntime sin requisitos documentados.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU integrada o dedicada reciente con soporte WebGPU; las variantes `cnn-*` estan pensadas para dispositivos de gama baja.
- Opciones de despliegue: WebGPU en navegador mediante `@websr/websr`; onnxruntime (Python, C++, apps nativas) para los ONNX de gan-s y gan-m; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: ver tabla de la seccion anterior; `cnn-xs` permite mas de 300 fps teoricos por fotograma en M4, mientras que `x4v3` queda en torno a 1,25 fps.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Factor de escala | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| WebSR (gan-s / gan-m) | 17,2 MB / 16,4 MB de pesos | 2x | No aplica | MIT | `.bin`, ONNX | Destilado de Real-ESRGAN para navegador |
| Real-ESRGAN x4v3 | 4,9 MB de pesos | 4x | No aplica | BSD-3-Clause (segun el proyecto original) | `.bin` reempaquetado | Superresolucion general de referencia |
| Anime4K CNN-L | No disponible | 2x | No aplica | MIT (segun el proyecto original) | Pesos WebSR | Enfocado a anime, muy ligero |
| WebSR cnn-xs | ~1,4k parametros | 2x | No aplica | MIT | `.bin` | Minimo coste para gama baja |

No se dispone de datos de calidad comparativa (PSNR/SSIM) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- No se documentan sesgos especificos, pero al ser un modelo de vision puede amplificar artefactos o patrones del contenido de entrenamiento (no disponible el dataset).
- Riesgo de artefactos y alucinacion visual: los modelos generativos de superresolucion pueden inventar texturas o detalles inexistentes, especialmente con factores de escala altos o contenido fuera de distribucion.
- La salida de los ONNX no esta recortada: hay que aplicar clip a [0, 1] antes de convertir a 8 bits.
- La calibracion por video debe calcularse una vez por secuencia y reutilizarse; recalcularla por fotograma puede introducir parpadeo o inconsistencia temporal.
- El repositorio es un espejo: las copias canonicas viven en GitHub y se sirven por jsDelivr, por lo que la disponibilidad depende de esos servicios.
- El modelo no procesa texto ni tiene capacidades de razonamiento, tool calling o agentes; no es adecuado para tareas de lenguaje.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los proyectos de origen (Real-ESRGAN y Anime4K) si se redistribuyen pesos derivados.
- Solo se han validado los ONNX contra las salidas de PyTorch y WebGPU; no hay garantias documentadas de paridad en otras plataformas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/katana-video/websr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/katana-video/websr-demo
- Repositorio GitHub de WebSR: https://github.com/sb2702/websr
- Documentacion de pesos y scripts de conversion: https://github.com/sb2702/websr/blob/v0.1.0/WEIGHTS.md
- Paquete npm: https://www.npmjs.com/package/@websr/websr
- CDN de pesos (jsDelivr): https://cdn.jsdelivr.net/gh/sb2702/websr@v0.1.0/
- Sitio en produccion: https://free.upscaler.video
