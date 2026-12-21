# Hooshaai/llava-qwen-0.5b-fusion-attn-scienceqa

## Resumen

`llava-qwen-0.5b-fusion-attn-scienceqa` es un checkpoint multimodal de tipo vision-language model (VLM) publicado por Hooshaai, derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una intervención de "cirugía de atención" (attention surgery) y destilación de conocimiento. El modelo sustituye la atención densa cuadrática en 18 de las 24 capas del decoder Qwen2 por un operador híbrido denominado `fusion_attn` (FUSIONATTN), que combina atención densa para secuencias cortas o cross-attention con atención dispersa con block gating para secuencias largas.

La relevancia de este checkpoint no radica en su rendimiento absoluto, sino en su carácter experimental: demuestra que es posible reducir drásticamente el tamaño del artefacto en disco (de 1,66 GB a 148,77 MB, un 91,3 % menos) manteniendo una precisión razonable en tareas de razonamiento visual STEM. Está pensado como pieza de una "Attention Surgery Zoo" de NeuralOps, una colección de checkpoints quirúrgicos para comparar operadores de atención alternativos sobre una misma arquitectura base.

El modelo se distribuye bajo licencia MIT, está orientado a inglés y se evalúa sobre el subconjunto de ScienceQA con imágenes (split de validación), donde alcanza un 43,75 % de accuracy y una perplejidad de 6,12 según los datos declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con operador `fusion_attn` en 18/24 capas |
| Parametros totales | No disponible (modelo base de 0,5B; el artefacto serializado pesa 148,77 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirúrgico en FP16) + manifiesto JSON y tokenizador BPE |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un vision tower SigLIP congelado de 27 capas, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim 64. La intervención quirúrgica reemplaza el módulo `self_attn` en 18 de las 24 capas del decoder (esquema `hybrid_3_1`) por el operador `fusion_attn`, que dispone de dos rutas de ejecución: atención densa cuando la secuencia tiene N ≤ 128 o cuando se trata de cross-attention, y atención dispersa con block gating para secuencias largas. Se conservan seis capas ancla cuadráticas en los índices [3, 7, 11, 15, 19, 23], junto con los MLP, embeddings, el vision tower y el proyector, que permanecen congelados y excluidos del artefacto serializado.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps sobre el dataset `derek-thomas/ScienceQA`. El proceso constó de 233 pasos de optimización (77 en la etapa 1 y 156 en la etapa 2), con una duración total de 120,4 segundos y un pico de VRAM de 14.613 MB en una NVIDIA GeForce RTX 3090 (24 GB), sin VRAM de profesor en GPU. Los resultados declarados muestran que la destilación recupera parte de la degradación inicial: la accuracy pasa del 31,87 % (zero-shot tras la cirugía) al 43,75 % final, frente al 63,75 % del profesor original; la perplejidad baja de 20,78 a 6,12, frente a 2,45 del profesor.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en formato conversacional.
- Respuesta a preguntas visuales de tipo STEM (ScienceQA), incluyendo preguntas de opción múltiple con imagen.
- Razonamiento visual básico sobre figuras, diagramas y contenido científico elemental.
- Formato de chat con plantilla (`chat_template.json`) para conversaciones multi-turno.
- Procesamiento de imágenes mediante preprocesador SigLIP configurado en el repositorio.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de audio, vídeo ni agentes multi-paso.

## Casos de uso

- Evaluación comparativa de operadores de atención: el checkpoint sirve como referencia experimental para medir el impacto de `fusion_attn` frente a atención densa sobre una misma base LLaVA-Qwen-0.5B, usando ScienceQA como banco de pruebas reproducible.
- Investigación en destilación de conocimiento eficiente en VRAM: el pipeline de NeuralOps con caché offline de representaciones permite reproducir el entrenamiento en una única RTX 3090, útil para laboratorios con recursos limitados que estudian compresión de VLMs.
- Prototipado de asistentes educativos STEM de bajo coste: con 148,77 MB de artefacto, el modelo puede desplegarse en entornos con almacenamiento y memoria restringidos para responder preguntas visuales sencillas de ciencias.
- Docencia y formación en técnicas de cirugía de atención: el repositorio incluye manifiesto quirúrgico y métricas legibles por máquina, lo que facilita su uso como material didáctico para explicar atención híbrida y block gating.
- Integración en pipelines de investigación sobre atención dispersa: los seis capas ancla cuadráticas y las 18 capas híbridas permiten estudiar el equilibrio entre coste computacional y calidad de representación en secuencias largas.
- Validación de infraestructura de serialización diferencial: el delta de pesos de 148,77 MB frente a los 1,66 GB del base demuestra un flujo de empaquetado quirúrgico reutilizable para otros checkpoints de la zoo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD (zero-shot tras cirugia) | Post-KD (final) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validation) | 63,75 | 31,87 | 43,75 | +11,88 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validation) | 2,45 | 20,78 | 6,12 | -14,66 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto serializado ocupa 148,77 MB en FP16, pero la inferencia requiere cargar además el vision tower SigLIP congelado, el proyector y el resto de componentes del modelo base, por lo que el consumo real será superior al del delta.
- GPU recomendadas: el autor reporta entrenamiento en NVIDIA GeForce RTX 3090 (24 GB) con un pico de 14.613 MB; para inferencia se espera que quepa en GPUs consumer de gama media-alta, aunque no se documentan mediciones específicas.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090 y tarjetas con VRAM similar; no se confirma para GPUs de 8 GB o menos.
- Opciones de despliegue: la model card utiliza la librería `neuralops` con la API `load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor solo reporta tiempos de entrenamiento (120,4 s para 233 pasos), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-fusion-attn-scienceqa` | ~0,5B (delta 148,77 MB) | No disponible | 43,75 % accuracy / 6,12 PPL (declarado) | MIT | Hugging Face, librería `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | ~0,5B (1,66 GB) | No disponible | 63,75 % accuracy / 2,45 PPL (declarado por el autor) | No disponible en la informacion | Hugging Face, transformers |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otras alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El rendimiento es notablemente inferior al del modelo base: 43,75 % frente a 63,75 % de accuracy en ScienceQA, una caída de 20 puntos porcentuales pese a la destilación.
- La evaluación se limita a un único dataset (ScienceQA, subconjunto con imagen, split de validación) y los resultados están marcados como no verificados (`verified: false`) en el model-index.
- El checkpoint es un delta quirúrgico: no contiene los pesos completos del modelo, sino solo las capas modificadas y los layernorms entrenados; requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar.
- El operador `fusion_attn` y la API de carga dependen de la librería `neuralops`, lo que limita la portabilidad a ecosistemas estándar como transformers, vLLM o llama.cpp.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se documenta longitud de contexto máxima ni comportamiento en secuencias largas más allá de la descripción cualitativa del block gating.
- Riesgo de alucinación no cuantificado; al tratarse de un modelo de 0,5B con accuracy moderada, la fiabilidad en producción es baja.
- La licencia MIT permite uso comercial, pero el modelo base y la librería `neuralops` pueden tener condiciones adicionales no detalladas en la información disponible.
- El repositorio tiene 34 descargas y 0 likes, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-fusion-attn-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `fusion_attn`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/fusion_attn.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
