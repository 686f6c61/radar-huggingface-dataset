# ictmpy/3d-ckpts-v3

## Resumen

3d-ckpts-v3 es un ajuste fino (fine-tune) del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario ictmpy en Hugging Face. El modelo parte de la base de 3 mil millones de parametros de Qwen y se ha entrenado especificamente para tareas de razonamiento espacial en 3D y comprension de escenas, segun indican sus etiquetas (3d, spatial-reasoning, scanqa, embodied). El entrenamiento se ha realizado con GRPO (Group Relative Policy Optimization) mediante el framework verl, una combinacion tipica de aprendizaje por refuerzo aplicado a modelos de vision-lenguaje.

El repositorio tiene un tamano de 1404.5 GB, lo que sugiere que contiene multiples checkpoints intermedios del proceso de entrenamiento, no solo un unico modelo final. Esta orientado a investigacion en razonamiento espacial y agentes embodied, y su licencia Apache 2.0 permite uso comercial, aunque el acceso esta restringido y requiere aceptar condiciones en Hugging Face.

La relevancia de este modelo radica en su especializacion: aplicar RL (GRPO) sobre un VLM compacto de 3B para mejorar el razonamiento espacial 3D, un area donde los modelos generalistas suelen fallar. No obstante, la informacion publica disponible es muy limitada y no se han publicado resultados de benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), basado en Qwen2.5-VL-3B-Instruct |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un transformer multimodal con un encoder de vision y un decoder de lenguaje, disenado para procesar imagenes y texto de forma conjunta. Sobre esta base, el autor ha aplicado un ajuste fino con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo sin modelo critico que optimiza recompensas relativas dentro de grupos de respuestas. El entrenamiento se ha llevado a cabo con verl, una libreria de RL para modelos de lenguaje de gran escala.

Las etiquetas del repositorio mencionan ScanQA, un benchmark de question answering sobre escenas 3D (nubes de puntos), lo que sugiere que el modelo se ha entrenado o evaluado en tareas de comprension espacial y respuesta a preguntas sobre entornos tridimensionales. Tambien aparecen las etiquetas "embodied" y "3d", indicando aplicaciones en agentes robotizados o simulados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas adicionales de SFT o DPO. El enorme tamano del repositorio (1404.5 GB) apunta a la inclusion de multiples checkpoints del proceso de RL, pero no se detalla su contenido.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes, heredadas del modelo base Qwen2.5-VL-3B.
- Razonamiento espacial 3D y comprension de escenas, segun las etiquetas del repositorio (3d, spatial-reasoning).
- Respuesta a preguntas sobre escenas 3D (ScanQA), potencialmente a partir de representaciones visuales o nubes de puntos proyectadas.
- Capacidades orientadas a agentes embodied (interaccion con entornos simulados o robotizados).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque el modelo base Qwen2.5-VL lo soporta.
- Capacidades multilingues: no disponibles; el modelo base soporta varios idiomas, pero no se especifica el alcance tras el ajuste.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Vision: si, heredada del modelo base.

## Casos de uso

- Investigacion en razonamiento espacial 3D: el modelo sirve como base para experimentos academicos sobre como el RL (GRPO) mejora la comprension espacial en VLMs compactos, permitiendo comparar checkpoints intermedios incluidos en el repositorio.
- Question answering sobre escenas 3D (ScanQA): se puede usar para responder preguntas del tipo "que objeto hay a la izquierda de la mesa" en entornos tridimensionales, aprovechando el ajuste especifico en este benchmark.
- Agentes embodied en simulacion: integrado en un bucle de percepcion-accion, el modelo puede interpretar observaciones visuales de un entorno simulado y generar instrucciones de navegacion o manipulacion.
- Robotica asistida: como modulo de comprension de escena para traducir imagenes de camara en descripciones espaciales que alimenten un planificador de movimiento.
- Prototipado de asistentes de realidad aumentada: dado su tamano de 3B, puede desplegarse en hardware modesto para tareas de comprension visual en tiempo real en aplicaciones de RA.
- Generacion de datos sinteticos para entrenamiento: el modelo puede anotar o describir escenas 3D para crear datasets de razonamiento espacial, especialmente en pipelines de investigacion.
- Evaluacion comparativa de tecnicas de RL: al incluir multiples checkpoints, es util para estudiar la evolucion del entrenamiento con GRPO y verl en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3B parametros, en precision FP16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion de 8 bits, unos 4 GB; en 4 bits, unos 2.5-3 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: NVIDIA A100, H100 o L40S para entrenamiento e inferencia a gran escala; RTX 4090 o RTX 3090 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060, etc.) en cuantizacion, aunque no se han publicado versiones GGUF oficiales.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles con la arquitectura Qwen2.5-VL, aunque no hay confirmacion de que el autor haya probado estos frameworks con este fine-tune. Ollama requeriria conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| ictmpy/3d-ckpts-v3 | 3B | No disponible | Razonamiento espacial 3D con GRPO | Apache 2.0 | Restringido (gated) |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | 32K (segun model card del base) | VLM generalista | Apache 2.0 | Abierto |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | 32K | VLM generalista | Apache 2.0 | Abierto |
| LLaVA-1.5-7B | 7B | 4K | VLM generalista | Apache 2.0 | Abierto |

La comparativa se limita al modelo base y alternativas generalistas, ya que no se dispone de datos de rendimiento del fine-tune ni de modelos especializados equivalentes en razonamiento espacial 3D con GRPO. No se puede establecer una comparacion cuantitativa sin benchmarks publicados.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de que el ajuste con GRPO mejore el rendimiento del modelo base en tareas espaciales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en investigacion abierta.
- Repositorio de 1404.5 GB: contiene multiples checkpoints, lo que dificulta su descarga y despliegue; no se especifica cual es el checkpoint final recomendado.
- Idiomas soportados no documentados: se desconoce si el ajuste ha degradado las capacidades multilingues del modelo base.
- Riesgo de alucinacion: como todo VLM, puede generar descripciones espaciales incorrectas o inventar objetos no presentes en la escena, especialmente en entornos 3D complejos.
- Sesgos conocidos: no documentados, pero heredados del dataset de entrenamiento del modelo base y del dataset de RL, que no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentacion sobre el dataset de entrenamiento pueden plantear riesgos legales o de cumplimiento en produccion.
- Sin soporte confirmado de tool calling ni de modo de razonamiento explicito tras el fine-tune.
- Fecha de creacion futura (2026-08-17): metadato anomalo que sugiere posible error en la publicacion o naturaleza experimental del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ictmpy/3d-ckpts-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Paper de Qwen2.5-VL: no disponible en la informacion proporcionada
- Repositorio de verl: no disponible en la informacion proporcionada
- Paper de GRPO: no disponible en la informacion proporcionada
- Benchmark ScanQA: no disponible en la informacion proporcionada
