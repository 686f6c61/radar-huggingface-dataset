# Hooshaai/llava-qwen-0.5b-eat-scienceqa

## Resumen

`llava-qwen-0.5b-eat-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por Hooshaai dentro de la "LLaVA-Qwen-0.5B Multimodal Attention Surgery Zoo" de NeuralOps. Parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas, dimension 1024, 16 cabezas) y sustituye la atención de 18 de sus 24 capas por el operador `EATBlock` (Efficient Attention Transformer with Progressive Token Pruning), manteniendo seis capas cuadráticas como anclas.

El modelo resuelve preguntas visuales de tipo STEM sobre ScienceQA mediante destilación de conocimiento: el autor reporta 61,25 % de precisión en el subconjunto con imagen del split de validación, partiendo de un 32,50 % previo a la destilación y frente al 63,75 % del profesor. La relevancia práctica está en el ahorro de tamaño: el artefacto serializado pesa 147,61 MB frente a 1,66 GB del modelo base completo (reducción del 91,3 %), lo que permite desplegar un VLM en hardware de consumo.

El repositorio es de carácter experimental y orientado a investigación sobre cirugía de atención, no a producción general. Tiene licencia MIT, soporte exclusivo de inglés y 42 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: torre visual SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atención reemplazada por EATBlock en 18/24 capas (`hybrid_3_1`) |
| Parametros totales | No disponible (el modelo base es de 0,5B; el checkpoint contiene 18/24 capas de self-attention modificadas) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP16 safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf`, con torre de visión SigLIP de 27 capas congelada, proyector multimodal MLP de dos capas y decodificador Qwen2 de 24 capas. La intervención quirúrgica sustituye la self-attention en 18 de las 24 capas del decodificador por el operador `EATBlock` (familia `adaptive`), deja intactas las capas cuadráticas ancla [3, 7, 11, 15, 19, 23], y conserva sin cambios el proyector, los MLP, los embeddings y la torre visual. También se entrenan los layernorm del decodificador.

