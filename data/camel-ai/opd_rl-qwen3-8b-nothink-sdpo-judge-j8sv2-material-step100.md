# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-material-step100

## Resumen

Este repositorio contiene un checkpoint de investigación denominado `opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-material-step100`, entrenado por el usuario xinhua dentro del proyecto opd_rl del equipo camel-ai. Se trata de un ajuste fino del modelo base Qwen3-8B mediante SDPO (Self-Distillation Policy Optimization), una variante de aprendizaje por refuerzo implementada sobre un fork de verl del repositorio lasgroup/SDPO. El checkpoint corresponde al paso 100 de entrenamiento sobre el conjunto de datos `sciknoweval/material`, con el modo de razonamiento desactivado (nothink) y respuestas de hasta 8.192 tokens.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.000 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 en la familia Qwen3). El entrenamiento emplea 32 preguntas con 8 rollouts por paso y una máscara de tokens basada en un modelo juez (`judge-*`), lo que constituye una innovación metodológica orientada a filtrar señales de recompensa durante la autodestilización.

La relevancia de este checkpoint es estrictamente investigadora: no ha sido evaluado en el protocolo cross-domain de opd_rl y se distribuye en formato raw de shards FSDP de verl, no en formato Hugging Face. Requiere un paso de conversión previo (unos 40 GB de RAM) antes de poder usarse con herramientas estándar de inferencia. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), decoder-only |
| Parametros totales | 8.000 millones (heredados de Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (heredado de Qwen3-8B; extensible a 131.072 según la familia base) |
| Tipos de cuantizacion | No disponible en el repo (formato raw FSDP); tras conversión, aplican las de Qwen3-8B (FP16, BF16, INT8, GGUF) |
| Idiomas soportados | No disponible en la model card; hereda los del modelo base Qwen3-8B |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP de verl (`model_world_size_4_rank_*.pt`), no convertidos a safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso con atención estándar y 8.000 millones de parámetros. Sobre esta base se aplica SDPO (Self-Distillation Policy Optimization), un método de aprendizaje por refuerzo que combina autodestilización con optimización de política. El entrenamiento se ejecuta con verl (framework de RL para LLMs) sobre un fork de lasgroup/SDPO, con el modo thinking desactivado y un límite de 8.192 tokens por respuesta.

La configuración concreta de este checkpoint incluye 32 preguntas por paso con 8 rollouts cada una, y una variante `judge-*` que aplica una máscara de tokens guiada por un modelo juez, presumiblemente para restringir la señal de recompensa a segmentos relevantes de la respuesta. El nombre del checkpoint codifica el método (sdpo), la variante (judge), el dataset (material), el paso (100) y la configuración de rollouts (j8sv2). Los hiperparámetros exactos del juez, SRPO y variantes OPD residen en scripts de trabajo de xinhua que no se incluyen en este registro. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de la referencia a `sciknoweval/material`.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (el entrenamiento desactiva explícitamente el modo de razonamiento extendido).
- Respuestas de hasta 8.192 tokens, adecuadas para tareas que requieren salidas largas.
- Capacidades heredadas de Qwen3-8B: código, matemáticas, comprensión lectora y multilingüismo (sin confirmar en esta model card).
- No se documenta soporte de tool calling ni function calling específico para este checkpoint.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de lo heredado del base.
- No se documenta visión, audio ni otras modalidades.
- No se documenta modo thinking (de hecho, el checkpoint se entrena con thinking off).

## Casos de uso

- Investigación en RL para LLMs: sirve como punto de comparación en experimentos de SDPO frente a GRPO u otras variantes, permitiendo analizar el efecto de la máscara de juez en el paso 100.
- Reproducción de experimentos: útil para validar pipelines de verl y conversión de shards FSDP a Hugging Face en entornos de investigación.
- Estudio de autodestilización: permite inspeccionar cómo evoluciona la política a lo largo del entrenamiento comparando checkpoints de distintos pasos.
- Evaluación de metodologías de recompensa: el uso de un modelo juez para enmascarar tokens ofrece un caso práctico para estudiar sesgos y estabilidad del reward shaping.
- Generación de texto en modo no-thinking: para tareas donde se prefiere respuesta directa sin cadena de razonamiento extendida, con salidas de hasta 8.192 tokens.
- Base para ajuste posterior: al estar bajo Apache 2.0 y derivar de Qwen3-8B, puede servir como punto de partida para fine-tuning específico tras la conversión a formato HF.
- Docencia y formación: ejemplo didáctico de checkpoint intermedio de RL con configuración documentada parcialmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cross-domain de opd_rl.

## Requisitos de hardware

- VRAM estimada para inferencia tras conversión: aproximadamente 16 GB en FP16/BF16 para los 8.000 millones de parámetros, más overhead de activaciones y KV cache.
- En cuantización INT8: en torno a 8-10 GB; en INT4/GGUF Q4: en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) suficiente para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (FP16) y en GPUs de 8-12 GB con cuantización GGUF agresiva.
- Conversión previa obligatoria: el repo contiene shards FSDP raw; se necesita ejecutar `verl.model_merger merge --backend fsdp` con unos 40 GB de RAM para obtener pesos Hugging Face.
- Opciones de despliegue tras conversión: vLLM, TGI, llama.cpp, Ollama (según cuantización disponible).
- Latencia y throughput: no disponibles; dependen del hardware y del backend tras la conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-material-step100 | 8B | 32.768 | Apache 2.0 | Shards FSDP verl | Checkpoint de investigación, no evaluado |
| Qwen/Qwen3-8B (base) | 8B | 32.768 (ext. 131.072) | Apache 2.0 | Safetensors | Modelo publicado y evaluado |
| Otros checkpoints opd_rl convertidos (colección camel-ai) | 8B | 32.768 | Apache 2.0 | Hugging Face | Convertidos y evaluados en protocolo cross-domain |
| lasgroup/SDPO (referencia metodológica) | No disponible | No disponible | No disponible | No disponible | Repositorio de método, no modelo |

## Limitaciones y advertencias

- Checkpoint no evaluado: no hay métricas de rendimiento publicadas; no debe asumirse calidad comparable al base Qwen3-8B.
- Formato no listo para uso: requiere conversión desde shards FSDP de verl con ~40 GB de RAM antes de cualquier inferencia.
- Configuración parcialmente documentada: los hiperparámetros del juez, SRPO y variantes OPD no están en el registro, solo en scripts externos de xinhua.
- Modo thinking desactivado: no es adecuado para tareas que se beneficien de razonamiento extendido.
- Riesgo de alucinación: inherente a los modelos de 8B; sin evaluación específica no puede cuantificarse.
- Sesgos: no documentados; hereda los del corpus de entrenamiento de Qwen3-8B y del dataset `sciknoweval/material`.
- Idiomas: no especificados en la model card; verificar contra el modelo base antes de uso multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación, su uso en producción no está recomendado.
- Sin descargas ni likes: repositorio recién creado, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-material-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO de referencia: https://github.com/lasgroup/SDPO
- Framework verl: https://github.com/volcengine/verl
- Colección opd_rl checkpoints (camel-ai): no disponible como URL directa en la información proporcionada
