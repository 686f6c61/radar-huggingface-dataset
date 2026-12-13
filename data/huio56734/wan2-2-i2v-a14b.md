# Huio56734/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de difusión para generación de vídeo a partir de imagen (image-to-video, I2V) desarrollado por el equipo Wan (Alibaba). Forma parte de la familia Wan2.2, una actualización mayor de los modelos fundacionales de vídeo Wan2.1, e introduce una arquitectura de mezcla de expertos (MoE) en el ámbito de los modelos de difusión de vídeo, separando el proceso de eliminación de ruido en distintos expertos especializados por tramos de timesteps. El modelo soporta resoluciones de 480P y 720P y está pensado para síntesis de vídeo más estable, con menor movimiento de cámara irreal y mejor soporte de escenas estilizadas.

El repositorio corresponde a una copia subida por el usuario Huio56734 del modelo oficial de Wan-AI, con licencia Apache 2.0 y pesos en formato safetensors. El tamaño del repositorio es de 126,2 GB, coherente con un modelo de 14B parámetros en precisión completa. La model card destaca que la familia Wan2.2 se entrenó con un 65,6 % más de imágenes y un 83,2 % más de vídeos que Wan2.1, lo que mejora la generalización en movimiento, semántica y estética.

La relevancia actual del modelo radica en que combina capacidad de generación cinematográfica controlable (con etiquetas detalladas de iluminación, composición, contraste y tono de color) con una arquitectura MoE que amplía la capacidad total sin incrementar proporcionalmente el coste computacional por paso. Está integrado en Diffusers y ComfyUI, lo que facilita su adopción en flujos de trabajo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con Mixture-of-Experts (MoE) por tramos de timesteps |
| Parámetros totales | 14B (denominación A14B) |
| Parámetros activos | no disponible (MoE con expertos especializados por timestep; número exacto de activos no especificado) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ventana temporal de vídeo no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers / wan2.2) |

## Arquitectura y entrenamiento

Wan2.2-I2V-A14B emplea una arquitectura de difusión de vídeo con mezcla de expertos. La innovación principal es la separación del proceso de eliminación de ruido en distintos expertos especializados según el tramo de timesteps, lo que amplía la capacidad global del modelo manteniendo el mismo coste computacional por paso. El modelo está diseñado específicamente para image-to-video, tomando una imagen de entrada y generándole movimiento coherente a 480P o 720P, con una mejora explícita en la estabilidad del vídeo resultante y en la reducción de movimientos de cámara irreales respecto a versiones anteriores.

En cuanto al entrenamiento, la model card indica que Wan2.2 se entrenó sobre un conjunto de datos significativamente mayor que Wan2.1, con un 65,6 % más de imágenes y un 83,2 % más de vídeos. Además, se incorporaron datos estéticos cuidadosamente curados con etiquetas detalladas de iluminación, composición, contraste y tono de color, lo que permite un control más preciso del estilo cinematográfico. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de difusión). La familia incluye también un VAE propio (Wan2.2-VAE) con ratio de compresión 16×16×4, empleado en el modelo TI2V-5B, aunque no se especifica si el I2V-A14B usa exactamente ese mismo VAE.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video) en resoluciones de 480P y 720P.
- Síntesis de movimiento complejo y coherente, con especial énfasis en la estabilidad y la reducción de movimientos de cámara irreales.
- Generación con estética cinematográfica controlable mediante etiquetas de iluminación, composición, contraste y tono de color.
- Soporte de escenas estilizadas diversas, según indica la model card.
- Idiomas de prompting: inglés (en) y chino (zh).
- Integración con Diffusers y ComfyUI para flujos de trabajo de generación.
- Soporte de inferencia multi-GPU (código de inferencia multi-GPU incluido en el repositorio oficial).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión general o audio; se trata de un modelo generativo de vídeo, no de un LLM.

## Casos de uso

