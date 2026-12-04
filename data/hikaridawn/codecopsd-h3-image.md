# HikariDawn/CodecOPSD-H3-Image

## Resumen

CodecOPSD-H3-Image es un adaptador LoRA desarrollado por HikariDawn que se aplica sobre el modelo base MiniMax-H3-Image de MiniMaxAI para generación de imágenes a partir de referencias visuales (reference-to-image). El adaptador implementa la técnica CodecOPSD (On-Policy Codec Distillation), que poda tokens de condición redundantes mediante un códec de vídeo y entrena una LoRA pequeña sobre los tokens conservados usando autodestilación on-policy. El problema que resuelve es el coste computacional creciente de los generadores secuenciales, que anexan cada imagen o vídeo de referencia a la secuencia de tokens de entrada.

En el modelo base MiniMax-H3-Image, cada referencia añadida incrementa linealmente el número de tokens de condición, lo que encarece el denoising. CodecOPSD elimina aproximadamente el 65% de los tokens de referencia y acelera el denoising unas 2 veces, manteniendo una calidad prácticamente inalterada. El adaptador tiene un tamaño de repositorio de 3,3 GB y se distribuye como LoRA en FP32 con rank y alpha de 128.

La relevancia actual del modelo radica en que aborda un cuello de botella práctico de los pipelines de generación condicionada por referencia: el coste de atención cuadrático respecto al número de tokens de condición. Al reducir la longitud efectiva de la secuencia, permite escenarios con múltiples referencias que antes resultaban prohibitivos en términos de latencia y memoria.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión MiniMax-H3-Image (pipeline diffusers) |
| Parametros totales | no disponible (LoRA de 2,6 GB en FP32; el modelo base no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la secuencia de tokens de condición del modelo base) |
| Tipos de cuantizacion | LoRA en FP32; el text encoder del base se carga en FP8 (fp8) |
| Idiomas soportados | en |
| Licencia | minimax-h3-image-community-license-agreement |
| Formato de pesos | safetensors (codecopsd_minimax_h3_image.safetensors) |

## Arquitectura y entrenamiento

El adaptador se construye sobre los módulos MiniMax-H3 de diffusers y se integra como un `DiffusionPipeline` con una etapa de poda por códec situada delante del transformer. La poda elimina tokens de condición redundantes mediante un códec de vídeo, y sobre los tokens conservados se entrena una LoRA de rank y alpha 128 mediante autodestilación on-policy. El resultado es un adaptador de 2,6 GB en FP32 que modifica el comportamiento del transformer de difusión del modelo base sin alterar su arquitectura subyacente.

El entrenamiento emplea la estrategia on-policy self-distillation: el modelo estudiante (con poda) aprende a imitar al modelo profesor (sin poda) sobre las trayectorias que él mismo genera, lo que alinea la distribución de entrenamiento con la de inferencia. En el modelo base MiniMax-H3-Image la poda elimina cerca del 65% de los tokens de referencia y acelera el denoising aproximadamente 2 veces. En la variante Ref2VA del mismo proyecto, la poda alcanza el 70% de los tokens con 1,87 veces más velocidad de denoising, y hasta 8,4 veces con más condiciones (tres vídeos de referencia, referencias de mayor resolución, más fotogramas y mayor tasa de poda).

## Capacidades

- Generación de imágenes condicionada por referencias visuales (reference-to-image): compone elementos de varias imágenes de entrada según el prompt, por ejemplo colocar un objeto de una imagen sobre una escena de otra.
- Poda de tokens de condición mediante códec de vídeo, con reducción aproximada del 65% de los tokens de referencia en el modelo base.
- Aceleración del denoising de aproximadamente 2 veces respecto al modelo base sin poda.
- Integración con el ecosistema diffusers mediante `MiniMaxH3ImageCodecOPSDPipeline`.
- Carga del adaptador mediante `load_condition_lora` con el fichero safetensors.
- Soporte de offload a CPU (`enable_model_cpu_offload`) para reducir requisitos de memoria.
- Control de reproducibilidad mediante semilla del generador de torch.
- Capacidades multilingües: solo inglés (en).

## Casos de uso

