# Avagr/FoDi-8B

## Resumen

FoDi-8B es un modelo de lenguaje y visión (image-text-to-text) de tipo block-diffusion, obtenido mediante fine-tuning de allenai/Molmo2-8B por el autor Alexander Agroskin (Avagr). A diferencia de los modelos autorregresivos convencionales, FoDi-8B genera texto mediante difusión por bloques con un esquema de enmascarado consciente de la modalidad ("focused masking"), que prioriza la predicción de tokens de texto frente a los visuales durante el proceso de difusión. El modelo tiene 8.661.703.120 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo está asociado al artículo "Focused Diffusion: Improving Diffusion Vision-Language Models through Modality-Aware Masking" (arXiv 2612.27166, 2026) y al repositorio de código github.com/Avagr/FoDi. Su relevancia radica en explorar una alternativa a la decodificación autorregresiva en modelos visión-lenguaje de 8B parámetros, manteniendo la base de Molmo2 de Allen Institute for AI y exponiendo un parámetro de inferencia (`tokens_per_step`) que permite intercambiar calidad por velocidad de decodificación. El modelo está publicado únicamente en inglés y orientado a inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block-diffusion vision-language model (fine-tune de allenai/Molmo2-8B) |
| Parámetros totales | 8.661.703.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers (>=4.57, <5), con `trust_remote_code=True` |
| Modelo base | allenai/Molmo2-8B |
| Tamaño del repositorio | 17,3 GB |

## Arquitectura y entrenamiento

FoDi-8B parte de Molmo2-8B (Allen Institute for AI) y lo adapta a un paradigma de difusión por bloques para generación de texto condicionada por imagen. La innovación principal descrita en la model card es el "focused masking": un esquema de enmascarado consciente de la modalidad que concentra el esfuerzo de denoising en los tokens de texto en lugar de tratar por igual las modalidades visual y textual. El modelo se ejecuta en modo inferencia; el entrenamiento debe realizarse desde el repositorio oficial de código.

La decodificación se controla mediante el parámetro `tokens_per_step` de `generate()`: el valor 1 corresponde a la configuración del artículo, mientras que valores mayores aceleran la decodificación a costa de la calidad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text), con soporte de conversaciones multi-turno mediante chat template.
- Descripción de imágenes y respuesta a preguntas visuales en inglés.
- Decodificación por difusión por bloques con control de velocidad mediante `tokens_per_step`.
- Soporte nativo en `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`.
- Capacidad de procesamiento por lotes (`return_tensors="pt"` y `apply_chat_template`).
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas, código, audio ni modo de razonamiento explícito.

## Casos de uso

- Descripción automática de imágenes: el modelo recibe una imagen y genera una descripción textual en inglés; es adecuado para pipelines de etiquetado y accesibilidad donde se necesita texto libre generado a partir de contenido visual.
- Atención al cliente con soporte visual: integrado en un chat multi-turno mediante `apply_chat_template`, permite que el usuario adjunte imágenes (capturas, productos, documentos) y el modelo responda en inglés en el mismo hilo conversacional.
- Moderación y análisis de contenido visual: el modelo puede generar descripciones detalladas de imágenes para revisión posterior por reglas o clasificadores, aprovechando su naturaleza multimodal.
- Asistentes de accesibilidad: generación de descripciones alternativas para imágenes en aplicaciones web o móviles, con control de latencia ajustando `tokens_per_step` según el presupuesto de tiempo.
- Investigación en modelos de difusión para lenguaje: el modelo sirve como referencia reproducible para experimentos sobre decodificación por difusión en tareas visión-lenguaje, dado que el código de entrenamiento e inferencia está publicado.
- Prototipado de asistentes visuales en entornos con GPUs de gama alta: al estar en safetensors y bfloat16, puede cargarse directamente con `transformers` en entornos de investigación sin necesidad de conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-18 GB en bfloat16 (8,66B parámetros × 2 bytes), más el overhead de activaciones y del procesador de imagen; el tamaño del repositorio es de 17,3 GB.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o GPUs con al menos 24 GB de VRAM para bfloat16 con margen para activaciones.
- Cabe en GPU de consumo: sí en RTX 3090/4090 (24 GB) en bfloat16 con margen ajustado; en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: `transformers` (>=4.57, <5) con `torch`, `torchvision` y `pillow`, usando `trust_remote_code=True`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` y decodificación por difusión por bloques hace improbable el soporte directo en esos motores.
- Latencia y throughput: no disponibles; el autor indica que `tokens_per_step=1` es la configuración del artículo y que valores mayores decodifican más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoDi-8B | 8,66B | no disponible | Block-diffusion (fine-tune de Molmo2-8B) | Apache 2.0 | Hugging Face (Avagr/FoDi-8B) |
| allenai/Molmo2-8B | ~8B (modelo base) | no disponible | Autorregresivo visión-lenguaje | Apache 2.0 | Hugging Face (Allen Institute for AI) |
| Modelos VLM autorregresivos de ~8B (p. ej. familia LLaVA/InternVL) | ~8B | no disponible en esta ficha | Autorregresivo | variable | Hugging Face |

La comparación directa con Molmo2-8B es la más pertinente: FoDi-8B es un fine-tune del mismo con un cambio de paradigma de decodificación (difusión por bloques frente a autorregresivo). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés, según el campo `language` de la model card.
- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base o a alternativas autorregresivas no está verificado en la información disponible.
- Requiere `transformers>=4.57,<5` y `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- El modelo está orientado a inferencia; el entrenamiento debe hacerse desde el repositorio oficial.
- La decodificación por difusión por bloques con `tokens_per_step=1` puede ser más lenta que la decodificación autorregresiva; valores mayores aceleran pero degradan la calidad según el autor.
- Riesgo de alucinación inherente a modelos generativos visión-lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Molmo2 (Allen Institute for AI) conviene revisar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Avagr/FoDi-8B
- Artículo (arXiv): https://arxiv.org/abs/2612.27166
- Código: https://github.com/Avagr/FoDi
- Modelo base: https://huggingface.co/allenai/Molmo2-8B
