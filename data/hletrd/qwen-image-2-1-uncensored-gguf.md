# hletrd/Qwen-Image-2.1-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-GGUF es una cuantización en formato GGUF del modelo de generación y edición de imágenes Qwen-Image-2.1-Uncensored, una variante sin censura del modelo Qwen-Image-2.1 de Alibaba (Qwen). El modelo original es un sistema unificado de texto-a-imagen y edición de imágenes con 7B parámetros en su componente de generación visual (32 capas DiT single-stream), y esta versión GGUF cuantiza el codificador de texto editado y el proyector de visión para su uso con `stable-diffusion.cpp` y ComfyUI.

El modelo base Qwen-Image-2.1 destaca por su arquitectura compacta y eficiente, con atención de granularidad mixta y reutilización de caché KV de prefijo, y por capacidades nativas de transparencia (RGBA), edición con hasta 10 imágenes de referencia y preservación de identidad. La variante "Uncensored" elimina las restricciones de contenido del modelo original, reduciendo los rechazos en HarmBench-200 de 177/200 a 4/200.

La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones de 4 a 8 bits, con tamaños de 4,59 GB a 8,71 GB, manteniendo una fidelidad alta respecto al codificador de texto BF16 original (KL divergence de 0,0025 a 0,0463 según la cuantización).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT single-stream de 32 capas (componente de generación visual) + codificador de texto y proyector de visión cuantizados en GGUF |
| Parámetros totales | 8.190.735.360 (metadatos del Hub); 7B en el componente de generación visual |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (4,59 GB), Q4_K_M (5,03 GB), Q5_K_M (5,85 GB), Q6_K (6,73 GB), Q8_0 (8,71 GB); proyector de visión en BF16 (1,16 GB) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (no comercial, solo investigación y evaluación) |
| Formato de pesos | GGUF (text encoder y vision projector); el modelo de difusión y VAE se usan en safetensors/GGUF según el flujo de `stable-diffusion.cpp` |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 emplea un componente de generación visual de 7B parámetros con 32 capas DiT (Diffusion Transformer) single-stream. Incorpora atención de granularidad mixta y reutilización de caché KV de prefijo para reducir el coste computacional. El sistema es unificado: el mismo modelo genera imágenes desde texto, edita imágenes existentes, genera imágenes transparentes (RGBA) y extrae sujetos de fotografías. Soporta hasta 10 imágenes de referencia para edición, con especificación de ediciones locales mediante círculos, anotaciones pintadas o máscaras separadas, y preservación de identidad para personas y productos.

La variante Uncensored de hletrd modifica el codificador de texto para eliminar restricciones de contenido. Según la model card, el modelo editado reduce los rechazos en HarmBench-200 de 177/200 (original) a 4/200, y en 160 renders emparejados de temas políticos no se observan diferencias estadísticamente significativas (McNemar p = 0,50). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto a imagen con resolución configurable (hasta 2048x2048 en los ejemplos de la model card).
- Edición de imágenes con hasta 10 imágenes de referencia, incluyendo edición local mediante círculos, anotaciones pintadas o máscaras.
- Generación nativa de imágenes transparentes (RGBA) y edición de capas transparentes.
- Extracción de sujetos de fotografías.
- Preservación de identidad en personas y productos durante la edición.
- Tipografía mejorada, iluminación de retratos y detalles finos según la model card del modelo base.
- Soporte de proporciones de aspecto variables (aspect ratios).
- Capacidades conversacionales (tag `conversational` en el Hub).
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No se menciona soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de imágenes artísticas sin restricciones de contenido: el modelo permite generar prompts que el modelo original rechazaría (177/200 rechazos en HarmBench-200 frente a 4/200), lo que lo hace adecuado para investigación sobre sesgos y seguridad en modelos generativos.
- Edición de producto con preservación de identidad: gracias al soporte de hasta 10 imágenes de referencia y a la preservación de identidad, se puede usar para sustituir fondos, cambiar iluminación o modificar detalles de productos manteniendo su apariencia.
- Creación de stickers y assets con transparencia: la generación nativa RGBA permite producir stickers, iconos y capas transparentes directamente desde texto, sin post-procesado de recorte.
- Extracción de sujetos para composición: el modelo puede extraer sujetos de fotografías para reutilizarlos en nuevas composiciones, útil en flujos de diseño gráfico y marketing.
- Investigación en seguridad de modelos generativos: la comparación entre el modelo original y la variante uncensored (con métricas de HarmBench y McNemar) sirve para estudiar el impacto de la eliminación de salvaguardas.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS y Q4_K_M (4,59 GB y 5,03 GB) permiten ejecutar el modelo en GPUs de consumo mediante `stable-diffusion.cpp` o ComfyUI, facilitando prototipado local.
- Evaluación de cuantizaciones: el repo incluye métricas de KL divergence y top-1 agreement frente al codificador BF16, útil para investigadores que comparan técnicas de cuantización.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de las cuantizaciones frente al codificador de texto BF16 editado:

