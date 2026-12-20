# Hooshaai/llava-qwen-0.5b-spectraformer-attention-scienceqa

## Resumen

`llava-qwen-0.5b-spectraformer-attention-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por Hooshaai dentro del proyecto NeuralOps «Attention Surgery Zoo». Se obtiene aplicando cirugía de atención al modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`: se sustituyen las capas de atención cuadrática por un operador lineal denominado Spectraformer Attention en 18 de las 24 capas del decodificador Qwen2, manteniendo seis capas de anclaje cuadráticas, y se afina el resultado sobre el subconjunto con imagen de ScienceQA mediante destilación de conocimiento.

El objetivo declarado no es competir en precisión con modelos frontera, sino servir como artefacto de referencia reproducible para estudiar el impacto de operadores de atención lineal en un VLM pequeño. El paquete en disco ocupa 259,26 MB frente a los 1,66 GB del base en FP16 (un 84,8 % menos), lo que facilita su inspección y reutilización como delta quirúrgico.

Es relevante ahora porque documenta de forma abierta el coste empírico de la linealización de atención en tareas STEM con imagen: la precisión cae del 63,75 % del profesor al 38,12 % tras la destilación, con perplejidad de 3,63.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención Spectraformer lineal en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el base es un Qwen2 de ~0,5B (etiqueta del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 en los pesos publicados (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, delta quirúrgico modular de 259,26 MB) |
| Libreria | `neuralops` |
| Tamano del repositorio | 0,3 GB (paquete total 274,45 MB) |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM que combina una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas de 64 dimensiones. La cirugía reemplaza la atención de 18 capas del decodificador por Spectraformer Attention, un mecanismo de atención lineal en tiempo exacto mediante kernelización con características aleatorias. Se preservan seis capas cuadráticas como anclaje en los índices 3, 7, 11, 15, 19 y 23, configurando un patrón híbrido `hybrid_3_1`. Quedan congelados la torre de visión, el proyector, los MLP del decodificador y los embeddings; solo se guardan las 18 capas modificadas y los layernorm del decodificador entrenados (516 tensores en el manifiesto `neuralops.surgery/v2`).

El ajuste se realizó sobre el subconjunto con imagen de `derek-thomas/ScienceQA` (split de validación) mediante destilación de conocimiento desde el modelo profesor. Se ejecutaron 295 pasos de optimización en dos etapas (129 + 166) durante 120,2 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 15.668 MB de VRAM. La destilación reduce la perplejidad de 200,85 (cero-shot antes de KD) a 3,63, pero la precisión final (38,12 %) queda 4,38 puntos por debajo del estado previo a KD (42,50 %) y muy lejos del profesor (63,75 %).

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas STEM de ScienceQA, incluyendo preguntas de opción múltiple con figura.
- Formato conversacional con plantilla de chat (`chat_template.json`) y tokenizador BPE rápido.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento con etiquetas think, audio ni vídeo.
- La atención lineal en 18 capas está orientada a reducir coste computacional de atención en secuencias largas, aunque no se publican mediciones de throughput.

## Casos de uso

- Investigación sobre atención lineal en VLMs: el checkpoint permite reproducir el efecto de Spectraformer Attention sobre un decodificador Qwen2 de 0,5B y comparar con el base en las mismas condiciones de ScienceQA.
- Benchmarking de cirugía de atención: sirve como punto de comparación para otras variantes del zoo NeuralOps (operadores lineales alternativos, distintos patrones híbridos), gracias al manifiesto `surgical_manifest.json` que documenta los prefijos modificados.
- Docencia y prototipado de destilación de conocimiento multimodal: el par de métricas pre-KD y post-KD (perplejidad 200,85 → 3,63; precisión 42,50 % → 38,12 %) ilustra el compromiso entre ajuste de distribución y exactitud.
- Evaluación de VQA educativa en entornos con recursos limitados: el delta de 259 MB se carga sobre una GPU de consumo (RTX 3090) y permite experimentos de preguntas STEM con imagen sin infraestructura grande.
- Auditoría de artefactos quirúrgicos: los ficheros de configuración y manifiesto permiten verificar qué componentes están congelados y cuáles entrenados, útil en pipelines de validación de modelos.
- Pruebas de integración de la librería `neuralops`: el ejemplo de carga con `load_surgeried_model` sirve para validar el API del hub antes de desplegar checkpoints mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (base) | Cero-shot pre-KD | Final post-KD |
|---|---:|---:|---:|
| Accuracy ScienceQA (subconjunto con imagen, validación) | 63,75 % | 42,50 % | 38,12 % |
| Perplejidad ScienceQA (subconjunto con imagen, validación) | 2,45 | 200,85 | 3,63 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el delta publicado pesa 259,26 MB en FP16, pero requiere el base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) para reconstruir el modelo completo; con el modelo ensamblado, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 8 GB o más para el modelo ensamblado en FP16; el entrenamiento documentado usó una RTX 3090 (24 GB) con pico de 15.668 MB.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con al menos 8 GB; no se documentan requisitos para cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: la librería `neuralops` con `load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La motivación del operador lineal es reducir el coste de atención en secuencias largas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-spectraformer-attention-scienceqa` | ~0,5B (base Qwen2) | No disponible | 38,12 % accuracy, PPL 3,63 | MIT | Hugging Face, 82 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible en la información | Hugging Face |
| Otras variantes del Attention Surgery Zoo (NeuralOps) | ~0,5B | No disponible | No disponible | MIT (según LICENSE del repositorio) | No disponible |

No se dispone de datos comparativos con otros VLMs pequeños de referencia (por ejemplo, familias PaliGemma o SmolVLM) en la información proporcionada.

## Limitaciones y advertencias

- La precisión final (38,12 %) es inferior a la del estado pre-KD (42,50 %) y 25,63 puntos por debajo del profesor (63,75 %): el checkpoint no es apto para producción en tareas STEM sin validación adicional.
- La linealización de 18 de 24 capas degrada la calidad; el patrón híbrido `hybrid_3_1` solo preserva seis capas cuadráticas.
- Solo soporta inglés; no se documenta cobertura multilingüe.
- El modelo está afinado específicamente sobre ScienceQA (subconjunto con imagen); el riesgo de alucinación y de sobreajuste fuera de ese dominio es alto y no se ha medido.
- El artefacto publicado es un delta quirúrgico: no funciona de forma aislada, requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la librería `neuralops` para reconstruirse.
- Las métricas del model-index están marcadas como `verified: false`; no han sido verificadas de forma independiente.
- No se documentan sesgos conocidos del modelo base ni del ajuste.
- La licencia MIT se aplica al paquete NeuralOps; conviene revisar la licencia del modelo base antes de uso comercial.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento con etiquetas think.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-spectraformer-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de Spectraformer Attention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/spectraformer_attention.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
