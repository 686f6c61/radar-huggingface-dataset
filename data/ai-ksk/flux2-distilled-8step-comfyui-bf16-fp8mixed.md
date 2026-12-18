# AI-KSK/flux2-distilled-8step-comfyui-bf16-fp8mixed

## Resumen

Repositorio de documentación publicado por AI-KSK que empaqueta una conversión del transformer destilado a 8 pasos de FLUX.2 (base_model: baseten/distilled_8step_FLUX.2-dev) a formatos BF16 y FP8 mixto para su uso en ComfyUI. El objetivo declarado es servir de companion escrito de un episodio en vídeo sobre edición de imagen con FLUX.2 destilado, no distribuir un grafo ejecutable. El repo ocupa 99,9 GB e incluye los safetensors `flux2_distilled_8step_bf16.safetensors` y `flux2_distilled_8step_fp8mixed.safetensors`, además de un script `conversion/convert_flux2_transformer_to_comfy.py`.

La relevancia es limitada pero concreta: ofrece pesos ya convertidos al formato que espera ComfyUI para el transformer de FLUX.2 destilado a 8 pasos, con dos variantes de precisión (BF16 completo y FP8 mixto), lo que permite reducir huella de VRAM en GPUs consumer a costa de precisión numérica. No es un modelo entrenado por AI-KSK: el autor declara explícitamente que no entrena ni redistribuye pesos de terceros y que la licencia del repositorio (Apache-2.0 para notas y stills) no cubre los modelos subyacentes, sujetos a términos propios y etiquetados como non-commercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (FLUX.2, destilado a 8 pasos); detalles internos no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantización | BF16 y FP8 mixto (dos checkpoints separados) |
| Idiomas soportados | No disponible (modelo texto-a-imagen / imagen-a-imagen) |
| Licencia | other (repo: Apache-2.0 para notas y stills; pesos: non-commercial según tags) |
| Formato de pesos | safetensors (BF16 y FP8 mixed) |
| Pipeline | image-to-image |
| Librería | comfyui |
| Modelo base | baseten/distilled_8step_FLUX.2-dev |
| Tamaño del repositorio | 99,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es el transformer destilado a 8 pasos de FLUX.2 publicado por Baseten (`baseten/distilled_8step_FLUX.2-dev`). La destilación reduce el número de pasos de muestreo necesarios para generar o editar una imagen a 8, lo que acelera la inferencia respecto al modelo no destilado. AI-KSK no ha entrenado ni fine-tuneado el modelo: su contribución es la conversión del transformer al formato esperado por ComfyUI mediante el script `conversion/convert_flux2_transformer_to_comfy.py`, y la publicación de dos variantes de precisión.

La variante BF16 conserva los pesos en coma flotante de 16 bits; la variante FP8 mixto aplica cuantización de 8 bits a un subconjunto de capas (mixed precision), reduciendo el tamaño en disco y la VRAM necesaria a cambio de una pérdida de fidelidad numérica que el autor no cuantifica. No se publican detalles sobre el dataset de entrenamiento original, el proceso de destilación (teacher, función de pérdida, número de tokens o imágenes) ni innovaciones técnicas adicionales más allá de la propia destilación a 8 pasos.

## Capacidades

- Generación de imagen a partir de texto (pipeline declarado como image-to-image, pero el modelo base FLUX.2 soporta texto-a-imagen).
- Edición de imagen guiada por prompt (image editing), según los tags `image-to-image` e `image-editing`.
- Muestreo en 8 pasos gracias a la destilación, frente a los 20-50 pasos típicos de un modelo de difusión no destilado.
- Integración con ComfyUI como nodo de transformer.
- Dos niveles de precisión intercambiables (BF16 / FP8 mixto) para ajustar calidad frente a VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión comprensiva ni audio: es un modelo generativo de imagen.

## Casos de uso

