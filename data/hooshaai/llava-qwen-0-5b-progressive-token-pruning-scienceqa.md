# Hooshaai/llava-qwen-0.5b-progressive-token-pruning-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-progressive-token-pruning-scienceqa` es un checkpoint experimental de un modelo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro de su "Attention Surgery Zoo" del framework NeuralOps. El modelo aplica una cirugía de atención denominada `progressive_token_pruning` (PTP v2) sobre 18 de las 24 capas del decodificador Qwen2, sustituyendo la atención estándar por una atención con poda progresiva de tokens guiada por una red de puntuación por capa.

La arquitectura base combina un vision tower SigLIP congelado, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con unos 0,5B de parámetros. El checkpoint se ha ajustado mediante destilación de conocimiento sobre el subconjunto con imágenes de ScienceQA (validación), alcanzando un 41,25 % de accuracy y una perplejidad de 1,82 según los datos declarados por el autor.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de cómo una técnica de compresión de atención (poda de tokens en lugar de atención cuadrática completa) afecta al rendimiento en razonamiento visual STEM, y demuestra un flujo de trabajo de destilación con caché offline de representaciones que cabe en una única RTX 3090 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención modificada `ProgressiveTokenPruning` en 18/24 capas |
| Parametros totales | Aproximadamente 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`); el artefacto serializado contiene 786 tensores de atención en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16 safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, delta quirúrgico de solo atención) + `surgical_manifest.json`, `config.json`, `training_metrics.json`, tokenizer y preprocesador |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con vision tower SigLIP de 27 capas congelado, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024 y 16 cabezas de atención de dimensión 64. La cirugía sustituye el módulo `self_attn` en 18 de las 24 capas (esquema `hybrid_3_1`), dejando 6 capas ancla con atención cuadrática estándar en los índices `[3, 7, 11, 15, 19, 23]`. También se ajustan las layernorms del decodificador; el vision tower, el proyector, los MLP y los embeddings permanecen congelados.

La atención `ProgressiveTokenPruning` (PTP v2) puntúa cada token mediante una `score_network` por capa (con opción de scorer compartido), fuerza a mantener el primer token ([CLS]/BOS) si es válido y selecciona `k = ceil(L · keep_ratio)` tokens: en capas bidireccionales toma el top-k por puntuación y en capas causales mantiene el primer token más los últimos `k-1` tokens para evitar fuga de futuro y pérdida de claves en el paso 0. Después calcula la atención sobre el conjunto reducido de claves y valores y devuelve la forma original (B, L, D). Si no hay poda efectiva y no hay caché, recurre al fast-path de SDPA.

El ajuste se realizó por destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM del profesor en GPU. Se ejecutaron 135 pasos de optimización (16 en la etapa 1 y 119 en la etapa 2) en 120,2 s, con un pico de VRAM de 15 329 MB. El dataset de evaluación y ajuste es `derek-thomas/ScienceQA`, subconjunto con imágenes de validación. No se documenta el número de tokens de entrenamiento ni detalles de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`) para preguntas y respuestas visuales.
- Razonamiento visual sobre contenido STEM (ciencia, tecnología, ingeniería y matemáticas) en el dominio de ScienceQA.
- Respuesta conversacional en inglés con plantilla de chat incluida (`chat_template.json`).
- Compresión efectiva de atención: poda adaptativa de tokens con preservación de causalidad en capas de decodificador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras modalidades más allá de imagen y texto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación comparativa de técnicas de compresión de atención: usar este checkpoint como referencia reproducible frente a la atención cuadrática completa en tareas de VQA STEM, midiendo la caída de accuracy y perplejidad introducida por PTP v2.
- Investigación en destilación de conocimiento con caché offline: reproducir el flujo de entrenamiento en una sola RTX 3090 (pico de 15,3 GB) para validar metodologías de distilación sin cargar el profesor en GPU.
- Prototipado de asistentes educativos de ciencias: responder preguntas de ScienceQA con imagen asociada, aprovechando que el modelo está ajustado específicamente en ese subconjunto y dominio.
- Benchmarking de inferencia eficiente en entornos limitados: el artefacto de 372,89 MB en FP16 permite desplegar el modelo en GPUs de consumo y medir latencia frente al modelo base de 1,66 GB.
- Estudio de cirugía de atención híbrida: analizar el efecto de mantener 6 capas ancla cuadráticas frente a 18 capas podadas, útil para diseñar esquemas `hybrid_3_1` en modelos mayores.
- Docencia y formación en IA: ejemplo didáctico y auditable (con manifiesto `surgical_manifest.json` y métricas en `training_metrics.json`) de cómo se modifica un VLM existente sin reentrenarlo desde cero.
- Validación de pipelines de serialización quirúrgica: comprobar la integridad del manifiesto (`schema_version=neuralops.surgery/v2`, 786 tensores) en flujos de integración continua de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en `model-index` y en la model card (no verificados por terceros):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imágenes, validación) | 63,75 | 30,00 | 41,25 | +11,25 |
| Perplejidad en ScienceQA (subconjunto con imágenes, validación) | 2,45 | 4,63 | 1,82 | -2,81 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el modelo base de 0,5B en FP16 ocupa unos 1,66 GB de pesos; el artefacto quirúrgico serializado ocupa 372,89 MB (solo tensores de atención), pero la inferencia completa requiere cargar también el resto de componentes del base (vision tower SigLIP, proyector, MLP, embeddings).
- GPU recomendadas: la model card documenta entrenamiento en NVIDIA GeForce RTX 3090 (24 GB) con pico de 15 329 MB. Para inferencia en FP16, una GPU consumer de 8-12 GB debería ser suficiente, aunque no se publican mediciones.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo base (0,5B). No se especifican modelos concretos probados.
- Opciones de despliegue: la librería declarada es `neuralops`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato de pesos es safetensors FP16 con manifiesto quirúrgico propio.
- Latencia y throughput: no disponibles. Solo se publica telemetría de entrenamiento (120,2 s para 135 pasos, pico de 15 329 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-progressive-token-pruning-scienceqa` | ~0,5B | No disponible | 41,25 % accuracy, PPL 1,82 | MIT | Hugging Face, 47 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | Teacher baseline: 63,75 % accuracy, PPL 2,45 | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. SmolVLM, Qwen2-VL-2B) | 0,5B-2B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa más amplia. La única comparación directa documentada es frente a su propio modelo base, que supera al checkpoint quirúrgico en 22,5 puntos de accuracy.

## Limitaciones y advertencias

- El checkpoint quirúrgico pierde 22,5 puntos de accuracy respecto al modelo base (41,25 % frente a 63,75 %), por lo que no es adecuado para producción sin un ajuste adicional.
- El modelo está ajustado y evaluado exclusivamente sobre ScienceQA (subconjunto con imágenes, validación) y en inglés; no hay evidencia de generalización a otros dominios ni idiomas.
- Los resultados de benchmarks están declarados por el autor con `verified: false`; no han sido reproducidos por terceros.
- Riesgo de alucinación: no evaluado en la información disponible. En VQA sobre contenido STEM, un accuracy del 41,25 % implica una tasa de error elevada.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el artefacto depende del modelo base `llava-interleave-qwen-0.5b-hf`, cuyas condiciones deben verificarse por separado.
- El formato de pesos es un delta quirúrgico de atención (`attention_weights.safetensors`) con manifiesto propio; requiere la librería `neuralops` o reconstrucción manual para cargarse en frameworks estándar como Transformers.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es apto para flujos agénticos.
- La model card no detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta auditar sesgos de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-progressive-token-pruning-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de PTP: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/progressive_token_pruning.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
