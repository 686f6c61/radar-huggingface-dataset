# Hooshaai/llava-qwen-0.5b-factorised-matrix-state-scienceqa

## Resumen

`llava-qwen-0.5b-factorised-matrix-state-scienceqa` es un checkpoint multimodal de tipo vision-language publicado por el usuario Hooshaai dentro del framework NeuralOps, derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`. No es un modelo entrenado desde cero: es un artefacto de "cirugia de atencion" (attention surgery) que sustituye las capas de auto-atencion cuadratica de 18 de las 24 capas del decoder Qwen2 por un operador de atencion lineal recurrente denominado `FactorisedMatrixState` (familia SVD), manteniendo 6 capas ancla con atencion cuadratica clasica.

El objetivo del experimento es comprimir y acelerar un VLM pequeno (0,5B parametros en el decoder, torre de vision SigLIP congelada) mediante destilacion de conocimiento offline, reduciendo el peso serializado a 187,03 MB frente a los 1,66 GB del modelo base FP16 (un 89,0 % menos). La evaluacion se realiza sobre el subconjunto con imagenes de ScienceQA (split de validacion), donde el modelo obtiene un 29,38 % de accuracy y una perplejidad de 3,26.

Es relevante ahora porque ilustra una linea de trabajo activa: reemplazar atencion cuadratica por mecanismos lineales recurrentes en VLMs pequenos para desplegarlos en hardware modesto, aunque los resultados publicados muestran una degradacion notable de precision frente al profesor (63,75 % -> 29,38 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal `FactorisedMatrixState` en 18/24 capas |
| Parametros totales | No disponible (el decoder base es de 0,5B; el artefacto serializado pesa 187,03 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirurgico de 196.120.336 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un VLM con torre SigLIP congelada, proyector de dos capas MLP y decoder Qwen2 de 24 capas. La intervencion quirurgica sustituye las capas `self_attn` en 18 de las 24 capas (esquema `hybrid_3_1`) por el operador `FactorisedMatrixState`, una atencion lineal recurrente con estado matricial factorizado basado en SVD, que admite variantes bidireccional y causal. Las 6 capas restantes, en los indices `[3, 7, 11, 15, 19, 23]`, conservan atencion cuadratica como anclas. Tambien se entrenan los layernorm del decoder. Quedan congelados y excluidos del artefacto la torre de vision (`vision_tower.*`), el proyector multimodal, los MLP del decoder y los embeddings.

El entrenamiento se realiza mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps (seccion 21.1), en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor en GPU. Se ejecutaron 94 pasos de optimizacion (31 en la etapa 1 y 63 en la etapa 2) durante 120,1 s, con un pico de VRAM de 16.214 MB. No se documentan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales.
- Razonamiento visual de tipo STEM sobre el conjunto ScienceQA (preguntas con imagen sobre ciencia, matematicas y materias afines).
- Formato conversacional con plantilla de chat propia (`chat_template.json`).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni vision de video.

## Casos de uso

- Evaluacion de tecnicas de atencion lineal en VLMs: el checkpoint sirve como referencia reproducible para comparar `FactorisedMatrixState` frente a atencion cuadratica en un decoder Qwen2 de 24 capas, dado que el manifiesto quirurgico y las metricas de entrenamiento estan serializados.
- Investigacion sobre destilacion offline: permite reproducir el flujo de cache de representaciones con 0 MB de VRAM del profesor en una unica RTX 3090, util para laboratorios con recursos limitados.
- Prototipado de asistentes visuales de bajo coste en entornos educativos: con 187 MB de delta y licencia MIT, se puede integrar en demos de preguntas sobre figuras cientificas, siempre que se acepte la precision reducida (29,38 % en ScienceQA).
- Pruebas de despliegue en hardware de consumo: el tamano reducido del artefacto permite validar pipelines de inferencia multimodal en GPUs de gama media, aunque la calidad final no sea apta para produccion.
- Benchmark interno de operadores SVD en atencion: el modelo expone la implementacion `neuralops/layers/svd/factorised_matrix_state.py` y el manifiesto `surgical_manifest.json`, utiles para auditar que prefijos se modificaron.
- Estudio de degradacion por compresion: la tabla comparativa profesor (63,75 %) frente a post-KD (29,38 %) permite analizar el coste en precision de sustituir 18/24 capas por atencion lineal en un VLM de 0,5B.
- Base para experimentos de recuperacion de calidad: al estar congelados torre de vision, proyector y MLPs, se puede aislar el efecto de reentrenar solo las capas de atencion y los layernorm del decoder.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 44,38 | 29,38 | -15,00 |
| Perplejidad (PPL) en ScienceQA | 2,45 | 121,12 | 3,26 | -117,86 |

Ambas metricas del modelo final figuran con `verified: false` en el `model-index`. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto serializado ocupa 187,03 MB en FP16 y la torre de vision, el proyector y los embeddings se heredan del modelo base (`llava-hf/llava-interleave-qwen-0.5b-hf`, 1,66 GB en FP16), por lo que la huella real de inferencia es mayor que el delta.
- GPU recomendadas: no se documentan recomendaciones de inferencia. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 16.214 MB de VRAM.
- Cabe en GPU de consumo: si, el modelo base de 0,5B es compatible con GPUs de gama media; no se especifican modelos concretos.
- Opciones de despliegue: la model card usa la libreria `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se reporta el tiempo de entrenamiento de destilacion (120,1 s en 94 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-factorised-matrix-state-scienceqa` | Decoder 0,5B (delta de 187,03 MB) | No disponible | 29,38 % accuracy, PPL 3,26 | MIT | Hugging Face (53 descargas, 0 likes) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | No disponible | 63,75 % accuracy (segun la model card, como profesor) | No disponible en la informacion | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes LLaVA-Qwen pequenas) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque no se proporcionan datos de alternativas de la misma categoria.

## Limitaciones y advertencias

- Degradacion de precision: el modelo final cae de 63,75 % a 29,38 % de accuracy frente al profesor en ScienceQA, una perdida de 15 puntos respecto al estado pre-KD y de 34,37 puntos respecto al profesor.
- Metricas no verificadas: el `model-index` marca accuracy y perplejidad como `verified: false`; los valores proceden del autor.
- Solo ingles: el campo `language` declara unicamente `en`, sin soporte multilingue documentado.
- Alcance reducido: el checkpoint es un delta quirurgico, no un modelo completo autonomo; requiere cargar el modelo base y aplicar la cirugia mediante `neuralops`.
- Dependencia de libreria: la carga se documenta solo con `neuralops.hub.load_surgeried_model`; no hay evidencia de compatibilidad con ecosistemas estandar (transformers, vLLM, llama.cpp).
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de alucinacion; en un VLM con precision de 29,38 % en tareas STEM el riesgo es alto.
- Sesgos: no se documentan analisis de sesgos ni composicion del dataset de destilacion.
- Licencia MIT: permite uso comercial, pero el modelo base (`llava-hf/llava-interleave-qwen-0.5b-hf`) tiene condiciones propias que deben revisarse antes de produccion.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide garantizar conversaciones multi-turno largas.
- Madurez: 53 descargas y 0 likes; sin evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-factorised-matrix-state-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/factorised_matrix_state.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
