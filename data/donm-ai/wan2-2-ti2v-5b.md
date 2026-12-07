# Donm-ai/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusión para generación de vídeo a partir de texto e imagen (text-to-video e image-to-video en un mismo checkpoint), desarrollado por el equipo Wan del grupo Alibaba. Se trata de la variante compacta de 5.000 millones de parámetros de la familia Wan2.2, publicada junto a los modelos MoE de 14B (T2V-A14B e I2V-A14B). Este repositorio concreto es una réplica alojada por el usuario Donm-ai del checkpoint oficial Wan-AI/Wan2.2-TI2V-5B.

La innovación principal de esta variante es su VAE de alta compresión, con un factor de compresión de 16x16x4, que reduce drásticamente el coste computacional del proceso de difusión y permite generar vídeo a 720p y 24 fps en una única GPU de consumo como la RTX 4090. Frente a Wan2.1, la familia Wan2.2 se entrenó con un 65,6 % más de imágenes y un 83,2 % más de vídeos, lo que mejora la generalización en movimiento, semántica y estética.

El modelo está pensado para investigadores y desarrolladores que necesitan generación de vídeo de alta definición con requisitos de hardware moderados, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Es relevante ahora porque combina resolución 720p, 24 fps y despliegue en hardware de consumo, un equilibrio poco habitual entre los modelos de vídeo abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (modelo de vídeo generativo) con VAE de alta compresión 16x16x4; la familia Wan2.2 introduce arquitectura MoE en los modelos de 14B, no en esta variante de 5B |
| Parametros totales | 5.000 millones (5B) |
| Parametros activos | no disponible (la variante TI2V-5B no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; genera clips de vídeo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers / wan2.2) |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusión para vídeo que unifica las tareas de text-to-video e image-to-video en un único checkpoint. Su elemento diferencial es el VAE Wan2.2-VAE, con un ratio de compresión de 16x16x4, que comprime mucho más la señal espacio-temporal que los VAE habituales y reduce el número de tokens latentes que debe procesar el denoiser, lo que abarata la inferencia y permite alcanzar 720p a 24 fps en hardware de consumo.

La familia Wan2.2 incorpora en sus modelos grandes una arquitectura Mixture-of-Experts que separa el proceso de denoising por pasos temporales con expertos especializados, ampliando la capacidad total sin aumentar el coste computacional por paso; esta innovación se aplica a los modelos A14B y 14B, mientras que la variante TI2V-5B aquí descrita es un modelo denso de 5B. El entrenamiento se realizó sobre un corpus notablemente ampliado respecto a Wan2.1 (+65,6 % de imágenes y +83,2 % de vídeos) e incluyó datos estéticos etiquetados con detalle (iluminación, composición, contraste, tono de color), lo que permite un control más preciso del estilo cinematográfico. No se detallan en la información disponible el número exacto de tokens, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 720p y 24 fps.
- Generación de vídeo a partir de una imagen (image-to-video) a 720p y 24 fps.
- Generación unificada text-image-to-video en un único modelo de 5B.
- Control de estética cinematográfica mediante datos etiquetados (iluminación, composición, contraste, tono).
- Generación de movimiento complejo, con mejor generalización en movimiento, semántica y estética que Wan2.1.
- Soporte multilingüe de prompts en inglés y chino.
- Integración con ComfyUI y Diffusers.
- Inferencia multi-GPU documentada para los modelos de la familia; el 5B está pensado para ejecutarse en una sola GPU de consumo.

## Casos de uso

- Prototipado rápido de vídeo publicitario: generar clips de 720p a 24 fps a partir de un prompt de texto para validar conceptos creativos antes de producir con equipos profesionales, gracias a que el modelo cabe en una RTX 4090.
- Animación de imágenes fijas para redes sociales: usar la modalidad image-to-video para dar movimiento a fotografías de producto o ilustraciones y publicar clips listos para plataformas sociales.
- Previsualización de storyboards en cine y animación: convertir descripciones de escena en vídeo preliminar con control de iluminación y composición para revisar el ritmo y la puesta en escena.
- Generación de material para videojuegos y entornos virtuales: producir clips de fondo, cinemáticas o texturas animadas a 720p que se integren en motores como Unreal o Unity.
- Investigación en generación de vídeo: servir como base de 5B accesible para experimentar con VAE de alta compresión, técnicas de difusión y evaluación de modelos, al estar disponible bajo Apache 2.0.
- Creación de contenido educativo y divulgativo: generar visualizaciones animadas de conceptos a partir de texto o de una imagen de referencia, con coste de hardware contenido.
- Automatización de pipelines de contenido en ComfyUI o Diffusers: integrar la generación de vídeo en flujos de trabajo por lotes para producir variantes de un mismo concepto con distintos estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que la familia Wan2.2 alcanza un rendimiento "TOP" entre modelos abiertos y cerrados, y que el TI2V-5B es uno de los modelos 720p a 24 fps más rápidos disponibles, pero no se proporcionan cifras concretas (FVD, VBench u otras métricas) en la información facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está diseñado para ejecutarse en una única GPU de consumo como la RTX 4090 (24 GB de VRAM).
- GPU recomendadas: RTX 4090 para el caso de consumo; para los modelos de la familia de mayor tamaño (A14B, 14B) se documenta inferencia multi-GPU.
- Cabe en GPU de consumo: sí, según la model card, en tarjetas del nivel de la RTX 4090.
- Opciones de despliegue: repositorio oficial Wan2.2 en GitHub (requiere torch >= 2.4.0), integración con ComfyUI, integración con Diffusers, descarga vía huggingface-cli o modelscope-cli.
- Latencia y throughput estimados: no disponible; la model card solo indica que es uno de los modelos 720p a 24 fps más rápidos, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720p / 24 fps | no aplica | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE, A14B) | 480p y 720p | no aplica | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE, A14B) | 480p y 720p | no aplica | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible en la informacion | no disponible | no aplica | Apache 2.0 (segun la familia Wan) | GitHub Wan-Video/Wan2.1 |

Los datos de modelos externos a la familia Wan (por ejemplo, otros generadores de vídeo abiertos) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una réplica no oficial: el repositorio Donm-ai/Wan2.2-TI2V-5B replica el checkpoint oficial Wan-AI/Wan2.2-TI2V-5B; para producción conviene usar el repositorio oficial del autor.
- Sesgos conocidos: no se documentan en la información disponible; los modelos de difusión entrenados con datos a gran escala pueden reproducir sesgos de representación.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir artefactos, incoherencias temporales o contenido que no se corresponde con el prompt.
- Limitaciones de idioma: los prompts están soportados en inglés y chino; no se garantiza un rendimiento equivalente en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del repositorio oficial y las dependencias (torch, diffusers, ComfyUI).
- Requisitos de hardware: aunque cabe en una RTX 4090, la generación de vídeo 720p a 24 fps sigue siendo intensiva en VRAM y tiempo; no se han publicado cifras de latencia.
- No se han publicado benchmarks cuantitativos en la información disponible, lo que dificulta una evaluación objetiva frente a alternativas.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/Donm-ai/Wan2.2-TI2V-5B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio en GitHub: https://github.com/Wan-Video/Wan2.2
- ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog oficial: https://wan.video/welcome
- Sitio web: https://wan.video
- Discord: https://discord.gg/AKNgpMK4Yj
- Repositorio Wan2.1 en GitHub: https://github.com/Wan-Video/Wan2.1
