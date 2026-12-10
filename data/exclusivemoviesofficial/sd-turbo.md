# ExclusiveMoviesOfficial/sd-turbo

## Resumen

SD-Turbo es un modelo generativo de texto a imagen desarrollado por Stability AI, destilado a partir de Stable Diffusion 2.1 mediante la técnica Adversarial Diffusion Distillation (ADD). Su principal innovación es que puede sintetizar imágenes fotorrealistas en una sola evaluación de red (un solo paso de muestreo), lo que reduce drásticamente el coste computacional frente a los modelos de difusión convencionales que requieren decenas de pasos. El repositorio analizado es una copia byte a byte de los pesos originales de `stabilityai/sd-turbo`, republicada por Exclusive Movies Ltd. sin ningún tipo de entrenamiento, ajuste o modificación adicional.

El modelo emplea una arquitectura de difusión latente heredada de Stable Diffusion 2.1, con un UNet de aproximadamente 866 millones de parámetros y un autoencoder VAE para la codificación y decodificación de imágenes en el espacio latente. Está pensado para generación a 512x512 píxeles, aunque admite resoluciones superiores. Su relevancia actual radica en su idoneidad para aplicaciones en tiempo real, prototipado rápido y entornos con recursos limitados, donde la latencia de generación es un factor crítico.

La licencia del modelo original no es de código abierto: Stability AI lo publica como artefacto de investigación bajo su Community License Agreement, que restringe el uso comercial y remite a los términos de Stability AI para obtener una licencia comercial. Este aspecto es fundamental para cualquier evaluación de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + text encoder CLIP) |
| Parametros totales | 865.910.724 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto a imagen, no procesa contexto textual extenso) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en fp16) |
| Idiomas soportados | No disponible (el texto de entrada se procesa mediante CLIP, principalmente ingles) |
| Licencia | Stability AI Community License Agreement (no es open source; uso comercial sujeto a terminos de Stability AI) |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

SD-Turbo es un modelo de difusion latente que reutiliza la arquitectura de Stable Diffusion 2.1: un UNet como red de denoising, un VAE para comprimir imagenes al espacio latente y un text encoder basado en CLIP para codificar las indicaciones textuales. La innovacion clave reside en el metodo de entrenamiento, Adversarial Diffusion Distillation (ADD), que combina destilacion por puntuacion (score distillation) usando el modelo profesor (Stable Diffusion 2.1) con una perdida adversarial. Esta combinacion permite que el modelo genere imagenes de alta fidelidad en regimenes de uno a cuatro pasos de muestreo, algo inviable para los modelos de difusion convencionales.

El entrenamiento se realizo sobre los datos originales de Stable Diffusion 2.1, aunque la model card no detalla el numero exacto de tokens de imagen ni la composicion del dataset. No se menciona el uso de RLHF ni DPO, ya que se trata de un modelo de difusion y no de un modelo de lenguaje. La innovacion tecnica destacable es la capacidad de muestreo en un solo paso, que elimina la necesidad de `guidance_scale` y `negative_prompt` (se desactivan con `guidance_scale=0.0`), simplificando el pipeline de inferencia y reduciendo la latencia de forma significativa.

## Capacidades

- Generacion de texto a imagen fotorrealista en un solo paso de muestreo, con calidad suficiente para aplicaciones en tiempo real.
- Generacion de imagen a imagen (image-to-image) mediante el pipeline de diffusers, donde el producto de `num_inference_steps` y `strength` debe ser mayor o igual a 1.
- Soporte de resoluciones de 512x512 píxeles de forma nativa, con posibilidad de generar tamanos superiores (aunque la calidad puede degradarse).
- No utiliza `guidance_scale` ni `negative_prompt`, lo que simplifica la API de inferencia.
- Capacidad multilingue limitada al comportamiento del text encoder CLIP, que esta principalmente entrenado en ingles.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), vision, audio ni otras capacidades multimodales mas alla de la generacion de imagenes.

## Casos de uso