El entrenamiento consistió en destilación de conocimiento (KD) desde el modelo base, ejecutada con la arquitectura NeuralOps Offline Representation Caching en una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM ocupada por el profesor. Se realizaron 205 pasos de optimización (76 en la etapa 1 y 129 en la etapa 2) en 120,6 s, con un pico de VRAM de 20 325 MB. Según la model card, la precisión pasa del 32,50 % (pre-KD) al 61,25 % (post-KD), y la perplejidad de 5,12 a 2,56.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`) orientada a preguntas visuales.
- Razonamiento visual sobre contenidos STEM: diagramas, figuras y esquemas de ScienceQA.
- Respuesta a preguntas de opción múltiple en formato conversacional (`chat_template.json` incluido).
- Capacidad de truncado progresivo de tokens mediante EATBlock (mecanismo de atención eficiente).
- Soporte de tool calling, agentes, modo de razonamiento explícito, visión de alta resolución o audio: no indicado en la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Evaluación académica de cirugía de atención: sirve como banco de pruebas para medir cuánta precisión se pierde al sustituir atención estándar por EATBlock en un VLM de 0,5B, comparando ready-made contra el profesor (63,75 %).
- Prototipado en tarjetas de consumidor: con 147,61 MB de pesos en FP16 se puede cargar en GPU de gama media o baja para experimentar con VQA visual sin necesidad de un servidor grande.
- Investigación sobre destilación con caché offline de representaciones: el repositorio documenta el protocolo NeuralOps §21.1 y las telemetrías (205 pasos, 120,6 s, pico de 20 325 MB), reutilizable para replicar experimentos de KD en un solo RTX 3090.
- Enseñanza de conceptos de atención adaptativa en cursos o talleres: el operador EATBlock ejemplifica el trade-off entre proporciones de capas atencionales y cuadráticas en un decodificador Transformer.
- Asistentes de preguntas visuales de ciencias a pequeña escala en entornos educativos experimentales: el modelo responde con letra de opción sobre ScienceQA y puede integrarse en un chat local con `chat_template.json`.
- Base para ablaciones de compresión de capas: el manifiesto `surgical_manifest.json` expone exactamente qué prefijos se modificaron, útil para estudiar el impacto de intervenciones parciales en el decodificador.

## Benchmarks y rendimiento

| Modelo / Configuracion | Accuracy (%) | Perplejidad |
|---|---:|---:|
| Profesor (baseline del autor) | 63,75 | 2,45 |
| Pre-KD / zero-shot | 32,50 | 5,12 |
| Post-KD / final (publicado) | 61,25 | 2,56 |

Fuente: métricas declaradas por el autor en la model card (task `visual-question-answering`, dataset `derek-thomas/ScienceQA`, subconjunto con imagen del split `validation`, `verified: false`). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño en disco del artefacto publicado: 147,61 MB (154 779 088 bytes); paquete completo 162,80 MB. Requiere además cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) para reconstruir el modelo, ya que el checkpoint solo contiene los pesos delta de atención.
- VRAM estimada en inferencia FP16: no disponible de forma explícita; el entrenamiento alcanzó un pico de 20 325 MB en una RTX 3090, pero corresponde a destilación, no a inferencia.
- GPU recomendadas: el autor documenta entrenamiento en NVIDIA GeForce RTX 3090 (24 GB); no especifica GPUs de inferencia. Cualquier GPU con 24 GB (A100, H100, RTX 4090, RTX 3090) es compatible con la carga del modelo base, sin datos de latencia.
- ¿Cabe en consumer GPU? Sí, como mínimo en tarjetas con ≥24 GB; para GPUs de menor VRAM sería necesario cuantizar el modelo base, aunque no se documenta ningún formato de cuantización en esta ficha.
- Opciones de despliegue: la model card muestra `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Only se reporta tiempo de entrenamiento (120,6 s para 205 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA (val, con imagen) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-eat-scienceqa` | Base 0,5B; 18/24 capas de atención modificadas | No disponible | 61,25 % | MIT | safetensors (delta de atención) vía neuralops |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % | No indicada en la ficha | safetensors, Hugging Face |
| Otros VLM de 0,5B o atención eficiente | No disponible | No disponible | No disponible | No disponible | — |

La comparativa directa es contra el propio modelo base usado como profesor: el checkpoint recupera 28,75 puntos porcentuales respecto a su estado pre-KD y se queda 2,50 puntos por debajo del profesor, con un artefacto 11,53 veces más pequeño.

## Limitaciones y advertencias

- Métricas no verificadas: `verified: false` en la model card; los resultados provienen del propio autor y no han sido auditados externamente.
- El artefacto no es autónomo: solo contiene pesos delta de atención; el despliegue requiere el modelo base completo de LLaVA Interleaved Qwen 0.5B y la librería `neuralops`.
- Evaluación restringida a un único dataset (ScienceQA, subconjunto con imagen, split de validación); no hay datos de generalization a otras tareas visuales.
- Idiomas: solo inglés. No debe esperarse un rendimiento fiable fuera de ese idioma.
- Longitud de contexto no documentada; no hay evidencia de manejo de prompts largos ni de conversaciones multi-turno extensas.
- Sesgo y alucinación: no hay estudio de sesgos ni de tasa de alucinación publicado; al tratarse de un modelo pequeño (0,5B) con destilación parcial, el riesgo de respuestas inventadas en preguntas fuera de dominio es relevante.
- El comportamiento conversacional es mínimo: la model card ejemplifica respuestas de pocos tokens (`max_new_tokens=16`) y opciones A/B/C.
- El código de la API pública del autor tiene un error de sintaxis en el snippet publicado (`print` sin cierre); conviene revisar los scripts antes de producción.
- Licencia MIT declarada en la ficha, aunque el enlace de licencia de la model card apunta al repositorio en GitHub; verificar si los términos del modelo base (LLaVA Interleaved Qwen 0.5B) añaden restricciones para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-eat-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador EAT: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/eat.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
