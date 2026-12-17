# Hooshaai/llava-qwen-0.5b-full-attention-scienceqa

## Resumen

`llava-qwen-0.5b-full-attention-scienceqa` es un checkpoint multimodal de tipo vision-lenguaje desarrollado por Hooshaai dentro del proyecto NeuralOps, que empaqueta un experimento de "attention surgery" sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`. El modelo combina un tower de visión SigLIP congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas y 0,5B parámetros, y ha sido ajustado específicamente para responder preguntas visuales de tipo STEM sobre el conjunto de datos ScienceQA.

Su relevancia radica en que demuestra que es posible sustituir las capas de atención de un VLM compacto por un operador de atención densa estándar (`FullAttention`, atención multi-cabeza con producto escalar escalado) en 18 de las 24 capas del decoder, manteniendo las 6 capas restantes como anclas cuadráticas, y recuperar —e incluso superar— el rendimiento del modelo profesor mediante destilación de conocimiento offline. El resultado es un artefacto de pesos de solo 147,61 MB (frente a 1,66 GB del base en FP16), una reducción del 91,3 %, entrenado en una única RTX 3090 en 120 segundos.

El modelo está orientado a evaluación e investigación sobre razonamiento visual multimodal, no a despliegue generalista: su licencia MIT y su tamaño reducido lo hacen útil como banco de pruebas reproducible para técnicas de compresión y cirugía de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: tower de visión SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirúrgico de 147,61 MB) + ficheros de tokenizador y configuración |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón LLaVA interleaved: un encoder visual SigLIP congelado de 27 capas extrae representaciones de la imagen, un proyector MLP de dos capas las alinea con el espacio del decoder, y un transformer decoder Qwen2 de 24 capas, dimensión oculta 1024, 16 cabezas y head_dim 64 genera la respuesta textual. La "cirugía" consiste en reemplazar las capas de auto-atención en 18 de las 24 capas del decoder por un operador `FullAttention` (atención multi-cabeza estándar con producto escalar escalado, familia densa), dejando intactas 6 capas ancla cuadráticas en los índices `[3, 7, 11, 15, 19, 23]` para preservar la estructura híbrida `hybrid_3_1`. También se entrenan los layernorm del decoder, mientras que el tower de visión, el proyector, los MLP y los embeddings permanecen congelados.

El ajuste se realizó mediante destilación de conocimiento offline con la arquitectura de caché de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM dedicada al profesor. El entrenamiento consta de 229 pasos de optimización (87 en la etapa 1 y 142 en la etapa 2), con una duración total de 120,1 segundos y un pico de VRAM de 17.678 MB. El conjunto de datos de evaluación y ajuste es `derek-thomas/ScienceQA`, en su subconjunto de validación con imágenes.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en inglés.
- Respuesta a preguntas visuales de razonamiento STEM (ciencia, tecnología, ingeniería y matemáticas) sobre ScienceQA.
- Comprensión de figuras, diagramas e ilustraciones científicas acompañadas de una pregunta textual.
- Capacidad conversacional básica (etiqueta `conversational` en la model card).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido (thinking mode), audio ni visión de vídeo.
- Multilingüismo limitado al inglés según la metadata del repositorio.

## Casos de uso

- Evaluación de técnicas de cirugía de atención: el checkpoint sirve como referencia reproducible para comparar operadores de atención densos frente a alternativas lineales o híbridas sobre un VLM de 0,5B, gracias a su manifiesto quirúrgico (`surgical_manifest.json`) y a las métricas de telemetría incluidas.
- Investigación en destilación de conocimiento offline: permite reproducir el pipeline de caché de representaciones con 0 MB de VRAM de profesor en una GPU de consumo, útil para validar metodologías de compresión de VLMs.
- Benchmarking académico sobre ScienceQA: el modelo está ajustado y evaluado en el subconjunto con imágenes de validación, por lo que es adecuado como línea base en comparativas de razonamiento visual STEM.
- Prototipado de asistentes educativos de ciencias: con 0,5B parámetros y 147,61 MB de pesos, puede integrarse en entornos de bajo recurso para responder preguntas sobre diagramas científicos en inglés.
- Docencia y formación en IA multimodal: su tamaño reducido y su licencia MIT permiten usarlo en aulas o talleres para ilustrar cómo funciona un VLM LLaVA y cómo se modifica su atención.
- Pruebas de pipelines de despliegue compactos: el artefacto de 147,61 MB facilita experimentar con carga de checkpoints quirúrgicos en entornos con VRAM limitada, aunque requiere la librería `neuralops`.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 32,50 | 66,88 | +34,38 |
| Perplexity en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 5,12 | 2,17 | -2,95 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 17.678 MB en una RTX 3090 (24 GB). Para inferencia en FP16 de un modelo de 0,5B más el tower SigLIP se espera un consumo notablemente inferior, pero no se documenta cifra concreta.
- GPU recomendadas: el autor reporta entrenamiento en NVIDIA GeForce RTX 3090 (24 GB); para inferencia debería caber en GPUs de consumo con al menos 8 GB, aunque no se confirma en la documentación.
- Cabe en consumer GPU: sí, según el hardware de entrenamiento reportado (RTX 3090); no se detallan modelos inferiores.
- Opciones de despliegue: el modelo se carga mediante la librería `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-full-attention-scienceqa` | 0,5B | No disponible | 66,88 % accuracy / 2,17 PPL (validación, subconjunto con imágenes) | MIT | Hugging Face (39 descargas, 0 likes) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0,5B | No disponible | 63,75 % accuracy / 2,45 PPL (baseline profesor reportado) | No disponible en la información | Hugging Face |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es frente al modelo base `llava-interleave-qwen-0.5b-hf`, sobre el que el checkpoint quirúrgico mejora +3,13 puntos de accuracy y reduce la perplejidad en 0,28. No se han encontrado en la información proporcionada comparativas con otros VLMs de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar ajustado únicamente sobre ScienceQA en inglés, su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; el ajuste sobre un dataset académico concreto no garantiza robustez fuera de distribución.
- Limitaciones de contexto e idioma: solo se declara inglés (`en`) y no se especifica la longitud de contexto del decoder Qwen2 subyacente.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el artefacto es un delta quirúrgico que requiere la librería `neuralops` y el modelo base para funcionar; conviene revisar la licencia del base `llava-interleave-qwen-0.5b-hf` antes de producción.
- Caveat de producción: el modelo no incluye pesos completos, sino un delta de 147,61 MB (`attention_weights.safetensors`) que debe combinarse con el base mediante el manifiesto quirúrgico; el proceso de carga depende de `neuralops`, una librería poco extendida.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.
- El repositorio tiene un uso muy bajo (39 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que carece de validación comunitaria.
- No se documenta soporte para cuantización, lo que limita su despliegue en entornos con herramientas estándar como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-full-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador FullAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