- Previsualización de storyboards animados: a partir de un fotograma clave o ilustración, el modelo genera un clip de vídeo que permite validar movimiento, ritmo y composición antes de producir la animación final, gracias a su soporte de 480P y 720P.
- Publicidad y marketing: animación de imágenes de producto o escenas estáticas para generar vídeos promocionales con control estético (iluminación, tono de color) mediante las etiquetas de estilo incluidas en el entrenamiento.
- Creación de contenido para redes sociales: conversión de imágenes fijas en clips cortos con movimiento realista, aprovechando la estabilidad de cámara que el modelo prioriza.
- Animación de ilustraciones y arte conceptual: el soporte de escenas estilizadas permite animar personajes o entornos de estilo no fotorrealista sin perder coherencia.
- Prototipado en estudios de VFX y animación: generación rápida de referencias de movimiento para secuencias, integrable en ComfyUI dentro de pipelines de previsualización.
- Investigación en generación de vídeo: el modelo sirve como base para experimentación académica con arquitecturas MoE en difusión, con pesos abiertos y licencia Apache 2.0 que facilita la reproducción de resultados.
- Educación y divulgación: creación de material audiovisual animado a partir de diagramas o imágenes estáticas, con control de estilo para mantener una estética consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card afirma que Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models", pero no se proporcionan cifras concretas (VBench, FVD, etc.) en el material facilitado, por lo que no se presentan datos comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 126,2 GB, lo que sugiere pesos en precisión completa (BF16/FP32) para un modelo de 14B; la inferencia requerirá múltiples GPU o cuantización para caber en memoria reducida.
- GPU recomendadas: no especificadas en la información disponible para el modelo A14B. El modelo hermano TI2V-5B se describe como ejecutable en tarjetas de consumo como la RTX 4090; para el A14B se recomienda consultar el repositorio oficial.
- ¿Cabe en GPU de consumo? No confirmado para el A14B; el modelo de 5B de la familia sí está pensado para 4090.
- Opciones de despliegue: Diffusers, ComfyUI y el código de inferencia oficial del repositorio Wan-Video/Wan2.2 (con soporte multi-GPU). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo en la mayoría de casos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-I2V-A14B | 14B (MoE) | 480P / 720P | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P / 720P | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720P @ 24 fps | Apache 2.0 | Hugging Face, ModelScope, ejecutable en RTX 4090 |
| Wan2.1 (generación anterior) | no disponible | no disponible | Apache 2.0 | Hugging Face, GitHub |

No se dispone en la información proporcionada de datos de rendimiento comparativo (métricas) frente a estos u otros modelos de image-to-video, por lo que la comparación se limita a parámetros, resolución, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como modelo entrenado con datos web a gran escala, es probable que herede sesgos de representación, pero no se detallan.
- Riesgo de alucinación: en el contexto de generación de vídeo, puede producir movimiento o detalles inconsistentes con la imagen de entrada; la model card afirma reducir movimientos de cámara irreales, pero no elimina el riesgo por completo.
- Limitaciones de idioma: el prompting está soportado en inglés y chino; no se garantiza buen rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, esta copia concreta es un reupload de un usuario tercero (Huio56734), por lo que se recomienda usar el repositorio oficial de Wan-AI para garantizar integridad y soporte.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y fue subido por un usuario no oficial; verificar los pesos antes de usarlos en producción. El tamaño de 126,2 GB implica requisitos de almacenamiento y ancho de banda considerables.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta la planificación de capacidad sin pruebas propias.

## Enlaces

- Repositorio Hugging Face (copia): https://huggingface.co/Huio56734/Wan2.2-I2V-A14B
- Repositorio oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Versión Diffusers oficial: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub: https://github.com/Wan-Video/Wan2.2
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog: https://wan.video/welcome
- Sitio web: https://wan.video
- Discord: https://discord.gg/AKNgpMK4Yj
- Documentación ComfyUI (EN): https://docs.comfy.org/tutorials/video/wan/wan2_2
- Documentación ComfyUI (CN): https://docs.comfy.org/zh-CN/tutorials/video/wan/wan2_2
