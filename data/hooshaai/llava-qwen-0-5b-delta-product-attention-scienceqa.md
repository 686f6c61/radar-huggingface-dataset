# Hooshaai/llava-qwen-0.5b-delta-product-attention-scienceqa

## Resumen

`llava-qwen-0.5b-delta-product-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una intervención de "attention surgery" del proyecto NeuralOps. El autor, Hooshaai, sustituye las capas de auto-atención cuadrática de 18 de las 24 capas del decodificador Qwen2 por el operador `DeltaProductAttention` (familia gated), que modela el estado mediante productos de reflexiones ortogonales de Householder para preservar la isometría y acotar el espectro de la matriz de atención.

El modelo se ha evaluado en el subconjunto con imagen de ScienceQA (validación) y se distribuye como un artefacto de pesos delta de 180,83 MB en safetensors FP16, aproximadamente un 89,4 % más pequeño que el checkpoint base completo (1,66 GB). La propuesta es relevante como ejemplo de cirugía de atención modular y compresión de checkpoints, no como un VLM competitivo: la precisión declarada es del 35,62 % frente al 63,75 % del modelo profesor, y la perplejidad se dispara a 1.823.153,49, lo que indica que la destilación no ha convergido.

Es un modelo de 0,5B parámetros con torre de visión SigLIP congelada, proyector MLP de 2 capas y decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), entrenado únicamente en inglés y publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con `DeltaProductAttention` (esquema híbrido `hybrid_3_1`) |
| Parametros totales | 0,5B (según el checkpoint base `llava-interleave-qwen-0.5b-hf`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, artefacto delta de 180,83 MB) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por una torre de visión SigLIP congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y dimensión por cabeza 64. Sobre esa base, NeuralOps aplica una cirugía de atención que reemplaza el mecanismo de auto-atención cuadrática en 18 de las 24 capas del decodificador por `DeltaProductAttention`, un operador de la familia gated implementado en `neuralops/layers/gated/flagship_fla.py`. Las seis capas restantes (índices 3, 7, 11, 15, 19 y 23) se mantienen como anclas cuadráticas, configurando un patrón híbrido `hybrid_3_1`. Los MLP del decodificador, los embeddings, el proyector multimodal y la torre de visión quedan congelados y excluidos del artefacto guardado, que solo contiene las capas de atención modificadas más los layernorms del decodificador.

El entrenamiento se realizó mediante destilación de conocimiento offline con la arquitectura de caché de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA` (subconjunto STEM con imagen). Se ejecutaron 82 pasos de optimización (26 en la etapa 1 y 56 en la etapa 2) durante 120,4 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 16.645 MB. No se documentan detalles sobre volumen de tokens, composición del dataset más allá de ScienceQA ni uso de RLHF o DPO. La innovación técnica principal es el propio `DeltaProductAttention`: rastrea el estado mediante productos acumulados de reflexiones ortogonales de Householder, lo que garantiza isometría estricta, espectro acotado y preservación de norma a lo largo de la dimensión de secuencia.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual básico sobre diagramas e ilustraciones científicas del dominio ScienceQA.
- Conversación multimodal con plantilla de chat incluida (`chat_template.json`).
- Capacidad multilingüe limitada al inglés; no se declara soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso explícito.
- No se documenta modo "thinking", audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Evaluación de técnicas de cirugía de atención: el modelo sirve como banco de pruebas reproducible para comparar `DeltaProductAttention` frente a atención cuadrática en un VLM pequeño, gracias al manifiesto quirúrgico (`surgical_manifest.json`) y a las métricas de entrenamiento incluidas.
- Investigación en compresión de checkpoints: el artefacto delta de 180,83 MB frente a los 1,66 GB del base permite estudiar esquemas de distribución parcial de pesos y reconstrucción en tiempo de carga.
- Prototipado de asistentes educativos de ciencias en inglés: puede responder preguntas sobre imágenes de ScienceQA en entornos de demostración, siempre que se acepte su precisión limitada (35,62 %).
- Docencia y divulgación sobre VLMs: su tamaño reducido (0,5B) y su licencia MIT lo hacen adecuado para talleres donde se explica la arquitectura LLaVA-Interleave y el papel del proyector multimodal.
- Experimentos de destilación offline: el pipeline de caché de representaciones documentado (0 MB de VRAM del profesor) puede replicarse con este checkpoint como estudiante en GPUs de consumo.
- Integración en pipelines de investigación con la librería `neuralops`: la API `load_surgeried_model` permite cargar el checkpoint quirúrgico directamente para estudios de ablación de capas ancla.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD / Zero-Shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validación) | 63,75 | 35,62 | 35,62 | +0,00 |
| Perplejidad en ScienceQA (subconjunto con imagen, validación) | 2,45 | 1.823.153,49 | 1.823.153,49 | +0,00 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento consumió un pico de 16.645 MB en una RTX 3090 de 24 GB; para inferencia en FP16 con un modelo de 0,5B más la torre SigLIP se estima un consumo muy inferior, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM es suficiente en la práctica para un VLM de 0,5B en FP16; el autor usó una NVIDIA GeForce RTX 3090 (24 GB) para el entrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; no se documenta una estimación oficial por cuantización.
- Opciones de despliegue: la librería `neuralops` con `load_surgeried_model` es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato delta probablemente requiera reconstruir el checkpoint completo antes de usar esos motores.
- Latencia y throughput: no disponibles; solo se documenta que el entrenamiento de 82 pasos tardó 120,4 segundos en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-delta-product-attention-scienceqa` | 0,5B | no disponible | 35,62 % accuracy; PPL 1.823.153,49 | MIT | Hugging Face (74 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | 0,5B | no disponible | 63,75 % accuracy; PPL 2,45 (según el autor) | no disponible en la información | Hugging Face |
| Otros VLM de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con su propio modelo base: la cirugía de atención reduce el artefacto un 89,4 % (de 1,66 GB a 180,83 MB) pero degrada la precisión en 28,13 puntos porcentuales y multiplica la perplejidad por más de 700.000, sin mejora tras la destilación (delta 0,00 en ambas métricas).

## Limitaciones y advertencias

- Degradación severa del rendimiento: 35,62 % de accuracy frente al 63,75 % del profesor y perplejidad de 1.823.153,49, lo que sugiere que la destilación no ha convergido y que el modelo no es fiable para uso en producción.
- Riesgo alto de alucinación y respuestas incoherentes, coherente con una perplejidad de ese orden de magnitud.
- Solo inglés; no hay soporte multilingüe declarado.
- Dominio restringido a preguntas visuales de tipo STEM (ScienceQA); no se documenta generalización fuera de ese conjunto.
- El artefacto es un delta quirúrgico que excluye la torre de visión, el proyector, los embeddings y los MLP; requiere el checkpoint base y la librería `neuralops` para reconstruirse, lo que limita su portabilidad a motores estándar.
- Licencia MIT en el repositorio NeuralOps, pero la licencia del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` no se detalla en la información proporcionada; conviene verificarla antes de un uso comercial.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.
- Longitud de contexto y opciones de cuantización no documentadas, lo que impide planificar despliegues con requisitos de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-delta-product-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `DeltaProductAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
