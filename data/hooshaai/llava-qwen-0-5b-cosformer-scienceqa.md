# Hooshaai/llava-qwen-0.5b-cosformer-scienceqa

## Resumen

`llava-qwen-0.5b-cosformer-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante cirugía de atención (attention surgery) y destilación de conocimiento, publicado por el autor Hooshaai bajo el framework NeuralOps. El modelo sustituye la atención cuadrática estándar de 18 de las 24 capas del decodificador Qwen2 por una atención lineal Cosformer (`CosformerAttention`, familia `linear`), manteniendo 6 capas ancla cuadráticas en los índices `[3, 7, 11, 15, 19, 23]` en un esquema híbrido `hybrid_3_1`.

El propósito del checkpoint es demostrar la viabilidad de comprimir y acelerar un VLM pequeño (0,5B parámetros) mediante operadores de atención lineal, evaluando el impacto en razonamiento visual sobre el subconjunto con imágenes de ScienceQA (validación). El artefacto serializado ocupa 184,78 MB en safetensors FP16, un 89,1 % menos que el modelo base completo (1,66 GB), lo que lo hace atractivo para experimentación en GPUs de consumo y para estudiar el compromiso precisión/eficiencia en atención lineal.

Es relevante ahora porque documenta de forma reproducible el coste de sustituir atención cuadrática por lineal en un VLM: la precisión cae del 63,75 % del profesor al 45,00 % tras la destilación, con una perplejidad de 3,38 frente a 2,45 del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atención lineal Cosformer en 18/24 capas, 6 capas cuadráticas ancla |
| Parametros totales | 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirúrgico de 184,78 MB) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y `head_dim` 64. La cirugía reemplaza la autoatención en 18 de las 24 capas por `CosformerAttention` (operador de familia lineal con atención local híbrida), dejando 6 capas cuadráticas intactas en los índices `[3, 7, 11, 15, 19, 23]` como anclas. Solo se modifican y guardan las capas `self_attn` afectadas y los layernorms del decodificador; la torre de visión, el proyector, los MLP y los embeddings permanecen congelados y excluidos del artefacto.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. Se ejecutaron 101 pasos de optimización (33 en la etapa 1 y 68 en la etapa 2) durante 120,5 s en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 19.937 MB y 0 MB de VRAM dedicada al profesor. La innovación técnica principal es el propio esquema de atención lineal híbrida y el flujo de destilación sin profesor en GPU.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM, orientada al formato de opción múltiple de ScienceQA.
- Conversación multimodal básica con plantilla de chat (`chat_template.json` incluido).
- Razonamiento visual de un solo turno sobre figuras e imágenes de contenido científico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de atención lineal en VLMs: usar el checkpoint como banco de pruebas para medir el impacto de sustituir atención cuadrática por Cosformer en tareas de razonamiento visual, comparando directamente contra el modelo base en ScienceQA.
- Investigación en destilación de conocimiento: reproducir el flujo de caché offline de representaciones con 0 MB de VRAM de profesor en una RTX 3090 y analizar la recuperación de precisión (de 30,63 % en cero-shot a 45,00 % tras destilación).
- Prototipado de asistentes educativos STEM: integrar el modelo en demos de preguntas y respuestas sobre diagramas científicos en inglés, aceptando la precisión moderada (45 %) como compromiso por el tamaño reducido (0,5B) y el artefacto de 184,78 MB.
- Despliegue en entornos con memoria limitada: el delta de pesos de 184,78 MB permite cargar el modelo quirúrgico sobre el base en GPUs de consumo para experimentos de inferencia multimodal de bajo coste.
- Estudio de compresión de modelos: analizar el manifiesto quirúrgico (`surgical_manifest.json`) y la topología híbrida `hybrid_3_1` para diseñar esquemas de compresión alternativos en otros VLMs.
- Benchmarking reproducible de operadores de atención: comparar `cosformer` frente a otros operadores del zoo de NeuralOps sobre el mismo subconjunto de ScienceQA con imágenes, usando las métricas de precisión y perplejidad ya publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados) sobre ScienceQA, subconjunto con imágenes STEM, split de validación:

| Metrica | Profesor (base) | Cero-shot previo a KD | Final tras KD | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 30,63 | 45,00 | +14,37 |
| Perplejidad | 2,45 | 121,07 | 3,38 | -117,69 |

Telemetría de entrenamiento declarada: 101 pasos de optimización, 120,5 s de duración, pico de 19.937 MB de VRAM en RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto quirúrgico pesa 184,78 MB en FP16 y el modelo base completo 1,66 GB, por lo que la inferencia completa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entrenó en NVIDIA GeForce RTX 3090 (24 GB); no se especifican requisitos mínimos de inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM para el modelo completo en FP16, aunque no hay cifras oficiales.
- Opciones de despliegue: el modelo usa la librería `neuralops` y la API `neuralops.hub.load_surgeried_model`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision ScienceQA (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-cosformer-scienceqa` | 0,5B | No disponible | 45,00 % (declarado, no verificado) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | 0,5B | No disponible | 63,75 % (referencia del autor) | No disponible | Hugging Face |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La precisión final (45,00 %) está muy por debajo del profesor (63,75 %), una caída de 18,75 puntos porcentuales; no es adecuado para producción con requisitos de exactitud.
- Las métricas del `model-index` están marcadas como no verificadas (`verified: false`) y proceden únicamente del autor.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No se documenta la longitud de contexto máxima del modelo.
- El checkpoint es un delta quirúrgico: requiere cargarse sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` mediante la API de NeuralOps, no como un modelo autónomo estándar de transformers.
- No hay soporte documentado para tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación no cuantificado; al ser un modelo de 0,5B especializado en un subconjunto de ScienceQA, su generalización fuera de dominio es incierta.
- La licencia MIT se enlaza a un archivo del repositorio de NeuralOps en GitHub, no a un `LICENSE` dentro del repo del modelo.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-cosformer-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de CosformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/cosformer.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
