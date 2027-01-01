# metalteca-tech/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo generativo de video de 5.000 millones de parametros desarrollado por Wan-AI (el repositorio indexado bajo el ID metalteca-tech/Wan2.2-TI2V-5B es una réplica del original Wan-AI/Wan2.2-TI2V-5B). Pertenece a la familia Wan2.2, una actualización de los modelos fundacionales de generación de video de Wan, y resuelve la generación conjunta de video a partir de texto (text-to-video) y a partir de una imagen con prompt de texto (image-to-video) en una sola variante de 5B.

Su relevancia radica en dos factores. Por un lado, incorpora un VAE de alta compresión con ratio 16×16×4, que reduce el coste computacional lo suficiente como para generar video a 720p y 24 fps en una única GPU de consumo, como una RTX 4090, algo inusual en la categoria. Por otro lado, forma parte de la familia Wan2.2, que introduce arquitectura Mixture-of-Experts (MoE) en difusión de video en los modelos A14B; la variante TI2V-5B herede el VAE de alta compresion y el soporte de resolucion 720p. El modelo sale bajo licencia Apache 2.0, con soporte para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de video (text-image-to-video) con VAE de alta compresión 16×16×4 |
| Parametros totales | 5B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repositorio incluye 34,2 GB, lo que sugiere pesos en fp16/bf16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un difusor de video de la familia Wan2.2 que unifica text-to-video e image-to-video en una sola red de 5B de parametros. El componente distintivo es su VAE de alta compresión con ratio 16×16×4, que permite comprimir el latente espacio-temporal lo suficiente para generar 720p a 24 fps con un coste menor que los difusores tradicionales. La familia Wan2.2 añade, en sus variantes A14B, una arquitectura MoE que separa el proceso de denoising por timesteps con expertos especializados; la variante TI2V-5B no indica explicitamente si emplea MoE, por lo que no se confirma el numero de parametros activos.

En cuanto a datos de entrenamiento, la model card indica que Wan2.2 se entrenó con un 65,6 % más de imagenes y un 83,2 % más de videos que Wan2.1, con datos esteticos curados y etiquetados (iluminación, composición, contraste, tono de color). No se detalla el numero exacto de tokens ni si hubo RLHF/DPO. La combinacion de datos ampliados y etiquetas finas busca mejorar la generalización en movimiento, semantica y estetica, y el control cinematico de la generación.

## Capacidades

- Generación de video a partir de texto (text-to-video) y a partir de una imagen más prompt (image-to-video) con el mismo modelo.
- Generación a resolución 720p con 24 fps.
- Generación de movimiento complejo en multiples escenarios, con mejora respecto a Wan2.1 en movimiento y semantica.
- Control estetico cinematico mediante etiquetas de iluminacion, composicion, contraste y tono de color.
- Soporte de integración con Diffusers, ComfyUI y librería `wan2.2`.
- Ejecución en GPU de consumo (una RTX 4090) y también con inferencia multi-GPU en los modelos hermanos (el 5B se documenta con código de inferencia multi-GPU).
- Idiomas: prompts en inglés y chino.
- No incluye generacion de audio, tool calling, function calling, agentes ni razonamiento multi-paso según la informacion disponible.

## Casos de uso

