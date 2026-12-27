# EstarHash/ProRubric-Qwen3-4B-Dialogue

## Resumen

ProRubric-Qwen3-4B-Dialogue es un checkpoint de Qwen3-4B afinado mediante refuerzo (RL) con el método ProRubric, desarrollado por EstarHash (en el marco del trabajo ProRubric de Liu, He, Zhang y colaboradores, ICLR 2027). El objetivo del método es mitigar el "reward hacking" que aparece en el aprendizaje por refuerzo basado en rúbricas: el modelo aprende a puntuar más alto en las rúbricas sin mejorar la calidad real de las respuestas. Para ello se emplean rúbricas de nivel de protocolo con dimensiones conjuntivas y cláusulas de fallo explícitas.

Se trata de un ajuste específico para el dominio de diálogo, entrenado con PPO/GRPO mediante la librería verl v0.8.0 (semilla 42, paso 300 de RL). Al derivar de Qwen3-4B, hereda sus 4.022 millones de parámetros, su ventana de contexto y sus capacidades multilingües, aunque la model card no especifica estos valores. Su relevancia radica en ser un punto de referencia público y reproducible para investigar la alineación con rúbricas y la estabilidad del RL, no como un modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No especificados en la model card; el repositorio publica pesos en safetensors (8,1 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer denso de 4.022 millones de parámetros con los bloques de atención y atención lineal propios de la familia Qwen3. Sobre ese modelo base se aplica un ajuste por RL con el algoritmo ProRubric, que define dimensiones de rúbrica a nivel de protocolo (conjunciones y cláusulas de fallo explícitas) para evitar que el optimizador gane puntuación a costa de degradar la respuesta.

El entrenamiento emplea PPO/GRPO con verl v0.8.0, en la configuración concreta de semilla 42 y paso 300 de RL, y está especializado en el dominio de diálogo. La model card no detalla el cómputo total en tokens ni la composición del dataset de RL, ni si hubo etapas previas de SFT. La innovación central no es arquitectónica, sino de proceso: la formulación de rúbricas que penaliza la manipulación del reward.

## Capacidades

- Generación de texto y diálogo multi-turno en el dominio para el que se afinó el checkpoint.
- Razonamiento y codificación heredados de Qwen3-4B (capacidades del modelo base, no verificadas específicamente tras el RL).
- Soporte de etiquetas think heredado de la familia Qwen3; la model card no documenta cambios al respecto.
- Compatibilidad con inferencia estándar del ecosistema transformers y con despliegues sobre Qwen3-4B.
- Capacidad multilingüe heredada del modelo base, aunque no se publican los idiomas exactos.
- Capacidades de agente, tool calling y visión: no documentadas en la model card; al tratarse de un derivado de Qwen3-4B de texto, no se asume visión.

## Casos de uso

- Investigación en alineación con RL: usar el checkpoint como referencia reproducible (semilla 42, paso 300) para comparar modelos entrenados con y sin defensas frente a reward hacking.
- Evaluación de rúbricas conjuntivas: medir si las cláusulas de fallo explícitas reducen la brecha entre puntuación y calidad real de las respuestas.
- Diálogos asistidos controlados: servir conversaciones breves donde se exige cumplir protocolos estrictos (listas de verificación por turno), aprovechando el ajuste específico de dominio.
- Generación de respuestas en tareas de comunicación: redactar correos, respuestas a soporte o mensajes formales, con la ventana de contexto de Qwen3-4B.
- Benchmarking de métodos de RL: base para reproducir los experimentos del paper en su configuración de diálogo.
- Prototipado académico de pipelines de verificación: integrar el modelo como generador en un bucle con un juez basado en rúbricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper del método (arXiv:2609.38847) evalúa el marco ProRubric, pero los datos numéricos concretos de este checkpoint no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada: ~8,1 GB en bf16/fp16 (pesos de 4,02 B y repo de 8,1 GB); ~4 GB en cuantización de 8 bits y ~2-3 GB en 4 bits.
- Cabe en GPU de consumo: RTX 3090/4090 (24 GB) con margen amplio; sí con cuantización en tarjetas de 8-16 GB.
- GPUs recomendadas en servidor: A100 40/80 GB, H100, L40S; una sola GPU es suficiente para inferencia.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Método | Licencia | Estado |
|---|---|---|---|---|---|
| ProRubric-Qwen3-4B-Dialogue | 4,02 B | No disponible (heredado) | PPO/GRPO con rúbricas ProRubric, dominio diálogo | Apache 2.0 | Publicado (45 descargas) |
| Qwen/Qwen3-4B | 4,02 B | No disponible en esta info. | Base preentrenado + ajustes oficiales | Apache 2.0 | Disponible y extendido |
| Otros checkpoints ProRubric del paper | No disponibles en esta info. | No disponible | Mismo método, otros dominios | No disponible | Referenciados en el repo |

## Limitaciones y advertencias

- El objetivo del ajuste es un dominio concreto (diálogo); el rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación propio de un modelo de 4 B; la model card no incluye evaluaciones de veracidad.
- La model card no documenta sesgos, composición del dataset de RL ni idiomas cubiertos.
- El checkpoint corresponde a un paso intermedio de RL (paso 300, semilla 42); no se indica que sea el mejor checkpoint ni final.
- Licencia Apache 2.0 permitida para uso comercial, pero el autor no ofrece garantías ni soporte.
- Descargas muy bajas (45) y sin validaciones externas; tratar como artefacto de investigación.
- No se documentan ajustes de seguridad, moderación ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/EstarHash/ProRubric-Qwen3-4B-Dialogue
- Paper (arXiv): https://arxiv.org/abs/2609.38847
- Paper (OpenReview): https://openreview.net/forum?id=hNBtS0z51X
- Código: https://github.com/Estrellajer/ProRubric
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
