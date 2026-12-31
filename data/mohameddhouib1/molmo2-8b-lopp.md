# MohamedDhouib1/Molmo2-8B-LoPP

## Resumen

Molmo2-8B-LoPP es un checkpoint multimodal de tipo image-text-to-text desarrollado por Mohamed Dhouib, que aplica el método LoPP (Learning Rotary Positions for Visual Token Merging) sobre el modelo base allenai/Molmo2-8B de Ai2. LoPP predice posiciones rotacionales para los tokens visuales fusionados, en lugar de heredar directamente la posición de un miembro del clúster, lo que permite comprimir agresivamente el número de tokens visuales (ratios de eliminación del 66 %, 75 % y 90 %) manteniendo la coherencia posicional en cada capa del modelo de lenguaje.

El modelo tiene 8.779.082.448 parámetros en pesos completos (bf16 en safetensors, con los tensores del predictor LoPP en fp32) y añade adaptadores LoRA de rango 32 aplicados por separado, junto con embeddings de layout y un predictor de posición en cada capa del language model. Se distribuye con licencia Apache 2.0 y requiere código personalizado (`trust_remote_code`) para cargarse con Transformers 4.57.6.

Es relevante porque aborda uno de los cuellos de botella de los modelos de visión-lenguaje: el coste cuadrático de la atención sobre ventanas visuales extensas. Al poder eliminar hasta un 90 % de los tokens de parche visual con posiciones aprendidas, reduce el cómputo manteniendo el formato de fusión con regla central, algo útil en evaluación de imágenes y vídeo de alta resolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Molmo2-8B) con LoPP: embeddings de layout, predictor de posición por capa y adaptadores LoRA rank-32; merging de tokens visuales |
| Parametros totales | 8.779.082.448 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors bf16; tensores del predictor LoPP en fp32; no se detallan cuantizaciones (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El checkpoint parte de allenai/Molmo2-8B y le incorpora LoPP: cuando varios tokens visuales se fusionan en uno, la posición rotacional del nuevo token se predice a partir de su estado oculto, de forma separada para cada cabeza key/value y para cada plano rotacional lento (un plano que gira como máximo dos veces a lo largo de la ventana visual). Tras cada fusión, cada capa genera estas predicciones a partir del estado oculto fusionado. Los embeddings de layout y el predictor de posición están presentes en todas las capas del language model, y los adaptadores LoRA de rango 32 se aplican por separado (integrarlos en los pesos bf16 altera los logits, según advierte el autor).

En la evaluación del paper, los planos lentos usan posiciones predichas desde el estado oculto fusionado y los planos rápidos conservan la posición original del miembro más central del clúster (criterio k-center, DPC y aglomerativo, o el key más cercano a la media del clúster en k-means). El clustering se realiza sobre tokens de parche visual en la entrada de la capa 1 del language model (índice cero), con ratios objetivo de eliminación del 66 %, 75 % y 90 %; la configuración recomendada es `--merge-rule central --lopp on`.

El post-entrenamiento constó de dos etapas de 2.000 pasos cada una sobre 64 GPUs H100, con merging de tokens visuales en la segunda etapa. Los datos provienen de 118 datasets de la mezcla de supervised fine-tuning de Molmo2, algunos solo parcialmente disponibles. No se indica uso de RLHF ni DPO.

## Capacidades

- Generación de texto condicionada a imagen (pipeline image-text-to-text) con plantilla de chat conversacional.
- Descripción de imágenes, respuesta a preguntas visuales y razonamiento multimodal en un único turno o conversación.
- Fusión y compresión de tokens visuales con ratios de eliminación configurables del 66 %, 75 % y 90 %, preservando delimitadores visuales y separadores de fila.
- Evaluación en tareas de conteo (por ejemplo, CountBench) con clustering k-center, DPC, k-means y aglomerativo.
- Soporte de vídeo en el flujo de evaluación del código LoPP (requiere torchcodec 0.9.0 y FFmpeg).
- Predicción de posiciones rotacionales por cabeza KV y plano lento, con adaptadores LoRA separados.
- Capacidades de tool calling / function calling: no disponibles.
- Capacidades de agentes y multi-step reasoning: no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Descripción de imágenes a escala: usar el modelo con `apply_chat_template` para generar descripciones a partir de una imagen RGB; el merging de tokens visuales reduce el coste de atención en imágenes de alta resolución.
- Evaluación de conteo visual: reproducir el benchmark CountBench con clustering k-center y ratio 0.9, útil para validar tareas de conteo de objetos en escenarios controlados.
- Compresión de contexto visual en producción: aplicar el 90 % de eliminación de tokens de parche para reducir memoria y latencia en pipelines de Q&A visual, manteniendo delimitadores visuales y separadores de fila.
- Investigación sobre token merging: comparar DPC, k-means, k-center y aglomerativo en la capa 1 del language model para estudiar el impacto de las posiciones predichas frente a las posiciones heredadas.
- Análisis de vídeo con decodificación FFmpeg: usar torchcodec y `docs/EVALUATION.md` para tareas de comprensión de vídeo con compresión de tokens visuales.
- Entrenamiento o adaptación LoRA: usar el checkpoint como base con adaptadores rank-32 separados para investigar fine-tuning sobre los 118 datasets de la mezcla SFT de Molmo2.
- Inferencia en un único H100 o A100 con bf16: cargar con `AutoModelForImageTextToText` y `dtype=torch.bfloat16`, tal como indica el ejemplo de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo indica que, con `OMP_NUM_THREADS=1` durante el preprocesado de imagen, las ocho repeticiones de LoPP coincidieron exactamente con las puntuaciones publicadas, sin incluir los valores concretos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 8.779.082.448 parámetros en bf16, el peso ronda los 17,5 GB, por lo que se requiere al menos una GPU con 24 GB para inferencia sin cuantizar.
- Entrenamiento documentado: 64 GPUs H100 en dos etapas de 2.000 pasos.
- GPU recomendadas: H100 (entorno de referencia), A100 de 40/80 GB; en consumer GPU solo las de 24 GB o más podrían alojar los pesos bf16, sin datos de latencia publicados.
- Opciones de despliegue: Transformers 4.57.6 con `trust_remote_code=True`, torch 2.9.1 y torchvision 0.24.1 (CUDA 12.8), einops 0.8.2, Pillow 11.3.0; evaluación nativa con `scripts/hf_to_native.py` y `torchrun`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo2-8B-LoPP | 8.779.082.448 | no disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face, custom_code |
| allenai/Molmo2-8B (base) | no disponible en la informacion | no disponible | Referencia de la model card | Apache 2.0 (segun model card original) | Hugging Face |
| Otras alternativas multimodales de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa identificable con los datos disponibles es el modelo base allenai/Molmo2-8B, del que LoPP hereda arquitectura y limitaciones.

## Limitaciones y advertencias

- Checkpoint entrenado en una única ejecución; hereda todos los sesgos y limitaciones de Molmo2-8B.
- Riesgo de alucinación habitual en modelos visión-lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- Algunos datasets de entrenamiento tienen restricciones académicas o no comerciales propias; hay que revisar esos términos antes de un uso comercial.
- Ai2 recomienda uso de investigación y educativo según sus Responsible Use Guidelines.
- Integrar los adaptadores LoRA en los pesos bf16 altera los logits; deben aplicarse por separado.
- En el flujo de evaluación, cambios en el número de hilos de preprocesado de imagen alteran ligeramente los tensores; se recomienda `OMP_NUM_THREADS=1` y `MKL_NUM_THREADS=1`.
- OmegaConf 2.4 rechaza la configuración de muestreo; se requiere omegaconf 2.3.1.
- Requiere `trust_remote_code=True`; el autor recomienda revisar los archivos Python incluidos antes de habilitarlo.
- La conversión `hf_to_native.py` enlaza los pesos in place, por lo que deben conservarse los archivos descargados.
- Idiomas soportados y longitud de contexto no disponibles en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/MohamedDhouib1/Molmo2-8B-LoPP
- Modelo base: https://huggingface.co/allenai/Molmo2-8B
- Guía de uso responsable de Ai2: https://allenai.org/responsible-use
- Repositorio de código LoPP: no disponible en la información proporcionada (se cita `docs/EVALUATION.md` y `docs/REPRODUCE.md` dentro del code release)
- Paper LoPP: pendiente de revisión (nota del autor en la cita BibTeX)
- Resultado de búsqueda web no relacionado con el modelo (Decathlon Co-creation): https://cocreation.decathlon.fr/