- Prototipado rápido de video generativo en un portátil o estación con RTX 4090: gracias a su tamaño de 5B y VAE de alta compresión, el modelo puede ejecutar generación 720p@24fps sin infraestructura de centro de datos, permitiendo iterar prompts y composiciones en local.
- Creación de contenido para redes sociales: generación de clips de video cortos 720p@24fps a partir de texto o de una imagen de referencia, con control de estilo cinematico mediante etiquetas, en flujos de diseño editorial o de marketing.
- Animación de imagenes fijas (image-to-video): convertir ilustraciones, fotografías de producto o renderes en clips animados, útil para publicidad, prototipos de storyboards y presentaciones.
- Storyboarding y previsualización cinematográfica: producción de previsualizaciones con iluminación y composición etiquetadas, para validar paletas y encuadres antes de producir con herramientas de mayor coste.
- Investigación academica en difusión de video: el modelo Apache 2.0 y la liberación de pesos permiten benchmarkear técnicas de generación de video, compresión de latentes y entrenamiento con datasets comparables.
- Integración en pipelines de Diffusers y ComfyUI: automatización de la generación de video dentro de flujos de trabajo de IA generativa, con nodos ComfyUI para producción semi-automatica y batch de variantes.
- Datos sintéticos para entrenamiento de modelos de video: generar clips 720p por lotes como dato de aumento con etiquetas esteticas, con coste controlado en GPU de consumo.
- Exploración de generación a partir de texto y a partir de imagen en mismo modelo: un solo checkpoint cubre ambos modos, simplificando la infraestructura y el mantenimiento de pipelines de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifra exacta. El repo pesa 34,2 GB en safetensors (pesos a precision alta); el tamaño del modelo es 5B, por lo que en fp16 se sitúa en el orden de 10-15 GB de pesos mas overhead de activaciones y latentes. La model card afirma que puede ejecutarse en una GPU de consumo como la RTX 4090.
- GPU recomendadas: RTX 4090 (uso confirmado por el autor); no se detallan recomendaciones para A100, H100 u otras.
- Cabe en GPU de consumo: si, según la model card, en una 4090.
- Opciones de despliegue: Diffusers, ComfyUI y código de inferencia del repositorio Wan2.2 (con multi-GPU documentado para modelos hermanos A14B/14B). No se menciona vLLM, llama.cpp ni Ollama (no aptos para difusión de video).
- Latencia y throughput: no disponibles. La model card afirma ser "uno de los modelos 720P@24fps más rápidos disponibles" pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720p @ 24 fps, texto + imagen a video | Apache 2.0 | Hugging Face, ModelScope, ComfyUI, Diffusers |
| Wan2.2-T2V-A14B | 14B (MoE) | 480p y 720p, texto a video | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | 480p y 720p, imagen a video | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 (familia) | no disponible en la informacion | no disponible | no disponible en la informacion | GitHub Wan-Video/Wan2.1 |

La comparativa con modelos de otros fabricantes (Modelos de video cerrados o de otros proveedores) no está disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos en la model card; al entrenar con datos web a gran escala son esperables sesgos de representacion.
- Riesgo de alucinacion: los difusores pueden generar contenido fisicamente implausible o inconsistente aunque la composicion sea convincente; no se publican tasas.
- Limitaciones de idioma: prompts soportados en inglés y chino; el castellano no figura como idioma de la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligaciones de atribución y sin garantías; revisar terminos del repo original Wan-AI.
- Caveat de producción: el repo indexado (metalteca-tech/Wan2.2-TI2V-5B) tiene 0 descargas y 0 likes; procede del original Wan-AI/Wan2.2-TI2V-5B. Verificar integridad de pesos y versión frente al repositorio oficial antes de usar en producción.
- Dependencias: requiere torch >= 2.4.0 y la librería `wan2.2`; la model card se trunca en la sección de ejecución, lo que puede afectar la reproducibilidad de los comandos.
- No hay datos de latencia, throughput ni calidad medidos en benchmarks publicos en la informacion disponible.

## Enlaces

- Hugging Face (repositorio indexado): https://huggingface.co/metalteca-tech/Wan2.2-TI2V-5B
- Hugging Face (repositorio oficial Wan-AI): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B
- GitHub Wan2.2: https://github.com/Wan-Video/Wan2.2
- Technical Report (arXiv:2503.20314): https://arxiv.org/abs/2503.20314
- Sitio oficial Wan: https://wan.video
- Blog Wan: https://wan.video/welcome
- Discord: https://discord.gg/AKNgpMK4Yj
- Hubs hermanos: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B y https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
