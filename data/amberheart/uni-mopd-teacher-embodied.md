# AmberHeart/Uni-MOPD-Teacher-Embodied

## Resumen

Uni-MOPD-Teacher-Embodied es un especialista de dominio único perteneciente al banco Uni-MOPD, desarrollado por AmberHeart. Se trata de un modelo vision-lenguaje multimodal de tipo mixture-of-experts (MoE) post-entrenado a partir del checkpoint base Qwen/Qwen3-VL-30B-A3B-Instruct, siguiendo una ruta de post-entrenamiento propia que culmina en aprendizaje por refuerzo sobre el dominio de comprensión encarnada (embodied understanding). Con 31.070.754.032 parámetros totales y pesos en bfloat16 distribuidos en 13 shards de safetensors, el modelo resuelve tareas de interpretación de escenas y razonamiento visual orientado a agentes y robótica.

El modelo se enmarca en el trabajo "Strong Starts, Simple Recipes: Unified Multi-Teacher On-Policy Distillation from Multimodal Specialists", que propone una receta de destilación on-policy multi-profesor. La idea central es que el punto de partida del estudiante es una variable de diseño: se inicializa con una fusión uniforme libre de entrenamiento de especialistas que comparten el mismo modelo base, y después se refina mediante una destilación corta con muestreo uniforme de dominios y divergencia KL inversa sobre el vocabulario completo. El banco cubre cinco dominios: razonamiento STEM, VQA general, comprensión de documentos/OCR/gráficos, GUI grounding y comprensión encarnada.

