# Hooshaai/llava-qwen-0.5b-residual-svd-attention-scienceqa

## Resumen
llava-qwen-0.5b-residual-svd-attention-scienceqa es un checkpoint multimodal derivado de llava-hf/llava-interleave-qwen-0.5b-hf publicado por Hooshaai bajo el marco NeuralOps. Aplica una intervencion de "attention surgery" denominada ResidualSVDAttention (SVD espectral de bajo rango sobre las atenciones) a 18 de las 24 capas del decoder Qwen2, manteniendo congelados el vision tower SigLIP de 27 capas, el proyector MLP de 2 capas, las capas de atencion cuadratica ancla y los MLP. El resultado es un artefacto de pesos de solo 40,46 MB (delta FP16 respecto al modelo base de 1,66 GB, una reduccion del 97,6 %).

El modelo resuelve una tarea muy concreta: razonamiento visual en preguntas de tipo STEM con imagenes, evaluado sobre el subconjunto con imagen del split de validacion de ScienceQA (dataset derek-thomas/ScienceQA). Su relevancia es metodologica: sirve como demostracion reproducible de cirugia de atencion y destilacion de conocimiento sobre un VLM pequeno de 0,5B, no como un modelo listo para produccion. El autor reporta 28,75 % de accuracy y 3,07 de perplejidad, frente a 63,75 % y 2,45 del profesor de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA-Interleave: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion modificada con ResidualSVDAttention en 18/24 capas (esquema h�­brido 3:1) |
| Parametros totales | ~0,5B en el modelo base (no se reporta el numero exacto de parametros del checkpoint quirurgico) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto distribuido en FP16 safetensors) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, solo atencion modificada; 40,46 MB, 336 tensores) acompanado de surgical_manifest.json, config.json y tokenizer.json |

## Arquitectura y entrenamiento
El modelo parte de llava-interleave-qwen-0.5b-hf, un VLM con vision tower SigLIP congelado, proyector MLP de dos capas y decoder Qwen2 de 24 capas con dimension oculta 1024 y 16 cabezas de atencion (head_dim 64). Sobre ese backbone se sustituye la atencion estandar por el operador ResidualSVDAttention (familia svd, implementado en neuralops/layers/svd/residual_svd_attention.py), que aplica una descomposicion SVD residual de bajo rango a las matrices de atencion. La cirugia afecta a 18 de las 24 capas del decoder (esquema hybrid_3_1) y a los layernorms del decoder; se dejan intactos el vision tower, el proyector, 6 capas de atencion cuadratica ancla (indices 3, 7, 11, 15, 19 y 23), los MLP y los embeddings.

El entrenamiento se realizo con destilacion de conocimiento en dos etapas sobre una NVIDIA GeForce RTX 3090 de 24 GB: 95 pasos en la etapa 1 y 147 en la etapa 2 (242 pasos en total), con una duracion de 120,1 s y un pico de VRAM de 16.574 MB. El dataset utilizado es derek-thomas/ScienceQA. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto condicionada por imagen (pipeline image-text-to-text) y respuesta a preguntas visuales de tipo STEM.
- Razonamiento multimodal basico sobre figuras, diagramas y cuestiones de ciencias en formato de opcion multiple.
- Formato conversacional mediante chat_template incluido en el repositorio.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito (etiquetas think), vision adicional, audio ni codigo.

## Casos de uso
- Prototipado de investigacion sobre compresion de atencion: el checkpoint permite reproducir el experimento de ResidualSVDAttention sobre un VLM de 0,5B con un artefacto de 40,46 MB, util para validar pipelines de cirugia de atencion antes de escalar a modelos mayores.
- Educacion asistida en ciencias con imagenes: responder preguntas de ScienceQA que incluyen figuras, diagramas o graficos, integrado en un tutor que muestre la pregunta, la opcion y la imagen; adecuado por su tamano reducido para prototipos academicos, aunque con precision limitada (28,75 % en el subconjunto con imagen).
- Evaluacion comparativa de tecnicas de destilacion: sirve como linea base post-KD (perplejidad 3,07 frente a 19,50 en zero-shot) para medir el efecto de la destilacion sobre un modelo quirurgico.
- Despliegue en entornos con restricciones severas de almacenamiento: el delta de 40,46 MB permite distribuir y cargar el modelo en dispositivos o contenedores con muy poco espacio, siempre que se disponga del modelo base como referencia.
- Pruebas de inferencia en GPU de consumo: con un pico de entrenamiento de 16,5 GB en una RTX 3090, el modelo es viable en tarjetas consumer de gama alta para experimentacion.
- Generacion de conjuntos de datos sinteticos de preguntas visuales de ciencias en ingles: util como generador rapido para aumentar datos de entrenamiento de otros modelos, aceptando el ruido derivado de su baja accuracy.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validacion:

| Metrica | Profesor (base) | Zero-shot pre-KD | Post-KD (final) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 31,25 | 28,75 | -2,50 |
| Perplejidad | 2,45 | 19,50 | 3,07 | -16,43 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no se reporta cifra de inferencia; el entrenamiento consumio un pico de 16.574 MB en una RTX 3090 de 24 GB. Para un modelo base de 0,5B en FP16, la carga completa rondaria el rango de 1-2 GB, aunque el checkpoint solo contiene los pesos de atencion modificados y debe combinarse con el modelo base.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la GPU usada en el entrenamiento; cualquier GPU con al menos ~16 GB de VRAM es suficiente para reproducir el flujo de entrenamiento. Para inferencia, GPUs consumer de gama media-alta (RTX 3060 12 GB en adelante) deberian ser suficientes, aunque no se han publicado mediciones.
- Cabe en GPU consumer: si, segun el pico de VRAM reportado (16,5 GB) en una RTX 3090.
- Opciones de despliegue: el modelo usa la libreria neuralops (load_surgeried_model); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (imagen, val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-residual-svd-attention-scienceqa (este) | ~0,5B (base) | no disponible | 28,75 % accuracy / 3,07 PPL (post-KD) | MIT | Hugging Face, 39 descargas |
| llava-hf/llava-interleave-qwen-0.5b-hf (modelo base) | ~0,5B | no disponible | 63,75 % accuracy / 2,45 PPL (declarado como profesor) | no disponible en esta ficha | Hugging Face |
| Zero-shot pre-KD del mismo checkpoint | ~0,5B (base) | no disponible | 31,25 % accuracy / 19,50 PPL | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La accuracy cae un 2,50 % respecto al profesor (63,75 % -> 28,75 %) y es inferior incluso al estado pre-KD (31,25 %); el modelo no es adecuado para tareas que exijan alta precision.
- El checkpoint solo contiene los pesos de atencion modificados (40,46 MB, 336 tensores); requiere el modelo base llava-hf/llava-interleave-qwen-0.5b-hf y la libreria neuralops para funcionar.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados (verified: false).
- Solo soporta ingles y una tarea muy restringida (ScienceQA con imagen); el riesgo de alucinacion en preguntas fuera de dominio es alto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el modelo no esta validado para produccion y no se han publicado mediciones de latencia ni robustez.
- La longitud de contexto, los tipos de cuantizacion y el numero exacto de parametros no se reportan.
- El modelo se actualizo por ultima vez el 19 de diciembre de 2026 y tiene 39 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-residual-svd-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion ResidualSVDAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/residual_svd_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
