# Hooshaai/llava-qwen-0.5b-decay-linear-attention-scienceqa

## Resumen

`llava-qwen-0.5b-decay-linear-attention-scienceqa` es un checkpoint experimental de visión-lenguaje publicado por el usuario Hooshaai dentro del proyecto NeuralOps ("Attention Surgery Zoo"). Se deriva de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de 2 capas y decodificador Qwen2 de 0,5B parámetros y 24 capas) y sustituye la atención cuadrática en 18 de las 24 capas del decodificador por un operador de atención lineal con decaimiento exponencial dependiente de los datos (`DecayLinearAttention`, familia *gated*). El objetivo es reducir el coste de atención manteniendo 6 capas de anclaje cuadrático (`hybrid_3_1`) para preservar calidad.

El modelo se evalúa en el subconjunto con imágenes de ScienceQA (validación) y se distribuye como un delta quirúrgico de pesos en FP16 de 148,18 MB, un 91,3 % más pequeño que el modelo base completo (1,66 GB). Los resultados declarados por el autor son modestos: 31,25 % de exactitud y perplejidad 4,65, idénticos antes y después de la destilación de conocimiento, frente a un 63,75 % de exactitud y 2,45 de perplejidad del modelo profesor. Es relevante como artefacto de investigación reproducible sobre cirugía de atención en VLMs pequeños, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención lineal con decaimiento en 18/24 capas y anclaje cuadrático en las capas [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (modelo base LLaVA-Interleave-Qwen-0.5B); delta guardado: 148,18 MB en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP16 safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`) + manifiesto `surgical_manifest.json`, tokenizer BPE y configs JSON |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado cuyas características se proyectan mediante un MLP de dos capas al espacio del decodificador Qwen2 de 24 capas. La intervención ("attention surgery") reemplaza el módulo `self_attn` en 18 de las 24 capas por `DecayLinearAttention`, una atención lineal con compuerta de decaimiento exponencial dependiente de la entrada, perteneciente a la familia de operadores *gated* del registro NeuralOps. Se dejan 6 capas con atención cuadrática completa como anclas para limitar la degradación. Los MLP, embeddings, layernorms de visión, el proyector y la torre SigLIP permanecen congelados; solo se entrenan las atenciones modificadas y los layernorms del decodificador.

El ajuste se realizó mediante destilación de conocimiento sobre ScienceQA usando la arquitectura de caché offline de representaciones de NeuralOps, en una única NVIDIA GeForce RTX 3090 (24 GB) con 68 pasos de optimización (22 en la etapa 1, 46 en la etapa 2), una duración de 121,6 s y un pico de VRAM de 15.430 MB. No se especifican el número de tokens de entrenamiento ni la composición del dataset más allá de `derek-thomas/ScienceQA`, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a respuesta a preguntas visuales de tipo STEM.
- Razonamiento visual básico sobre figuras y diagramas de ScienceQA (ciencias naturales y matemáticas elementales).
- Conversación multi-turno según la etiqueta `conversational` y la plantilla de chat incluida (`chat_template.json`).
- Soporte de preguntas de opción múltiple con formato de respuesta por letra.
- Capacidad multilingüe limitada al inglés.
- No se documentan tool calling, function calling, modo de razonamiento extendido, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Investigación sobre eficiencia de atención en VLMs: el checkpoint permite medir el impacto real de sustituir atención cuadrática por atención lineal con decaimiento en un VLM de 0,5B, comparando directamente contra el modelo base en el mismo conjunto de evaluación.
- Reproducción de experimentos de destilación offline: los ficheros `training_metrics.json` y `surgical_manifest.json` documentan pasos, VRAM y topología, lo que facilita replicar el pipeline de NeuralOps en una GPU de 24 GB.
- Prototipado de asistentes de ciencias en el aula: con 31,25 % de exactitud solo es adecuado como demostración educativa o generador de borradores que un humano revisa, no como tutor autónomo.
- Banco de pruebas para cuantización y despliegue: al ser un delta de 148 MB sobre un modelo base pequeño, sirve para validar flujos de carga de pesos quirúrgicos en entornos con poca VRAM.
- Estudio de compromisos calidad/memoria: el artefacto reduce el peso en disco un 91,3 % frente al base de 1,66 GB, útil para analizar el coste de la compresión en tareas visuales.
- Generación de preguntas de práctica STEM a partir de imágenes: puede producir borradores de preguntas y respuestas sobre diagramas, siempre con verificación humana por la tasa de error observada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA, subconjunto con imágenes STEM, split de validación:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) | 63,75 | 31,25 | 31,25 | +0,00 |
| Perplejidad | 2,45 | 4,65 | 4,65 | +0,00 |

La destilación no produjo mejora medible según los propios datos del autor; el modelo final rinde aproximadamente la mitad que el profesor en exactitud.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 ronda 1-2 GB de pesos; con el delta quirúrgico el artefacto en disco es de 148,18 MB, pero la inferencia requiere cargar el modelo base completo más el delta.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente en FP16; el entrenamiento documentado se hizo en una RTX 3090 (24 GB) con pico de 15.430 MB.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores; también en GPUs integradas con cuantización, aunque no se publican recetas de cuantización.
- Opciones de despliegue: la carga documentada usa la API `neuralops.hub.load_surgeried_model`; al estar basado en `llava-hf/llava-interleave-qwen-0.5b-hf`, en principio es compatible con Transformers y servidores estándar de VLMs, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el único dato de tiempo es el entrenamiento (121,6 s para 68 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA (val, con imagenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (decay linear attention) | 0,5B | no disponible | 31,25 % exactitud / 4,65 PPL | MIT | Hugging Face (37 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | 0,5B | no disponible | 63,75 % exactitud / 2,45 PPL | no disponible en la informacion | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes Qwen-VL pequeñas) | ~0,5B | no disponible | no disponible | no disponible | no disponible |

La comparativa directa relevante es contra su propio modelo base, que duplica la exactitud en el mismo conjunto. No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: 31,25 % de exactitud en ScienceQA frente al 63,75 % del modelo base; no es apto para uso en producción sin supervisión humana.
- La destilación no aportó mejora (delta 0,00 en exactitud y perplejidad), lo que sugiere que el pipeline de ajuste no convergió o no fue efectivo.
- Métricas no verificadas (`verified: false` en el model-index) y declaradas por el propio autor.
- Solo inglés; sin datos sobre sesgos, alucinación o robustez fuera de ScienceQA.
- Licencia MIT permisiva para uso comercial, pero el modelo base y los datos de entrenamiento (ScienceQA) pueden tener condiciones propias no detalladas aquí.
- El artefacto es un delta quirúrgico: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto; no es un checkpoint autónomo estándar de Transformers.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni compatibilidad con servidores de inferencia habituales.
- El repositorio tiene muy poca tracción (37 descargas, 0 likes) y fue creado y actualizado en fechas de 2026; trátese como experimento de investigación, no como modelo consolidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-decay-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/decay_linear_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