Este repositorio concreto contiene el especialista de comprensión encarnada, que lidera su propio dominio entre los cinco especialistas del banco. Es relevante para investigadores y desarrolladores que necesitan un componente docente (teacher) en pipelines de destilación o que buscan un modelo especializado en interpretación visual para agentes embodied, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje con mixture-of-experts (Qwen3-VL MoE) |
| Parametros totales | 31.070.754.032 (aproximadamente 31,07 mil millones) |
| Parametros activos | no disponible (el modelo base es A3B, pero la cifra activa no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 13 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen3-VL-30B-A3B-Instruct: un transformer multimodal con mezcla de expertos que procesa entradas de imagen y texto y genera texto. La clase de implementación es `Qwen3VLMoeForConditionalGeneration`, disponible en transformers a partir de la versión 4.57.1. El modelo base es un modelo instruido, por lo que la arquitectura ya incorpora alineación conversacional antes del post-entrenamiento específico de dominio.

El entrenamiento de este especialista sigue la ruta de su dominio dentro del banco Uni-MOPD: parte del checkpoint base compartido, se post-entrena por una vía propia y finaliza con aprendizaje por refuerzo sobre el dominio de comprensión encarnada. La innovación metodológica del trabajo es la combinación de un "strong start" (fusión uniforme de especialistas en el espacio de pesos, sin entrenamiento) con una receta simple de destilación on-policy multi-profesor con muestreo uniforme de dominios y KL inversa de vocabulario completo. Al compartir arquitectura y vocabulario con los demás especialistas, el modelo permite tanto la fusión en espacio de pesos como la destilación a nivel de token. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de pares imagen-texto.
- Comprensión de escenas y razonamiento visual orientado a dominios embodied (interpretación de entornos, objetos y relaciones espaciales).
- Respuesta a preguntas visuales (VQA) en el contexto de su especialización.
- Conversación multi-turno con entradas multimodales, gracias a la plantilla de chat del modelo base.
- Procesamiento de imágenes mediante `AutoProcessor` y generación condicionada con `generate`.
- Capacidad de actuar como profesor (teacher) en pipelines de destilación on-policy, que es su función principal dentro del banco Uni-MOPD.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio especiales: no disponible en la información proporcionada más allá de la entrada imagen-texto.

## Casos de uso

- Destilación on-policy multi-profesor: el modelo actúa como profesor del dominio embodied en la receta Uni-MOPD, supervisando las respuestas del estudiante a consultas de ese dominio mediante KL inversa sobre el vocabulario completo. Es su uso principal y para el que fue diseñado.
- Comprensión de escenas para robótica: interpretar imágenes de un entorno físico y responder preguntas sobre objetos, posiciones y relaciones espaciales, lo que permite a un agente embodied razonar sobre su entorno antes de planificar acciones.
- Anotación asistida de datos embodied: generar descripciones y respuestas de referencia sobre imágenes de entornos para construir datasets de entrenamiento de modelos de navegación o manipulación.
- Evaluación de modelos de visión-lenguaje: usar el especialista como referencia de dominio para medir la calidad de otros modelos en tareas de comprensión encarnada.
- Investigación en integración de capacidades: comparar el comportamiento del especialista frente al estudiante unificado Uni-MOPD para estudiar cómo la destilación preserva o pierde capacidades de dominio.
- Generación de descripciones multimodales en pipelines de datos: procesar lotes de imágenes y producir texto asociado con `AutoProcessor` y `generate`, integrándose en flujos de preprocesamiento.
- Prototipado de asistentes visuales especializados: desplegar el modelo como servicio de image-text-to-text para consultas de comprensión de escenas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (31,07 mil millones de parámetros), se requieren aproximadamente 62 GB solo para los pesos, más memoria para activaciones y caché KV. El tamaño del repositorio (62,2 GB) es coherente con esta estimación.
- GPU recomendadas: para bfloat16 completo se necesita hardware de clase A100 80 GB o H100 80 GB; una configuración multi-GPU también es viable con `device_map="auto"`.
- Cabe en GPU de consumo: no en bfloat16. Sería necesario cuantizar (por ejemplo, a 4 bits) para intentar encajar en GPUs de consumo de gama alta con suficiente VRAM, aunque no se proporcionan recetas de cuantización en la información disponible.
- Opciones de despliegue: transformers (versión 4.57.1 o superior) con `Qwen3VLMoeForConditionalGeneration` y `AutoProcessor`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-MOPD-Teacher-Embodied | 31,07 mil millones | no disponible | Comprensión encarnada | Apache 2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3-VL-30B-A3B-Instruct | no disponible | no disponible | Multimodal general | no disponible | Hugging Face |
| Uni-MOPD (estudiante unificado) | no disponible | no disponible | Cinco dominios integrados | Apache 2.0 | Hugging Face, ModelScope |
| Uni-MOPD-Teacher-STEM | no disponible | no disponible | Razonamiento STEM | Apache 2.0 | Hugging Face, ModelScope |

Los especialistas del banco comparten arquitectura, vocabulario y checkpoint base, por lo que la comparación relevante es entre dominios: este modelo lidera el dominio embodied según la model card, mientras que los demás especialistas cubren STEM, VQA, OCR y GUI. El estudiante Uni-MOPD integra las capacidades de los cinco. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un especialista de dominio único: su rendimiento fuera de la comprensión encarnada puede ser inferior al del modelo base o al del estudiante unificado.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible; la model card no detalla la ventana de contexto ni los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las obligaciones de atribución y las condiciones del modelo base Qwen3-VL.
- Requiere transformers 4.57.1 o superior; versiones anteriores no cargarán la clase `Qwen3VLMoeForConditionalGeneration`.
- El uso previsto principal es como profesor en pipelines de destilación; su despliegue directo en producción no está documentado ni validado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-Embodied
- Paper: https://arxiv.org/abs/2611.34397
- Código: https://github.com/AmberHeart/Uni-MOPD
- Página del proyecto: https://amberheart.github.io/Uni-MOPD/
- Colección en Hugging Face: https://huggingface.co/collections/AmberHeart/uni-mopd
- Colección en ModelScope: https://modelscope.cn/collections/AmberHeart/Uni-MOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Estudiante unificado: https://huggingface.co/AmberHeart/Uni-MOPD
- Fusión inicial: https://huggingface.co/AmberHeart/Uni-MOPD-Merge
- Especialista STEM: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-STEM
- Especialista VQA: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-VQA
- Especialista OCR: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR
- Especialista OCR (Bank2): https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR-Bank2
- Especialista GUI: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-GUI
