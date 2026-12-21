# Hooshaai/llava-qwen-0.5b-svd-projection-attention-scienceqa

## Resumen

`llava-qwen-0.5b-svd-projection-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro de la librería NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una cirugía de atención sobre el modelo base: se sustituyen las proyecciones lineales de la atención multi-cabeza por proyecciones factorizadas mediante SVD (`svd_projection_attention`) en 18 de las 24 capas del decodificador, manteniendo congelados el torreón de visión SigLIP, el proyector multimodal y seis capas de atención cuadrática como anclas.

El objetivo es comprimir el artefacto de pesos y estudiar el efecto de la factorización SVD en un VLM pequeño (Qwen2 de 0,5B parámetros con D=1024, H=16, head_dim=64), usando destilación de conocimiento sobre el subconjunto de ScienceQA con imágenes. El resultado declarado por el autor es un artefacto de solo 46,36 MB en safetensors FP16 (frente a 1,66 GB del base completo, una reducción del 97,3 %) con una precisión del 43,75 % en validación de ScienceQA, por debajo del 63,75 % del profesor.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de atención quirúrgica y compresión de pesos en VLMs, no como un modelo listo para producción generalista. La licencia MIT y el formato modular de NeuralOps facilitan su inspección y reutilización en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torreón de visión SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención SVD factorizada en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5B y el artefacto guardado contiene 336 tensores con 46,36 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors FP16 (`attention_weights.safetensors`, 48.617.064 bytes) + manifiesto JSON de topología quirúrgica |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un VLM con torreón SigLIP congelado, proyector MLP de dos capas y decodificador Qwen2 de 24 capas. La intervención quirúrgica reemplaza la atención multi-cabeza estándar por `SVDProjectionAttention`, que factoriza las proyecciones lineales mediante descomposición en valores singulares. El alcance es de 18 de las 24 capas del decodificador bajo un patrón `hybrid_3_1`, conservando seis capas cuadráticas ancla en los índices [3, 7, 11, 15, 19, 23]. Quedan congelados y excluidos del checkpoint el torreón de visión, el proyector multimodal, los MLP del decodificador y los embeddings; solo se guardan las atenciones modificadas y los layernorm del decodificador.

El entrenamiento se realizó en dos etapas con destilación de conocimiento sobre el subconjunto de ScienceQA con imágenes (split de validación). Se ejecutaron 303 pasos de optimización (137 en la etapa 1 y 166 en la etapa 2) en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 14.998 MB y una duración total de 120,1 segundos. El autor documenta correcciones técnicas relevantes en la implementación: fallback de Triton en `SVDProjectionLinear` para CPU/MPS, manejo nativo de GQA por SDPA sin repetición innecesaria, eliminación del casting forzado a FP16 y errores explícitos ante desajustes de forma en lugar de padding silencioso.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de razonamiento científico y STEM sobre el conjunto ScienceQA.
- Conversación multimodal con plantilla de chat incluida (`chat_template.json`).
- Razonamiento visual de un solo turno orientado a preguntas de opción múltiple con imagen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint permite reproducir el efecto de sustituir proyecciones de atención por factorizaciones SVD en un VLM de 0,5B, comparando directamente la precisión pre-KD (30,00 %) y post-KD (43,75 %) frente al profesor (63,75 %).
- Estudio de destilación de conocimiento en VLMs pequeños: con solo 303 pasos y 120 segundos de entrenamiento en una RTX 3090, sirve como banco de pruebas de bajo coste para técnicas de KD sobre subconjuntos de ScienceQA.
- Auditoría de artefactos y topologías quirúrgicas: el `surgical_manifest.json` (schema `neuralops.surgery/v2`, 336 tensores) permite verificar qué prefijos del modelo se modificaron y cuáles quedaron congelados, útil en pipelines de trazabilidad de modelos.
- Prototipado de asistentes educativos STEM: para preguntas de ciencias con soporte de imagen en inglés, el modelo puede integrarse como componente de demostración, siempre que se acepte su precisión moderada (43,75 %).
- Evaluación comparativa de operadores de atención: el zoo de NeuralOps incluye varias implementaciones (familia `svd`), y este checkpoint actúa como referencia `svd_projection_attention` para comparar frente a atención cuadrática completa.
- Despliegue de bajo consumo en entornos de laboratorio: el artefacto de 46,36 MB (frente a 1,66 GB del base) reduce el coste de almacenamiento y distribución en experimentos reproducibles, aunque requiere el modelo base para reconstruir el VLM completo.
- Formación y docencia sobre atención factorizada: el código de `neuralops/layers/svd/svd_projection_attention.py` y las métricas de entrenamiento publicadas permiten ilustrar el impacto de la SVD en la atención con datos reales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validación) | 63,75 | 30,00 | 43,75 | +13,75 |
| Perplexity en ScienceQA (subconjunto STEM con imagen, validación) | 2,45 | 5,22 | 3,06 | -2,16 |

Telemetría de entrenamiento declarada: 303 pasos (137 + 166), 120,1 s, pico de VRAM de 14.998 MB en RTX 3090, marca temporal 2026-11-11T10:46:03Z.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 14.998 MB de pico en una RTX 3090. Al tratarse de un VLM de 0,5B con torreón SigLIP congelado, la inferencia completa en FP16 debería situarse en el rango de pocos GB, pero el dato no está publicado.
- GPU recomendadas: el autor entrenó en NVIDIA GeForce RTX 3090 (24 GB). No se documentan recomendaciones de inferencia para A100, H100 u otras.
- Cabe en GPU de consumo: sí, el propio entrenamiento se realizó en una RTX 3090; no hay datos para GPUs de gama inferior.
- Opciones de despliegue: la model card referencia la librería NeuralOps y su API pública (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-svd-projection-attention-scienceqa` (este) | Base 0,5B; artefacto de 46,36 MB | No disponible | 43,75 % accuracy / 3,06 PPL (declarado) | MIT | Hugging Face, librería NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % accuracy / 2,45 PPL (según la model card) | No disponible en la información | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa directa más relevante es frente a su propio modelo base, que actúa como profesor en la destilación: el checkpoint quirúrgico pierde 20 puntos de accuracy (63,75 % → 43,75 %) a cambio de reducir el artefacto de pesos un 97,3 % (1,66 GB → 46,36 MB). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión moderada: 43,75 % de accuracy en ScienceQA, 20 puntos por debajo del modelo base; no es adecuado para aplicaciones donde se requiera alta fiabilidad en razonamiento visual.
- Sesgos conocidos: no documentados por el autor; al estar entrenado solo en ScienceQA en inglés, el dominio y la distribución de idioma están muy acotados.
- Riesgo de alucinación: no evaluado explícitamente; en un VLM de 0,5B con destilación parcial es esperable un riesgo elevado fuera del dominio de entrenamiento.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está publicada.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse por separado.
- Caveat de producción: el checkpoint no contiene el modelo completo; solo incluye las atenciones modificadas y los layernorm del decodificador (336 tensores, 46,36 MB). Para inferencia completa es necesario reconstruir el VLM con el modelo base y la topología del `surgical_manifest.json`.
- Métricas no verificadas: los resultados del `model-index` están marcados como `verified: false`; proceden del propio autor.
- Dependencia de la librería NeuralOps: el despliegue está ligado a esa librería y a su API de hub, lo que limita la portabilidad a stacks estándar como Transformers o vLLM.
- Entrenamiento muy corto (303 pasos, 120 s): el ajuste es limitado y no hay evidencia de generalización fuera de ScienceQA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-svd-projection-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `svd_projection_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_projection_attention.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (derek-thomas/ScienceQA): https://huggingface.co/datasets/derek-thomas/ScienceQA
