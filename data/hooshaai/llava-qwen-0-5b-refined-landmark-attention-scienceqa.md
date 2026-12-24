# Hooshaai/llava-qwen-0.5b-refined-landmark-attention-scienceqa

## Resumen

`llava-qwen-0.5b-refined-landmark-attention-scienceqa` es un checkpoint multimodal de tipo vision-language desarrollado por Hooshaai dentro del proyecto NeuralOps. Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada + proyector MLP de 2 capas + decoder Qwen2 de 0,5B parámetros) y aplica una cirugía de atención selectiva: sustituye la atención cuadrática en 18 de las 24 capas del decoder por el operador híbrido `RefinedLandmarkAttention` (LEKAv3, atención lineal con marcadores ponderados por valor), manteniendo 6 capas ancla con atención cuadrática.

El modelo está afinado mediante destilación de conocimiento sobre el subconjunto con imágenes de ScienceQA (STEM visual), con el objetivo de evaluar el impacto de operadores de atención lineal en tareas de razonamiento visual. Es relevante porque demuestra un flujo de trabajo reproducible de "attention surgery" que reduce el artefacto serializado a 73,24 MB (frente a 1,66 GB del base en FP16, un 95,7 % menos) y mejora la precisión en ScienceQA del 33,75 % (pre-destilación) al 41,88 % tras 273 pasos de optimización en una RTX 3090.

