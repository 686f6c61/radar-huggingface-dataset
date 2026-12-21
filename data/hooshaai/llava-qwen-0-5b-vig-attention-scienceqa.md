# Hooshaai/llava-qwen-0.5b-vig-attention-scienceqa

## Resumen

`llava-qwen-0.5b-vig-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model (VLM) publicado por el usuario Hooshaai dentro del ecosistema NeuralOps. Se construye sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de vision SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64). El modelo aplica una cirugia de atencion conocida como ViGAttention (Vision GNN-inspired 2D Grid Linear Attention with Learned Gated Fusion) sobre 18 de las 24 capas del decodificador, siguiendo un patron hibrido `hybrid_3_1`.

El problema que aborda es la reduccion del coste computacional y de memoria de la atencion en modelos multimodales pequenos, sustituyendo la atencion cuadratica por una combinacion de rama grafica (ventana local + ancla en el primer token) y rama lineal con kernel softplus de memoria O(N), fusionadas mediante un mecanismo de gating aprendido por cabeza y por token. La evaluacion se realiza sobre el subconjunto con imagenes del dataset ScienceQA (split de validacion), donde el modelo alcanza un 36,88 % de precision y una perplejidad de 3,05 tras destilacion de conocimiento desde el modelo profesor.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de "attention surgery" y destilacion sobre un VLM de 0,5B parametros que cabe en una unica GPU de consumo (RTX 3090, 24 GB), con un artefacto en disco de solo 148,74 MB frente a los 1,66 GB del modelo base completo (-91,3 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave (SigLIP vision tower + MLP projector + Qwen2 decoder de 24 capas, D=1024, H=16, head_dim=64) con atencion ViGAttention en 18/24 capas |
| Parametros totales | no disponible (modelo base de 0,5B; el checkpoint guarda solo 318 tensores de atencion y layernorm) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en FP16 safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, `attention_weights.safetensors`, 148,74 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre de vision SigLIP congelada de 27 capas, un proyector multimodal de dos capas MLP y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y head_dim de 64. Sobre esta base se aplica una cirugia de atencion que reemplaza la atencion cuadratica en 18 de las 24 capas por ViGAttention, manteniendo 6 capas cuadraticas como anclas en los indices `[3, 7, 11, 15, 19, 23]` segun el patron `hybrid_3_1`. ViGAttention combina dos ramas paralelas: una rama grafica con ventana local y un ancla en el primer token (atencion dispersa) y una rama lineal con kernel softplus y normalizacion L2 (memoria O(N)), fusionadas mediante un gating aprendido por cabeza y por token.

El entrenamiento se realizo mediante destilacion de conocimiento (knowledge distillation) en dos etapas: Stage 1 con 51 pasos y Stage 2 con 121 pasos, totalizando 172 pasos de optimizacion en 120,7 segundos sobre una NVIDIA GeForce RTX 3090 (24 GB) con un pico de VRAM de 6609 MB. El dataset de evaluacion y entrenamiento es `derek-thomas/ScienceQA`, en concreto el subconjunto con imagenes del split de validacion. Los componentes congelados y excluidos del checkpoint son la torre de vision SigLIP, el proyector multimodal, las 6 capas cuadraticas ancla, los MLP del decodificador y los embeddings. El checkpoint final guarda unicamente 318 tensores correspondientes a las capas de atencion modificadas y los layernorm del decodificador.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de razonamiento visual y STEM.
- Respuesta a preguntas visuales (visual question answering) sobre imagenes cientificas y educativas.
- Razonamiento multimodal de un solo turno o conversacional segun el chat template incluido (`chat_template.json`).
- Procesamiento de imagenes mediante el preprocesador SigLIP incluido (`preprocessor_config.json`).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni otras modalidades (audio, video).

## Casos de uso

- Evaluacion de tecnicas de attention surgery: el modelo sirve como banco de pruebas reproducible para comparar ViGAttention frente a atencion cuadratica estandar en un VLM de 0,5B, gracias al manifiesto `surgical_manifest.json` que documenta la topologia exacta de capas modificadas.
- Educacion STEM asistida por imagen: el modelo puede responder preguntas sobre diagramas cientificos, ilustraciones de ciencias naturales y esquemas de asignaturas STEM, aprovechando su entrenamiento y evaluacion sobre ScienceQA.
- Investigacion en destilacion de conocimiento multimodal: el par profesor (63,75 % de precision) frente a estudiante (36,88 %) permite estudiar la transferencia de capacidades en modelos pequenos con atencion eficiente.
- Despliegue en entornos con recursos limitados: con un artefacto de 148,74 MB en FP16 y un pico de entrenamiento de 6609 MB de VRAM, es adecuado para prototipado en GPU de consumo (RTX 3090 o inferiores) y para experimentos de investigacion con presupuesto de memoria reducido.
- Benchmarking de eficiencia de atencion lineal: la rama lineal con kernel softplus de memoria O(N) permite medir el ahorro de memoria y latencia frente a atencion cuadratica en secuencias largas dentro de un VLM.
- Base para experimentos de fine-tuning ligero: al guardar solo los tensores de atencion y layernorm modificados, el checkpoint puede combinarse con el modelo base para iterar rapidamente sobre nuevas variantes de cirugia de atencion sin redistribuir el modelo completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / Zero-shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 35,00 | 36,88 | +1,88 |
| Perplejidad en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 5,95 | 3,05 | -2,90 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 6609 MB en una RTX 3090 (24 GB), por lo que la inferencia en FP16 deberia situarse por debajo de esa cifra.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la GPU usada en el entrenamiento; el modelo base de 0,5B cabe tambien en GPUs de consumo como RTX 4090, RTX 3080 o superiores.
- Cabe en GPU de consumo: si, segun el pico de VRAM de entrenamiento (6609 MB).
- Opciones de despliegue: la model card documenta la API `neuralops.hub.load_surgeried_model` de la libreria `neuralops`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; solo se documenta un tiempo de entrenamiento de 120,7 s para 172 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/llava-qwen-0.5b-vig-attention-scienceqa | ~0,5B (base Qwen2) | no disponible | 36,88 % (subconjunto con imagenes, validacion) | MIT | Hugging Face, 65 descargas |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | ~0,5B | no disponible | 63,75 % (mismo subconjunto, segun el autor) | no disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base profesor, ya que no se han proporcionado datos de otros VLM de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Precision limitada: 36,88 % en ScienceQA (subconjunto con imagenes, validacion), muy por debajo del 63,75 % del profesor, lo que indica una perdida sustancial de capacidad tras la cirugia de atencion y la destilacion.
- Solo ingles: la model card declara exclusivamente el idioma `en`; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: al ser un modelo de 0,5B con precision baja en razonamiento visual, es propenso a respuestas incorrectas o inventadas en preguntas STEM complejas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` puede tener condiciones propias que deben verificarse antes de produccion.
- Dependencia de la libreria `neuralops`: el checkpoint no es un modelo completo, sino un delta de atencion y layernorm que requiere cargarse junto al modelo base mediante la API de NeuralOps; no es directamente compatible con pipelines estandar de transformers, vLLM o llama.cpp.
- Evaluacion no verificada: las metricas del model-index tienen `verified: false`; no han sido replicadas de forma independiente.
- Contexto no documentado: no se especifica la longitud de contexto soportada, lo que dificulta planificar despliegues con conversaciones largas.
- Uso en produccion: el modelo esta orientado a investigacion en cirugia de atencion y destilacion; su precision actual no lo hace adecuado para aplicaciones comerciales de alta fiabilidad sin fine-tuning adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-vig-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de ViGAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/vig_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
