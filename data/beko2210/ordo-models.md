# Beko2210/ordo-models

## Resumen

Ordo models es un repositorio de conversiones ONNX de seis modelos abiertos de procesamiento de imagen, publicado por el usuario Beko2210. El paquete agrupa modelos de superresolucion (Real-ESRGAN), segmentacion (MobileSAM, U-2-Net, BiRefNet_lite), inpainting (MI-GAN, LaMa) y edicion de imagen, todos exportados a formato ONNX para su uso en dispositivos locales con ONNX Runtime.

El objetivo del repositorio es facilitar la inferencia en CPU mediante ONNX Runtime y el backend XNNPACK, sin dependencias de PyTorch en tiempo de ejecucion. Cada modelo mantiene su licencia original, que difiere entre carpetas (BSD-3-Clause, Apache-2.0, MIT), por lo que la licencia global se declara como "per-model".

El repositorio ocupa 0,5 GB, se distribuye bajo la libreria `onnx` y esta etiquetado con tareas de segmentacion, image-to-image, inpainting y superresolucion. No incluye modelos de lenguaje ni datos de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: SRVGGNetCompact (Real-ESRGAN), TinyViT + decoder SAM (MobileSAM), U-2-Net small, BiRefNet_lite, MI-GAN, LaMa |
| Parametros totales | No disponible de forma agregada; por modelo: Real-ESRGAN x4v3 ~2,45 MB en pesos fp16; MobileSAM encoder ~16,6 MB; MobileSAM decoder ~16,5 MB |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | Pesos fp16 con computo fp32 ("fp16w") en la mayoria; fp32 completo en el decoder de MobileSAM |
| Idiomas soportados | No disponible (modelos de imagen, sin capacidades linguisticas) |
| Licencia | per-model: BSD-3-Clause (Real-ESRGAN), Apache-2.0 (MobileSAM, U-2-Net, LaMa), MIT (MI-GAN, BiRefNet_lite); scripts de conversion MIT |
| Formato de pesos | ONNX (opset 17, pesos embebidos, sin datos externos) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos convertidos de modelos abiertos existentes. La conversion se realiza con `torch.onnx.export` (exportador TorchScript, `dynamo=False`), opset 17 y solo operadores estandar `ai.onnx`. El preprocesado y postprocesado se integran dentro del grafo mediante un modulo envoltorio, de modo que todos los modelos aceptan entrada float32, formato NCHW, RGB y rango 0..1.

La innovacion tecnica principal es el esquema "fp16w": cada inicializador float32 con 1024 o mas elementos se almacena como float16 seguido de un `Cast(to=FLOAT)`, manteniendo entradas, salidas y computo en float32 (ORT pliega los casts al cargar). Si los pesos fp16 desplazaban alguna salida mas de 0,02 (diferencia absoluta maxima en escala 0..1) respecto a PyTorch fp32, el modelo se distribuye con pesos fp32. La verificacion se hizo con `onnx.checker` y onnxruntime 1.32.0 CPU frente al modelo PyTorch original sobre `skimage.data.astronaut()`. El toolchain empleado fue torch 2.15.0+cpu, torchvision 0.29.2, onnx 1.23.2, onnxruntime 1.32.0, transformers 5.27.1 y timm 1.0.32.

## Capacidades

- Superresolucion de imagen x4 con Real-ESRGAN (`realesr-general-x4v3`), entrada dinamica HxW y salida 4Hx4W.
- Segmentacion de imagen con MobileSAM (encoder TinyViT + decoder SAM), U-2-Net small y BiRefNet_lite.
- Segmentacion interactiva con puntos de prompt en MobileSAM (coordenadas y etiquetas de punto, mask input opcional).
- Inpainting con MI-GAN 512 (Places2) y LaMa big-lama.
- Edicion image-to-image mediante los modelos de inpainting y superresolucion.
- Ejecucion en dispositivo con ONNX Runtime (CPU / XNNPACK), sin PyTorch en inferencia.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Superresolucion de fotografias en aplicaciones de escritorio: Real-ESRGAN x4v3 permite ampliar imagenes 128x128 a 512x512 en 0,09 s y 512x512 a 2048x2048 en ~2,3 s en un Ryzen 7 5800X con 8 hilos, adecuado para procesado por lotes local.
- Segmentacion interactiva en herramientas de edicion: MobileSAM acepta puntos de prompt en el marco redimensionado a 1024 y devuelve mascaras con prediccion de IoU, util para seleccion de objetos con un clic.
- Recorte de fondos y mascaras de primer plano: U-2-Net small y BiRefNet_lite generan mascaras de segmentacion para pipelines de produccion de imagen.
- Eliminacion de objetos en fotos: MI-GAN 512 y LaMa realizan inpainting sobre regiones enmascaradas, integrables en flujos de retoque automatizado.
- Restauracion de imagenes historicas o de baja resolucion: la combinacion de superresolucion e inpainting permite restaurar y ampliar material degradado en local.
- Procesado en el borde (edge) sin GPU: al usar ONNX Runtime con XNNPACK en CPU, los modelos son aptos para dispositivos con recursos limitados y sin acelerador grafico.
- Automatizacion de catalogos de imagen: segmentacion y superresolucion en lote para normalizar y mejorar miniaturas en un servidor CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son modelos de lenguaje. Si se documentan verificaciones numericas y tiempos de inferencia por modelo:

