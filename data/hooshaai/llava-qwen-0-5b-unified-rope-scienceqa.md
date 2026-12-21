# Hooshaai/llava-qwen-0.5b-unified-rope-scienceqa

## Resumen

llava-qwen-0.5b-unified-rope-scienceqa es un checkpoint multimodal de tipo vision-language derivado de llava-hf/llava-interleave-qwen-0.5b-hf, publicado por el autor Hooshaai dentro del ecosistema NeuralOps (Attention Surgery Zoo). El modelo aplica una tecnica de "cirugia de atencion" denominada UnifiedRoPE (Universal Rotary Position Embedding Attention, familia `modern`) sobre 18 de las 24 capas del decodificador Qwen2, manteniendo congelados el vision tower SigLIP, el proyector MLP de dos capas y seis capas "ancla" con atencion cuadratica original.

El checkpoint se ha ajustado mediante destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA (validation), un benchmark STEM de razonamiento visual. Su interes practico reside en que reduce el artefacto en disco a 370,62 MB frente a los 1,66 GB del modelo base FP16 (un 78,2 % menos, 4,59x mas pequeno) manteniendo el pipeline image-text-to-text, lo que lo hace viable en GPUs de consumo y en entornos con restricciones de memoria.

El contexto, el numero exacto de parametros totales y los tipos de cuantizacion no estan documentados en la informacion disponible; la model card solo detalla la arquitectura del decodificador (24 capas, D=1024, H=16, head_dim=64) y el reparto de componentes congelados y modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA multimodal: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atencion UnifiedRoPE (esquema `hybrid_3_1`) |
| Parametros totales | no disponible (el decodificador base es Qwen2 de 0.5B; el repo pesa 0.4 GB con solo pesos de atencion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, solo atencion) + `surgical_manifest.json`, `config.json`, tokenizer BPE |

## Arquitectura y entrenamiento

El modelo parte de llava-hf/llava-interleave-qwen-0.5b-hf y aplica una cirugia selectiva de atencion: se sustituye la atencion cuadratica por UnifiedRoPE en 18 de las 24 capas del decodificador, dejando seis capas ancla (indices 3, 7, 11, 15, 19 y 23) con atencion cuadratica original. El vision tower SigLIP (27 capas), el multi_modal_projector y los MLP y embeddings del decodificador permanecen congelados y excluidos del artefacto serializado. El manifiesto de cirugia (`schema_version=neuralops.surgery/v2`) registra 714 tensores guardados en formato `attention_only_fp16`.

El ajuste se realizo mediante destilacion de conocimiento en dos etapas (123 + 162 pasos, 285 en total) sobre ScienceQA, con una duracion de 120,5 s y un pico de VRAM de 16.188 MB en una NVIDIA GeForce RTX 3090 (24 GB). La evaluacion reportada por el autor muestra una mejora respecto al baseline teacher: accuracy del 63,75 % al 67,50 % (+8,12 puntos porcentuales sobre el estado pre-KD de 59,38 %) y perplejidad de 2,45 a 2,32 (-0,30). No se documentan datos de RLHF, DPO ni composicion detallada del dataset de entrenamiento.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM (ScienceQA), incluyendo seleccion de opcion por letra.
- Razonamiento visual multimodal sobre figuras y diagramas cientificos.
- Conversacion multi-turno mediante plantilla de chat (`chat_template.json`).
- Formato de entrada con marcador `<image>` seguido de texto.
- Capacidad de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, audio, video): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de cirugia de atencion: el checkpoint sirve como referencia reproducible para comparar UnifiedRoPE frente a atencion cuadratica en un VLM de 0.5B, con metricas declaradas de accuracy y perplejidad sobre ScienceQA.
- Investigacion en destilacion de conocimiento multimodal: permite reproducir el pipeline de dos etapas (123 + 162 pasos) en una unica RTX 3090 con 16 GB de VRAM pico, util para validar metodologias de KD en modelos pequenos.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas con imagen y opciones multiples en ScienceQA, adecuado para demos de tutoria cientifica en ingles con presupuesto de memoria reducido.
- Despliegue en entornos con VRAM limitada: el artefacto de 370,62 MB (frente a 1,66 GB del base) facilita la carga en GPUs de consumo y en contenedores con cuotas de memoria estrictas.
- Investigacion sobre eficiencia de atencion: el esquema `hybrid_3_1` con seis capas ancla permite estudiar el compromiso entre coste de atencion y calidad en tareas de razonamiento visual.
- Integracion en pipelines de evaluacion automatica: el formato de salida (letra de opcion) y la plantilla de chat facilitan la evaluacion por lotes sobre el split de validacion de ScienceQA.
- Base para fine-tuning posterior: al conservar el tokenizer BPE, el proyector y el vision tower congelados, puede servir como punto de partida para tareas visuales en ingles con requisitos de memoria bajos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA (Image-Bearing STEM Subset, validation):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 59,38 | 67,50 | +8,12 |
| Perplejidad | 2,45 | 2,62 | 2,32 | -0,30 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 16.188 MB pico en una RTX 3090 (24 GB). El artefacto de pesos es de 370,62 MB en FP16, por lo que la inferencia cabe holgadamente en GPUs de 8-12 GB junto con el vision tower SigLIP.
- GPU recomendadas: NVIDIA RTX 3090 (usada en el entrenamiento), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU consumer con >= 8 GB es suficiente para inferencia en FP16.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: la model card usa la libreria `neuralops` (`load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo (285 pasos) tardo 120,5 s en RTX 3090, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-unified-rope-scienceqa | Decodificador Qwen2 0.5B + SigLIP (artefacto 370,62 MB) | no disponible | 67,50 % accuracy en ScienceQA (validation) | MIT | Hugging Face (63 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (base) | Qwen2 0.5B + SigLIP (1,66 GB FP16) | no disponible | 63,75 % accuracy segun el autor (teacher baseline) | no disponible | Hugging Face |
| Otros VLM de ~0.5B (p. ej. variantes Qwen2-VL pequenas) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y al checkpoint derivado, ya que no se proporcionan datos de alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento se limita a ScienceQA en ingles, por lo que el modelo puede heredar sesgos del dataset.
- Riesgo de alucinacion: presente como en cualquier VLM; el ajuste sobre un unico benchmark STEM no garantiza generalizacion fuera de dominio.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no documentada.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el enlace de licencia apunta al repositorio NeuralOps.
- Caveat importante para produccion: el checkpoint solo contiene pesos de atencion (`attention_only_fp16`, 714 tensores) y requiere cargar el resto de componentes desde el modelo base mediante `neuralops.hub.load_surgeried_model`; no es un checkpoint autonomo en formatos estandar como GGUF o transformers.
- Metricas no verificadas: los resultados de accuracy y perplejidad estan marcados como `verified: false` en el model-index.
- Dependencia de la libreria `neuralops`: el despliegue fuera de ese ecosistema no esta documentado.
- El modelo esta orientado a evaluacion de tecnicas de cirugia de atencion, no a uso general en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-unified-rope-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion UnifiedRoPE: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/unified_rope.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
