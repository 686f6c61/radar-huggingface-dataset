# GmanDude/wan2.2-Remix

## Resumen

Wan2.2-Remix es un modelo de generación de vídeo (texto a vídeo e imagen a vídeo) publicado por el usuario GmanDude en Hugging Face, derivado mediante fine-tuning y fusión de los modelos Wan-AI/Wan2.1-T2V-14B y Wan-AI/Wan2.1-I2V-14B, con componentes adicionales de la familia Wan 2.2 (Lightning y repackaging de Comfy-Org). El modelo se presenta como una herramienta de investigación y creación orientada a generar clips cinematográficos cortos con énfasis en dinámica humana, movimiento realista y consistencia de escena, sin necesidad de configurar LoRA adicionales.

El repositorio ocupa 314,4 GB, lo que refleja la inclusión de varios componentes de difusión en precisión fp16 y fp8 (modelo de alto ruido T2V, modelo de alto ruido I2V y modelo de bajo ruido). La model card indica que incorpora capacidades NSFW de forma nativa y que se distribuye bajo licencia "other", además de estar marcado con la etiqueta `not-for-all-adult-audiences` en los metadatos de Hugging Face.

Es relevante ahora porque combina el ecosistema Wan 2.1/Wan 2.2 con aceleración de inferencia (Lightning, 4 pasos) y flujos de trabajo listos para ComfyUI, lo que reduce la barrera de despliegue local para generación de vídeo de alta resolución, aunque con requisitos de hardware considerables. El modelo se encuentra en estado beta según su autor y no dispone de pipeline declarado ni de métricas de rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (familia Wan 2.1/2.2), con componentes de alto y bajo ruido; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | No disponible (los modelos base Wan2.1 T2V/I2V son de 14B; el repositorio combina varios componentes) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 y fp8 (componentes cuantizados a fp8 según la model card) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible de forma explícita; el repositorio contiene archivos de modelos de difusión para ComfyUI (típicamente safetensors, no confirmado) |

## Arquitectura y entrenamiento

La información disponible indica que Wan2.2-Remix se construye a partir de varios componentes de difusión: un modelo de alto ruido para texto a vídeo basado en Lightx2v Wan2.2 Lightning (versión dyno, cuantizada a fp8), un modelo de alto ruido para imagen a vídeo proveniente del repackaging de Comfy-Org para Wan 2.2 (fp16, cuantizado a fp8) y un modelo de bajo ruido del mismo repackaging. Los modelos base declarados son Wan-AI/Wan2.1-T2V-14B y Wan-AI/Wan2.1-I2V-14B, lo que sitúa la escala de parámetros en torno a 14B por componente, aunque el repositorio combina varios.

El entrenamiento incluye la fusión de datos de LoRA de movimiento de código abierto y un refinamiento del entrenamiento de poses para mejorar el realismo, la precisión anatómica y la diversidad de gestos. El changelog de la versión I2V v3.0 menciona la incorporación de VBVR LoRA para mejorar la comprensión espacial y la consistencia de escena, así como una optimización con UnifiedReward. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Generación de vídeo a partir de texto (T2V): creación de clips cortos cinematográficos con movimiento realista y consistencia de escena.
- Generación de vídeo a partir de imagen (I2V): animación de imágenes de entrada manteniendo la coherencia visual.
- Dinámica humana mejorada: énfasis en movimiento corporal realista, precisión anatómica y diversidad de gestos gracias al entrenamiento de poses y a LoRA de movimiento.
- Generación NSFW nativa: la model card indica que el modelo incluye capacidades NSFW sin necesidad de LoRA adicional.
- Compatibilidad con lightx2v: integración directa con el ecosistema de aceleración Lightning, incluyendo variantes de 4 pasos.
- Flujos de trabajo para ComfyUI: los componentes están empaquetados para su uso en ComfyUI y en flujos online (RunningHub).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step ni soporte multilingüe explícito.

## Casos de uso

