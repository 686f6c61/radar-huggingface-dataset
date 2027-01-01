# FrugalSDCPP/Qwen-Image-Edit-2511-INT8-INT4

## Resumen

Qwen-Image-Edit-2511-INT8-INT4 es una recualificación cuantizada del modelo de edición de imágenes Qwen-Image-Edit-2511, creada por el usuario FrugalSDCPP para su ejecución en equipos domésticos mediante la herramienta stable-diffusion.cpp (FrugalSDCPP). El modelo base, desarrollado por Qwen, resuelve tareas de edición de imágenes a partir de instrucciones en lenguaje natural y también permite combinar hasta tres imágenes de entrada en una única salida coherente. La versión cuantizada mantiene el pipeline image-to-image y está destinada a PCs con GPU de gama media.

El interés de esta ficha radica en que reduce el peso del modelo original en bf16 (40,86 GB) hasta 20,50 GB (int8) o 14,84 GB (int4), lo que permite inferencia en GPU de consumo como una RTX 5060 de 8 GB con 64 GB de RAM, a costa de una fidelidad menor en los detalles finos con int4. La cuantización se ha realizado directamente desde los pesos bf16 originales, no desde copias ya comprimidas, e incluye capas de modulación y atención en int8 dentro del fichero int4 para preservar rostros y tejidos. Esta versión no cuenta con respaldo oficial de los autores del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion de edicion de imagenes, pipeline image-to-image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 y int4 (formato `comfy_quant` / convrot de ComfyUI) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qwen_image_edit_2511_fsdcpp_int8.safetensors`, 20,50 GB; `qwen_image_edit_2511_fsdcpp_int4.safetensors`, 14,84 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El pipeline declarado es image-to-image y el modelo acepta instrucciones de edición en lenguaje natural, además de combinar hasta tres imágenes de entrada. La cuantización se ha generado a partir de los pesos bf16 originales del modelo Qwen-Image-Edit-2511 (40,86 GB, reempaquetados por Comfy-Org) mediante FrugalSDCPP, aplicando cuantización int8 o int4 con la disposición `comfy_quant` (convrot) de ComfyUI.

En el fichero int4 se mantienen en int8 las capas de modulación y las capas de atención de imagen, lo que según el autor preserve la calidad de rostros y prendas de vestir. El fichero int4 publicado fue reemplazado el 30 de diciembre de 2026 porque la versión inicial podía dejar un mosaico ligero sin el LoRA Lightning; la versión actual corrige ese comportamiento. Los checksums de los ficheros están disponibles en el archivo `SHA256SUMS` del repositorio. No se indica en la información disponible si el modelo base utilice RLHF/DPO ni el número de tokens o la composición del conjunto de entrenamiento.

## Capacidades

- Edición de imágenes por instrucciones en lenguaje natural, generando una única imagen coherente a partir de una o varias imágenes de entrada.
- Combinación de hasta tres imágenes en una sola salida (por ejemplo, aplicar la ropa o accesorios de una imagen a persona de otra).
- Edición contextual: el modelo identifica elementos concretos entre las imágenes de entrada y los transfiere a la escena de destino.
- Compatible con el LoRA Qwen-Image-Edit-2511-Lightning para reducir el número de pasos de inferencia de 40 a 4.
- Inferencia en CPU/GPU híbrida mediante stable-diffusion.cpp (FrugalSDCPP) con soporte CUDA.
- No se documentan capacidades de visión en texto, tool calling, agentes ni otras tareas fuera del pipeline image-to-image en la información disponible.

## Casos de uso

- Edición fotográfica doméstica en PC de gama media: con el fichero int4 (14,84 GB) y una GPU de 8 GB más 64 GB de RAM se pueden aplicar cambios de vestuario o accesorios a retratos con instrucciones en lenguaje natural en aproximadamente 9,9 s por paso.
- Composición de productos comerciales: combinar hasta tres imágenes de entrada permite integrar un modelo, un accesorio y un fondo en una única imagen para catálogos de e-commerce, reduciendo trabajo manual de retoque.
- Variantes rápidas de un mismo producto: gracias al LoRA Lightning y 4 pasos de inferencia se pueden generar múltiples variantes de color o accesorios en segundos por imagen, útil para pruebas A/B de creatividades publicitarias.
- Flujos reproducibles con stable-diffusion.cpp: al encajar en FrugalSDCPP, el modelo puede integrarse en scripts de generación por lotes en Windows o Linux para producir conjuntos de imágenes consistentemente y con pesos verificados por checksum.
- Edición de imágenes para contextos con recursos limitados: el formato int8 (20,50 GB) sirve como alternativa de mayor fidelidad cuando se dispone de una GPU de 16 GB o más y suficiente RAM, sin depender de hardware de servidor.
- Prototipado de asistentes de edición visual: la combinación de varios ficheros (modelo, text encoder, VAE y LoRA opcional) permite montar demos locales de edición de imágenes sin conexión, útil para investigación interna y pruebas de concepto.
- Transferencia de ropa en fotografías de moda: el modelo aplica prendas de una imagen de referencia sobre una persona de otra, adecuado para previsualizar cambios de vestuario en editoriales de moda de forma local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento recogido es de velocidad: en una GeForce RTX 5060 de 8 GB con Core i3-12100F y 64 GB de RAM, el int8 procesa una composición de dos imágenes a 1024x1024 con 4 pasos y LoRA en unos 9,5 s por paso; el int4 tarda 9,9 s por paso y 81 s incluyendo la carga del modelo.

## Requisitos de hardware

- VRAM estimada: no se publica un requisito explícito de VRAM; los pesos ocupan 20,50 GB (int8) y 14,84 GB (int4), con el text encoder `qwen_2.5_vl_7b_fp8_scaled.safetensors` (9,38 GB), el VAE `qwen_image_vae.safetensors` y, opcionalmente, el LoRA Lightning (4 pasos).
- GPU recomendadas: según el autor, int8 está pensado para tarjetas gráficas de 16 GB o más; el fichero int4 se ha probado en una GeForce RTX 5060 de 8 GB con 64 GB de RAM y CUDA.
- Ejecución en GPU de consumo: sí; el int4 cabe en 8 GB de VRAM si se acompaña de 64 GB de RAM, y el int8 requiere 16 GB o más de VRAM y "mucha RAM" según el autor.
- Opciones de despliegue: FrugalSDCPP (stable-diffusion.cpp) versión 0.3.0 o superior en Windows o Linux; los ficheros emplean el layout `comfy_quant` (convrot) de ComfyUI y solo se han verificado en FrugalSDCPP. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 9,5 s por paso con int8 y 9,9 s por paso con int4 en las condiciones indicadas anteriormente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit-2511 (bf16, original) | no disponible (40,86 GB en bf16 reempaquetado por Comfy-Org) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| FrugalSDCPP/Qwen-Image-Edit-2511-INT8-INT4 (este) | no disponible (20,50 GB int8 / 14,84 GB int4) | no disponible | 9,5 s/paso int8 y 9,9 s/paso int4 en RTX 5060 8 GB | Apache 2.0 | Hugging Face |
| Alternativas cuantizadas de Qwen-Image-Edit-2511 en ComfyUI o stable-diffusion.cpp | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un lanzamiento oficial de los autores del modelo original y no está respaldado por ellos; el autor recomienda usar el fichero int4 actualizado del 30 de diciembre de 2026 y no cuantizaciones antiguas generadas con FrugalSDCPP 0.3.1-beta o anteriores.
- La cuantización int4 puede alterar detalles finos aunque conserve la escena; el int8 está más cerca del modelo original.
- El modelo se ha verificado únicamente en FrugalSDCPP, no en otras herramientas; el layout `comfy_quant` (convrot) limita la portabilidad directa.
- Se necesita además el text encoder `qwen_2.5_vl_7b_fp8_scaled.safetensors` (9,38 GB) y el VAE `qwen_image_vae.safetensors`, lo que incrementa el requisito total de almacenamiento y memoria.
- Los pesos se distribuyen "tal cual", sin garantías, y se aplican íntegramente las limitaciones de responsabilidad de la licencia Apache 2.0, también a favor de los autores originales.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio para conocer los cambios efectuados.
- No se documentan sesgos ni tasas de alucinación específicas en la información disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de los datos consultados, por lo que el modelo no cuenta aún con validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/FrugalSDCPP/Qwen-Image-Edit-2511-INT8-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Pesos bf16 originales (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI/tree/main/split_files/diffusion_models
- Text encoder `qwen_2.5_vl_7b_fp8_scaled.safetensors` (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/tree/main/split_files/text_encoders
- VAE: https://huggingface.co/FrugalSDCPP/VAE
- LoRA Lightning (4 pasos): https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- FrugalSDCPP (repositorio): https://github.com/Rogala/FrugalSDCPP
