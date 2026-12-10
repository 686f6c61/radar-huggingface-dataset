# ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0

## Resumen

SDXL 1.0-base es un modelo de difusion latente texto-a-imagen desarrollado por Stability AI, publicado originalmente en julio de 2023 y reempaquetado en este repositorio por ExclusiveMoviesOfficial. Se trata de una copia byte a byte de los pesos originales (verificada por sha256 sobre 55 archivos), sin entrenamiento, ajuste fino ni evaluacion adicional por parte del republicador. El modelo genera imagenes de hasta 1024x1024 pixeles a partir de descripciones textuales y constituye la base de la familia SDXL, que introdujo una mejora sustancial de calidad frente a Stable Diffusion 1.5 y 2.1.

Tecnicamente es un UNet de difusion con dos codificadores de texto fijos (OpenCLIP-ViT/G y CLIP-ViT/L), con 2.567 millones de parametros en el conjunto del pipeline. Su diseno de "ensemble of experts" permite combinarlo con un modelo refinador opcional para las ultimas etapas de eliminacion de ruido. Emplea atencion cruzada sobre las representaciones de ambos codificadores de texto, lo que le permite manejar prompts mas ricos y detallados que sus predecesores.

La relevancia de esta ficha radica en que SDXL sigue siendo, a dia de hoy, uno de los modelos base mas utilizados como punto de partida para ajustes finos y pipelines de generacion de imagenes en produccion, gracias a su licencia permisiva para uso comercial (OpenRAIL++-M) y a su amplio ecosistema de herramientas en la libreria diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-based text-to-image (UNet + VAE + doble text encoder: OpenCLIP-ViT/G y CLIP-ViT/L) |
| Parametros totales | 2.567.463.684 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el limite practico lo marca el tokenizador CLIP, 77 tokens por encoder) |
| Tipos de cuantizacion | fp16 (variante oficial), fp32; cuantizaciones de la comunidad (fp8, int8) no incluidas en este repo |
| Idiomas soportados | principalmente ingles en los prompts; el resto no disponible oficialmente |
| Licencia | openrail++ (CreativeML Open RAIL++-M) |
| Formato de pesos | safetensors, diffusers, onnx |

## Arquitectura y entrenamiento

SDXL es un modelo de difusion latente que opera en el espacio comprimido de un autoencoder variacional (VAE). El componente principal es un UNet que recibe los latents ruidosos, el paso de tiempo y las representaciones de texto de dos codificadores CLIP independientes (OpenCLIP-ViT/G, de mayor capacidad, y CLIP-ViT/L). Esta doble condicion textual, junto con un mayor tamano del UNet respecto a versiones anteriores, es una de las claves de la mejora de calidad. El pipeline admite un segundo modelo refinador (no incluido en este repositorio) que aplica SDEdit sobre los ultimos pasos de denoising para mejorar el detalle.

Segun la model card original, el modelo fue entrenado por Stability AI con un esquema de ensemble of experts y evaluado mediante preferencia humana frente a SDXL 0.9, SD 1.5 y SD 2.1. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma estandar a modelos de difusion). Este repositorio concreto no aporta informacion de entrenamiento propia: es una republicacion integra de los pesos de `stabilityai/stable-diffusion-xl-base-1.0` en la revision `462165984030d82259a11f4367a4eed129e94a7b`.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta resolucion (hasta 1024x1024) a partir de prompts descriptivos.
- Modificacion de imagenes existentes mediante img2img (SDEdit) e inpainting/outpainting con los pipelines adecuados de diffusers.
- Composicion de escenas complejas con multiples sujetos y atributos gracias al doble text encoder.
- Generacion de estilos artisticos diversos (fotografia, ilustracion, render 3D, etc.) segun el prompt.
- Integracion con el modelo refinador SDXL para mejorar el detalle en las ultimas etapas de denoising.
- Soporte de control adicional mediante adaptadores externos de la comunidad (ControlNet, LoRA, IP-Adapter), aunque no forman parte de este repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidad multilingue limitada: los prompts funcionan mejor en ingles; el resto de idiomas no esta oficialmente soportado.

## Casos de uso

