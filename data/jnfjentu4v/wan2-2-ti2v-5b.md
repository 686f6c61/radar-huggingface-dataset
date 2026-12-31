# jnfjentu4v/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion de video open source de 5.000 millones de parametros disenado para generacion conjunta de texto a video e imagen a video (TI2V). Ha sido desarrollado por Wan-AI (equipo de Wan, vinculado al ecosistema Alibaba) como parte de la familia Wan2.2, una actualizacion de los modelos fundacionales Wan2.1. El modelo resuelve el problema de la generacion de video en alta definicion en hardware de consumo: llega a 720p a 24 fps en una unica GPU consumer como la RTX 4090.

Su relevancia tecnica reside en el VAE de nueva generacion Wan2.2-VAE, con ratio de compresion 16x16x4, que reduce drasticamente el coste computacional de la difusion en espacio latente y permite un modelo de 5B que compite en velocidad con alternativas de mayor tamano. La familia Wan2.2 introduce ademas una arquitectura de mezcla de expertos (MoE) en los modelos A14B; el TI2V-5B usa una variante densa simplificada orientada a despliegue rapido. La licencia Apache 2.0 y la integracion con Diffusers y ComfyUI lo convierten en una opcion practica para investigacion y produccion.

Esta ficha corresponde a la replica `jnfjentu4v/Wan2.2-TI2V-5B`, un espejo no oficial del repositorio original `Wan-AI/Wan2.2-TI2V-5B` en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video con VAE de compresion 16x16x4 (familia Wan2.2; los modelos A14B usan MoE, el TI2V-5B es denso) |
| Parametros totales | 5.000 millones (5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (modelo de difusion, no autoregresivo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusion de video que opera en espacio latente. Su componente diferencial es el Wan2.2-VAE, con un ratio de compresion de 16x16x4 (en frente de las 8x8x4 habituales en modelos de video anteriores), lo que multiplica la eficiencia de la difusion y permite resolver 720p a 24 fps con 5B de parametros. La familia Wan2.2 introduce una arquitectura Mixture-of-Experts en los modelos A14B, que separa el proceso de eliminacion de ruido por franjas temporales asignando expertos especializados; el TI2V-5B, por el contrario, es un modelo denso optimizado para inferencia rapida en una sola GPU.

Segun la model card, el entrenamiento se apoyo en un dataset notablemente ampliado respecto a Wan2.1: un 65,6 % mas de imagenes y un 83,2 % mas de videos, con anotaciones detalladas de iluminacion, composicion, contraste y tono de color para control estetico. No se informa del numero exacto de tokens ni de si se empleo RLHF o DPO. La interoperabilidad con Diffusers y ComfyUI esta confirmada en la lista de tareas del proyecto.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en 720p a 24 fps.
- Generacion de video a partir de imagen (image-to-video) con el mismo modelo TI2V.
- Generacion condicionada por prompts en ingles y chino.
- Control estetico cinematico: iluminacion, composicion, contraste y tono de color mediante etiquetas de datos curados.
- Generacion de movimiento complejo en escenas con movimientos y semantica variados.
- Inferencia en una sola GPU consumer (RTX 4090) a 720p@24fps.
- Integracion con Diffusers y ComfyUI para flujos de trabajo de generacion.
- Soporte multi-GPU en el codigo de inferencia oficial.
- No dispone de tool calling, function calling ni capacidades de agente (no es un LLM).

## Casos de uso

- Generacion de video publicitario de 720p: el modelo permite a agencias crear clips de 24 fps con control estetico (iluminacion, tono, composicion) sin infraestructura de GPUs de datacenter, gracias a su encaje en una RTX 4090.
- Prototipado de animaticos en preproduccion: a partir de guiones o storyboards, el modo text-to-video genera versiones preliminares de escenas en minutos, acelerando la iteracion creativa en equipos de cine y publicidad.
- Conversion de imagen fija a video para ecommerce: el modo I2V anima fotos de producto en clips de 5 a 10 segundos aptos para redes sociales, con el modelo condicionado por la imagen de entrada y el texto descriptivo.
- Investigacion academica en difusion de video: el VAE 16x16x4 y el codigo open source Apache 2.0 facilitan la reproduccion de experimentos y la investigacion de arquitecturas de compresion latente en video.
- Creacion de contenido educativo en chino e ingles: el soporte bilingue (en/zh) permite generar videos explicativos o demostraciones tecnicas a partir de prompts en ambos idiomas sin traducir a una tercera lengua.
- Aumento de datos sinteticos para entrenamiento de modelos de vision: el modelo puede generar clips de movimiento controlado (objetos, camara, iluminacion) como datos etiquetados para tareas de video understanding.
- Integracion en pipelines de ComfyUI para estudio de diseno: el soporte nativo en ComfyUI permite a artistas tecnicos encadenar el modelo con nodos de postprocesado, upscaling o edicion de video dentro de un flujo visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo pesa 34,2 GB y la model card afirma que el modelo corre en una sola GPU consumer como la RTX 4090 (24 GB de VRAM). Se recomienda al menos 24 GB para inferencia en precision nativa; las cuantizaciones no estan documentadas en la informacion disponible.
- GPU recomendadas: RTX 4090 (24 GB) para consumo; A100 40/80 GB, H100 o H200 para produccion multi-GPU.
- Cabe en GPU consumer: si, en RTX 4090 segun la model card.
- Opciones de despliegue: codigo oficial de inferencia de Wan2.2 (repositorio GitHub), Diffusers, ComfyUI y ModelScope. No se menciona soporte de vLLM (no aplica a modelos de difusion) ni de llama.cpp.
- Latencia y throughput estimados: no disponibles. La model card lo describe como uno de los modelos 720p@24fps mas rapidos disponibles, pero no ofrece cifras concretas de tiempo por video.
- Codigo de inferencia multi-GPU disponible en el repositorio oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720p@24fps, T2V+I2V | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P y 720P, solo T2V | No disponible | Apache 2.0 (segun familia) | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | 480P y 720P, solo I2V | No disponible | Apache 2.0 (segun familia) | Hugging Face, ModelScope |
| Wan2.1 (familia) | Varios | No disponible | No disponible | Apache 2.0 | GitHub Wan-Video/Wan2.1 |

La diferencia clave del TI2V-5B frente a los A14B es que cubre T2V e I2V en un unico modelo denso de 5B, con coste computacional inferior y despliegue en GPU consumer; los A14B usan MoE y estan especializados por tarea. No se dispone de cifras de benchmark para comparar con modelos externos (Sora, Veo, Kling, Hailuo) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial (`jnfjentu4v/Wan2.2-TI2V-5B`) con 0 descargas y 0 likes; para uso real conviene descargar desde el repositorio oficial `Wan-AI/Wan2.2-TI2V-5B`.
- Generacion condicionada solo por texto o imagen; no es un modelo multimodal de razonamiento ni admite tool calling.
- Idiomas limitados a ingles y chino; los prompts en otros idiomas pueden degradar la calidad.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion de video: anatomias incorrectas, texto ilegible y coherencia temporal imperfecta en escenas largas o complejas.
- Sesgos heredados de los datos de entrenamiento no cuantificados en la informacion disponible.
- No se documentan cuantizaciones ni requisitos de VRAM exactos; el despliegue en GPUs con menos de 24 GB no esta garantizado.
- Licencia Apache 2.0 permitida para uso comercial, pero se recomienda revisar los terminos del repositorio oficial y las politicas de contenido del servicio Wan.
- La informacion de benchmarks y latencias es escasa; no se deben extrapolar cifras de rendimiento sin mediciones propias.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/jnfjentu4v/Wan2.2-TI2V-5B
- Hugging Face (oficial): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub Wan2.2: https://github.com/Wan-Video/Wan2.2
- GitHub Wan2.1: https://github.com/Wan-Video/Wan2.1
- ModelScope (oficial TI2V-5B): https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B
- ModelScope (organizacion): https://modelscope.cn/organization/Wan-AI
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web Wan: https://wan.video
- Blog Wan: https://wan.video/welcome
- Discord: https://discord.gg/AKNgpMK4Yj