- Generacion de imagenes en tiempo real para aplicaciones interactivas: el modelo puede producir una imagen en un solo paso, lo que permite integrarlo en interfaces de usuario donde el usuario ve el resultado casi instantaneamente, como herramientas de diseno o demos de generacion visual.
- Prototipado rapido de conceptos visuales: disenadores y artistas pueden generar multiples variaciones de una idea en segundos, facilitando la exploracion creativa sin necesidad de infraestructura de GPU de alta gama.
- Generacion de miniaturas y assets para videojuegos o aplicaciones moviles: la baja latencia y el reducido coste computacional permiten generar recursos visuales de forma masiva en pipelines automatizados.
- Filtrado y aumento de datos para investigacion en vision por computador: el modelo puede generar imagenes sinteticas para aumentar datasets de entrenamiento, aprovechando su velocidad de inferencia.
- Educacion y divulgacion sobre modelos generativos: su simplicidad de uso (un solo paso, sin guidance) lo hace adecuado para talleres y demostraciones practicas sobre difusion.
- Investigacion sobre seguridad y sesgos en modelos generativos: la model card sugiere explicitamente su uso para estudiar la generacion de contenido danino y los sesgos, gracias a su rapidez de muestreo que permite generar grandes volumenes de imagenes para analisis.
- Creacion de arte generativo y herramientas creativas: integrable en aplicaciones de diseno grafico o generacion de contenido para redes sociales, siempre que se respete la licencia de Stability AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye graficos de preferencia humana que indican que SD-Turbo evaluado en un solo paso es preferido por votantes humanos en calidad de imagen y seguimiento de indicaciones frente a LCM-Lora XL y LCM-Lora 1.5, pero no se proporcionan valores numericos concretos (FID, CLIP score, etc.) en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 para el UNet y el VAE, dependiendo de la resolucion y del pipeline utilizado.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100, H100. Tambien puede ejecutarse en GPUs consumer de gama media como RTX 3060 (12 GB) o RTX 4060 Ti (16 GB).
- Cabe en GPUs consumer: si, en la mayoria de GPUs con al menos 6 GB de VRAM en fp16. En cuantizacion a 8 bits o mediante optimizaciones de diffusers, podria caber en GPUs con 4 GB.
- Opciones de despliegue: diffusers (biblioteca oficial), con soporte para `AutoPipelineForText2Image` y `AutoPipelineForImage2Image`. Tambien es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se menciona soporte nativo para llama.cpp, Ollama o TGI, ya que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada, aunque la naturaleza de un solo paso sugiere latencias del orden de decenas de milisegundos en GPUs modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-Turbo | 865.910.724 | 512x512 nativo | Preferido sobre LCM-Lora XL y LCM-Lora 1.5 en un paso (segun model card) | Stability AI Community License (no open source) | Hugging Face (copia republicada) |
| SDXL-Turbo | No disponible en la informacion | No disponible | Recomendado por Stability AI por mayor calidad y comprension de indicaciones | Stability AI Community License | Hugging Face (stabilityai/sdxl-turbo) |
| LCM-Lora XL | No disponible | No disponible | Inferior a SD-Turbo en un paso segun preferencia humana | No disponible | No disponible |
| LCM-Lora 1.5 | No disponible | No disponible | Inferior a SD-Turbo en un paso segun preferencia humana | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no es de codigo abierto: se trata de la Stability AI Community License Agreement, que restringe el uso comercial y remite a los terminos de Stability AI. Cualquier uso en produccion comercial requiere revisar y posiblemente adquirir una licencia adicional.
- El repositorio analizado es una copia no oficial de los pesos originales; no ha sido entrenado, ajustado ni evaluado por el publicador. La responsabilidad sobre el comportamiento del modelo recae en el autor original.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes que no se corresponden fielmente con la indicacion textual, especialmente en composiciones complejas o con multiples objetos.
- Limitaciones de idioma: el text encoder CLIP esta principalmente entrenado en ingles, por lo que las indicaciones en otros idiomas pueden producir resultados de menor calidad o incorrectos.
- Sesgos conocidos: el modelo puede reflejar sesgos presentes en los datos de entrenamiento de Stable Diffusion 2.1, incluyendo sesgos de genero, raza y cultura. No se proporcionan metricas especificas de sesgo en la informacion disponible.
- Limitaciones de resolucion: aunque admite tamanos superiores a 512x512, la calidad puede degradarse y aparecer artefactos. La model card recomienda 512x512 como tamano preferido.
- No dispone de mecanismos de seguridad integrados mas alla de los del modelo original; la model card sugiere su uso para investigar la generacion de contenido danino, pero no se detallan filtros o salvaguardas.
- El modelo no es adecuado para tareas de razonamiento, codigo, matematicas o procesamiento de lenguaje natural, al ser exclusivamente un modelo de texto a imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo
- Modelo original: https://huggingface.co/stabilityai/sd-turbo
- Repositorio de codigo: https://github.com/Stability-AI/generative-models
- Informe tecnico (Adversarial Diffusion Distillation): https://stability.ai/research/adversarial-diffusion-distillation
- Demo de SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Licencia de Stability AI: https://stability.ai/license
- Membresia comercial: https://stability.ai/membership
- Modelo base Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Modelo SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Provenance file-by-file: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
