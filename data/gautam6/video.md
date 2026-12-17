# Gautam6/Video

## Resumen

`Gautam6/Video` es un repositorio de Hugging Face que redistribuye los pesos del modelo **Wan2.2 TI2V-5B**, un modelo de difusion para generacion de video texto-a-video e imagen-a-video desarrollado por Wan-AI (equipo de Alibaba). El modelo genera clips a 720p y 24 fps a partir de una descripcion textual o de una imagen inicial, y esta construido sobre un VAE propio con una tasa de compresion espaciotemporal de 16x16x4 que reduce drasticamente el coste computacional frente a VAEs convencionales.

La relevancia de este modelo radica en que, segun la model card, es uno de los modelos de 720p a 24 fps mas rapidos disponibles en abierto y puede ejecutarse en una unica GPU de consumo como la RTX 4090, lo que lo situa en la frontera entre la investigacion academica y el despliegue industrial. La familia Wan2.2 introduce ademas una arquitectura Mixture-of-Experts en el proceso de denoising (variantes A14B) y entrenamiento con mas datos etiquetados esteticamente, aunque este repositorio concreto aloja la variante densa de 5B parametros.

El repositorio tiene 0 descargas y 0 likes, fue creado el 17 de diciembre de 2026 y ocupa 34,2 GB. Se trata de una copia no oficial: el repositorio canonico es `Wan-AI/Wan2.2-TI2V-5B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (texto-a-video e imagen-a-video) con VAE de compresion 16x16x4; la familia Wan2.2 incluye variantes MoE, pero esta variante TI2V-5B es densa |
| Parametros totales | 4.999.787.712 (~5B) |
| Parametros activos | No aplica (variante densa; las variantes A14B de la familia son MoE) |
| Longitud de contexto | No disponible (modelo generativo de video, no de lenguaje) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) y chino (zh) en los prompts de texto |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, compatible con la libreria `diffusers` (clase `WanPipeline`) |

## Arquitectura y entrenamiento

Wan2.2 es un modelo de difusion para video que opera en el espacio latente de un VAE con factor de compresion 16x16x4 (16 en altura, 16 en anchura y 4 en tiempo). Esta compresion permite representar clips de 720p a 24 fps con una secuencia latente mucho mas corta que la de VAEs con compresion 8x8x4, lo que explica que el modelo de 5B pueda ejecutarse en una GPU de consumo. La variante TI2V-5B unifica en un solo checkpoint la generacion texto-a-video y la generacion imagen-a-video.

Segun la model card, la familia Wan2.2 se entreno con un 65,6% mas de imagenes y un 83,2% mas de videos que Wan2.1, con datos curados y etiquetados en atributos esteticos (iluminacion, composicion, contraste, tono de color). Las variantes A14B emplean una arquitectura Mixture-of-Experts que separa el proceso de denoising por intervalos de timesteps con expertos especializados, ampliando la capacidad del modelo sin incrementar el coste computacional por paso. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720p y 24 fps.
- Generacion de video a partir de una imagen inicial (image-to-video) en el mismo checkpoint (TI2V).
- Control estetico fino mediante prompts que describen iluminacion, composicion, contraste y tono de color, gracias al etiquetado estetico del entrenamiento.
- Generacion de movimiento complejo y mayor generalizacion en semantica y estetica respecto a Wan2.1.
- Soporte de prompts en ingles y chino.
- Integracion con `diffusers` (clase `WanPipeline`) y con ComfyUI.
- Ejecucion en una unica GPU de consumo (RTX 4090) segun la model card.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni thinking mode (no aplican a un modelo de difusion de video).

## Casos de uso

- Prototipado rapido de video publicitario: generar clips de 720p a 24 fps a partir de un prompt descriptivo para validar conceptos creativos antes de producir con herramientas profesionales; el modelo cabe en una RTX 4090, lo que abarata la iteracion.
- Animacion de imagenes de producto: usar la modalidad image-to-video para convertir una fotografia fija de un producto en un clip con movimiento de camara o luz, util en catalogos y demos de comercio electronico.
- Generacion de material para redes sociales: producir clips cortos en 720p con estilos cinematograficos controlados mediante prompts de iluminacion y composicion, aprovechando el etiquetado estetico del entrenamiento.
- Investigacion en generacion de video: servir como linea base reproducible (pesos abiertos, licencia Apache 2.0, integracion con `diffusers`) para comparar metodos de difusion, VAEs de alta compresion o tecnicas de muestreo.
- Creacion de datasets sinteticos de video: generar clips etiquetados por prompt para entrenar o evaluar modelos de vision por computador (deteccion de movimiento, segmentacion temporal) sin coste de grabacion.
- Previsualizacion de storyboards: convertir guiones con descripciones de escena en clips de referencia para equipos de direccion y montaje, reduciendo el coste frente a previsualizaciones 3D.
- Demos interactivas en entornos academicos: desplegar el modelo en un laboratorio con una sola GPU de consumo para docencia o talleres sobre modelos generativos de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models" en generalizacion de movimiento, semantica y estetica, pero no incluye tablas numericas de metricas (FVD, VBench, CLIP score, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card indica que el TI2V-5B puede ejecutarse en una unica GPU de consumo como la RTX 4090 (24 GB de VRAM). El repositorio ocupa 34,2 GB en disco, por lo que se recomienda al menos ese espacio en almacenamiento.
- GPU recomendadas: RTX 4090 para inferencia en consumo; para las variantes A14B de la familia (no alojadas en este repositorio) la model card menciona inferencia multi-GPU. No se especifican A100, H100 ni otras GPUs de datacenter en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 4090 segun la model card.
- Opciones de despliegue: `diffusers` (clase `WanPipeline`), ComfyUI, y el codigo de inferencia del repositorio GitHub `Wan-Video/Wan2.2` (requiere torch >= 2.4.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput estimados: no disponibles. La model card describe el modelo como "one of the fastest 720P@24fps models currently available", sin cifras concretas de segundos por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2 TI2V-5B (este repo) | ~5B | 720p a 24 fps | en, zh | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2 T2V-A14B | 14B (MoE) | 480p y 720p | en, zh | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2 I2V-A14B | 14B (MoE) | 480p y 720p | en, zh | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | no disponible | no disponible | GitHub Wan-Video/Wan2.1 |

La comparativa con modelos de otros desarrolladores (por ejemplo, familias de video difusion de otros laboratorios) no esta disponible en la informacion proporcionada. Dentro de la propia familia Wan2.2, la variante TI2V-5B destaca por ser la unica densa de 5B, la unica que unifica texto-a-video e imagen-a-video en un checkpoint y la unica que la model card declara ejecutable en una RTX 4090.

## Limitaciones y advertencias

- Repositorio no oficial: `Gautam6/Video` es una copia de `Wan-AI/Wan2.2-TI2V-5B` con 0 descargas y 0 likes; para produccion conviene usar el repositorio canonico de Wan-AI, que recibe actualizaciones.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar artefactos, incoherencias temporales, anatomias incorrectas o texto ilegible en el video; no se documentan tasas de fallo en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card; el entrenamiento con datos etiquetados esteticamente puede favorecer ciertos estilos cinematograficos y sesgar la distribucion de salidas hacia esos estetica.
- Idiomas: los prompts solo estan soportados en ingles y chino; otros idiomas pueden degradar la fidelidad de la generacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del repositorio canonico y de los pesos originales, ya que este repositorio es una redistribucion.
- Caveat de produccion: el modelo ocupa 34,2 GB en disco y la model card no detalla requisitos exactos de VRAM ni latencias; es necesario medir en el hardware objetivo antes de comprometer SLA.
- La generacion a 720p y 24 fps puede requerir ajustes de memoria en GPUs con menos de 24 GB; no se documentan recetas de cuantizacion en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gautam6/Video
- Repositorio canonico TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio canonico T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repositorio canonico I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Organizacion Wan-AI en ModelScope: https://modelscope.cn/organization/Wan-AI
- Codigo en GitHub: https://github.com/Wan-Video/Wan2.2
- Codigo de Wan2.1 en GitHub: https://github.com/Wan-Video/Wan2.1
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web del proyecto: https://wan.video
- Blog: https://wan.video/welcome
- Discord: https://discord.gg/AKNgpMK4Yj
- Demo en video: https://cloud.video.taobao.com/vod/4szTT1B0LqXvJzmuEURfGRA-nllnqN_G2AT0ZWkQXoQ.mp4