- Edición de imagen en local con ComfyUI: cargar el checkpoint FP8 mixto en el nodo de transformer de FLUX.2 y aplicar ediciones guiadas por prompt sobre imágenes existentes, aprovechando los 8 pasos para reducir el tiempo por imagen en GPUs consumer.
- Prototipado rápido de pipelines de image-to-image: la variante destilada a 8 pasos permite iterar sobre prompts y parámetros con muchas menos llamadas al transformer que un modelo estándar, útil en fases de exploración creativa.
- Despliegue en estaciones de trabajo con VRAM limitada: la variante FP8 mixto reduce la huella del transformer respecto a BF16, permitiendo ejecutar FLUX.2 en GPUs de 24 GB o menos según resolución y offload.
- Generación de variaciones de producto en flujos de diseño: usar image-to-image con el checkpoint BF16 para máxima fidelidad cuando la VRAM lo permite, y FP8 mixto para lotes grandes.
- Reproducción de tutoriales técnicos: el repositorio sirve como material de referencia para seguir el episodio en vídeo de AI-KSK sobre FLUX.2 destilado en ComfyUI, con los checkpoints ya convertidos.
- Investigación sobre cuantización FP8 en transformers de difusión: comparar cualitativamente salidas BF16 frente a FP8 mixto en el mismo prompt y seed para evaluar el impacto de la cuantización.
- Base para fine-tuning o LoRA sobre FLUX.2 destilado: los safetensors convertidos al formato ComfyUI pueden servir de punto de partida en pipelines de entrenamiento que esperen ese layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica medidas de wall-clock porque el tiempo de ejecución depende de GPU, resolución, número de pasos y configuración de offload, y que cualquier cifra sin esos parámetros sería engañosa.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo ocupa 99,9 GB, lo que sugiere checkpoints de gran tamaño; la variante FP8 mixto está pensada para reducir la VRAM frente a BF16.
- GPU recomendadas: no disponibles. Por el tamaño del transformer y el pipeline FLUX.2, se espera que BF16 requiera GPUs de gama alta (A100/H100 o RTX 4090 con offload) y que FP8 mixto permita configuraciones más ajustadas, pero el autor no publica cifras.
- Cabe en consumer GPU: no confirmado; la existencia de la variante FP8 mixto apunta a ese objetivo, sin datos verificables.
- Opciones de despliegue: ComfyUI (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles. El autor remite al walkthrough en vídeo para ver el comportamiento real en su hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Precisión publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK flux2-distilled-8step-comfyui-bf16-fp8mixed | Conversión ComfyUI de FLUX.2 destilado | 8 | BF16, FP8 mixto | other / non-commercial | Hugging Face (repo AI-KSK) |
| baseten/distilled_8step_FLUX.2-dev | Modelo base original | 8 | No disponible | No disponible | Hugging Face (Baseten) |
| FLUX.2-dev (no destilado) | Modelo de difusión | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparativa cuantitativa con alternativas. La única comparación fiable es estructural: este repo es una conversión de `baseten/distilled_8step_FLUX.2-dev` con dos precisiones, no un modelo distinto.

## Limitaciones y advertencias

- El repositorio es documentación, no un grafo ejecutable: el autor declara que no incluye ningún grafo de ComfyUI y que la configuración ejecutable solo se muestra en el vídeo enlazado.
- Los pesos están etiquetados como non-commercial: el uso comercial de los checkpoints no está permitido según los tags del repo, aunque la licencia Apache-2.0 del repositorio solo cubre notas y stills.
- AI-KSK no redistribuye pesos de terceros según su propia declaración, pero el repo contiene safetensors de 99,9 GB; la procedencia y los términos exactos de los pesos subyacentes deben verificarse en el modelo base de Baseten.
- Sin benchmarks publicados: no hay datos objetivos de calidad de imagen ni de impacto de la cuantización FP8 mixto frente a BF16.
- Sin información sobre sesgos, idiomas de prompt soportados ni límites de resolución.
- Los enlaces a vídeo, bundle de drive y mirror se mantienen dinámicamente y pueden cambiar entre episodios.
- El comportamiento puede variar entre builds de ComfyUI y versiones de custom nodes; el autor advierte que un rebuild en otro entorno puede diferir.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API); no afecta al modelo pero conviene tenerlo en cuenta al evaluar la independencia de la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/flux2-distilled-8step-comfyui-bf16-fp8mixed
- Modelo base: https://huggingface.co/baseten/distilled_8step_FLUX.2-dev
- Script de conversión incluido en el repo: `conversion/convert_flux2_transformer_to_comfy.py`
- Walkthrough en vídeo: enlazado dinámicamente desde la model card (no se proporciona URL fija en la información disponible)
- Plataforma de API mencionada (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
