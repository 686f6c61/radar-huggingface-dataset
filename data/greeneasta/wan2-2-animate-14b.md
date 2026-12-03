# greeneasta/Wan2.2-Animate-14B

## Resumen

Wan2.2-Animate-14B es un modelo de difusión de vídeo para animación de personajes y sustitución de movimiento (video-to-video), publicado por el equipo Wan (Alibaba) el 19 de septiembre de 2025 y redistribuido en Hugging Face por el usuario greeneasta. Forma parte de la familia Wan2.2, una actualización de los modelos fundacionales de generación de vídeo que introduce una arquitectura de mezcla de expertos (MoE) en el proceso de difusión, separando el denoising por pasos temporales con expertos especializados para ampliar la capacidad total sin incrementar el coste computacional por paso.

El modelo base es Wan-AI/Wan2.2-I2V-A14B (image-to-video), sobre el que se construye la variante Animate, orientada a replicar el movimiento y las expresiones faciales de un personaje de referencia sobre una imagen o vídeo objetivo. El repositorio redistribuido contiene 17.274.817.108 parámetros en safetensors (el "14B" del nombre corresponde a los parámetros activos del MoE), ocupa 72,4 GB e incluye pesos en safetensors y ONNX, con integración nativa en diffusers.

Su relevancia actual radica en que es una de las primeras implementaciones abiertas de animación de personajes con replicación holística de movimiento y expresión dentro del ecosistema Wan2.2, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La familia Wan2.2 se distribuye además con soporte para ComfyUI, Diffusers y ModelScope, y con variantes de 5B (TI2V) que caben en GPU de consumo como la RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con mezcla de expertos (MoE) por pasos temporales; variante Animate para animación de personajes |
| Parametros totales | 17.274.817.108 (según safetensors del repo) |
| Parametros activos | 14B (denominación comercial del modelo base I2V-A14B) |
| Longitud de contexto | No aplica (modelo de difusión de vídeo, no de lenguaje); no disponible la longitud de vídeo máxima |
| Tipos de cuantizacion | FP8 soportada vía DiffSynth-Studio; otras cuantizaciones no disponibles en la información proporcionada |
| Idiomas soportados | No disponible (modelo vídeo, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Wan2.2 emplea una arquitectura de difusión con mezcla de expertos que separa el proceso de denoising por pasos temporales, asignando expertos especializados a distintos rangos de timesteps. Esto permite aumentar la capacidad total del modelo manteniendo el coste computacional por paso. La variante Animate-14B se construye sobre el modelo I2V-A14B y añade módulos para la replicación de movimiento y expresión facial de un personaje de referencia sobre un vídeo o imagen objetivo, dando lugar a una pipeline de video-to-video.

El entrenamiento de la familia Wan2.2 se realizó sobre un conjunto de datos significativamente mayor que Wan2.1: un 65,6 % más de imágenes y un 83,2 % más de vídeos, con datos estéticos curados y etiquetados en iluminación, composición, contraste y tono de color para permitir un control cinematográfico preciso. La información proporcionada no detalla el número exacto de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El VAE de Wan2.2 alcanza una relación de compresión de 16×16×4, lo que reduce el coste de representación latente del vídeo.

## Capacidades

- Animación de personajes: replicación holística de movimiento y expresión facial de un personaje de referencia sobre un vídeo o imagen objetivo.
- Sustitución de personaje (character replacement) en vídeo, manteniendo coherencia de movimiento.
- Generación de vídeo image-to-video (heredada del modelo base I2V-A14B).
- Generación de vídeo text-to-video en la familia Wan2.2 (variantes T2V).
- Generación de vídeo a 720p y 24 fps en la variante TI2V-5B de la familia (no confirmado para Animate-14B).
- Control estético cinematográfico mediante etiquetas de iluminación, composición, contraste y tono de color.
- Integración con Diffusers, ComfyUI y ModelScope.
- Soporte de cuantización FP8 y offload por capas para GPUs con poca memoria.
- No se ha confirmado soporte de tool calling ni de razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Producción audiovisual y doblaje: animar un personaje sobre un vídeo de referencia para sincronizar expresiones y movimiento, útil en localización de contenido donde el actor original debe ser sustituido manteniendo la interpretación.
- Publicidad y marketing: generar variantes de un anuncio con distintos personajes a partir de una misma secuencia de movimiento, reduciendo el coste de rodaje.
- Creación de contenido para redes sociales: animar retratos o avatares estáticos con movimiento realista a partir de un vídeo de referencia, gracias a la pipeline video-to-video.
- Previsualización en cine y animación: prototipar escenas con actores digitales antes del rodaje, usando el modelo para validar movimiento y expresividad.
- Videojuegos y avatares: generar animaciones de personajes a partir de capturas de movimiento, integrables en pipelines de producción con ComfyUI o Diffusers.
- Investigación en generación de vídeo: servir como base para fine-tuning con LoRA (soportado por DiffSynth-Studio) en estudios sobre animación y transferencia de movimiento.
- Educación y formación: crear vídeos demostrativos con instructores digitales que replican movimientos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repo completo ocupa 72,4 GB; la inferencia en FP16 requiere del orden de 35-40 GB de VRAM solo para pesos, más memoria para activaciones y latentes de vídeo.
- GPU recomendadas: A100 80 GB, H100 80 GB para inferencia sin cuantizar; varias RTX 4090 (24 GB) con offload por capas o FP8.
- No cabe en una única GPU de consumo (RTX 4090, 24 GB) sin cuantización u offload; la variante TI2V-5B de la familia sí está diseñada para 4090.
- Opciones de despliegue: Diffusers, ComfyUI (con WanVideoWrapper de Kijai), DiffSynth-Studio (offload por capas, FP8, paralelismo de secuencia).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-Animate-14B | 17,27B totales (14B activos) | Difusión MoE video-to-video | 720p/24fps en variante TI2V; no confirmado en Animate | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B (base) | 14B activos | Difusión MoE image-to-video | 720p | Apache 2.0 | Hugging Face, Diffusers |
| Wan2.2-TI2V-5B | 5B | Difusión híbrida T2V/I2V | 720p/24fps, cabe en RTX 4090 | Apache 2.0 | Hugging Face, Diffusers, ComfyUI |
| Wan2.1 (generación anterior) | No disponible | Difusión | No disponible | Apache 2.0 | Hugging Face, GitHub |

## Limitaciones y advertencias

- Modelo de difusión de vídeo: no procesa texto ni lenguaje, por lo que no aplican evaluaciones de MMLU, HumanEval o GSM8K.
- Riesgo de artefactos y alucinación visual: pueden aparecer inconsistencias de identidad, parpadeos o deformaciones en movimientos complejos; no hay datos publicados sobre tasas de fallo.
- Sesgos: los datos estéticos curados pueden favorecer ciertos estilos cinematográficos y demografías; no se documentan sesgos específicos en la información disponible.
- Idiomas: no disponible; el modelo no genera texto, aunque los prompts suelen estar en inglés o chino.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Wan-AI/Wan2.2-I2V-A14B y las políticas de uso aceptable del proyecto Wan.
- Requisitos de hardware elevados: 72,4 GB de pesos y ~35-40 GB de VRAM en FP16 hacen necesaria cuantización u offload para GPUs de consumo.
- Repositorio redistribuido por un tercero (greeneasta) con 0 likes y 694 descargas; se recomienda verificar la integridad de los pesos frente al repo oficial de Wan-AI.
- No se documentan limitaciones de longitud de vídeo, resolución máxima ni número de frames en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/greeneasta/Wan2.2-Animate-14B
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Paper: https://arxiv.org/abs/2503.20314
- GitHub: https://github.com/Wan-Video/Wan2.2
- Blog: https://wan.video/welcome
- Demo Animate: https://humanaigc.github.io/wan-animate
- Space Animate: https://huggingface.co/spaces/Wan-AI/Wan2.2-Animate
- ModelScope Studio: https://www.modelscope.cn/studios/Wan-AI/Wan2.2-Animate
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- ComfyUI WanVideoWrapper: https://github.com/kijai/ComfyUI-WanVideoWrapper
- Documentación ComfyUI Wan2.2: https://docs.comfy.org/tutorials/video/wan/wan2_2
- Discord: https://discord.gg/AKNgpMK4Yj
