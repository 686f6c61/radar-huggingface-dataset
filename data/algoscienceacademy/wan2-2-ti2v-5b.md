# algoscienceacademy/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo generativo de vídeo de tipo text-image-to-video (TI2V) desarrollado por el equipo Wan del grupo Alibaba, distribuido en el ecosistema Hugging Face bajo el identificador algoscienceacademy/Wan2.2-TI2V-5B. Forma parte de la familia Wan2.2, una actualización mayor de los modelos fundacionales de vídeo de Wan que introduce una arquitectura de mezcla de expertos (MoE) en modelos de difusión para vídeo. Esta variante concreta de 5B parámetros emplea un VAE propio de Wan2.2 con una relación de compresión de 16x16x4, lo que reduce drásticamente el coste computacional y permite generar vídeo a 720P y 24 FPS en una única GPU de consumo como la RTX 4090.

El modelo resuelve el problema de la generación de vídeo de alta definición con un coste de hardware accesible, algo históricamente reservado a clústeres de GPUs. Al integrar tanto text-to-video como image-to-video en un mismo checkpoint, simplifica los flujos de producción frente a tener que desplegar dos modelos separados. La familia Wan2.2 declara mejoras sustanciales respecto a Wan2.1 en volumen de datos de entrenamiento (+65,6 % de imágenes y +83,2 % de vídeos), lo que se traduce en mejor generalización en movimiento, semántica y estética.

