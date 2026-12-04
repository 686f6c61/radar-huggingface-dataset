# da-eun07/rest2art-models

## Resumen

rest2art-models es el repositorio de checkpoints asociado al trabajo "Articulated Object Reconstruction from Rest-State Observation" (Rest2Art), presentado en ECCV 2026 por el grupo SNU-VGILab (Lee, Lee, Kim, Jung y Park). No es un modelo generativo independiente, sino una coleccion de pesos y configuraciones que da soporte a un pipeline de reconstruccion de objetos articulados (puertas, cajones, electrodomesticos) a partir de una unica observacion en estado de reposo. El repositorio rehostea exclusivamente los LoRAs de generacion de video sobre Wan2.2-I2V-A14B, cuya inferencia es sensible a la configuracion y dificil de reproducir; el resto de modelos del pipeline se enlazan a sus repositorios originales.

La pieza central alojada son tres adaptadores LoRA (LightX2V, Kijai y VBVR) que se aplican sobre el modelo base Wan-AI/Wan2.2-I2V-A14B, un modelo de image-to-video de tipo Mixture of Experts con 14.000 millones de parametros activos. El pipeline completo combina GPT (via API de OpenAI) para el razonamiento de alto nivel, SAM 3 para segmentacion, Qwen3-VL-8B-Instruct para comprension visual, CoTracker3 para seguimiento de puntos y Wan2.2 para sintetizar las vistas que permiten inferir la cinematica del objeto.

