# ExclusiveMovies/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de difusión de vídeo para la tarea de imagen-a-vídeo (image-to-video) desarrollado por el equipo Wan (Alibaba), distribuido en este repositorio por el usuario ExclusiveMovies como espejo del modelo oficial. Forma parte de la familia Wan2.2, una actualización mayor de los modelos fundacionales de generación de vídeo de Wan, e introduce una arquitectura de mezcla de expertos (MoE) aplicada a modelos de difusión de vídeo: el proceso de eliminación de ruido se separa por pasos temporales entre expertos especializados, lo que amplía la capacidad total del modelo manteniendo el mismo coste computacional.

El modelo está diseñado específicamente para animar imágenes fijas en vídeos, con soporte para resoluciones de 480P y 720P, y se presenta como una alternativa de código abierto con licencia Apache 2.0 frente a modelos propietarios de generación de vídeo. Según la documentación, la arquitectura MoE aporta una síntesis de vídeo más estable, con menos movimientos de cámara irreales y mejor soporte para escenas estilizadas diversas.

El repositorio ocupa 126,2 GB e incluye pesos en formato safetensors, con integración en Diffusers y ComfyUI. El modelo se publica con un informe técnico en arXiv (2503.20314) y soporta los idiomas inglés y chino en las instrucciones de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con mezcla de expertos (MoE) |
| Parametros totales | 14B (denominación A14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resoluciones soportadas | 480P y 720P |
| Tarea | Image-to-video (I2V) |
| Librería | wan2.2 (integrado en Diffusers y ComfyUI) |
| Tamaño del repositorio | 126,2 GB |

## Arquitectura y entrenamiento

Wan2.2-I2V-A14B emplea una arquitectura de difusión de vídeo basada en transformer con mezcla de expertos (MoE). La innovación principal descrita en la model card es la separación del proceso de eliminación de ruido por pasos temporales entre expertos especializados, lo que permite ampliar la capacidad total del modelo sin incrementar el coste computacional de inferencia. El modelo está diseñado para generar vídeo a partir de una imagen de entrada, con soporte para 480P y 720P.

En cuanto a los datos de entrenamiento, la documentación indica que Wan2.2 se entrenó con un conjunto de datos significativamente mayor que Wan2.1: un 65,6 % más de imágenes y un 83,2 % más de vídeos. Además, se incorporaron datos estéticos cuidadosamente curados con etiquetas detalladas de iluminación, composición, contraste y tono de color, lo que permite un control más preciso del estilo cinematográfico. No se detallan en la información disponible el número exacto de tokens, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO. El informe técnico asociado es arXiv:2503.20314.

## Capacidades

- Generación de vídeo a partir de una imagen fija (image-to-video) en resoluciones de 480P y 720P.
- Generación de movimiento complejo, con mejor generalización en movimiento, semántica y estética respecto a Wan2.1.
- Estética de nivel cinematográfico con control de iluminación, composición, contraste y tono de color.
- Soporte para escenas estilizadas diversas y síntesis de vídeo más estable con menos movimientos de cámara irreales.
- Instrucciones en inglés y chino.
- Integración con Diffusers y ComfyUI para flujos de trabajo de generación.
- No dispone de tool calling, function calling ni capacidades de agente (es un modelo de difusión de vídeo, no un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Animación de fotografías para redes sociales: el modelo convierte una imagen fija en un vídeo de 480P o 720P, adecuado para crear contenido animado a partir de fotos de producto o retratos sin necesidad de rodaje.
- Previsualización de escenas en producción audiovisual: a partir de un fotograma clave o un concept art, el modelo genera una animación que permite validar movimiento, cámara y estética antes de la producción real.
- Publicidad y marketing: generación de vídeos promocionales a partir de imágenes de producto, con control de estilo cinematográfico gracias a los datos estéticos etiquetados.
- Creación de contenido para videojuegos: animación de ilustraciones o sprites para cinemáticas, menús o fondos animados, con soporte para escenas estilizadas.
- Educación y divulgación: animación de diagramas o ilustraciones científicas para explicar procesos de forma visual.
- Prototipado rápido de ideas visuales: equipos de diseño pueden convertir storyboards o bocetos en clips de vídeo para comunicar conceptos a clientes o stakeholders.
- Investigación en generación de vídeo: el modelo sirve como base para experimentos académicos sobre difusión de vídeo con arquitecturas MoE, al estar disponible con licencia Apache 2.0 y código de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models", pero no incluye tablas numéricas de métricas como FVD, CLIPSIM u otras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El repositorio ocupa 126,2 GB, lo que sugiere que la inferencia en precisión completa requiere hardware de gama alta (múltiples GPU).
- GPU recomendadas: la model card indica que el modelo TI2V-5B puede ejecutarse en tarjetas de consumo como la RTX 4090; para el I2V-A14B no se especifica una GPU concreta, pero por su tamaño (14B) se recomienda hardware profesional como A100 o H100, y la documentación menciona inferencia multi-GPU para el modelo A14B.
- ¿Cabe en GPU de consumo? No hay confirmación para el I2V-A14B; el modelo hermano TI2V-5B sí cabe en una RTX 4090.
- Opciones de despliegue: Diffusers, ComfyUI y el repositorio oficial Wan2.2 en GitHub (con código de inferencia multi-GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-I2V-A14B | 14B (MoE) | 480P, 720P | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P, 720P | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720P @ 24fps | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | Apache 2.0 | Hugging Face, GitHub |

La comparativa se limita a los modelos de la propia familia Wan2.2 y Wan2.1, ya que la información proporcionada no incluye datos de modelos de terceros. El I2V-A14B se diferencia del T2V-A14B en que está especializado en imagen-a-vídeo, y del TI2V-5B en que este último es un modelo más pequeño (5B) con VAE de alta compresión (16×16×4) que soporta tanto texto-a-vídeo como imagen-a-vídeo a 720P y 24fps.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: como modelo generativo de vídeo, puede producir movimientos o detalles irreales; la model card indica que la arquitectura MoE reduce los movimientos de cámara irreales, pero no los elimina.
- Limitaciones de idioma: las instrucciones solo están soportadas en inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos completos de la licencia y las condiciones del repositorio original de Wan-AI.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y está publicado por un usuario tercero (ExclusiveMovies); se recomienda verificar la integridad de los pesos frente al repositorio oficial Wan-AI/Wan2.2-I2V-A14B antes de usarlo en producción.
- El tamaño del repositorio (126,2 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el rendimiento en hardware de consumo para este modelo concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/Wan2.2-I2V-A14B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Versión Diffusers: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web de Wan: https://wan.video
- Blog: https://wan.video/welcome
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Documentación de ComfyUI: https://docs.comfy.org/tutorials/video/wan/wan2_2
- Discord: https://discord.gg/AKNgpMK4Yj
- Repositorio Wan2.1: https://github.com/Wan-Video/Wan2.1
