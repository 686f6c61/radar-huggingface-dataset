# Hooshaai/llava-qwen-0.5b-hybrid-local-kernel-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-hybrid-local-kernel-scienceqa` es un checkpoint derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` publicado por el autor Hooshaai dentro del marco NeuralOps y su "Multimodal Attention Surgery Zoo". El modelo mantiene la arquitectura del VLM base (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con D=1024, H=16 y head_dim=64) pero sustituye el mecanismo de atención en 18 de las 24 capas del decodificador por un operador denominado `HybridLocalKernelAttention` (variante `hybrid_3_1`), conservando seis capas con atención cuadrática como anclas (índices 3, 7, 11, 15, 19 y 23).

El modelo está ajustado y evaluado sobre el subconjunto con imágenes de ScienceQA (validación). La relevancia no reside en su rendimiento absoluto, sino en su enfoque de ingeniería: en lugar de republicar el modelo completo (1,66 GB en FP16), el repositorio distribuye un delta quirúrgico de pesos de 62,84 MB en safetensors, lo que supone un 96,3 % de reducción de tamaño del artefacto. Este planteamiento de "cirugía de atención" más destilación offline mediante caché de representaciones interesa a desarrolladores que investigan compresión de VLMs y experimentación modular sobre capas de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA interleaved: torre visual SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atención híbrida local-kernel en 18/24 capas |
| Parametros totales | No disponible como cifra exacta; el decodificador Qwen2 base es aproximadamente de 0,5 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta modular `attention_weights.safetensors`, 62,84 MB) |
| Biblioteca | `neuralops` |
| Pipeline | `image-text-to-text` |
| Modelo base | `llava-hf/llava-interleave-qwen-0.5b-hf` |
| Alcance quirúrgico | 18/24 capas (`hybrid_3_1`); capas ancla cuadráticas: 3, 7, 11, 15, 19, 23 |
| Dataset de evaluación | `derek-thomas/ScienceQA` (subconjunto con imágenes, validación) |

## Arquitectura y entrenamiento

El modelo hereda de `llava-interleave-qwen-0.5b-hf` una arquitectura multimodal estándar de dos torres: un codificador visual SigLIP de 27 capas que permanece congelado, un proyector multimodal de dos capas que mapea las representaciones visuales al espacio del decodificador y un transformer Qwen2 de 24 capas con dimensión 1024 y 16 cabezas de atención. La modificación respecto al base es la "atención híbrida local-kernel": en 18 de las 24 capas del decodificador se reemplaza la autoatención cuadrática por el operador `HybridLocalKernelAttention` (familia `hybrid`), manteniendo seis capas con atención cuadrática original como anclas. Solo se modifican y guardan las afectadas: 18/24 bloques `self_attn` del decodificador y sus layernorms, mientras que la torre visual, el proyector, las capas ancla, los MLP y los embeddings quedan excluidos del artefacto.

El entrenamiento es una destilación de conocimiento realizada con la "NeuralOps Offline Representation Caching Architecture", sobre una NVIDIA RTX 3090 de 24 GB, con 0 MB de VRAM de profesor en GPU y serialización determinista de pesos. Se ejecutaron 88 pasos de optimización (29 en la etapa 1 y 59 en la etapa 2) durante 121,3 s, con un pico de VRAM de 17 124 MB. El resultado de la destilación no mejora la precisión: el baseline del profesor sobre ScienceQA es 63,75 % y el modelo, tanto antes como después de la KD, se mantiene en 31,25 % (perplejidad del profesor: 2,45). No se documenta el número de tokens de entrenamiento ni la composición del corpus más allá de ScienceQA.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales sobre contenidos STEM/científicos en inglés, orientada al formato de ScienceQA (preguntas con opciones y respuestas por letra).
- Conversación multimodal con plantilla de chat incluida (`chat_template.json`).
- Razonamiento visual básico sobre figuras e imágenes de 384×384 píxeles según el preprocesador del modelo.
- No se documentan capacidades de tool calling, function calling ni de agentes multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think), visión de video, audio ni OCR fino.
- Idiomas: solo inglés, según los metadatos de la model card.

## Casos de uso

