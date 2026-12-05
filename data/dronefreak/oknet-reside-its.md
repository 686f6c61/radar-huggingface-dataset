# dronefreak/oknet-reside-its

## Resumen

OKNet (omni-kernel network) es una red convolucional para restauracion de imagenes, en concreto para eliminacion de niebla (dehazing) en una sola imagen. Este repositorio es un espejo no oficial de los pesos oficiales del proyecto [c-yn/OKNet](https://github.com/c-yn/OKNet), publicado por el usuario dronefreak. Los pesos son identicos a los originales; el repositorio anade una copia en `model.safetensors`, un `config.json` con procedencia y evaluacion independiente, y ejemplos renderizados.

El modelo fue propuesto por Yuning Cui y colaboradores en el articulo "Omni-Kernel Network for Image Restoration" (AAAI 2024) y esta entrenado sobre el subconjunto ITS de RESIDE-Standard (13.990 pares de imagenes con y sin niebla, generados a partir de 1.399 escenas interiores). Con solo 4,72 millones de parametros, el checkpoint alcanza 40,79 dB de PSNR y 0,996 de SSIM en el conjunto de test SOTS indoor segun la medicion del espejo.

Es relevante porque demuestra que un modelo convolucional muy pequeno puede competir en dehazing de interiores con arquitecturas mucho mayores, gracias a un diseno de kernel omni-direccional que combina convoluciones de gran tamano, atencion en el dominio de la frecuencia y ramas locales. Su licencia MIT facilita la integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OKNet (CNN U-Net de tres escalas, multi-entrada multi-salida, con modulo omni-kernel en el cuello de botella) |
| Parametros totales | 4.722.857 (4,72 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; al ser un modelo de 4,72 M cabe en FP32 sin problema) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`its.pkl`) |
| Tarea | Image-to-image: eliminacion de niebla (single image dehazing) |
| Dataset de entrenamiento | RESIDE-Standard, subconjunto ITS (13.990 pares, 1.399 escenas interiores) |
| Entrada / salida | Imagen RGB, salida RGB a resolucion completa (mas salidas auxiliares a 1/4 y 1/2) |
| Restriccion de entrada | Lados deben ser multiplos de 4 (padding reflectivo en borde derecho e inferior) |

## Arquitectura y entrenamiento

OKNet es una U-Net convolucional de tres escalas con un estilo multi-entrada y multi-salida: devuelve tres tensores, a 1/4, 1/2 y resolucion completa, y solo el ultimo se considera el resultado final. En el cuello de botella (la resolucion mas baja) se situa el modulo omni-kernel, que combina tres ramas: una rama de kernel grande con convoluciones depthwise de 63x63, 1x63 y 63x1; una rama global que repondera caracteristicas en el dominio de la frecuencia mediante atencion de canal basada en FFT y una compuerta frecuencial; y una rama local con convolucion 1x1. Concentrar los kernels grandes en el cuello de botella permite un campo receptivo amplio con muy pocos parametros.

El entrenamiento se realizo sobre el subconjunto ITS de RESIDE-Standard, compuesto por 13.990 pares de imagenes con y sin niebla sintetizada a partir de 1.399 escenas interiores. La model card no detalla el numero de tokens ni la composicion exacta del dataset mas alla de esa cifra, ni menciona tecnicas de RLHF o DPO (no aplicables a un modelo de restauracion de imagen). La evaluacion del espejo reproduce el `eval.py` oficial: padding reflectivo hasta multiplo de 4, recorte de la salida a resolucion original, PSNR calculado como `10 * log10(1 / MSE)` sobre la salida recortada a [0,1] y SSIM con `pytorch-msssim` sobre imagenes promediadas por `round(min(H, W) / 256)`.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing) en escenas interiores, entrenado especificamente sobre RESIDE-ITS.
- Restauracion de imagen a resolucion completa: la salida final conserva la resolucion de la entrada tras el recorte del padding.
- Generacion de salidas intermedias a 1/4 y 1/2 de resolucion, utiles para analisis o pipelines multiescala.
- Inferencia determinista y ligera: 4,72 M de parametros, apta para CPU y GPU de gama baja.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente visual).
- No soporta procesamiento de lenguaje ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la restauracion de imagen.

## Casos de uso

