# Hooshaai/llava-qwen-0.5b-hybrid-attention-scienceqa

## Resumen

`llava-qwen-0.5b-hybrid-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugía de atención denominada `hybrid_attention` (familia `hybrid`), publicada por el autor Hooshaai dentro del ecosistema NeuralOps. El modelo combina una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), y sustituye la atención cuadrática en 18 de las 24 capas por una atención híbrida con fusión dinámica por cabeza.

El problema que aborda es la reducción del coste computacional de la atención en un VLM pequeño sin perder calidad: tras un proceso de destilación de conocimiento offline (caché de representaciones del profesor), el modelo recupera buena parte del rendimiento del profesor en ScienceQA, pasando de 33,12 % a 58,75 % de precisión, frente al 63,75 % del profesor original. El artefacto serializado ocupa 180,79 MB frente a los 1,66 GB del base FP16 completo (un 89,4 % menos), lo que lo hace atractivo para entornos con VRAM limitada.

Es relevante ahora porque demuestra una técnica reproducible de "attention surgery" aplicable a VLMs de 0,5 B parámetros, útil para investigación en eficiencia de atención y para despliegues en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención híbrida en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5 B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16); artefacto `attention_weights.safetensors` de 180,79 MB |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por una torre de visión SigLIP congelada de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y dimensión por cabeza 64. La cirugía aplicada, `hybrid_attention` (HybridAttention, familia `hybrid`), sustituye la self-attention cuadrática en 18 de las 24 capas del decodificador por una atención híbrida que combina softmax y atención lineal con fusión dinámica por cabeza; se mantienen como anclas cuadráticas las capas [3, 7, 11, 15, 19, 23]. Quedan congelados y excluidos del guardado la torre de visión, el proyector, los MLP del decodificador y los embeddings; solo se guardan las 18 capas modificadas y los layernorm del decodificador entrenados.

El entrenamiento se realizó mediante destilación de conocimiento offline con la arquitectura NeuralOps Offline Representation Caching (§21.1), sobre una NVIDIA GeForce RTX 3090 de 24 GB y con 0 MB de VRAM ocupada por el profesor en GPU. Se ejecutaron 175 pasos de optimización (5 en la etapa 1 y 170 en la etapa 2) en 120,2 s, con un pico de VRAM de 22.236 MB. El dataset empleado es `derek-thomas/ScienceQA`, evaluado sobre el subconjunto de validación con imágenes de tipo STEM.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de razonamiento STEM, especialmente en el dominio ScienceQA.
- Formato conversacional con plantilla de chat (`chat_template.json`).
- Razonamiento multimodal básico sobre figuras y diagramas científicos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, audio, visión adicional): no disponible; únicamente visión.

## Casos de uso

- Evaluación comparativa de técnicas de atención eficiente: el checkpoint permite medir directamente el impacto de `hybrid_attention` frente a la atención cuadrática del base en ScienceQA, con métricas de precisión y perplejidad ya reportadas.
- Prototipado de tutores educativos STEM en inglés: el modelo responde preguntas visuales sobre diagramas científicos con 58,75 % de precisión en el subconjunto con imágenes de ScienceQA, suficiente para experimentación en entornos de bajo presupuesto.
- Investigación en destilación de conocimiento multimodal: sirve como caso reproducible de destilación offline con 0 MB de VRAM del profesor en GPU, útil para estudiar el compromiso entre tamaño de artefacto y calidad.
- Despliegue en GPU de consumo para demos de VQA: con 180,79 MB de pesos en FP16, cabe con holgura en tarjetas de 8 GB o incluso menores, permitiendo prototipos locales de pregunta-respuesta sobre imágenes.
- Integración en pipelines de evaluación de atención: al exponer un manifiesto quirúrgico (`surgical_manifest.json`) con las capas modificadas, facilita la comparación sistemática entre variantes del zoo de atención.
- Base para fine-tuning específico de dominio: su licencia MIT y su tamaño reducido lo hacen adecuado como punto de partida para ajustar tareas STEM concretas en inglés sin requerir infraestructura de gran escala.
- Análisis de ahorro de almacenamiento en servicios de modelos: el artefacto de 180,79 MB frente a 1,66 GB del base permite reducir el coste de distribución y almacenamiento en repositorios de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset / Tarea | Metrica | Valor |
|---|---|---|
| ScienceQA (Image-Bearing STEM Subset, validation) | Accuracy (%) | 58,75 |
| ScienceQA (Image-Bearing STEM Subset, validation) | Perplexity | 2,28 |

Comparativa interna reportada por el autor en la model card:

| Metrica | Teacher Baseline | Pre-KD / Zero-Shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 33,12 | 58,75 | +25,63 |
| Perplexity (PPL) | 2,45 | 6,30 | 2,28 | -4,02 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 180,79 MB en FP16, por lo que la inferencia completa con activaciones y torre de visión requiere previsiblemente varios GB, pero no se publica cifra exacta.
- GPU recomendadas: no disponible; el autor usó una RTX 3090 (24 GB) para el entrenamiento con un pico de 22.236 MB.
- GPU de consumo: el tamaño reducido del artefacto sugiere viabilidad en tarjetas de 8 GB o superiores, aunque no hay confirmación oficial.
- Opciones de despliegue: el modelo se carga mediante la librería `neuralops` (`load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-hybrid-attention-scienceqa | ~0,5 B (base) | No disponible | 58,75 % acc., PPL 2,28 en ScienceQA (validation) | MIT | Hugging Face (repo 0,2 GB) |
| llava-hf/llava-interleave-qwen-0.5b-hf (base) | ~0,5 B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Teacher baseline (referido en la model card) | No disponible | No disponible | 63,75 % acc., PPL 2,45 en ScienceQA (validation) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre ScienceQA en inglés, puede heredar sesgos del dataset.
- Riesgo de alucinación: no evaluado explícitamente; la precisión de 58,75 % en ScienceQA indica que un 41,25 % de respuestas son incorrectas en ese subconjunto.
- Limitaciones de contexto e idioma: solo inglés; longitud de contexto no especificada.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el enlace de licencia apunta a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`.
- Caveats para producción: los benchmarks están marcados como no verificados (`verified: false`); el modelo requiere la librería `neuralops` para cargarse, lo que limita la portabilidad frente a ecosistemas estándar (transformers, vLLM); el artefacto guarda solo las capas modificadas y depende del base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el modelo completo; el pipeline es únicamente `image-text-to-text` y no se documentan capacidades de tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-hybrid-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Implementación de HybridAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/hybrid_attention.py
- Licencia (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