| Modelo | Prueba | Resultado |
|---|---|---|
| Real-ESRGAN x4v3 | 128x128 -> 512x512 | max abs diff 0,00401; mean 0,000066; 0,09 s |
| Real-ESRGAN x4v3 | 136x200 no cuadrada | max abs diff 0,00299; mean 0,000060 |
| Real-ESRGAN x4v3 | 512x512 -> 2048x2048 | ~2,3 s; pico RSS 325 MB |
| MobileSAM encoder | 512x384 -> 1024x768 + padding | embeddings max abs diff 0,00099; mean 0,000066; 0,46 s; pico RSS 414 MB |
| MobileSAM decoder | mismo embedding | logits max diff 0,000044; IoU 1,0; 0,022 s |
| MobileSAM end-to-end | encoder + decoder ONNX vs PyTorch | logits max diff 0,0250; mean 0,0028; IoU 1,0; IoU predicho 0,99 |

Los tiempos se midieron tras un calentamiento en un Ryzen 7 5800X de escritorio con 8 hilos y son de referencia.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime (probado con 1.32.0 y backend XNNPACK).
- VRAM no aplica en el modo CPU; en GPU se requiere ONNX Runtime con provider CUDA o similar, no documentado en el repositorio.
- Pico de memoria RSS medido: 325 MB para Real-ESRGAN en 512->2048 y 414 MB para el encoder de MobileSAM.
- Cabe en cualquier equipo consumer con CPU moderna; los tamanos de pesos individuales (2,4 MB a 16,6 MB) permiten ejecucion en dispositivos de baja memoria.
- Opciones de despliegue: ONNX Runtime (CPU/XNNPACK); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia de referencia: 0,09 s (Real-ESRGAN 128->512), ~2,3 s (512->2048), 0,46 s (encoder MobileSAM), 0,022 s (decoder MobileSAM).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ordo models (este repo) | Paquete ONNX de 6 modelos de imagen | Repo 0,5 GB; pesos individuales 2,4-16,6 MB | No aplica | per-model (BSD-3, Apache-2.0, MIT) | Hugging Face, ONNX |
| Real-ESRGAN original | Superresolucion | ~2,4 MB (x4v3) | No aplica | BSD-3-Clause | GitHub, PyTorch |
| MobileSAM original | Segmentacion | ~40 MB (encoder+decoder) | No aplica | Apache-2.0 | GitHub, PyTorch |
| MI-GAN original | Inpainting | 512 Places2 | No aplica | MIT | GitHub, PyTorch |

La ventaja del paquete Ordo es la disponibilidad en ONNX con pre/postprocesado integrado y verificacion numerica frente a PyTorch; la desventaja es la ausencia de benchmarks publicados y de documentacion de rendimiento en GPU.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta texto, razonamiento, codigo ni tool calling.
- Las licencias difieren por modelo; es obligatorio revisar la licencia de cada carpeta antes de uso comercial (BSD-3-Clause, Apache-2.0 o MIT).
- El repositorio solo redistribuye pesos convertidos; el credito corresponde a los autores originales.
- La verificacion se limita a una imagen de prueba (`skimage.data.astronaut()`) y a una mascara de ejemplo; no hay evaluacion exhaustiva en datasets.
- Los tiempos de inferencia son de referencia en CPU concreta (Ryzen 7 5800X) y no garantizan el rendimiento en otros equipos.
- El wrapper de MI-GAN no incluye el recorte/redimensionado ni el pegado con desenfoque del pipeline original, por lo que el resultado puede diferir del demo oficial.
- El modelo de superresolucion es el x4v3 sin mezcla dni; no se incluye la variante con dni.
- No hay datos de sesgos ni de comportamiento multilingue porque no aplica a modelos de imagen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Beko2210/ordo-models
- Real-ESRGAN (codigo): https://github.com/xinntao/Real-ESRGAN
- Real-ESRGAN pesos x4v3: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- MI-GAN: https://github.com/Picsart-AI-Research/MI-GAN
- MI-GAN pesos (Google Drive): https://drive.google.com/drive/folders/1xNtvN2lto0p5yFKOEEg9RioMjGrYM74w
