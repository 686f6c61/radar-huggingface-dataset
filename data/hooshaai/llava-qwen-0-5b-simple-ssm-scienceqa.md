# Hooshaai/llava-qwen-0.5b-simple-ssm-scienceqa

## Resumen

`llava-qwen-0.5b-simple-ssm-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante la tecnica de "attention surgery" del proyecto NeuralOps. El autor, Hooshaai, sustituye en 18 de las 24 capas del decoder Qwen2 el bloque de self-attention cuadratica por un operador SSM simplificado (`SimpleSSM`) con proyecciones Q/K/V/O alineadas con GQA, decaimiento exponencial acotado y scan causal paralelo por chunks. El resultado es un modelo que conserva el vision tower SigLIP congelado y el proyector MLP, pero con un decoder hibrido 3:1 (tres capas SSM por cada capa de atencion cuadratica ancla).

El modelo se ha afinado con destilacion de conocimiento sobre el subconjunto con imagen de ScienceQA (STEM multimodal) y se distribuye como delta quirurgico de solo 147,62 MB en safetensors FP16, frente a los 1,66 GB del base completo, lo que supone una reduccion del 91,3 %. Es relevante ahora porque ejemplifica una linea de trabajo activa: reducir el coste cuadratico de la atencion en VLMs pequenos mediante sustitucion selectiva por bloques de estado espacial, manteniendo el checkpoint base congelado y publicando solo los pesos modificados.

El modelo tiene 0,5B parametros en el decoder Qwen2 (D=1024, H=16, head_dim=64) mas el vision tower SigLIP de 27 capas. Su evaluacion publicada en ScienceQA (validacion, subconjunto con imagen) es de 43,12 % de accuracy y perplejidad 2,97, frente al 63,75 % del teacher original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido: SigLIP vision tower congelado + proyector MLP de 2 capas + decoder Qwen2 de 24 capas con 18 capas sustituidas por SimpleSSM (patron hybrid_3_1) |
| Parametros totales | 0,5B en el decoder Qwen2 (el repo distribuye solo el delta de 147,62 MB; el base completo pesa 1,66 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto publicado es FP16 safetensors) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, delta quirurgico FP16 de solo atencion) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un vision tower SigLIP congelado de 27 capas, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La intervencion quirurgica sustituye el bloque `self_attn` en 18 de las 24 capas del decoder por el operador `SimpleSSM`, dejando seis capas de atencion cuadratica como anclas en los indices [3, 7, 11, 15, 19, 23]. Ademas se entrenan los layernorm del decoder. Permanecen congelados el vision tower, el proyector multimodal, los MLP del decoder y los embeddings.

`SimpleSSM` es un bloque de estado espacial simplificado con proyecciones Q/K/V/O alineadas con GQA, decaimiento exponencial selectivo y acotado, scan causal paralelo por chunks y una inicializacion de skip residual sobre el valor. El entrenamiento se realizo en dos etapas de destilacion de conocimiento sobre ScienceQA: 68 pasos en la etapa 1 y 114 en la etapa 2, 182 pasos totales, en una RTX 3090 de 24 GB con un pico de 13.523 MB de VRAM y una duracion total de 120,6 segundos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes STEM, orientada al subconjunto con imagen de ScienceQA.
- Razonamiento multimodal de un solo turno con formato conversacional (`image-text-to-text`).
- Generacion de texto condicionada a imagen mediante el chat template incluido (`chat_template.json`).
- Procesamiento de imagenes con el preprocesador SigLIP del checkpoint base.
- Capacidad multilingue limitada al ingles (`language: en`).
- No disponible: tool calling, function calling, modo thinking, soporte de audio, agentes multi-paso o razonamiento encadenado explicito.

## Casos de uso

- Evaluacion academica de tecnicas de attention surgery: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por SSM en VLMs pequenos, comparando directamente contra el teacher `llava-interleave-qwen-0.5b-hf` en ScienceQA.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas de ciencias sobre diagramas y figuras del dominio ScienceQA, adecuado para demos de bajo coste en portatiles o GPUs de consumo.
- Investigacion en destilacion de conocimiento multimodal: los artefactos incluyen `training_metrics.json` y `surgical_manifest.json`, utiles para reproducir el pipeline de destilacion en dos etapas sobre un modelo base congelado.
- Despliegue en entornos con VRAM muy restringida: al publicarse solo el delta de 147,62 MB, el modelo es atractivo para experimentar con checkpoints quirurgicos sin almacenar el base completo en cada iteracion.
- Base para ablaciones de patrones hibridos: el esquema `hybrid_3_1` con anclas en indices concretos permite estudiar variantes (2:1, 4:1, distinta colocacion de anclas) partiendo de este checkpoint.
- Filtrado o clasificacion visual de preguntas de opcion multiple: el formato de respuesta con letra de opcion encaja con tareas de evaluacion automatica tipo examen.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validacion) | 63,75 | 32,50 | 43,12 | +10,62 |
| Perplejidad en ScienceQA (subconjunto con imagen, validacion) | 2,45 | 204,30 | 2,97 | -201,33 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio un pico de 13.523 MB en una RTX 3090 (24 GB), y el delta publicado pesa 147,62 MB en FP16.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para cargar el modelo base completo mas el delta; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 3090.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/3070/4060 y superiores, dado el tamano de 0,5B del decoder.
- Opciones de despliegue: la model card solo documenta la API publica de NeuralOps (`neuralops.hub.load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de delta quirurgico probablemente impide su carga directa en esos motores.
- Latencia y throughput: no disponibles. El unico dato temporal es la duracion de entrenamiento (120,6 s para 182 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-simple-ssm-scienceqa` | 0,5B (decoder) | no disponible | 43,12 % accuracy, PPL 2,97 | MIT | Hugging Face (delta de 147,62 MB) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | 0,5B (decoder) | no disponible | 63,75 % accuracy, PPL 2,45 | no disponible en la informacion | Hugging Face (1,66 GB) |
| Otros VLMs de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas informativa es contra su propio teacher: el modelo pierde 20,63 puntos de accuracy en ScienceQA tras la sustitucion por SimpleSSM y la destilacion, a cambio de un artefacto 11,53 veces mas pequeno (147,62 MB frente a 1,66 GB).

## Limitaciones y advertencias

- Caida de rendimiento notable frente al teacher: -20,63 puntos de accuracy en ScienceQA (43,12 % frente a 63,75 %), lo que limita su uso en produccion real.
- El checkpoint distribuido es un delta quirurgico de solo atencion (`weights_format=attention_only_fp16`), no un modelo completo; requiere cargar el base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el delta con la libreria NeuralOps.
- Solo ingles (`language: en`); no hay soporte multilingue documentado.
- Entrenado exclusivamente sobre ScienceQA, por lo que el dominio fuera de STEM multimodal es incierto y el riesgo de alucinacion en preguntas abiertas es alto.
- No se documentan sesgos conocidos, pero el modelo hereda los del checkpoint base Qwen2 y SigLIP.
- Los resultados de benchmarks estan marcados como `verified: false` en el model-index; no han sido auditados de forma independiente.
- Licencia MIT declarada, pero el enlace apunta al LICENSE del repositorio NeuralOps (`github.com/tahamajs/NeuralOps`), no a un fichero del propio repo de Hugging Face; conviene verificar compatibilidad antes de uso comercial.
- Longitud de contexto no especificada; el patron hibrido 3:1 con SSM podria degradar el modelado de dependencias largas respecto a la atencion cuadratica original.
- No hay soporte documentado de tool calling, agentes ni formatos de cuantizacion GGUF/AWQ/GPTQ.
- Solo 58 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria ni issues conocidos que sirvan de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-simple-ssm-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de SimpleSSM: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/simple_ssm.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
