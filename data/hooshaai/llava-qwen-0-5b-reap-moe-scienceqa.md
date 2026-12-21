# Hooshaai/llava-qwen-0.5b-reap-moe-scienceqa

## Resumen

`llava-qwen-0.5b-reap-moe-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugía de atención denominada REAP-MoE (Robust Expert Allocation and Pruning Mixture of Experts Attention), implementada en la librería NeuralOps del autor Hooshaai. El modelo combina una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas, y sustituye la atención cuadrática en 18 de esas 24 capas por módulos de atención dispersa con asignación de expertos.

La motivación es reducir el coste computacional y el tamaño en disco del VLM base (1,66 GB en FP16) manteniendo la precisión en razonamiento visual STEM. El artefacto serializado ocupa 411,64 MB (un 75,8 % menos, 4,13x más pequeño) e incluye únicamente los pesos de atención modificados y los layernorms entrenados, no el modelo completo.

El checkpoint se ha ajustado con destilación de conocimiento sobre el subconjunto con imagen de ScienceQA (validación), donde declara un 64,38 % de accuracy y una perplejidad de 2,60, ligeramente por encima del profesor base (63,75 % de accuracy, 2,45 de perplejidad). Es relevante como ejemplo reproducible de compresión de atención en VLMs pequeños, aunque su ámbito de evaluación es estrecho y sus métricas no están verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atención REAP-MoE dispersa (`hybrid_3_1`), 6 capas ancla cuadráticas en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base es de la familia 0,5B y el artefacto guardado contiene 1272 tensores en FP16 |
| Parametros activos | No disponible (el autor describe REAP-MoE como "Mixture of Experts Attention", sin detallar número de expertos ni parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (safetensors FP16, solo atención y layernorms; `weights_format=attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`: una torre de visión SigLIP congelada que alimenta, a través de un proyector MLP de dos capas, un decodificador Qwen2 de 24 capas con dimensión oculta 1024 y 16 cabezas de atención de dimensión 64. Sobre esa base, NeuralOps aplica una cirugía de atención: 18 de las 24 capas del decodificador reemplazan la atención cuadrática por el operador `REAPMoEAttention` (familia `sparse`, implementado en `neuralops/layers/sparse/reap_moe.py`), mientras que 6 capas ancla en los índices 3, 7, 11, 15, 19 y 23 conservan atención cuadrática. La torre de visión, el proyector, los MLP del decodificador y los embeddings permanecen congelados y no se guardan en el repositorio.

El entrenamiento se realizó con destilación de conocimiento desde el modelo base sobre el subconjunto con imagen de ScienceQA. Según la model card, se ejecutaron 317 pasos de optimización (142 en la etapa 1 y 175 en la etapa 2) en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 16.153 MB y una duración total de 120,4 segundos. No se detalla el número de tokens de entrenamiento, la composición del dataset más allá de ScienceQA, ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a pregunta-respuesta visual.
- Razonamiento visual sobre contenidos STEM: la evaluación se centra en ScienceQA con imágenes.
- Respuesta en formato conversacional, con plantilla de chat incluida (`chat_template.json`).
- Capacidad de seguir instrucciones de formato, como responder con la letra de la opción en preguntas de elección múltiple.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitado al inglés.
- Modo de razonamiento extendido (etiquetas think), visión adicional o audio: no disponible.

## Casos de uso

- Evaluación de técnicas de compresión de atención: el checkpoint sirve como referencia reproducible para comparar cirugías de atención dispersa frente al VLM base en un benchmark acotado como ScienceQA.
- Investigación en destilación de conocimiento para VLMs: permite estudiar cómo recuperar precisión tras una poda agresiva de atención (de 31,87 % a 64,38 % en ScienceQA) con pocos pasos de entrenamiento en una GPU de consumo.
- Prototipado de asistentes educativos STEM en inglés: el modelo responde preguntas de ciencias con imagen y opciones múltiples, adecuado para demos de bajo coste en un portátil con GPU.
- Clasificación y respuesta automática de ítems de elección múltiple con imagen: puede integrarse en pipelines de corrección o generación de explicaciones para bancos de preguntas tipo ScienceQA.
- Despliegue en entornos con memoria limitada: al ocupar 411,64 MB el artefacto de atención, es viable cargarlo en GPUs de gama media o incluso en CPU para pruebas de inferencia puntual.
- Base para experimentos de atención híbrida: las 6 capas ancla cuadráticas y las 18 dispersas permiten estudiar el equilibrio entre coste y calidad en arquitecturas VLM pequeñas.
- Generación de datos sintéticos de QA visual en inglés: puede usarse para preetiquetar pares imagen-pregunta en dominios científicos antes de una revisión humana.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validación:

| Metrica | Profesor base | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 31,87 | 64,38 | +32,51 |
| Perplejidad | 2,45 | 5,12 | 2,60 | -2,52 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento alcanzó un pico de 16.153 MB en una RTX 3090 de 24 GB. Al tratarse de un modelo de la familia 0,5B con torre SigLIP, la inferencia en FP16 debería situarse muy por debajo de esa cifra, pero no hay medición publicada.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la hardware usada para el ajuste; para inferencia, cualquier GPU con suficiente VRAM para el modelo base de 1,66 GB en FP16.
- GPU de consumo: cabe previsiblemente en GPUs consumer de 8 GB o superiores, aunque no se aporta medición concreta.
- Opciones de despliegue: la model card muestra carga mediante `neuralops.hub.load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-reap-moe-scienceqa` | Familia 0,5B (artefacto de atención de 411,64 MB) | No disponible | 64,38 % accuracy en ScienceQA (validación, con imagen) | MIT | Hugging Face (55 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor base) | Familia 0,5B (1,66 GB en FP16) | No disponible | 63,75 % accuracy en ScienceQA (validación, con imagen) | No disponible en la información | Hugging Face |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas de la misma categoría.

## Limitaciones y advertencias

- Evaluación muy acotada: solo se reporta ScienceQA con imagen en validación; no hay evidencia de generalización a otras tareas visuales.
- Métricas no verificadas (`verified: false` en el model-index): los resultados son declarados por el autor.
- El artefacto guardado contiene únicamente pesos de atención y layernorms (`attention_only_fp16`); requiere el modelo base y la librería NeuralOps para cargarse, no es un checkpoint autónomo estándar de transformers.
- Solo inglés: no hay soporte multilingüe documentado.
- Longitud de contexto no especificada, lo que impide planificar casos de uso con entradas largas.
- Riesgo de alucinación inherente a un modelo de 0,5B ajustado con destilación sobre un dataset específico; no se han publicado evaluaciones de robustez ni de sesgos.
- La licencia MIT se enlaza a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`, no a un fichero del propio repositorio de Hugging Face; conviene verificar los términos antes de uso comercial.
- El nombre del autor en Hugging Face (`Hooshaai`) difiere del identificador usado en el código de ejemplo (`tahamajs`); hay que confirmar la ruta correcta de carga.
- No se documenta compatibilidad con ecosistemas de despliegue estándar (vLLM, TGI, llama.cpp), lo que limita su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-reap-moe-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador REAP-MoE: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/reap_moe.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
