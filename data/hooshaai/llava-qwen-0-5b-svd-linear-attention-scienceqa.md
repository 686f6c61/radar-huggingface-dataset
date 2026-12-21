# Hooshaai/llava-qwen-0.5b-svd-linear-attention-scienceqa

## Resumen

LLaVA-Qwen-0.5B con atención lineal SVD es un checkpoint experimental de visión-lenguaje publicado por Hooshaai dentro del proyecto NeuralOps. Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y head_dim 64) y sustituye la atención cuadrática estándar por un operador `SVDLinearAttention` (atención lineal factorizada mediante SVD con compuerta de decaimiento exponencial opcional) en 18 de las 24 capas del decodificador, bajo un esquema híbrido 3:1 que conserva 6 capas de atención cuadrática como anclas.

El objetivo del experimento es reducir el coste computacional y el tamaño del artefacto mediante cirugía de atención y destilación de conocimiento, evaluando el impacto en razonamiento visual STEM sobre el subconjunto con imágenes de ScienceQA (split de validación). El resultado declarado por el autor es una precisión del 50,62 % y una perplejidad de 2,73 tras la destilación, frente al 63,75 % y 2,45 del modelo profesor, lo que sitúa al modelo por debajo del techo del profesor pero muy por encima de su estado previo a la destilación (31,87 % de precisión y perplejidad 607,29).

