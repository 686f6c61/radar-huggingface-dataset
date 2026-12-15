# Beko2210/ordo-models

## Resumen

Ordo models es un repositorio de conversiones a ONNX de seis modelos abiertos de procesamiento de imagen, publicado por el usuario Beko2210 en Hugging Face. El paquete agrupa modelos de superresolucion (Real-ESRGAN), segmentacion de imagenes (MobileSAM, U-2-Net small, BiRefNet_lite) e inpainting (MI-GAN 512 Places2, LaMa big-lama), todos exportados con un esquema comun de conversion que permite ejecutarlos en dispositivo con ONNX Runtime en CPU o XNNPACK.

El objetivo del repositorio no es entrenar modelos nuevos, sino redistribuir pesos convertidos con preprocesado y postprocesado integrados en el propio grafo, de modo que cada modelo acepte una entrada uniforme en float32, formato NCHW, RGB en rango 0..1. La conversion usa opset 17 con operadores estandar de `ai.onnx`, pesos incrustados en el archivo (sin datos externos) y una estrategia de pesos fp16 con computo fp32 que reduce el tamano sin degradar la salida por encima de 0,02 de diferencia maxima absoluta.

Es relevante para desarrolladores que necesitan inferencia local de vision por computador sin dependencias de PyTorch, con verificacion numerica frente a los modelos originales y con la licencia de cada modelo upstream claramente separada por carpeta. El tamano total del repositorio es de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: SRVGGNetCompact (Real-ESRGAN), TinyViT + decodificador SAM (MobileSAM), U-2-Net small, BiRefNet_lite, MI-GAN 512, LaMa big-lama |
| Parametros totales | No disponible (depende del modelo; el repositorio ocupa 0,3 GB) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | Pesos fp16 con computo fp32 ("fp16w") en la mayoria de modelos; decoder de MobileSAM en fp32; exportacion ONNX opset 17 |
| Idiomas soportados | No disponible (no aplica a modelos de imagen) |
| Licencia | Per-model: BSD-3-Clause (Real-ESRGAN), Apache-2.0 (MobileSAM, U-2-Net, LaMa), MIT (MI-GAN, BiRefNet_lite); scripts de conversion MIT |
| Formato de pesos | ONNX (pesos incrustados, sin datos externos) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte y empaqueta seis arquitecturas ya publicadas. La conversion se realiza con `torch.onnx.export` (exportador TorchScript, `dynamo=False`), opset 17 y solo operadores estandar de `ai.onnx`. Cada modelo incluye un modulo envoltorio que incorpora el preprocesado y el postprocesado dentro del grafo, de forma que la entrada es siempre float32, NCHW, RGB en 0..1.

La innovacion tecnica principal es el esquema "fp16w": todo inicializador float32 con 1024 o mas elementos se almacena como float16 seguido de un `Cast(to=FLOAT)`, mientras que entradas, salidas y todos los calculos permanecen en float32 (ONNX Runtime pliega los casts al cargar). Si la conversion a fp16 provoca una diferencia maxima absoluta superior a 0,02 respecto al modelo PyTorch fp32, el modelo se distribuye con pesos fp32. La verificacion se realizo con `onnx.checker` y ONNX Runtime 1.32.0 en CPU frente al modelo PyTorch original sobre `skimage.data.astronaut()`, con mascara de borrado de rectangulo 120x80 (x 20..140, y 30..110).

## Capacidades

- Superresolucion de imagen x4 con Real-ESRGAN (`realesr-general-x4v3`), entrada dinamica HxW y salida 4Hx4W.
- Segmentacion de imagenes interactiva con MobileSAM (codificador TinyViT y decodificador SAM) mediante puntos de prompt.
- Segmentacion de objetos con U-2-Net small (u2netp) y BiRefNet_lite.
- Inpainting de imagenes con MI-GAN 512 Places2 y LaMa big-lama.
- Ejecucion en dispositivo con ONNX Runtime en CPU o XNNPACK, sin dependencia de PyTorch en inferencia.
- Entrada uniforme float32 NCHW RGB 0..1 en todos los modelos, con preprocesado y postprocesado integrados en el grafo.
- No incluye capacidades de texto, tool calling, agentes ni multilingues: son exclusivamente modelos de vision.

## Casos de uso

