# dronefreak/oknet-o-haze

## Resumen

OKNet entrenado sobre O-Haze es un modelo convolucional de eliminación de niebla en imágenes individuales (single image dehazing), desarrollado originalmente por Yuning Cui y publicado en el paper "Omni-Kernel Network for Image Restoration" (AAAI 2024). El repositorio analizado es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos oficiales sin modificarlos, anadiendo una copia en safetensors, un config.json y una evaluacion independiente. El modelo resuelve la tarea de image-to-image: recibe una imagen con niebla y devuelve una version restaurada.

La arquitectura es una U-Net convolucional de tres escalas con salidas multiples (1/4, 1/2 y resolucion completa), cuyo cuello de botella incorpora el modulo omni-kernel con tres ramas: convoluciones depthwise grandes (63x63, 1x63, 63x1), una rama global con atencion de canal basada en FFT y compuerta frecuencial, y una rama local 1x1. Con solo 4,72 millones de parametros consigue un campo receptivo amplio gracias a mantener los kernels grandes en la resolucion mas baja.

Es relevante para desarrolladores e investigadores que necesiten un modelo ligero y rapido de restauracion de imagenes para pipelines de vision por computador, especialmente en escenarios de desnieblado de imagenes aereas o de trafico. No es un modelo de lenguaje ni multimodal general: es un CNN especializado en una unica tarea de restauracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OKNet (omni-kernel network), U-Net convolucional de tres escalas con salidas multiples |
| Parametros totales | 4.722.857 (4,72 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y checkpoint original ohaze.pkl |

## Arquitectura y entrenamiento

OKNet es una red convolucional tipo U-Net de tres escalas que sigue el estilo multi-input multi-output: produce tres salidas a resoluciones 1/4, 1/2 y completa, siendo la ultima el resultado final. El cuello de botella, en la resolucion mas baja, aloja el modulo omni-kernel con tres ramas paralelas: una rama de convoluciones depthwise grandes (63x63, 1x63 y 63x1), una rama global que repondera caracteristicas en el dominio de la frecuencia mediante atencion de canal basada en FFT y una etapa de compuerta frecuencial, y una rama local 1x1. Esta combinacion permite un campo receptivo amplio con un coste parametrico bajo.

El checkpoint fue entrenado sobre O-Haze (NTIRE 2018), un conjunto de 45 pares reales de imagenes con y sin niebla capturadas con una maquina de niebla, dejando las imagenes 41-45 como conjunto de test. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni si se aplico RLHF/DPO (no aplica a un modelo de restauracion de imagen). La innovacion tecnica destacable es el uso de kernels grandes en el cuello de botella combinado con atencion frecuencial, lo que aporta un campo receptivo global con solo 4,72 M de parametros.

## Capacidades

- Restauracion de imagenes con niebla (dehazing) en una unica pasada image-to-image.
- Salida a resolucion completa, con salidas intermedias a 1/4 y 1/2 que pueden aprovecharse en pipelines de superresolucion o analisis.
- Procesamiento de imagenes RGB de cualquier tamano, con padding reflectante a multiplos de 4.
- Inferencia en CPU y GPU con PyTorch; no requiere dependencias exotimas.
- No soporta tool calling, function calling ni agentes.
- No soporta razonamiento multi-paso ni texto.
- No tiene capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Desnieblado de imagenes de trafico: el modelo puede limpiar fotogramas de camaras de vigilancia o drones afectados por niebla, mejorando la visibilidad para sistemas de deteccion de matricula o peatones. Su tamano reducido permite ejecutarlo en tiempo real sobre GPU de gama media.
- Preprocesado en pipelines de vision aerea: antes de alimentar un detector de objetos o un modelo de segmentacion, se aplica OKNet para eliminar la niebla y reducir falsos negativos en escenas con baja visibilidad.
- Restauracion de fotografia de paisaje: util para aplicaciones de edicion fotografica que necesiten recuperar contraste y color en imagenes tomadas con niebla densa.
- Mejora de datasets de entrenamiento: se puede usar para generar pares sinteticos limpios a partir de imagenes con niebla y aumentar el volumen de datos de entrenamiento de otros modelos de vision.
- Monitorizacion medioambiental: desnieblado de imagenes de satelite o de camaras de vigilancia de incendios para mejorar la deteccion temprana de humo o de cambios en el terreno.
- Integracion en pipelines de CI/CD de vision: al ser un modelo pequeno (4,72 M de parametros) y con licencia MIT, se puede incluir en tests automatizados de calidad de imagen o en servicios de postprocesado de bajo coste.
- Prototipado rapido en investigacion: sirve como baseline ligero para comparar tecnicas de dehazing en articulos o experimentos, con la ventaja de que los pesos estan disponibles en safetensors y el codigo oficial es reproducible.

## Benchmarks y rendimiento

Resultados medidos por el autor del espejo sobre las imagenes 41-45 de O-Haze (5 pares, resolucion completa):

| Metrica | Valor |
|---|---|
| PSNR (dB) | 25,64 |
| SSIM | 0,939 |

El README oficial no lista resultados por dataset; los datos del paper AAAI 2024 no se han transcrito en esta ficha. No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una imagen de 512x512, dado el reducido numero de parametros (4,72 M). En FP16 se reduce aun mas.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas. El modelo cabe en GPU de portatil.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual (GTX 1650, RTX 3050, etc.) e incluso en CPU para imagenes de tamano moderado.
- Opciones de despliegue: PyTorch nativo (recomendado, ya que el codigo oficial vive en el repositorio de GitHub), exportacion a ONNX o TorchScript para produccion, y despliegue en servidores con FastAPI o Triton. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | PSNR/SSIM en su test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OKNet (este) | 4,72 M | no aplica | dehazing O-Haze | 25,64 / 0,939 | MIT | Hugging Face (espejo) |
| ConvIR-S (O-Haze) | 5,53 M | no aplica | dehazing O-Haze | no disponible en esta ficha | MIT (repo oficial) | Hugging Face (espejo) |
| ConvIR-S (RESIDE-ITS) | 5,53 M | no aplica | dehazing SOTS indoor | 41,53 / 0,996 | MIT | Hugging Face (espejo) |
| ConvIR-S (Dense-Haze) | 5,53 M | no aplica | dehazing Dense-Haze | 17,45 / 0,648 | MIT | Hugging Face (espejo) |

La comparacion directa con OKNet en O-Haze no esta disponible en la informacion proporcionada; los datos de ConvIR-S corresponden a otros conjuntos de test y no son directamente comparables. No se dispone de datos de otros modelos de dehazing en la informacion.

## Limitaciones y advertencias

- El entrenamiento se realizo sobre O-Haze, con solo 45 pares de imagenes capturadas con una maquina de niebla concreta; se espera una generalizacion limitada a otros tipos de niebla (niebla natural, niebla densa, bruma urbana).
- Riesgo de alucinacion visual: el modelo puede inventar texturas o colores en zonas donde la niebla oculta informacion, especialmente en areas de bajo contraste.
- No es un modelo de lenguaje ni multimodal: no procesa texto, audio ni instrucciones; cualquier uso fuera de restauracion de imagen no es valido.
- La licencia MIT permite uso comercial, pero el autor del espejo no ofrece garantias sobre los pesos originales; se recomienda verificar la procedencia en el repositorio oficial c-yn/OKNet.
- El espejo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad sobre esta copia concreta.
- El modelo requiere padding reflectante a multiplos de 4 y seleccionar la salida de resolucion completa (indice 2); un uso incorrecto de las salidas intermedias produce resultados erroneos.
- No se documentan sesgos conocidos ni limitaciones de idioma porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/oknet-o-haze
- Repositorio oficial de codigo: https://github.com/c-yn/OKNet
- Paper (AAAI 2024): https://ojs.aaai.org/index.php/AAAI/article/view/27907
- Dataset O-Haze (espejo en Hugging Face): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Repositorio de pytorch-msssim (usado en la evaluacion): https://github.com/VainF/pytorch-msssim
- Espejos relacionados del mismo autor: https://huggingface.co/dronefreak/convir-s-o-haze, https://huggingface.co/dronefreak/convir-s-reside-its, https://huggingface.co/dronefreak/convir-s-csd, https://huggingface.co/dronefreak/convir-s-dense-haze, https://huggingface.co/dronefreak/convir-s-nh-haze, https://huggingface.co/dronefreak/convir-s-i-haze
