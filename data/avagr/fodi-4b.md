# Avagr/FoDi-4B

## Resumen

FoDi-4B es un modelo vision-lenguaje (VLM) de tipo block-diffusion desarrollado por Alexander Agroskin y Hilde Kühne, obtenido mediante fine-tuning de allenai/Molmo2-4B con una técnica de enmascarado selectivo denominada "focused masking". El modelo resuelve la generación de texto condicionada por imagen (pipeline image-text-to-text) utilizando un paradigma de difusión por bloques en lugar de la decodificación autorregresiva clásica, lo que permite generar tokens en paralelo dentro de cada bloque.

Con 4.461.913.040 parámetros, el modelo se distribuye en formato safetensors y requiere `transformers>=4.57,<5` junto con código personalizado (`trust_remote_code=True`). Su relevancia radica en que introduce una variante de difusión para modelos VLM que, según el paper asociado (arXiv:2612.27166), mejora los modelos de difusión para visión-lenguaje mediante enmascarado consciente de la modalidad. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion vision-language model (fine-tune de Molmo2-4B) |
| Parametros totales | 4.461.913.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FoDi-4B es un fine-tune de allenai/Molmo2-4B (relación `base_model_relation: finetune`) que sustituye o adapta el mecanismo de decodificación hacia un esquema de **block-diffusion**: el modelo genera bloques de tokens mediante difusión, con un parámetro `tokens_per_step` que controla cuántos tokens se decodifican por paso. El paper de referencia ("Focused Diffusion: Improving Diffusion Vision-Language Models through Modality-Aware Masking", Agroskin y Kühne, 2026) describe la innovación principal: un enmascarado consciente de la modalidad que enfoca el proceso de difusión en las regiones relevantes de la secuencia multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo es de inferencia únicamente según la model card; el entrenamiento debe realizarse con el codebase oficial. La configuración del paper corresponde a `tokens_per_step=1`, y valores mayores aceleran la decodificación a costa de la fidelidad del paper.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text).
- Descripción de imágenes y respuesta a preguntas visuales en inglés.
- Decodificación por difusión por bloques con control de `tokens_per_step` para ajustar velocidad frente a calidad.
- Conversación multimodal mediante plantilla de chat (`apply_chat_template`).
- Soporte de código personalizado en transformers (`trust_remote_code=True`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión de vídeo, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- **Descripción automática de imágenes**: el modelo recibe una imagen y un prompt de texto y genera una descripción en inglés; adecuado para pipelines de etiquetado o accesibilidad donde se requiere un VLM de 4B parámetros con licencia permisiva.
- **Preguntas y respuestas visuales (VQA)**: integrable en flujos de conversación multimodal mediante `apply_chat_template`, útil para asistentes que interpretan capturas o documentos escaneados.
- **Investigación en modelos de difusión para VLM**: el modelo sirve como referencia reproducible del método "focused masking" descrito en el paper, permitiendo comparar decodificación por difusión frente a autorregresiva con el mismo backbone (Molmo2-4B).
- **Prototipado de inferencia multimodal en GPU de gama media**: con 4,46B parámetros en bfloat16 (unos 8,9 GB de pesos), puede desplegarse en GPUs de 16-24 GB para experimentación.
- **Evaluación de trade-offs velocidad/calidad**: el parámetro `tokens_per_step` permite experimentar con distintos regímenes de decodificación paralela en tareas de captioning.
- **Base para fine-tuning multimodal**: al ser un fine-tune de Molmo2-4B con licencia Apache 2.0, puede servir como punto de partida para adaptaciones a dominios específicos mediante el codebase oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,9 GB de pesos en bfloat16 (tamaño del repo: 8,9 GB), más overhead de activaciones y caché; se recomienda al menos 16 GB de VRAM para inferencia cómoda.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, encaja en RTX 4090 (24 GB), A100 (40/80 GB) y H100.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090/4090 (24 GB) y GPUs de 16 GB con margen ajustado.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` con `trust_remote_code=True`, `transformers>=4.57,<5`), `torch`, `torchvision`, `pillow`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que `tokens_per_step=1` es la configuración del paper y que valores mayores decodifican más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoDi-4B | 4,46B | no disponible | Block-diffusion VLM (fine-tune de Molmo2-4B) | Apache 2.0 | Hugging Face (Avagr/FoDi-4B) |
| allenai/Molmo2-4B | no disponible en la informacion | no disponible | VLM autorregresivo (modelo base) | Apache 2.0 (según model card) | Hugging Face |
| Otros VLM de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con su modelo base, allenai/Molmo2-4B, del que FoDi-4B hereda la arquitectura y sobre el que aplica el fine-tuning de difusión por bloques con focused masking. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no se declara soporte multilingüe.
- Modelo de inferencia únicamente: el entrenamiento requiere el codebase oficial.
- Requiere `trust_remote_code=True` y una versión específica de transformers (`>=4.57,<5`), lo que implica ejecutar código personalizado del autor.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se documentan evaluaciones de fidelidad.
- No se han publicado benchmarks ni evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución a Molmo2 (Allen Institute for AI) y al trabajo derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo recién publicado sin validación comunitaria.
- El número de contexto no está documentado; no debe asumirse una ventana larga sin verificarla en la configuración del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Avagr/FoDi-4B
- Paper (arXiv): https://arxiv.org/abs/2612.27166
- Código: https://github.com/Avagr/FoDi
- Modelo base: https://huggingface.co/allenai/Molmo2-4B