Es relevante ahora porque combina licencia Apache 2.0, integración con Diffusers y ComfyUI, y un tamaño (5B) que lo sitúa en el rango de lo desplegable en estaciones de trabajo individuales, manteniendo resolución 720P y 24 FPS. El repositorio ocupa 34,2 GB y se publica con pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo con VAE de alta compresión (16x16x4); la familia Wan2.2 introduce MoE en sus variantes A14B/14B, mientras que esta variante TI2V-5B se describe como modelo de 5B con VAE avanzado |
| Parámetros totales | 5B (según denominación del modelo) |
| Parámetros activos | no disponible (la variante TI2V-5B no se describe como MoE en la información disponible) |
| Longitud de contexto | no disponible (modelo generativo de vídeo; no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusión para generación de vídeo que emplea un VAE de nueva generación (Wan2.2-VAE) con una relación de compresión de 16x16x4. Esta compresión espacial y temporal agresiva reduce el número de tokens latentes a procesar, lo que permite alcanzar 720P a 24 FPS con un presupuesto computacional contenido y ejecutarse en GPUs de consumo. La familia Wan2.2 introduce además una arquitectura MoE en sus variantes mayores (A14B y 14B), donde el proceso de denoising se separa por pasos temporales con expertos especializados, ampliando la capacidad del modelo sin incrementar el coste de cómputo; esta variante TI2V-5B se presenta como un modelo de 5B con el VAE de alta compresión.

En cuanto a los datos de entrenamiento, la model card indica que Wan2.2 se entrenó con un volumen significativamente mayor que Wan2.1, con un +65,6 % de imágenes y un +83,2 % de vídeos. También se menciona la incorporación de datos estéticos curados con etiquetas detalladas de iluminación, composición, contraste y tono de color, lo que habilita un control más preciso del estilo cinematográfico. No se detalla en la información disponible el número exacto de tokens, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 720P y 24 FPS.
- Generación de vídeo a partir de imagen (image-to-video) a 720P y 24 FPS, unificada en el mismo checkpoint TI2V.
- Control de estética cinematográfica mediante etiquetas de iluminación, composición, contraste y tono de color.
- Generación de movimiento complejo, con mejor generalización en movimiento, semántica y estética respecto a Wan2.1.
- Soporte multilingüe de prompts en inglés y chino.
- Integración con Diffusers y ComfyUI para flujos de trabajo de generación.
- Inferencia multi-GPU disponible en el código de referencia del repositorio.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión de entrada arbitraria, audio ni modo de razonamiento explícito.

## Casos de uso

- Previsualización de storyboards para cine y publicidad: el modelo genera clips de 720P a 24 FPS a partir de prompts de texto o de un fotograma clave, lo que permite a equipos creativos iterar sobre la puesta en escena antes del rodaje con un coste de hardware de una sola RTX 4090.
- Generación de vídeo a partir de imagen en producción de contenidos: dado un still de producto o de personaje, el modelo anima la imagen manteniendo coherencia visual, útil para catálogos, redes sociales y campañas.
- Prototipado rápido en investigación en generación de vídeo: al ser un modelo de 5B con licencia Apache 2.0 y pesos safetensors, sirve como base para fine-tuning y experimentación académica sin las barreras de cómputo de modelos de 14B o superiores.
- Creación de material para videojuegos y entornos virtuales: generación de animaciones cortas de referencia, texturas en movimiento o cinemáticas preliminares que luego se refinan en el motor.
- Automatización de contenido para marketing: pipelines que reciben un brief textual y un asset visual y producen variantes de vídeo en 720P para pruebas A/B, aprovechando la integración con Diffusers y ComfyUI.
- Docencia y divulgación sobre modelos generativos: su tamaño contenido y su ejecución en GPU de consumo lo hacen adecuado para talleres prácticos donde se explica el funcionamiento de la difusión para vídeo y el papel del VAE de alta compresión.
- Localización de contenido audiovisual: con soporte de prompts en inglés y chino, se puede emplear para adaptar piezas visuales a mercados de habla inglesa y china generando variaciones controladas por prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica en la información proporcionada; el modelo declara poder ejecutarse en una única GPU de consumo como la RTX 4090 (24 GB de VRAM), lo que sitúa el requisito práctico en el entorno de los 24 GB.
- GPU recomendadas: RTX 4090 para el caso de consumo declarado; para despliegues de mayor throughput, GPUs de centro de datos como A100 o H100, si bien no se detallan cifras de rendimiento específicas.
- ¿Cabe en GPU de consumo? Sí, según la model card, en una RTX 4090.
- Opciones de despliegue: código de inferencia del repositorio oficial Wan2.2 (GitHub), integración con Diffusers, integración con ComfyUI, y descarga vía huggingface-cli o modelscope-cli. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card lo describe como uno de los modelos 720P@24fps más rápidos disponibles, sin cifras concretas.
- Requisito de software: torch >= 2.4.0 según las instrucciones de instalación.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / FPS | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720P @ 24 FPS | T2V + I2V unificado | Apache 2.0 | Hugging Face y ModelScope |
| Wan2.2-T2V-A14B | A14B (MoE) | 480P y 720P | Text-to-video | Apache 2.0 (según familia Wan2.2) | Hugging Face y ModelScope |
| Wan2.2-I2V-A14B | A14B (MoE) | 480P y 720P | Image-to-video | Apache 2.0 (según familia Wan2.2) | Hugging Face y ModelScope |

La comparativa se limita a las variantes de la propia familia Wan2.2 documentadas en la información disponible; no se dispone de datos de benchmarks ni de especificaciones de modelos competidores de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos web a gran escala, es esperable heredar sesgos de representación, pero no se detallan.
- Riesgo de alucinación visual: como modelo generativo, puede producir movimiento, físicas o detalles inconsistentes con el prompt; no se aportan métricas de fidelidad.
- Limitaciones de idioma: los prompts solo están soportados en inglés y chino según la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del repositorio espejo de terceros (algoscienceacademy) frente al repositorio oficial Wan-AI, ya que este último es la fuente canónica.
- Caveat de producción: el repositorio listado tiene 0 descargas y 0 likes y está alojado por un tercero; para uso en producción se recomienda descargar los pesos desde el repositorio oficial Wan-AI/Wan2.2-TI2V-5B.
- Requisito de hardware: aunque se declara ejecutable en RTX 4090, el tamaño del repositorio (34,2 GB) y la generación a 720P implican tiempos de inferencia y consumo de VRAM considerables; no se aportan cifras de latencia.
- Sin datos de benchmarks: no hay métricas publicadas en la información disponible para validar la calidad frente a alternativas.

## Enlaces

- Hugging Face (repositorio listado): https://huggingface.co/algoscienceacademy/Wan2.2-TI2V-5B
- Hugging Face oficial del modelo: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub oficial Wan2.2: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web de Wan: https://wan.video
- Blog de Wan: https://wan.video/welcome
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