Por su tamaño (0,5B) y su naturaleza experimental, es un modelo orientado a investigación en eficiencia de atención y destilación multimodal más que a despliegue en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atención híbrida con `RefinedLandmarkAttention` en 18/24 capas y atención cuadrática en 6 capas ancla [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en FP16; formato `attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 73,24 MB; delta quirúrgico solo de atención, no pesos completos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved de Qwen: una torre de visión SigLIP congelada de 27 capas, un proyector multimodal MLP de 2 capas y un decoder Qwen2 de 24 capas con dimensión 1024, 16 cabezas y head_dim 64. Sobre esta base se aplica una cirugía de atención (`hybrid_3_1`) que reemplaza la self-attention cuadrática en 18 de las 24 capas por `RefinedLandmarkAttention` (LEKAv3: Linear-time Efficient Kernel Attention with Value-Scored Landmarks), un operador de familia híbrida con coste lineal. Las 6 capas ancla restantes (índices 3, 7, 11, 15, 19 y 23), la torre visual, el proyector, los MLP y los embeddings permanecen congelados y no se guardan en el artefacto.

El ajuste se realiza mediante destilación de conocimiento en dos etapas (Stage 1: 116 pasos; Stage 2: 157 pasos; total 273 pasos) sobre el dataset `derek-thomas/ScienceQA`, evaluando en el subconjunto con imágenes de la partición de validación. El entrenamiento completo se ejecutó en 120,3 segundos sobre una NVIDIA GeForce RTX 3090 (24 GB) con un pico de VRAM de 13.489 MB. El artefacto resultante pesa 73,24 MB (732 tensores, formato `attention_only_fp16`), un 95,7 % menos que los 1,66 GB del base en FP16 (factor 23,23x). No se documentan datos sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) para preguntas y respuestas visuales.
- Razonamiento visual sobre contenido STEM (ciencia, tecnología, ingeniería y matemáticas) con imágenes.
- Formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Soporte de opciones de respuesta múltiple (la guía de uso solicita responder con la letra de la opción).
- Capacidad multilingüe limitada al inglés.
- Sin soporte documentado de tool calling, function calling ni uso como agente.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Investigación en atención lineal: evaluar `RefinedLandmarkAttention` frente a atención cuadrática en un backbone LLaVA-Qwen de 0,5B sobre tareas visuales controladas.
- Experimentos de destilación de conocimiento multimodal: reproducir el flujo de dos etapas (pre-KD y post-KD) para medir la recuperación de precisión tras sustituir la atención.
- Benchmarking de eficiencia de memoria y artefacto: comparar el delta de 73,24 MB frente a los 1,66 GB del modelo base para estudiar el coste de almacenamiento de las cirugías de atención.
- Educación asistida en STEM con imágenes: responder preguntas tipo ScienceQA sobre diagramas y figuras cuando la precisión del 41,88 % sea suficiente para un prototipo de investigación.
- Pruebas de concepto en hardware de consumo: ejecutar un VLM de 0,5B con atención lineal en GPU con 24 GB (RTX 3090) para validar pipelines de prototipado rápido.
- Estudio de ablaciones por capa: variar qué 6 capas mantienen atención cuadrática y medir el efecto sobre la precisión en validación de ScienceQA.
- Docencia y formación en técnicas de "attention surgery": usar el repositorio NeuralOps y el manifiesto quirúrgico (`surgical_manifest.json`) como material reproducible.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card, evaluados en ScienceQA (subconjunto con imágenes, validación, split validation):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 33,75 | 41,88 | +8,13 |
| Perplexity | 2,45 | 3,74 | 3,13 | -0,61 |

Notas de telemetría: 273 pasos de optimización (116 en Stage 1, 157 en Stage 2), 120,3 s de entrenamiento, pico de VRAM de 13.489 MB en RTX 3090. Los resultados del model-index figuran como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra oficial; el entrenamiento consumió un pico de 13.489 MB en una RTX 3090 (24 GB) con el backbone de 0,5B en FP16.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) usada en el entrenamiento; por tamaño de backbone, GPU con >= 8 GB deberían ser suficientes para inferencia en FP16, aunque no hay mediciones publicadas.
- GPU de consumo: previsiblemente cabe en tarjetas de 12-16 GB o superiores; no hay datos verificados para tarjetas de 8 GB o menores.
- Opciones de despliegue: `neuralops` (API `load_surgeried_model`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: 88,45 MB de paquete total (73,24 MB de pesos `attention_weights.safetensors` + manifiesto + tokenizer).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-refined-landmark-attention-scienceqa` | 0,5B | No disponible | 41,88 % (con imágenes, validación) | MIT | HF (39 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/teacher) | 0,5B | No disponible | 63,75 % (baseline del autor) | No disponible | HF |
| Alternativas de 0,5B VLM no disponibles | - | - | - | - | - |

La comparación más directa es con el propio modelo base, que actúa como teacher: este checkpoint recupera 41,88 % frente al 63,75 % del docente (una caída de 21,87 puntos), lo que refleja el coste de sustituir 18 de 24 capas de atención cuadrática.

## Limitaciones y advertencias

- Precisión inferior al modelo base: 41,88 % frente al 63,75 % del teacher, una brecha de casi 22 puntos, a pesar de la ganancia de 8,13 puntos respecto al punto de partida pre-KD.
- Solo guarda los pesos modificados de atención: el artefacto es un delta quirúrgico de 73,24 MB; requiere cargar primero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para ser operable.
- Idiomas: únicamente inglés; no hay soporte documentado de castellano.
- Longitud de contexto: no disponible en la documentación; no debe asumirse un valor concreto.
- Riesgo de alucinación: inherente a los VLM de 0,5B; especialmente relevante en preguntas visuales STEM, donde las opciones de respuesta pueden ser verdaderas o falsas sin verificación.
- Licencia MIT: permite uso comercial sin restricción de campos de uso según la documentación del repositorio NeuralOps, aunque no se detallan cláusulas adicionales.
- Resultados no verificados: el model-index marca `verified: false` y las cifras provienen solo del autor; no se han reproducido de forma independiente.
- Uso en producción: no recomendado para aplicaciones de usuario final dadas su precisión, su condición de delta y la ausencia de datos de latencia y robustez.
- La librería `neuralops` y el repositorio `tahamajs/NeuralOps` albergan el código de carga; el modelo llama a Python específico, no a bibliotecas estándar como transformers o vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-refined-landmark-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `RefinedLandmarkAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/refined_landmark_attention.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