- Superresolucion de fotos en aplicaciones moviles o de escritorio: Real-ESRGAN x4 convierte una imagen 128x128 en 512x512 en 0,09 s en un Ryzen 7 5800X con 8 hilos, lo que permite mejorar miniaturas o capturas en local sin subir datos a la nube.
- Segmentacion interactiva en herramientas de edicion: MobileSAM acepta puntos positivos y negativos sobre una imagen redimensionada a lado largo 1024 y devuelve mascaras e IoU predicho, adecuado para seleccion de objetos por clic.
- Eliminacion de fondos y recorte automatico: U-2-Net small y BiRefNet_lite generan mascaras de segmentacion para pipelines de retoque fotografico o catalogos de producto.
- Relleno de regiones borradas en fotografia: MI-GAN 512 Places2 y LaMa big-lama permiten inpainting local para quitar objetos no deseados o restaurar zonas danadas.
- Procesado por lotes en servidores sin GPU: al usar ONNX Runtime CPU con XNNPACK, los modelos se integran en servicios backend ligeros que no pueden depender de CUDA.
- Verificacion y auditoria de modelos: el repositorio incluye hashes SHA-256, tamanos y diferencias numericas frente a PyTorch, util para equipos que necesitan trazabilidad en despliegues de vision.
- Prototipado rapido en navegador o edge: la exportacion ONNX estandar permite ejecutar los modelos con ONNX Runtime Web o en dispositivos embebidos compatibles con XNNPACK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente verificaciones numericas frente a los modelos PyTorch originales y tiempos de inferencia de referencia:

| Modelo | Verificacion (dif. max. abs.) | Tiempo de referencia |
|---|---|---|
| Real-ESRGAN x4v3 | 0,00401 (128x128); 0,00299 (136x200) | 0,09 s (128->512); ~2,3 s (512->2048) |
| MobileSAM encoder | 0,00099 en embeddings | 0,46 s |
| MobileSAM decoder | 0,000044 (decoder solo); 0,0250 (extremo a extremo) | 0,022 s |
| MI-GAN 512 | No disponible en el extracto | No disponible |
| U-2-Net small, BiRefNet_lite, LaMa | No disponible en el extracto | No disponible |

Las mediciones se tomaron en un Ryzen 7 5800X de escritorio con 8 hilos, tras un calentamiento, y son solo de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,3 GB en disco y los modelos individuales van desde ~2,4 MB (Real-ESRGAN) hasta ~16,5 MB (MobileSAM encoder y decoder).
- GPU recomendadas: no se especifican; el repositorio esta orientado a CPU con ONNX Runtime y XNNPACK.
- Cabe en GPU consumer: si, cualquier GPU con ONNX Runtime compatible, aunque el foco es ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (CPU / XNNPACK, probado con 1.32.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: Real-ESRGAN 128->512 en 0,09 s y 512->2048 en ~2,3 s (peak RSS 325 MB); MobileSAM encoder 0,46 s (peak RSS 414 MB); decoder 0,022 s. El resto no disponible en el extracto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ordo models (ONNX) | Paquete de 6 modelos de vision convertidos | No disponible | No aplica | Per-model (BSD-3, Apache-2.0, MIT) | Hugging Face, ONNX |
| Real-ESRGAN original | Superresolucion | No disponible | No aplica | BSD-3-Clause | GitHub, PyTorch |
| MobileSAM original | Segmentacion interactiva | No disponible | No aplica | Apache-2.0 | GitHub, PyTorch |
| LaMa original | Inpainting | No disponible | No aplica | Apache-2.0 | GitHub, PyTorch |

La ventaja de Ordo frente a los originales es la distribucion en ONNX con preprocesado integrado y verificacion numerica; la desventaja es que no aporta mejoras de calidad ni modelos nuevos.

## Limitaciones y advertencias

- Las licencias son distintas por modelo (BSD-3-Clause, Apache-2.0, MIT); hay que revisar cada carpeta antes de uso comercial.
- El repositorio solo redistribuye pesos convertidos; el credito y las obligaciones de atribucion corresponden a los autores originales.
- La conversion a fp16 puede introducir diferencias de hasta 0,02 en la escala 0..1 en modelos que no pasaron el umbral y se dejaron en fp32.
- El wrapper de MI-GAN no incluye el recorte, redimensionado ni el pegado con desenfoque del pipeline original, por lo que la calidad puede diferir en imagenes de entrada grandes.
- El decodificador de MobileSAM requiere coordenadas en el marco redimensionado a 1024 y relleno con el color medio de SAM; un preprocesado incorrecto degrada las mascaras.
- No hay datos de benchmarks estandar ni de sesgos; la verificacion se limita a una imagen de prueba.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- No se especifican idiomas ni requisitos de hardware mas alla de ONNX Runtime 1.32.0 en CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beko2210/ordo-models
- Real-ESRGAN (upstream): https://github.com/xinntao/Real-ESRGAN
- Pesos Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
- MobileSAM (upstream): https://github.com/ChaoningZhang/MobileSAM
- Pesos MobileSAM: https://github.com/ChaoningZhang/MobileSAM/raw/f706ad9c4eb7f219c00d9050e46328518ffb65d2/weights/mobile_sam.pt
- MI-GAN (upstream): https://github.com/Picsart-AI-Research/MI-GAN
- Pesos MI-GAN (Google Drive): https://drive.google.com/drive/folders/1xNtvN2lto0p5yFKOEEg9RioMjGrYM74w