- Composición de producto en escena: colocar un objeto recortado de una imagen de referencia sobre una imagen de fondo, como en el ejemplo de la model card ("Put the lamp on the desk"), aprovechando la poda de tokens para mantener la latencia baja.
- Edición de imágenes con múltiples referencias: pipelines que combinan dos o más imágenes de entrada (objeto, estilo, fondo) donde el coste de tokens crecía con cada referencia y ahora se reduce cerca del 65%.
- Prototipado rápido en demos Gradio: el repositorio incluye un `app.py ref2image` que arranca un demo Gradio, adecuado para validar el adaptador antes de integrarlo en producción.
- Generación de variaciones controladas: uso de semillas fijas con `torch.Generator().manual_seed(42)` para reproducir composiciones y comparar resultados entre configuraciones.
- Despliegue en entornos con memoria limitada: el offload a CPU del pipeline permite ejecutar el adaptador en GPUs de gama media, aunque el modelo base y el text encoder en FP8 condicionan el presupuesto total.
- Investigación en eficiencia de difusión: el adaptador sirve como referencia reproducible para estudiar poda de tokens de condición y autodestilación on-policy en generadores secuenciales.
- Integración en flujos de diseño asistido: generación de bocetos compuestos a partir de referencias de mobiliario, materiales o iluminación, con menor coste por iteración gracias a la aceleración del denoising.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de eficiencia: reducción de aproximadamente el 65% de los tokens de referencia y aceleración del denoising de aproximadamente 2 veces en MiniMax-H3-Image, y en la variante Ref2VA una reducción del 70% de tokens con 1,87 veces más velocidad y hasta 8,4 veces con más condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 2,6 GB en FP32 y el repositorio completo 3,3 GB, a lo que hay que sumar el modelo base MiniMax-H3-Image y el text encoder en FP8.
- GPU recomendadas: no disponibles en la información proporcionada; el uso de `enable_model_cpu_offload` sugiere que el pipeline completo puede no caber en GPUs de consumo sin offload.
- ¿Cabe en GPU de consumo? No confirmado; el offload a CPU está soportado para reducir el pico de memoria.
- Opciones de despliegue: pipeline diffusers `MiniMaxH3ImageCodecOPSDPipeline` del paquete `codecopsd`, demo Gradio (`python app.py ref2image`) y descarga de modelos base mediante `python -m codecopsd.download minimax_h3_image --no-examples`.
- Latencia y throughput estimados: no disponibles en valores absolutos; se reporta una aceleración relativa de aproximadamente 2 veces en el denoising respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / tokens de condición | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodecOPSD-H3-Image | LoRA sobre MiniMax-H3-Image | Reference-to-image | Poda ~65% de tokens de referencia | MiniMax-H3-Image Community License | Hugging Face, demo Gradio |
| CodecOPSD-H3-Ref2VA | LoRA sobre MiniMax-H3 Ref2VA | Reference-to-video | Poda ~70% de tokens; hasta 8,4x más rápido con más condiciones | MiniMax-H3 Community License (según modelo base) | Hugging Face, demo Gradio |
| MiniMax-H3-Image (base) | Modelo de difusión | Reference-to-image | Sin poda; todos los tokens de referencia | MiniMax-H3-Image Community License | Hugging Face |
| Qwen-Image 2.1 / FLUX 3 Image Klein | Generadores secuenciales | Generación de imagen | Sin poda en la versión pública; CodecOPSD "coming soon" | no disponible | Hugging Face (modelos base) |

## Limitaciones y advertencias

- Solo soporta inglés como idioma, según el campo `language` de la model card.
- Es un adaptador LoRA, no un modelo autónomo: requiere el modelo base MiniMax-H3-Image y el text encoder en FP8 para funcionar.
- La licencia es la MiniMax-H3-Image Community License Agreement, no una licencia open source estándar; el uso comercial está sujeto a los términos del acuerdo y al NOTICE obligatorio.
- No se han publicado evaluaciones de calidad objetivas (FID, CLIP, benchmarks de fidelidad) que cuantifiquen la degradación introducida por la poda; la afirmación de "calidad casi inalterada" es del autor.
- La poda del 65% de tokens puede degradar casos con referencias muy detalladas o composiciones complejas; no se documentan umbrales de fallo.
- Riesgo de alucinación visual inherente a los modelos de difusión condicionados: el modelo puede inventar detalles no presentes en las referencias.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- El repositorio depende de código externo (GitHub Kiteretsu77/CodecOPSD) y de un paper con identificador arXiv 2611.31184; la reproducibilidad depende de la versión del paquete `codecopsd`.
- No se especifican requisitos mínimos de VRAM ni GPUs validadas, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HikariDawn/CodecOPSD-H3-Image
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Variante Ref2VA: https://huggingface.co/HikariDawn/CodecOPSD-H3-Ref2VA
- Repositorio GitHub: https://github.com/Kiteretsu77/CodecOPSD
- Página del proyecto: https://kiteretsu77.github.io/CodecOPSD_website/
- Galería: https://kiteretsu77.github.io/CodecOPSD_website/#gallery-h3img
- Paper: https://arxiv.org/abs/2611.31184
- Demo (imagen): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Image
- Demo (Ref2VA): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Ref2VA
- Colección de modelos: https://huggingface.co/collections/HikariDawn/codecopsdopsd-6b04b49f98f5b4b68c5f7f9a
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/492fd8c4eca666f1085f57e30738c1e0d86b3439/LICENSE