- Producción de vídeo creativo y artístico: el modelo genera clips cinematográficos cortos a partir de prompts de texto, adecuado para artistas que necesitan prototipar ideas visuales sin configurar LoRA adicionales.
- Animación de ilustraciones y fotografías: mediante el modo I2V, se pueden animar imágenes estáticas manteniendo la consistencia de escena, útil para creadores de contenido en redes sociales.
- Previsualización de storyboards: equipos de producción pueden generar versiones animadas rápidas de escenas antes de rodar, aprovechando la coherencia de movimiento y la dinámica humana.
- Generación de contenido para publicaciones: creación de clips cortos para marketing o divulgación, con la ventaja de integrarse en flujos de ComfyUI y en plataformas online como RunningHub.
- Investigación en generación de vídeo: el modelo sirve como base para experimentar con fusión de LoRA, entrenamiento de poses y optimización con UnifiedReward, dado su carácter de modelo de investigación en beta.
- Creación de contenido para adultos: la model card indica capacidades NSFW nativas, orientadas a creadores que trabajan en ese nicho y que necesitan generar vídeo sin LoRA adicional, siempre que cumplan con la licencia y la normativa aplicable.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: la disponibilidad de componentes en fp8 y la integración con Lightning permiten inferencia acelerada en entornos con 48 GB de VRAM o superiores, según los flujos promocionados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio de 314,4 GB incluye múltiples componentes en fp16 y fp8, por lo que la inferencia requiere cargar selectivamente los modelos de alto y bajo ruido. Los flujos promocionados por el autor mencionan GPUs de 48 GB.
- GPU recomendadas: el autor promociona el uso en GPUs de 48 GB (por ejemplo, A6000, RTX 6000 Ada o similares); no se detallan modelos concretos como A100 u H100 en la información disponible.
- ¿Cabe en GPU consumer? No se confirma; los componentes de 14B en fp8 pueden requerir más de 24 GB de VRAM, por lo que las RTX 4090 (24 GB) podrían ser insuficientes para el conjunto completo, aunque no hay datos oficiales.
- Opciones de despliegue: ComfyUI (con repackaging de Comfy-Org), lightx2v, y flujos online en RunningHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de difusión de vídeo.
- Latencia y throughput: no disponibles; la variante Lightning de 4 pasos sugiere una reducción del número de pasos de difusión, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-Remix | No disponible (base 14B por componente) | No disponible | Sin benchmarks publicados | other | Hugging Face (GmanDude/wan2.2-Remix) |
| Wan-AI/Wan2.1-T2V-14B | 14B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Wan-AI) |
| Wan-AI/Wan2.1-I2V-14B | 14B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Wan-AI) |
| Lightx2v/Wan2.2-Lightning | No disponible | No disponible | Optimizado para 4 pasos | No disponible | Hugging Face (lightx2v) |

La comparativa se limita a los modelos base y componentes citados en la model card; no se dispone de datos de rendimiento comparativo ni de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo en estado beta según su autor: funcional pero en mejora, con posible inestabilidad en resultados.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir artefactos, inconsistencias anatómicas o transiciones no realistas, especialmente en escenas complejas.
- Contenido NSFW nativo: la model card indica capacidades para generar contenido para adultos; su uso requiere cumplir la normativa legal aplicable y las políticas de las plataformas de despliegue.
- Licencia "other": no se detallan los términos exactos, por lo que el uso comercial no está claro y requiere revisión de la licencia del repositorio y de los modelos base.
- Idiomas no especificados: no se documenta el soporte multilingüe en prompts.
- Requisitos de hardware elevados: el repositorio de 314,4 GB y la necesidad de cargar componentes de alto y bajo ruido limitan el despliegue a equipos con gran capacidad de VRAM.
- Dependencia de componentes de terceros: el modelo integra piezas de Lightx2v y Comfy-Org, cuyas licencias y condiciones pueden aplicar de forma adicional.
- Sin benchmarks publicados: no hay métricas objetivas de calidad, lo que dificulta la comparación con alternativas.
- Etiqueta `not-for-all-audiences` en Hugging Face: el repositorio está marcado para audiencias restringidas, lo que puede limitar su visibilidad y uso en entornos corporativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GmanDude/wan2.2-Remix
- Modelo base T2V: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Modelo base I2V: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B
- Lightx2v Wan2.2 Lightning: https://huggingface.co/lightx2v/Wan2.2-Lightning
- Componente Lightning dyno T2V: https://huggingface.co/lightx2v/Wan2.2-Lightning/tree/main/Wan2.2-T2V-A14B-4steps-250928-dyno
- Repackaging Comfy-Org Wan 2.2: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files/diffusion_models
- CLIP recomendado (NSFW-Wan-UMT5-XXL): https://huggingface.co/NSFW-API/NSFW-Wan-UMT5-XXL/tree/main
- Grupo de Telegram: https://t.me/wan22remix
- Página en Civitai: https://civitai.com/models/2003153
- Flujo online I2V 3.0: https://www.runninghub.ai/post/2033536710499373058/?inviteCode=rh-v1325
- Flujo online I2V v2.1: https://www.runninghub.ai/post/2008833586203463682/?inviteCode=rh-v1325
- Flujo online I2V Comfy-Qwen3: https://www.runninghub.ai/post/1986632318448267265/?inviteCode=rh-v1325
- Flujo online T2V v2.0: https://www.runninghub.ai/post/1991533843182264322/?inviteCode=rh-v1325
