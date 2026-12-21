# Hooshaai/llava-qwen-0.5b-rala-attention-scienceqa

## Resumen

`llava-qwen-0.5b-rala-attention-scienceqa` es un checkpoint multimodal de tipo vision-language publicado por Hooshaai dentro del ecosistema NeuralOps. Se deriva del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una técnica de cirugía de atención denominada RALALinearAttention (Rank-Augmented Linear Attention), que sustituye la atención cuadrática por una atención lineal en 18 de las 24 capas del decodificador Qwen2.

El modelo está especializado en razonamiento visual sobre preguntas de ciencia (ScienceQA, subconjunto con imágenes) y se ha ajustado mediante destilación de conocimiento offline desde el modelo profesor. Su interés radica en el enfoque de compresión quirúrgica: el artefacto serializado ocupa 259,69 MB frente a los 1,66 GB del base en FP16, una reducción del 84,7 %, manteniendo el tower de visión SigLIP congelado y solo 6 capas de atención cuadrática como anclas.

Es un modelo pequeño (0,5B) orientado a investigación y experimentación con operadores de atención lineal y destilación, no a despliegues generalistas de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave: SigLIP vision tower congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención lineal RALA en 18/24 capas |
| Parametros totales | No disponible (modelo base de 0,5B; artefacto serializado 259,69 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, 552 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un tower de visión SigLIP de 27 capas con un proyector MLP de 2 capas y un decodificador Qwen2 de 24 capas. La cirugía NeuralOps (`hybrid_3_1`) reemplaza la self-attention de 18 de las 24 capas por `RALALinearAttention` (familia linear), conservando 6 capas cuadráticas como anclas en los índices [3, 7, 11, 15, 19, 23]. Se congelan el vision tower, el proyector, los MLP del decodificador, los embeddings y las capas ancla; solo se modifican y guardan las self-attention quirúrgicas y los layernorm del decodificador.

El ajuste se realizó mediante destilación de conocimiento offline con caché de representaciones (arquitectura NeuralOps §21.1) sobre una NVIDIA RTX 3090 de 24 GB, con 0 MB de VRAM del profesor. Se ejecutaron 316 pasos de optimización (141 en etapa 1 y 175 en etapa 2) en 120,5 segundos, con un pico de VRAM de 13.959 MB. El dataset de evaluación y ajuste es `derek-thomas/ScienceQA` (subconjunto STEM con imágenes, split de validación).

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text) y respuesta a preguntas visuales.
- Razonamiento visual sobre contenido STEM: preguntas de ciencia con apoyo de imagen.
- Conversación multi-turno mediante plantilla de chat incluida (`chat_template.json`).
- Evaluación específica en ScienceQA (subconjunto con imágenes).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni capacidades de audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en operadores de atención lineal: sirve como banco de pruebas para comparar RALALinearAttention frente a atención cuadrática en un VLM pequeño, con métricas de precisión y perplejidad ya reportadas.
- Experimentos de destilación offline: el pipeline NeuralOps de caché de representaciones permite reproducir el ajuste en una única RTX 3090 sin cargar el profesor en GPU.
- Evaluación académica de razonamiento visual STEM: útil para medir el impacto de la cirugía de atención en tareas de ScienceQA con imágenes.
- Prototipado de asistentes educativos de ciencia en inglés: el modelo responde preguntas visuales sobre diagramas y figuras científicas, aunque con precisión moderada (45 %).
- Estudio de compresión de modelos multimodales: el artefacto de 259,69 MB frente a 1,66 GB permite analizar el compromiso entre tamaño y calidad.
- Base para ablaciones de capas ancla: los 6 índices cuadráticos conservados permiten estudiar cuántas capas cuadráticas son necesarias para mantener el rendimiento.
- Integración en pipelines de investigación con la librería `neuralops`, no recomendada para producción generalista.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA, subconjunto STEM con imágenes, split de validación:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 40,00 | 45,00 | +5,00 |
| Perplexity | 2,45 | 243,65 | 3,16 | -240,49 |

Telemetría de entrenamiento: 316 pasos, 120,5 s, pico de VRAM 13.959 MB en RTX 3090 (24 GB).

## Requisitos de hardware

- El artefacto serializado pesa 259,69 MB en FP16; el paquete completo ocupa 274,88 MB.
- Al derivar de un modelo de 0,5B, la inferencia cabe holgadamente en GPUs de consumo; el entrenamiento documentado usó una RTX 3090 de 24 GB con pico de 13.959 MB.
- GPU recomendadas para entrenamiento: RTX 3090 o superior; para inferencia, cualquier GPU con varios GB de VRAM es suficiente.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-rala-attention-scienceqa | 0,5B (base) | No disponible | 45,00 % accuracy (no verificado) | MIT | Hugging Face (48 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5B | No disponible | 63,75 % accuracy (según el autor) | No disponible | Hugging Face |
| Otras variantes NeuralOps Attention Zoo | No disponible | No disponible | No disponible | MIT (según repo) | No disponible |

## Limitaciones y advertencias

- La precisión final (45 %) es 18,75 puntos inferior a la del profesor (63,75 %); la cirugía de atención degrada notablemente el rendimiento.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`).
- Solo soporta inglés.
- El modelo está especializado en ScienceQA; su generalización a otras tareas visuales no está documentada.
- Riesgo de alucinación en preguntas visuales fuera de distribución, agravado por el tamaño reducido (0,5B).
- La licencia MIT del checkpoint remite al LICENSE del repositorio NeuralOps; conviene verificar la licencia del modelo base antes de uso comercial.
- Requiere la librería `neuralops` para la carga documentada; no hay formato GGUF ni integración estándar con transformers documentada.
- No se documenta longitud de contexto, sesgos ni comportamiento en conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-rala-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación RALALinearAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/rala_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