- Generacion de ilustraciones para articulos y blogs: se puede invocar el pipeline con prompts descriptivos para producir imagenes de cabecera a 1024x1024 en una sola pasada, integrandolo en un CMS o script de publicacion.
- Creacion de assets para videojuegos y prototipado conceptual: artistas tecnicos pueden generar variaciones de personajes, entornos o iconos de interfaz de forma iterativa, usando img2img para refinar bocetos existentes.
- Marketing y publicidad: generacion de banners y creatividades a partir de briefs textuales, con la posibilidad de fijar semillas para reproducibilidad y de aplicar el refinador para mejorar el detalle final.
- Edicion fotografica asistida (inpainting): eliminar o sustituir objetos en una fotografia proporcionando una mascara y un prompt, usando los pipelines de inpainting de diffusers sobre este checkpoint base.
- Base para ajuste fino (fine-tuning) y LoRA: al ser un checkpoint base con licencia permisiva, sirve como punto de partida para entrenar estilos o conceptos especificos con tecnicas como DreamBooth o LoRA, que luego se cargan sobre este modelo.
- Generacion de datasets sinteticos: crear conjuntos de imagenes etiquetadas para entrenar clasificadores o detectores, controlando la distribucion mediante prompts y semillas.
- Prototipado rapido en notebooks: con `enable_model_cpu_offload` se puede ejecutar en GPUs de consumo, lo que facilita experimentacion en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

La model card original incluye una comparacion de preferencia humana (grafico `comparison.png`) que situa a SDXL por encima de SDXL 0.9, SD 1.5 y SD 2.1, y al pipeline base+refiner como el de mejor rendimiento global. No se proporcionan cifras numericas de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no se presentan valores concretos.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8-10 GB para el pipeline base a 1024x1024; con `enable_model_cpu_offload` se reduce el pico de VRAM a costa de velocidad.
- GPU recomendadas: A100 (40/80 GB) o H100 para produccion de alto throughput; RTX 4090 (24 GB) para uso profesional en una sola GPU; RTX 3090/4080 (16-24 GB) para uso avanzado.
- Cabe en GPUs de consumo: si, en RTX 3060 (12 GB) o superiores con fp16 y atencion eficiente; en GPUs de 8 GB es necesario cpu offloading o resoluciones menores.
- Opciones de despliegue: diffusers (recomendado, >= 0.19.0), con soporte de `torch.compile` para acelerar un 20-30 % en torch >= 2.0; tambien existen integraciones en ComfyUI, Automatic1111 y APIs de inferencia compatibles con el formato ONNX incluido.
- Latencia y throughput estimados: no disponibles de forma oficial; dependen de la GPU, el numero de pasos (tipicamente 20-50) y el uso del refinador. El uso del refinador anade una segunda pasada y aumenta el coste.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL 1.0-base (este repo) | 2.567 M | 1024x1024 | 77 tokens por encoder | openrail++ | Hugging Face, diffusers |
| Stable Diffusion 1.5 | ~860 M (UNet) | 512x512 | 77 tokens | CreativeML OpenRAIL-M | Hugging Face, amplio ecosistema |
| Stable Diffusion 2.1 | ~865 M (UNet) | 768x768 | 77 tokens | CreativeML OpenRAIL++-M | Hugging Face |
| SDXL 0.9 | no disponible | 1024x1024 | 77 tokens por encoder | openrail++ (research) | Hugging Face (acceso restringido) |

Segun la model card, SDXL 1.0-base supera en preferencia humana a SDXL 0.9, SD 1.5 y SD 2.1. No se dispone de cifras objetivas adicionales para completar la comparacion.

## Limitaciones y advertencias

- Sesgos conocidos: como todo modelo entrenado con datos web a gran escala, puede reproducir estereotipos de genero, raza, profesion o cultura presentes en el dataset; la model card original no detalla mitigaciones especificas.
- Riesgo de alucinacion visual: puede generar anatomia incorrecta (manos, dedos), texto ilegible en la imagen y composiciones fisicamente imposibles, especialmente con prompts ambiguos.
- Limitaciones de contexto e idioma: los prompts estan limitados a 77 tokens por encoder CLIP; prompts mas largos se truncan. El rendimiento optimo se da en ingles.
- Restricciones de licencia: la licencia OpenRAIL++-M permite uso comercial pero incluye restricciones de uso (no generar contenido ilegal, danino o que viole derechos); es responsabilidad del usuario cumplir las clausulas de uso aceptable.
- Caveat de procedencia: este repositorio es una republicacion no oficial; para produccion se recomienda usar el repositorio original de Stability AI, que recibe actualizaciones y mantenimiento.
- Uso en produccion: no incluye el modelo refinador; para maxima calidad hay que descargarlo por separado. La generacion de contenido sintetico puede requerir marcado de agua invisible (el pipeline oficial lo incorpora via `invisible_watermark`).
- No apto para tareas de lenguaje: no genera texto coherente ni soporta razonamiento, codigo o tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0
- Modelo original: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo refinador: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Paper SDXL: https://arxiv.org/abs/2307.01952
- Paper ensemble of experts: https://arxiv.org/abs/2211.01324
- Paper SDEdit: https://arxiv.org/abs/2108.01073
- Paper Latent Diffusion: https://arxiv.org/abs/2112.10752
- Repositorio de codigo: https://github.com/Stability-AI/generative-models
- Demo oficial: https://clipdrop.co/stable-diffusion
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