- Preprocesado en pipelines de vision por computador: aplicar OKNet antes de un detector o segmentador en escenas con niebla interior (por ejemplo, vigilancia en aparcamientos o pasillos) para mejorar la relacion senal-ruido de las caracteristicas.
- Restauracion de fotografias de interior con niebla o velo atmosferico: el modelo elimina la capa de dispersion y recupera contraste y color, adecuado para post-procesado de imagenes de camaras de vigilancia o drones en interiores.
- Limpieza de datasets de vision: aplicar dehazing a un lote de imagenes antes de etiquetarlas o entrenar otro modelo, reduciendo el dominio de entrada y mejorando la consistencia.
- Prototipado rapido en entornos con recursos limitados: sus 4,72 M de parametros permiten ejecutarlo en CPU o en GPUs consumer (por ejemplo, una GTX 1650) para pruebas de concepto sin infraestructura dedicada.
- Investigacion en restauracion de imagen: sirve como baseline convolucional pequeno para comparar con arquitecturas transformer o hibridas en tareas de dehazing.
- Integracion en aplicaciones moviles o embebidas: al ser un modelo MIT de pocos parametros, puede exportarse y desplegarse en dispositivos con poca memoria para mejorar imagenes capturadas en interiores con niebla.
- Evaluacion comparativa de tecnicas de dehazing: el espejo incluye una tabla de otros modelos de Yuning Cui con metricas medidas de forma homogenea, util para seleccionar el checkpoint adecuado segun la tarea.

## Benchmarks y rendimiento

Resultados medidos por el espejo sobre SOTS indoor (500 pares) con el codigo de evaluacion oficial:

| Modelo | Entrenado en | Test | Parametros | PSNR (dB) | SSIM |
|---|---|---|---|---|---|
| OKNet (este repo) | RESIDE-ITS | SOTS indoor | 4,72 M | 40,79 | 0,996 |
| ConvIR-S | RESIDE-ITS | SOTS indoor | 5,53 M | 41,53 | 0,996 |

El README oficial no lista resultados por dataset; las cifras del articulo AAAI no se transcriben en la model card. Los datos de la tabla anterior son la medicion independiente del espejo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para imagenes de resolucion moderada (el modelo pesa unos 19 MB en FP32); el consumo depende sobre todo de la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3060, GTX 1650 y similares.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para imagenes pequenas.
- Opciones de despliegue: PyTorch nativo (el codigo oficial vive en el repositorio GitHub `c-yn/OKNet`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tamano). Es posible exportar a ONNX o TorchScript para despliegue en produccion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU y de decenas a cientos de milisegundos en CPU para imagenes de resolucion tipica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR en SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OKNet (este repo) | 4,72 M | imagen RGB, lados multiplos de 4 | 40,79 dB / 0,996 SSIM | MIT | Hugging Face (espejo) y GitHub oficial |
| ConvIR-S (RESIDE-ITS) | 5,53 M | imagen RGB | 41,53 dB / 0,996 SSIM | no disponible en la informacion | Hugging Face (espejo) y GitHub oficial |
| Otros modelos de dehazing de RESIDE | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con ConvIR-S, otro modelo del mismo autor con espejo en Hugging Face. No se dispone de datos de benchmarks de alternativas como FFA-Net, AECR-Net o DehazeFormer en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos de interiores (RESIDE-ITS); la propia model card advierte de que los modelos entrenados con datos sinteticos pueden no transferir bien a fotografias reales.
- El rendimiento en escenas exteriores o con niebla densa no esta documentado y probablemente sea inferior al de SOTS indoor.
- Riesgo de artefactos o alucinacion de texturas en regiones muy degradadas; al ser una red convolucional, puede suavizar detalles finos.
- La entrada debe tener lados multiplos de 4; es necesario aplicar padding reflectivo y recortar la salida, como muestra el ejemplo de uso.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Licencia MIT: permite uso comercial, pero el espejo no es oficial y no ofrece garantias; para produccion conviene verificar los pesos contra el repositorio original.
- No se documentan cuantizaciones oficiales ni resultados de latencia; el rendimiento en hardware concreto debe medirse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/oknet-reside-its
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Codigo oficial: https://github.com/c-yn/OKNet
- Paper (AAAI 2024): https://ojs.aaai.org/index.php/AAAI/article/view/27907
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S NH-Haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S I-Haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Espejo ConvIR-S O-Haze: https://huggingface.co/dronefreak/convir-s-o-haze
- pytorch-msssim: https://github.com/VainF/pytorch-msssim
