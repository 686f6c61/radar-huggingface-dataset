# BlackCat1337/gemma-trace-v5-26b-a4b

## Resumen

Gemma-trace-v5-26b-a4b es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario BlackCat1337 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 25.800 millones de parametros totales, orientado a tareas de razonamiento espacial, coherencia entre vistas y abstencion ante oclusiones en escenarios de vision por computador y robotica. El modelo se presenta como participante en la competicion "white-circle-halo" y esta especializado en el conjunto de evaluacion propio LucidGemma.

El modelo parte de un transformer multimodal de Google (Gemma 4) y se ha afinado para responder a preguntas visuales sobre objetos parcialmente ocluidos, manteniendo consistencia espacial entre vistas y absteniendose de responder cuando la informacion visible es insuficiente. Esto lo hace relevante para aplicaciones de robotica manipulativa, inspeccion industrial y agentes embodied que necesitan razonar sobre el espacio y reconocer sus propios limites perceptuales. El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.

La ficha se basa en la informacion publica disponible en la model card y en los metadatos del repositorio; muchos datos tecnicos (idiomas, composicion del dataset, detalles de entrenamiento) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture-of-Experts (MoE), base Gemma 4 |
| Parametros totales | 25.805.936.206 (~25,8 B) |
| Parametros activos | no disponible (modelo etiquetado como MoE A4B, sin desglose publicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tag de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-26B-A4B-it, un transformer multimodal de tipo Mixture-of-Experts con capacidad image-text-to-text. El sufijo "A4B" sugiere un esquema de expertos con activacion parcial, aunque el numero exacto de parametros activos por token no esta publicado. El ajuste fino se realizo sobre el dataset propietario BlackCat1337/gemma-trace-v5-train, cuyo contenido, tamano y composicion no se detallan en la informacion disponible.

La model card referencia tecnicas como "wise-ft" (weight-space fine-tuning), "counterfactual" y "occlusion-abstention", lo que indica un entrenamiento orientado a que el modelo aprenda a distinguir entre informacion visible e inferida, y a abstenerse cuando la evidencia visual es insuficiente. No se especifica si se uso RLHF, DPO u otras tecnicas de alineacion, ni el numero de tokens de entrenamiento. El paper asociado es arxiv:2605.30557, aunque su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (image-text-to-text).
- Razonamiento espacial entre vistas (cross-view spatial consistency).
- Abstencion ante oclusiones: el modelo puede declinar responder cuando el objeto no es visible.
- Razonamiento embodied y de robotica (tag "robotics", "spatial-reasoning").
- Capacidad conversacional multi-turno (tag "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponible (solo se declara "en").
- Modo thinking, vision o audio: vision confirmada; thinking y audio no disponibles.

## Casos de uso

- Robotica manipulativa: el modelo puede razonar sobre la posicion y visibilidad de objetos en escenas parcialmente ocluidas, ayudando a un brazo robotico a decidir si un objeto es alcanzable o si necesita cambiar de punto de vista.
- Inspeccion industrial con multiples camaras: la coherencia entre vistas permite verificar que un componente visto desde distintos angulos es el mismo objeto, util en lineas de montaje.
- Atencion al cliente tecnica con imagenes: el modelo puede gestionar conversaciones multi-turno donde el usuario envia fotos de productos y el sistema debe abstenerse si la imagen no muestra el defecto.
- Agentes embodied en entornos simulados: integracion en pipelines de investigacion en robotica para tareas de navegacion y reconocimiento de objetos con oclusiones.
- Evaluacion de calidad de datasets visuales: el modelo puede detectar cuando una anotacion se basa en informacion no visible, ayudando a limpiar datasets de vision.
- Sistemas de asistencia a personas con discapacidad visual: descripcion de escenas con advertencia explicita cuando un objeto no es visible, evitando afirmaciones no fundamentadas.
- Investigacion en calibracion y abstencion: util como baseline para estudiar como los modelos multimodales manejan la incertidumbre perceptual.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| T-LESS Real-Val (180 items, 20 escenas, 3 semillas) | T2/T3 Scene-Macro Accuracy | 51,82 |
| T-LESS Real-Val | Occlusion Hallucination Rate (U+, menor es mejor) | 67,74 |
| T-LESS Real-Val | Visible False Abstention Rate (F+, menor es mejor) | 12,20 |
| Sealed YCB-V Real-Test (119 items, 12 escenas, 3 semillas) | T2/T3 Scene-Macro Accuracy (RTX 6000 PRO) | 62,81 |
| Sealed YCB-V Real-Test | T2/T3 Scene-Macro Accuracy (Ampere A100-80GB) | 63,33 |
| Sealed YCB-V Real-Test | Visible False Abstention Rate (F+, menor es mejor) | 1,68 |
| FlagEval/ERQA (400 items, nativo, 3 semillas) | Native Accuracy (RTX 6000 PRO) | 49,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Todos los valores estan marcados como "verified: false" en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 25,8 B de parametros totales, en FP16 se requeririan aproximadamente 52 GB de VRAM; en cuantizacion de 8 bits, unos 26 GB; en 4 bits, unos 13-15 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: el autor reporta evaluaciones en RTX 6000 PRO y Ampere A100-80GB, lo que sugiere que el modelo cabe en GPUs profesionales de 48-80 GB.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) solo con cuantizacion agresiva (4 bits), no confirmado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-trace-v5-26b-a4b | ~25,8 B (MoE) | no disponible | Apache 2.0 | gated en HF |
| google/gemma-4-26B-A4B-it (base) | ~25,8 B (MoE) | no disponible | Apache 2.0 | HF |
| Alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada. La comparativa se limita al modelo base, del que este es un fine-tuning especializado en razonamiento espacial y abstencion.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Benchmarks no verificados: todos los resultados del model-index estan marcados como "verified: false" y provienen del propio autor.
- Tasa de alucinacion en oclusiones elevada: el Occlusion Hallucination Rate de 67,74 en T-LESS Real-Val indica que el modelo sigue inventando informacion sobre objetos no visibles en un porcentaje alto de casos.
- Idioma: solo se declara ingles ("en"); el rendimiento en castellano no esta documentado.
- Datos de entrenamiento no publicados: no se conoce la composicion del dataset, lo que dificulta evaluar sesgos.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar usos con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de garantias del autor recomiendan validacion propia antes de produccion.
- Modelo de nicho: orientado a robotica y razonamiento espacial; su rendimiento en tareas generales de texto no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/BlackCat1337/gemma-trace-v5-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train
- Dataset de evaluacion: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-eval
- Paper: https://arxiv.org/abs/2605.30557
- Benchmark FlagEval/ERQA: https://huggingface.co/datasets/FlagEval/ERQA
