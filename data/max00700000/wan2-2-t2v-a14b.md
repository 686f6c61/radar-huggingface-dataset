# max00700000/Wan2.2-T2V-A14B

## Resumen

Wan2.2-T2V-A14B es un modelo de difusión texto-a-vídeo desarrollado por el equipo Wan (Alibaba) y distribuido a través del ecosistema Hugging Face. Se trata de la variante Text-to-Video de la familia Wan2.2, presentada en julio de 2025 como una actualización mayor de los modelos fundacionales Wan2.1. El modelo genera vídeos de 5 segundos a resoluciones de 480P y 720P a partir de descripciones textuales, e incorpora una arquitectura de mezcla de expertos (MoE) aplicada por primera vez a un modelo de difusión de vídeo.

La innovación principal reside en separar el proceso de eliminación de ruido (denoising) por pasos temporales con expertos especializados, lo que amplía la capacidad total del modelo manteniendo el coste computacional constante. Además, Wan2.2 introduce datos estéticos etiquetados (iluminación, composición, contraste, tono de color) que permiten un control más preciso del estilo cinematográfico, y se entrena sobre un volumen significativamente mayor de imágenes (+65,6 %) y vídeos (+83,2 %) respecto a Wan2.1.

El repositorio corresponde a una republicación del modelo original bajo el identificador `max00700000/Wan2.2-T2V-A14B`, con licencia Apache 2.0 y un tamaño de 126,2 GB en safetensors. Es relevante para desarrolladores e investigadores que necesitan generación de vídeo de código abierto con calidad cinematográfica y control estético, sin depender de APIs comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con mezcla de expertos (MoE) por pasos temporales |
| Parametros totales | 14B (denominación A14B) |
| Parametros activos | no disponible (MoE con expertos especializados por timestep; número de activos no especificado) |
| Longitud de contexto | no disponible (generación de clips de 5 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en lenguaje natural; idiomas no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers / wan2.2) |
| Resoluciones | 480P y 720P |
| Duración de vídeo | 5 segundos |
| FPS | no disponible para este modelo (el TI2V-5B soporta 24 fps) |
| Tamaño del repo | 126,2 GB |
| Pipeline | text-to-video |

## Arquitectura y entrenamiento

Wan2.2-T2V-A14B emplea una arquitectura de difusión de vídeo con mezcla de expertos (MoE). A diferencia de los MoE clásicos en transformers de lenguaje, aquí la separación por expertos se aplica al proceso de denoising a lo largo de los pasos temporales: distintos expertos especializados se encargan de rangos de timesteps, lo que incrementa la capacidad total del modelo sin aumentar el coste computacional por paso. El modelo se denomina A14B, lo que indica 14 mil millones de parámetros en la configuración de referencia.

El entrenamiento incorpora un conjunto de datos estéticos curado con etiquetas detalladas de iluminación, composición, contraste y tono de color, lo que habilita la generación con estilo cinematográfico controlable. Respecto a Wan2.1, el corpus de entrenamiento crece un 65,6 % en imágenes y un 83,2 % en vídeos, mejorando la generalización en movimiento, semántica y estética. No se detalla en la información disponible el número exacto de tokens de vídeo, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO. La integración con Diffusers y ComfyUI está confirmada en la hoja de ruta del proyecto.

## Capacidades

- Generación de vídeo texto-a-vídeo a 480P y 720P con clips de 5 segundos.
- Control estético cinematográfico mediante etiquetas de iluminación, composición, contraste y tono de color.
- Generación de movimiento complejo, con mejor generalización en semántica y dinámica que Wan2.1.
- Integración con Diffusers y ComfyUI para flujos de trabajo de difusión.
- Inferencia multi-GPU disponible en el código de inferencia oficial.
- Soporte de prompt extension (extensión de prompts) en el pipeline de generación.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito, al tratarse de un modelo generativo de vídeo y no de un LLM.

## Casos de uso