Su relevancia es fundamentalmente metodológica: demuestra que es posible empaquetar únicamente los pesos quirúrgicos modificados (80,71 MB en safetensors FP16 frente a 1,66 GB del modelo base completo, un 95,3 % menos) y reconstruir el modelo aplicando ese delta sobre el checkpoint original. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaVA híbrido: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atención lineal SVD en 18 capas y atención cuadrática en 6 capas ancla (índices 3, 7, 11, 15, 19, 23) |
| Parámetros totales | No disponible de forma explícita; el modelo base es de la familia 0,5B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos serializados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors FP16 (`attention_weights.safetensors`, 80,71 MB); requiere el checkpoint base para reconstruir el modelo completo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved de `llava-hf/llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con D=1024, H=16 y head_dim=64. Sobre esa base, la cirugía reemplaza el módulo `self_attn` en 18 de las 24 capas por `SVDLinearAttention`, un operador de atención lineal factorizado por SVD con compuerta de decaimiento exponencial opcional. Las 6 capas restantes (3, 7, 11, 15, 19 y 23) mantienen atención cuadrática como anclas, siguiendo el patrón híbrido `hybrid_3_1`. Quedan congelados y excluidos del artefacto la torre visual, el proyector, los MLP del decodificador y los embeddings; solo se guardan las 18 capas modificadas más los layernorm del decodificador entrenados.

El entrenamiento se realizó mediante destilación de conocimiento desde el modelo base como profesor, sobre el dataset `derek-thomas/ScienceQA` (subconjunto STEM con imágenes). Se ejecutaron 293 pasos de optimización en dos etapas (133 en la etapa 1 y 160 en la etapa 2) durante 120,1 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 16 264 MB. El manifiesto quirúrgico (`surgical_manifest.json`, esquema `neuralops.surgery/v2`) registra 426 tensores guardados con formato `attention_only_fp16`.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo test sobre contenido STEM (ScienceQA), incluyendo selección de letra de opción.
- Razonamiento multimodal básico sobre figuras, diagramas y elementos visuales de ciencias.
- Conversación multi-turno mediante plantilla de chat (`chat_template.json`).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni entrada de audio.

## Casos de uso

- Evaluación comparativa de operadores de atención: el checkpoint sirve como referencia reproducible para medir la degradación de precisión al sustituir atención cuadrática por atención lineal SVD en un VLM de 0,5B, con métricas declaradas de precisión y perplejidad sobre ScienceQA.
- Investigación en cirugía de atención y compresión de modelos: el formato de delta quirúrgico (80,71 MB sobre un base de 1,66 GB) permite estudiar técnicas de empaquetado selectivo de pesos y reconstrucción en tiempo de carga.
- Destilación de conocimiento desde modelos profesor a arquitecturas modificadas: el flujo de dos etapas y las métricas pre/post destilación (31,87 % → 50,62 %) sirven de plantilla para experimentos similares en otros dominios.
- Prototipado de asistentes educativos STEM en inglés: para preguntas de ciencias con imagen en entornos de bajo presupuesto de cómputo, siempre que se acepte una precisión moderada (~50 % en el subconjunto evaluado).
- Banco de pruebas para pipelines de inferencia multimodal con arquitecturas híbridas: útil para validar que frameworks como vLLM o TGI soportan capas de atención lineal intercaladas con capas cuadráticas.
- Docencia y formación en arquitecturas VLM: el modelo, por su tamaño reducido y su manifiesto quirúrgico explícito, es adecuado para explicar cómo se compone un LLaVA (torre visual, proyector, decodificador) y cómo se modifica quirúrgicamente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto STEM con imágenes, split de validación:

| Métrica | Profesor (base) | Pre-destilación (zero-shot) | Post-destilación (final) | Delta |
|---|---:|---:|---:|---:|
| Precisión (%) | 63,75 | 31,87 | 50,62 | +18,75 |
| Perplejidad | 2,45 | 607,29 | 2,73 | -604,56 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 16 264 MB en una RTX 3090 de 24 GB. Al ser un modelo de la familia 0,5B, la inferencia en FP16 debería situarse en un rango de pocos GB, aunque no hay cifra publicada.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la hardware usada para el entrenamiento. No hay recomendaciones publicadas para inferencia.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs de consumo con suficiente VRAM para un VLM de 0,5B, pero no se documenta.
- Opciones de despliegue: la model card solo documenta la API pública de NeuralOps (`neuralops.hub.load_surgeried_model`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la naturaleza híbrida de las capas de atención y el formato de delta quirúrgico hacen probable que estos frameworks no funcionen sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/llava-qwen-0.5b-svd-linear-attention-scienceqa | Familia 0,5B (delta de 80,71 MB) | No disponible | 50,62 % precisión, PPL 2,73 (validación, subconjunto con imágenes) | MIT | Hugging Face, requiere base `llava-interleave-qwen-0.5b-hf` |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | Familia 0,5B | No disponible | 63,75 % precisión, PPL 2,45 (mismo split, según el autor) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión inferior al modelo base: 50,62 % frente a 63,75 % en ScienceQA, una caída de 13,13 puntos porcentuales tras la cirugía y la destilación.
- Evaluación muy limitada: solo se reporta un benchmark (ScienceQA, subconjunto con imágenes, validación) y las métricas están marcadas como no verificadas (`verified: false`).
- Idioma único: solo inglés; no hay soporte multilingüe documentado.
- Contexto no documentado: se desconoce la longitud máxima de contexto efectiva tras la sustitución de capas de atención.
- Riesgo de alucinación: no evaluado; al ser un modelo de 0,5B entrenado con destilación sobre un dataset específico, la generalización fuera de ScienceQA es incierta.
- Sesgos: no documentados.
- Licencia MIT: permite uso comercial, pero el artefacto es un delta que depende del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, cuyas condiciones de licencia deben verificarse por separado.
- Formato no estándar: los pesos son solo deltas quirúrgicos en `attention_weights.safetensors` y requieren la librería `neuralops` y el checkpoint base para reconstruir el modelo; no es un checkpoint autónomo.
- No apto para producción sin validación adicional: el autor no documenta pruebas fuera del benchmark declarado, ni latencias, ni comportamiento en conversaciones abiertas.
- Posible discrepancia de identificador: la model card cita `tahamajs/llava-qwen-0.5b-svd-linear-attention-scienceqa` en el ejemplo de carga, mientras que el ID del repositorio es `Hooshaai/llava-qwen-0.5b-svd-linear-attention-scienceqa`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-svd-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_linear_attention.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
