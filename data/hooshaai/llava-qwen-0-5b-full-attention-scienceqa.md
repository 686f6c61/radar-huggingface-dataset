# Hooshaai/llava-qwen-0.5b-full-attention-scienceqa

## Resumen

`llava-qwen-0.5b-full-attention-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por Hooshaai dentro de su proyecto NeuralOps "Attention Surgery Zoo". Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, una arquitectura LLaVA que combina un vision encoder SigLIP congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64), y aplica una intervencion quirurgica de atencion sobre 18 de las 24 capas del decoder.

El modelo resuelve el problema especifico de evaluar el impacto de distintas arquitecturas de atencion (en este caso, atencion multi-cabeza escalada estandar, `full_attention`) en tareas de razonamiento visual STEM, mediante destilacion de conocimiento offline desde el modelo maestro. El resultado es un artefacto de solo 147,61 MB en safetensors FP16, aproximadamente 11,5 veces menor que el base completo (1,66 GB), que alcanza un 66,88 % de accuracy en el subconjunto de ScienceQA con imagenes (split de validacion) y una perplejidad de 2,17.

Es relevante para investigadores que estudian eficiencia en VLMs de menos de 1B de parametros y para desarrolladores que necesitan un VLM ligero, con licencia MIT y ejecutable en GPUs consumer, orientado a preguntas visuales sobre contenido cientifico. El entrenamiento se realizo en una RTX 3090 con 17.678 MB de VRAM pico en 120,1 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA multimodal: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | No disponible explicitamente; el base `llava-interleave-qwen-0.5b-hf` ronda los 0,5B por nombre y 1,66 GB en FP16 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se declaran cuantizaciones publicadas; los pesos se distribuyen en safetensors FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16); delta quirurgico `attention_weights.safetensors` de 147,61 MB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA de `llava-hf/llava-interleave-qwen-0.5b-hf`: un vision tower SigLIP congelado de 27 capas, un proyector MLP de dos capas que alinea las embeddings visuales con el espacio del texto, y un decoder Qwen2 denso de 24 capas con dimension oculta 1024, 16 cabezas de atencion y head_dim 64. Sobre esta base se realiza una "attention surgery" de ambito `hybrid_3_1`: se sustituyen las self_attentions de 18 de las 24 capas del decoder, manteniendo 6 capas ancla cuadraticas en los indices `[3, 7, 11, 15, 19, 23]`, junto con los layernorms del decoder. El operador aplicado es `full_attention`, es decir, atencion multi-cabeza escalada producto-punto estandar (Vaswani et al., 2017), familia densa.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. Se ejecutaron 229 pasos de optimizacion en dos etapas (87 en la etapa 1, 142 en la etapa 2) durante 120,1 segundos en una RTX 3090 de 24 GB, con un pico de 17.678 MB de VRAM y sin VRAM de profesor en GPU. El checkpoint resultante guarda solo el delta quirurgico y los componentes modificados, no el modelo completo: el vision tower, el proyector, las MLPs y las embeddings quedan excluidos del artefacto. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto multimodal a partir de imagen y texto (`image-text-to-text`), con foco en preguntas y respuestas conversacionales.
- Razonamiento visual sobre contenido STEM: el checkpoint esta especializado en el subconjunto de ScienceQA con imagenes (ciencia, matematicas basicas, preguntas de opcion multiple con soporte visual).
- Capacidad conversacional declarada en los tags (`conversational`), con plantilla de chat incluida (`chat_template.json`).
- Soporte de formato de chat via `chat_template.json` y tokenizer BPE rapido incluido en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Solo ingles como idioma declarado.

## Casos de uso

- Evaluacion comparativa de arquitecturas de atencion: investigadores que replican el Attention Zoo de Hooshaai pueden cargar este checkpoint como baseline `full_attention` y comparar accuracy y perplejidad frente a otras variantes del leaderboard en ScienceQA.
- Prototipado de tutoria STEM con imagenes: un asistente que recibe un diagrama o figura cientifica y genera una respuesta razonada en ingles, aprovechando la especializacion del modelo en el subconjunto visual de ScienceQA.
- Clasificacion y respuesta a preguntas de opcion multiple sobre figuras cientificas: en pipelines de evaluacion automatica donde se quiere un VLM ligero que responda preguntas con imagen y texto y se mida acierto frente a ground truth.
- Investigacion academica sobre destilacion de VLMs de menos de 1B: el checkpoint documenta el proceso completo (pasos, tiempo, VRAM pico, delta de metricas) y sirve como referencia reproducible de destilacion offline con cache de representaciones.
- Despliegue en entornos con VRAM muy limitada: con 147,61 MB de pesos delta y un base de 1,66 GB en FP16, el modelo es adecuado para demos o servicios de bajo coste en GPUs consumer.
- Benchmark de robustez de modelos quirurgicos: al ser un delta parcial (18/24 capas modificadas) util para estudiar como el numero y posicion de capas intervenidas afecta a la calidad final en tareas visuales.
- Ensayos de pipelines multilingues con adaptacion posterior: aunque el modelo solo soporta ingles, su tamano pequeno facilita fine-tuning sobre datos en otros idiomas en una unica GPU de 24 GB.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto STEM con imagenes, split de validacion (`derek-thomas/ScienceQA`):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 32,50 | **66,88** | +34,38 |
| Perplejidad (PPL) | 2,45 | 5,12 | **2,17** | -2,95 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El checkpoint pesa 147,61 MB (delta safetensors FP16) y el paquete completo ocupa 0,2 GB segun el repositorio; requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) en memoria junto con el delta.
- VRAM estimada para inferencia del modelo combinado: no disponible de forma explicita; con 0,5B parametros en FP16 y actividad de vision tower SigLIP se estima en el rango de varios GB, aunque el dato no esta documentado.
- GPU de entrenamiento: NVIDIA GeForce RTX 3090 (24 GB) con pico de 17.678 MB de VRAM.
- GPUs recomendadas para inferencia: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer con capacidad suficiente para el base de 0,5B mas el vision tower.
- Cabe en GPU consumer: si, segun el perfil de entrenamiento en RTX 3090 y el tamano del artefacto; capacidades exactas en GPUs de menor VRAM no estan documentadas.
- Opciones de despliegue: el modelo declara `library_name: neuralops` y se carga con `neuralops.hub.load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de entrenamiento (120,1 segundos totales, 229 pasos) y no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ScienceQA, validacion, subconjunto con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-full-attention-scienceqa` | Base 0,5B (delta de 147,61 MB) | No disponible | Accuracy 66,88 %, PPL 2,17 | MIT | Hugging Face, libreria NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` | 0,5B | No disponible | Teacher baseline: accuracy 63,75 %, PPL 2,45 | No especificada en la informacion disponible | Hugging Face |
| Otras variantes del Attention Zoo de Hooshaai | No disponible | No disponible | No disponible; consultar leaderboard | MIT (segun el proyecto) | Leaderboard en HF Spaces |
| Otras alternativas VLM <1B (p. ej., SmolVLM) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); conviene replicar la evaluacion antes de usarlos en comparativas serias.
- El modelo solo soporta ingles; no hay evidencia de capacidades multilingues.
- Es un checkpoint de investigacion sobre una tarea acotada (ScienceQA, subconjunto con imagen, validacion); su rendimiento fuera de ese dominio no esta documentado.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El checkpoint no es autonómo: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria `neuralops`, lo que anade dependencia de un ecosistema especifico.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con prompts largos.
- Licencia MIT: permisiva para uso comercial, pero el autor enlaza la licencia al repositorio GitHub del proyecto (`NeuralOps`), por lo que conviene revisar los terminos exactos del proyecto.
- No se documenta soporte de tool calling ni de agentes; no asumir capacidades de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-full-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset de entrenamiento: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Metricas crudas del proyecto: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador full_attention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