Su relevancia actual es doble: por un lado, aborda un problema poco explorado en vision 3D (reconstruir la estructura articulada de un objeto sin observarlo en movimiento), y por otro, publica de forma abierta los adaptadores de video necesarios para reproducir el sistema, algo poco habitual en trabajos de esta categoria. El repositorio ocupa 2,0 GB y se distribuye bajo licencia Apache-2.0, aunque algunos modelos enlazados tienen licencias mas restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene LoRAs sobre Wan2.2-I2V-A14B, un modelo de difusion video MoE; los LoRA no definen arquitectura propia) |
| Parametros totales | No disponible (los LoRA son adaptadores de bajo rango; el modelo base Wan2.2-I2V-A14B tiene 14B activos) |
| Parametros activos | No disponible (heredados del base Wan2.2-I2V-A14B, MoE con 14B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la cuantizacion depende del runtime de Wan2.2) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 (LoRAs de Wan-AI y lightx2v); el LoRA VBVR sigue los terminos de Kijai/WanVideo_comfy |
| Formato de pesos | safetensors (LoRAs en `wan2.2-i2v-loras/loras/*.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: agrupa tres adaptadores LoRA que se inyectan sobre el modelo base Wan2.2-I2V-A14B, un generador image-to-video de Wan-AI basado en difusion con arquitectura Mixture of Experts. Los LoRA provienen de tres fuentes distintas (Wan-AI, lightx2v/Wan2.2-Distill-Loras y Kijai/WanVideo_comfy) y se combinan para controlar el estilo y la fidelidad de las vistas sintetizadas. La model card advierte que la inferencia de estos LoRA es sensible a la configuracion, motivo por el cual se rehostean en lugar de enlazarse.

El pipeline Rest2Art completo integra cinco componentes adicionales que no se alojan aqui: GPT (API de OpenAI) para planificacion, SAM 3 (facebook/sam3) para segmentacion, Qwen3-VL-8B-Instruct para razonamiento visual, CoTracker3 (facebook/cotracker3, en variante scaled_offline) para seguimiento de puntos a lo largo de las vistas sintetizadas, y el VAE y el codificador de texto UMT5-XXL T5 de Wan2.2. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; el articulo asociado (arXiv 2607.27749) es la referencia para esos detalles.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) mediante los LoRA sobre Wan2.2-I2V-A14B.
- Sintesis de vistas multiples de un objeto articulado a partir de una unica observacion en reposo, que alimentan la etapa de reconstruccion.
- Reconstruccion de la estructura articulada (ejes, juntas, grados de libertad) de objetos como puertas, cajones o electrodomesticos, combinando los modelos del pipeline.
- Segmentacion de objetos y partes mediante SAM 3.
- Comprension y razonamiento visual con Qwen3-VL-8B-Instruct.
- Seguimiento de puntos a lo largo de secuencias con CoTracker3.
- Planificacion y razonamiento de alto nivel mediante GPT (API).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Reconstruccion de objetos articulados para robotica: el pipeline permite inferir como se abre una puerta o un cajon a partir de una sola foto en reposo, informacion util para planificacion de manipulacion en entornos domesticos.
- Creacion de activos 3D para simulacion: a partir de un render o una malla en estado de reposo, el sistema genera la cinematica del objeto para su uso en motores fisicos y simuladores.
- Digitalizacion de mobiliario para comercio electronico: generar vistas y modelos articulados de productos (armarios, sillas plegables) a partir de una unica imagen de catalogo.
- Investigacion en vision 3D: banco de pruebas reproducible para estudiar reconstruccion de articulaciones sin observacion en movimiento, con checkpoints publicados.
- Generacion de video controlada: los LoRA de Wan2.2 pueden reutilizarse de forma aislada para tareas de image-to-video con estilos concretos, siguiendo la documentacion de `wan2.2-i2v-loras/`.
- Prototipado de pipelines multimodales: el repositorio sirve como ejemplo de orquestacion de GPT, SAM 3, Qwen3-VL, CoTracker3 y Wan2.2 en una sola cadena, reutilizable en otros problemas de vision.
- Docencia y reproduccion de resultados: al rehostear los LoRA y ofrecer scripts de descarga y renderizado de configuracion, facilita replicar el articulo en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Wan2.2-I2V-A14B (14B activos) y el VAE y UMT5-XXL T5 asociados requieren un entorno de GPU de alta gama.
- Espacio en disco: aproximadamente 119 GB para el modelo base Wan2.2, UMT5-XXL T5 y VAE, segun el script `download_assets.sh`; el repositorio de LoRA ocupa 2,0 GB.
- GPU recomendadas: no disponible en la informacion; por el tamano del base se espera A100/H100 o GPUs de 80 GB para ejecucion comoda, aunque no se confirma.
- Cabe en GPU de consumo: no confirmado; los LoRA en si son ligeros, pero el modelo base completo dificilmente cabe en GPUs de 24 GB sin cuantizacion.
- Opciones de despliegue: el pipeline se ejecuta con `python -m rest2art.main` desde el repositorio GitHub; la etapa de video usa la configuracion LightX2V renderizada con `render_config.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rest2art-models (este repo) | LoRA sobre Wan2.2-I2V-A14B | Adaptadores (base 14B activos) | No disponible | Apache-2.0 (VBVR con terminos de Kijai) | Hugging Face, 2,0 GB |
| Wan-AI/Wan2.2-I2V-A14B | Image-to-video MoE | 14B activos | No disponible | Apache-2.0 | Hugging Face |
| lightx2v/Wan2.2-Distill-Loras | LoRA de destilacion sobre Wan2.2 | Adaptadores | No disponible | Apache-2.0 | Hugging Face |
| Kijai/WanVideo_comfy | LoRA y utilidades para WanVideo | Adaptadores | No disponible | Terminos propios | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: sin el modelo base Wan2.2-I2V-A14B, el VAE, UMT5-XXL T5 y los demas componentes del pipeline, los LoRA no son funcionales.
- La inferencia de los LoRA es sensible a la configuracion; pequenos cambios en los parametros pueden degradar la calidad del video generado.
- El pipeline depende de la API de OpenAI (GPT) y de una clave `OPENAI_API_KEY`, lo que introduce coste externo y dependencia de un servicio propietario.
- CoTracker3 se distribuye bajo CC BY-NC 4.0, lo que restringe el uso comercial del pipeline completo aunque los LoRA sean Apache-2.0.
- El LoRA VBVR sigue los terminos de Kijai/WanVideo_comfy, que pueden no ser compatibles con uso comercial.
- Idiomas soportados limitados al ingles segun la model card.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-07-01) y la referencia arXiv (2607.27749) deben verificarse en el articulo original antes de citar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/da-eun07/rest2art-models
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- LoRA de destilacion: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- Utilidades WanVideo: https://huggingface.co/Kijai/WanVideo_comfy
- Repositorio GitHub: https://github.com/SNU-VGILab/Rest2Art
- Pagina del proyecto: https://da-eun07.github.io/rest2art/
- arXiv: https://arxiv.org/abs/2607.27749
- Dataset: https://huggingface.co/datasets/da-eun07/rest2art
- SAM 3: https://huggingface.co/facebook/sam3
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- CoTracker3: https://huggingface.co/facebook/cotracker3