- Investigación en cirugía de atención: el artefacto permite sustituir la atención cuadrática por el operador híbrido local-kernel en 18 capas del decodificador y medir el impacto en ScienceQA sin reentrenar desde cero. El delta de 62,84 MB evita descargar y almacenar el modelo completo de 1,66 GB.
- Estudio de compresión de VLMs: sirve como referencia empírica de un esquema en el que solo se serializan las capas modificadas y los layernorms afectados, útil para diseñar formatos de distribución modulares de deltas de pesos.
- Evaluación de destilación offline: el flujo NeuralOps con caché de representaciones permite ajustar el modelo en una única RTX 3090 sin mantener el profesor en GPU, lo cual es replicable en entornos con una sola GPU de 24 GB.
- Prototipado educativo de preguntas visuales sobre ciencias: con 31,25 % de precisión en ScienceQA, es adecuado como baseline de laboratorio o demo de pipeline VLM, no como sistema de evaluación automática de estudiantes.
- Benchmarking de operadores de atención: las seis capas ancla en los índices 3, 7, 11, 15, 19 y 23 proporcionan un diseño controlado para comparar operadores híbridos frente a atención cuadrática bajo las mismas condiciones de datos.
- Pruebas de integración con la librería `neuralops`: el ejemplo de la model card usa `load_surgeried_model` para cargar el delta junto con el modelo base, útil para validar el flujo de carga quirúrgica en un entorno de desarrollo.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados externamente):

| Metrica | Profesor (base) | Zero-shot pre-KD | Final post-KD | Delta |
|---|---:|---:|---:|---:|
| Exactitud en ScienceQA (subconjunto con imágenes, validacion) | 63,75 % | 31,25 % | 31,25 % | +0,00 % |
| Perplejidad (PPL) | 2,45 | no disponible | no disponible | no disponible |

Métricas de entrenamiento declaradas: 88 pasos de optimización (29 etapa 1, 59 etapa 2), 121,3 s de duración y 17 124 MB de VRAM pico en una RTX 3090 de 24 GB.

## Requisitos de hardware

- El checkpoint publicado es un delta de 62,84 MB; para inferencia funcional hay que cargarlo junto con el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16), según el ejemplo `load_surgeried_model` de la model card.
- VRAM de inferencia estimada: no disponible en la documentación. Por tamaño del decodificador (≈0,5 B) y la torre SigLIP, cabe en tarjetas de consumo con 8 GB en FP16, aunque el dato no está publicado.
- GPU utilizada para el ajuste y la evaluación: NVIDIA GeForce RTX 3090 (24 GB), con 17 124 MB de pico durante la destilación.
- Despliegue: la librería indicada es `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-hybrid-local-kernel-scienceqa` | decodificador Qwen2 0,5 B + SigLIP congelada | no disponible | 31,25 % en ScienceQA (subconjunto con imágenes, validación) | MIT | Hugging Face (35 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | decodificador Qwen2 0,5 B + SigLIP | no disponible | 63,75 % en ScienceQA según la model card del derivado | no disponible | Hugging Face |
| `derek-thomas/ScienceQA` (dataset) | no aplica | no aplica | Benchmark de referencia del evaluado | no disponible | Hugging Face Datasets |

Otros VLMs de tamaño comparable (por ejemplo, Qwen2-VL-2B o LLaVA de 0,5 B) no aparecen en la información proporcionada, por lo que la comparativa se limita a los elementos anteriores: no disponible para alternativas adicionales.

## Limitaciones y advertencias

- Rendimiento bajo: la exactitud de 31,25 % en ScienceQA es la mitad que la del modelo base (63,75 %) y la destilación no produce mejora (delta 0,00 %). No es apto para producción realista en tareas de razonamiento visual STEM.
- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Sesgos: no disponibles en la información proporcionada.
- Alucinación: no se documentan evaluaciones específicas de fidelidad visual ni de alucinación.
- Dependencia de librería: requiere `neuralops` y el modelo base; no hay conversión publicada a GGUF ni compatibilidad documentada con runtimes estándar como llama.cpp u Ollama.
- Dependencia de datos: el ajuste y la evaluación se limitan a ScienceQA; el rendimiento fuera de ese dominio no está medido.
- Licencia MIT, que permite uso comercial, pero la información sobre licencia de la torre SigLIP o de Qwen2 subyacentes no está detallada en la model card; conviene verificar las licencias del modelo base antes de uso comercial.
- El usuario de la model card (`Hooshaai`) y el de la API pública (`tahamajs`) no coinciden; el código de ejemplo apunta a otro repositorio, lo que debe considerarse al integrar.
- Exactitud declarada por el autor con estado `verified: false`; no existe verificación independiente.
- El repositorio público no contiene el modelo completo, solo el delta quirúrgico; el tamaño total del modelo en disco tras cargarlo supera ampliamente los 62,84 MB publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-hybrid-local-kernel-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Implementación del operador (`hybrid_local_kernel_attention.py`): https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/hybrid_local_kernel_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