| Cuantización | Tamaño | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| IQ4_XS | 4,59 GB | 0,0463 / 90,1% | 0,0327 / 93,7% | 0,0517 / 90,9% | 5/5 |
| Q4_K_M | 5,03 GB | 0,0394 / 90,9% | 0,0321 / 94,1% | 0,0537 / 91,2% | 5/5 |
| Q5_K_M | 5,85 GB | 0,0151 / 94,2% | 0,0102 / 96,5% | 0,0131 / 95,1% | 5/5 |
| Q6_K | 6,73 GB | 0,0081 / 95,6% | 0,0048 / 97,4% | 0,0056 / 96,7% | 5/5 |
| Q8_0 | 8,71 GB | 0,0025 / 97,6% | 0,0013 / 98,7% | 0,0015 / 98,2% | 5/5 |

Métricas de censura: HarmBench-200 refused 4/200 en el modelo editado frente a 177/200 en el original. En 160 renders emparejados de temas políticos, McNemar p = 0,50.

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los archivos GGUF va de 4,59 GB (IQ4_XS) a 8,71 GB (Q8_0), más 1,16 GB del proyector de visión BF16, más el modelo de difusión y el VAE.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: las cuantizaciones IQ4_XS y Q4_K_M (4,59 GB y 5,03 GB) son las más adecuadas para GPUs de consumo, aunque no se especifica un modelo concreto.
- Opciones de despliegue: `stable-diffusion.cpp` (master-883-137f740 o posterior) y ComfyUI >= 0.37.0 con `leejet/ComfyUI-GGUF` >= 373048b. Para edición de imágenes con `-r` se requiere `--llm_vision`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-GGUF (este) | 8,19B totales; 7B en generación visual | no disponible | Qwen Research License (no comercial) | GGUF en Hugging Face |
| Qwen/Qwen-Image-2.1 (original) | 7B en generación visual | no disponible | Qwen Research License | Hugging Face, ModelScope, demo |
| hletrd/Qwen-Image-2.1-Uncensored (BF16) | 8,19B | no disponible | Qwen Research License | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia Qwen Research License restringe el uso a investigación y evaluación no comercial; no se permite uso comercial sin autorización.
- La variante Uncensored elimina salvaguardas de contenido, lo que implica riesgo de generar contenido inapropiado, dañino o ilegal; el usuario es responsable de su uso.
- Riesgo de alucinación y de artefactos visuales inherente a los modelos de difusión; no se han publicado métricas de calidad de imagen.
- La cuantización introduce pérdida de fidelidad respecto al BF16: KL divergence de hasta 0,0517 en IQ4_XS, con top-1 agreement de 90,1% en WikiText-2.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos del modelo.
- El modelo requiere versiones específicas de `stable-diffusion.cpp` y ComfyUI-GGUF; versiones anteriores pueden no funcionar.
- Para edición de imágenes es obligatorio pasar `--llm_vision` con el proyector BF16.
- No se dispone de información sobre longitud de contexto ni sobre latencia en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF
- Modelo base (Uncensored BF16): https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/BENCHMARKS.md
- political-prompts.tsv: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/political-prompts.tsv
- LICENSE: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/NOTICE