- Producción de vídeo publicitario: generación de clips de 5 segundos a 720P con control de iluminación y composición para prototipos creativos y storyboards, gracias a las etiquetas estéticas del entrenamiento.
- Previsualización cinematográfica: creación rápida de planos de referencia con tono de color y contraste ajustables antes del rodaje, reduciendo costes de preproducción.
- Generación de contenido para redes sociales: clips cortos verticales u horizontales a partir de descripciones textuales, con la ventana de 5 segundos adecuada para formatos de vídeo breve.
- Investigación en difusión de vídeo: el modelo sirve como base para estudiar arquitecturas MoE aplicadas a difusión, al ser uno de los primeros de código abierto en este enfoque.
- Automatización de pipelines de marketing: integración vía Diffusers o ComfyUI para generar variaciones de vídeo a partir de plantillas de prompt en lotes.
- Creación de material educativo: generación de animaciones explicativas cortas a 480P para inserción en presentaciones o cursos, con coste controlado.
- Pruebas de concepto en estudios de animación: generación de movimiento complejo para validar secuencias antes de la animación definitiva, aprovechando la mejora en generalización de movimiento frente a Wan2.1.

## Benchmarks y rendimiento

La model card menciona que, en el benchmark propietario Wan-Bench 2.0, el modelo supera a los principales modelos comerciales en la mayoría de las dimensiones clave de evaluación. Sin embargo, no se proporcionan cifras numéricas concretas (MMLU, FVD, CLIP score u otras métricas) en la información disponible.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| Wan-Bench 2.0 | Superior a modelos comerciales líderes en la mayoría de dimensiones (sin cifras) | No se aportan números |
| Otras métricas (FVD, CLIP, etc.) | no disponible | no disponible |

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 126,2 GB en safetensors, lo que requiere múltiples GPU para carga completa en precisión nativa.
- GPU recomendadas: el código oficial soporta inferencia multi-GPU; se requieren configuraciones con varias GPU de datacenter (A100, H100) para el modelo A14B a 720P.
- Consumer GPU: el modelo A14B no está pensado para GPU de consumo; la variante TI2V-5B de la misma familia sí se indica como ejecutable en una RTX 4090 a 720P y 24 fps.
- Opciones de despliegue: Diffusers, ComfyUI, código de inferencia oficial del repositorio GitHub de Wan2.2; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI (no aplicables a difusión de vídeo en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B | 14B (MoE) | 480P / 720P | 5 s | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720P a 24 fps | no disponible | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, GitHub |
| Wan2.2-I2V-A14B | 14B (MoE) | 480P / 720P | no disponible | Apache 2.0 | Hugging Face, ModelScope |

La comparativa se limita a la propia familia Wan, ya que la información proporcionada no incluye datos de modelos competidores de otros desarrolladores (por ejemplo, modelos de vídeo abiertos o comerciales) con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los modelos de difusión entrenados con datos web pueden heredar sesgos de representación.
- Riesgo de alucinación visual: como modelo generativo, puede producir artefactos, incoherencias temporales o movimientos no realistas, especialmente en escenas complejas.
- Limitaciones de idioma: los idiomas soportados no están declarados; el rendimiento con prompts en idiomas distintos del inglés no está garantizado.
- Duración limitada: los clips generados son de 5 segundos, lo que restringe casos de uso que requieran secuencias más largas sin concatenación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del repositorio original y de los pesos distribuidos por terceros.
- Republicación de terceros: este repositorio (`max00700000`) no es el oficial de Wan-AI; conviene verificar la integridad de los pesos frente al repositorio canónico.
- Requisitos de hardware elevados: el tamaño de 126,2 GB y la necesidad de multi-GPU limitan el despliegue en entornos con recursos modestos.
- Sin datos de benchmarks numéricos: la ausencia de métricas verificables dificulta la comparación objetiva con alternativas.

## Enlaces

- Hugging Face (republicación): https://huggingface.co/max00700000/Wan2.2-T2V-A14B
- Hugging Face (oficial): https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-T2V-A14B
- GitHub: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog: https://wan.video/welcome
- Sitio web: https://wan.video
- Discord: https://discord.gg/AKNgpMK4Yj
- Hugging Face organización Wan-AI: https://huggingface.co/Wan-AI/
