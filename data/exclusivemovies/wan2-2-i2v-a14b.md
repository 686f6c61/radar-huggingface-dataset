# ExclusiveMovies/Wan2.2-I2V-A14B

## Resumen

ExclusiveMovies/Wan2.2-I2V-A14B es un fine-tune del modelo de difusión de vídeo Wan2.2-I2V-A14B desarrollado originalmente por Wan-AI (Alibaba), publicado por el usuario ExclusiveMovies bajo una licencia propietaria denominada "proprietary-exclusive-movies-ltd". El modelo resuelve la tarea de generación de vídeo a partir de una imagen (image-to-video, I2V), produciendo clips coherentes con la imagen de entrada en resoluciones de 480P y 720P.

Se trata de un modelo de difusión de vídeo con arquitectura Mixture-of-Experts (MoE) que separa el proceso de eliminación de ruido entre expertos especializados según el paso temporal, lo que amplía la capacidad del modelo manteniendo el coste computacional. El repositorio tiene un tamaño de 126,2 GB en formato safetensors y está etiquetado con la librería `wan2.2` y el pipeline `image-to-video`.

Es relevante ahora porque Wan2.2 representa la integración de MoE en modelos de difusión de vídeo, con mejoras en estética cinematográfica y generación de movimiento complejo respecto a Wan2.1, y porque este fine-tune concreto introduce una licencia propietaria que restringe su uso, lo que obliga a los desarrolladores a evaluar cuidadosamente los términos antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con Mixture-of-Experts (MoE) |
| Parametros totales | 14B (según nomenclatura A14B) |
| Parametros activos | No disponible (el número exacto de expertos activos por paso no se detalla en la información proporcionada) |
| Longitud de contexto | No aplica / no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se detallan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | proprietary-exclusive-movies-ltd (licencia "other" propietaria) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de difusión de vídeo Wan2.2, que incorpora un esquema Mixture-of-Experts (MoE) en el que el proceso de denoising se reparte entre expertos especializados a lo largo de los pasos temporales. Esta separación permite aumentar la capacidad total del modelo (14B de parámetros en la variante A14B) sin incrementar proporcionalmente el coste computacional por paso de inferencia.

Según la model card del modelo base, Wan2.2 se entrenó con un 65,6 % más de imágenes y un 83,2 % más de vídeos que Wan2.1, e incorpora datos estéticos curados con etiquetas detalladas de iluminación, composición, contraste y tono de color para un control más preciso del estilo cinematográfico. La variante I2V-A14B está diseñada específicamente para generación de vídeo a partir de imagen, con soporte para 480P y 720P, y con mejoras en estabilidad del vídeo sintetizado y reducción de movimientos de cámara irreales. No se detalla en la información proporcionada si el fine-tune de ExclusiveMovies añade datos o técnicas de entrenamiento adicionales (RLHF, DPO, etc.), ni el número exacto de tokens o clips de entrenamiento.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) en resoluciones de 480P y 720P.
- Generación de movimiento complejo y coherente con la imagen de entrada.
- Control de estética cinematográfica (iluminación, composición, contraste, tono de color) gracias a los datos etiquetados del modelo base.
- Soporte para escenas estilizadas diversas y reducción de movimientos de cámara irreales.
- Idiomas de prompts: inglés y chino.
- Compatibilidad con las integraciones del modelo base: Diffusers, ComfyUI y el repositorio oficial Wan2.2.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio, al tratarse de un modelo de generación de vídeo.

## Casos de uso

- Publicidad y marketing: generar clips de producto animados a partir de una fotografía fija, aprovechando la resolución 720P y el control estético para piezas de campaña.
- Creación de contenido para redes sociales: animar imágenes clave en vídeos cortos con movimiento de cámara controlado, reduciendo la necesidad de rodaje.
- Previsualización cinematográfica (previz): convertir storyboards o fotogramas fijos en secuencias de movimiento para validar planos antes de la producción.
- Efectos visuales en postproducción: animar fotografías de archivo o elementos fijos de una escena para integrarlos en una secuencia existente.
- Prototipado de videojuegos y animación: generar animaciones de referencia a partir de arte conceptual para testear timing y movimiento.
- Educación y documentación: animar diagramas o ilustraciones técnicas para explicar procesos de forma dinámica.
- Evaluación de pipelines de generación de vídeo: usar el modelo como referencia en comparativas de calidad, ya que el modelo base Wan2.2 ha sido reportado como de rendimiento TOP entre modelos abiertos y cerrados según la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 126,2 GB en safetensors, correspondiente a los pesos del modelo MoE de 14B; la VRAM necesaria para inferencia dependerá de la cuantización y del número de pasos, pero no se proporciona una cifra exacta.
- El modelo base Wan2.2 se ha integrado en Diffusers, ComfyUI y el repositorio oficial Wan2.2, lo que ofrece varias opciones de despliegue.
- La model card del modelo base menciona que la variante TI2V-5B puede ejecutarse en GPUs de consumo como la RTX 4090; para la variante I2V-A14B no se indica explícitamente si cabe en GPU de consumo, por lo que se recomienda hardware de mayor VRAM (A100, H100 o similar) aunque no se dispone de datos concretos en la información proporcionada.
- No se proporcionan cifras de latencia ni throughput para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMovies/Wan2.2-I2V-A14B | 14B (MoE) | No aplica | No disponible | proprietary-exclusive-movies-ltd | Hugging Face (94 descargas) |
| Wan-AI/Wan2.2-I2V-A14B | 14B (MoE) | No aplica | Reportado como TOP entre modelos abiertos y cerrados según la model card | Licencia del modelo base (no detallada en la información proporcionada) | Hugging Face y ModelScope |
| Wan2.2-TI2V-5B | 5B | No aplica | 720P@24fps, ejecutable en RTX 4090 | Licencia del modelo base | Hugging Face y ModelScope |

El fine-tune de ExclusiveMovies hereda la arquitectura y capacidades del modelo base Wan-AI/Wan2.2-I2V-A14B, pero sustituye la licencia por una licencia propietaria, lo que limita su uso comercial y su redistribución. No se dispone de información sobre mejoras de rendimiento específicas de este fine-tune frente al modelo base.

## Limitaciones y advertencias

- Licencia propietaria "proprietary-exclusive-movies-ltd": restringe el uso comercial y la redistribución; es imprescindible revisar los términos completos antes de cualquier uso en producción.
- El modelo base tiene una licencia "other" no detallada en la información proporcionada; el fine-tune añade una capa de restricción adicional.
- Riesgo de alucinación visual (artefactos, movimientos irreales) inherente a los modelos de difusión de vídeo, aunque la model card indica mejoras en estabilidad respecto a Wan2.1.
- Soporte de idiomas limitado a inglés y chino para los prompts.
- No se documentan datos de entrenamiento específicos del fine-tune, por lo que no se puede evaluar el posible sesgo introducido por ExclusiveMovies.
- El tamaño del repositorio (126,2 GB) exige infraestructura de almacenamiento y ancho de banda considerables.
- Las descargas son muy bajas (94) y no hay likes, lo que indica una validación comunitaria mínima.
- La fecha de creación es 2026-12-13, por lo que es un modelo muy reciente con poca trayectoria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/Wan2.2-I2V-A14B
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio oficial Wan: https://wan.video
- Blog: https://wan.video/welcome
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Diffusers I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Documentación ComfyUI: https://docs.comfy.org/tutorials/video/wan/wan2_2
- Discord: https://discord.gg/AKNgpMK4Yj
