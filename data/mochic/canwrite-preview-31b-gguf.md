# MochiC/CanWrite-Preview-31B-GGUF

## Resumen

CanWrite-Preview-31B (会写？) es un modelo de generación de texto en chino especializado en escritura creativa de novelas web, desarrollado por MochiC. Se trata de un ajuste fino del modelo base `google/gemma-4-31B`, partiendo directamente del checkpoint base (no de una versión instruida con RLHF), con el objetivo de evitar los vicios de estilo de los asistentes conversacionales genéricos: muletillas, fórmulas de cortesía y prosa artificial. El modelo está diseñado para convertir esquemas detallados (细纲), borradores toscos o texto previo en prosa narrativa coherente y natural, más que para inventar tramas desde cero.

El repositorio publicado es una versión cuantizada en GGUF del modelo original, con 30.697.345.596 parámetros totales (aproximadamente 30,7 mil millones) y un tamaño de repositorio de 76,5 GB. Incluye tres niveles de cuantización: Q4_K_M (18,7 GB), Q6_K (25,2 GB) y Q8_0 (32,6 GB), lo que permite ejecutarlo en una única GPU de 24 GB o en un Mac con 32 GB de memoria unificada.

La relevancia del modelo radica en su enfoque vertical: frente a modelos generalistas que escriben chino correcto pero carecen de técnica literaria, CanWrite-Preview apuesta por supervisión exclusivamente humana en la prosa y por un proceso de alineación con DPO y RPO orientado a eliminar errores de continuidad física, tópicos de IA y añadidos gratuitos de trama. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-31B) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en los ejemplos de vLLM y llama.cpp) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B` en su versión base pura, sin pasar por la fase de alineación conversacional del modelo original. Esta decisión es deliberada: el autor busca evitar que la prosa herede el registro de asistente (fórmulas de cortesía, estructuras repetitivas, tono explicativo) que introducen las fases de RLHF en los modelos instruidos. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA en BF16 con rango `r=32` y `alpha=64`, congelando el módulo de visión y el vocabulario convencional, y entrenando únicamente la capa de lenguaje junto con los embeddings de seis tokens de control de diálogo de Gemma 4.

La supervisión de prosa proviene exclusivamente de novelas chinas escritas por autores humanos, sin destilación de ningún otro modelo grande. Se mezclaron además datos de lógica y comprensión lectora en chino para preservar las capacidades de razonamiento básicas, y no se incluyó ningún dato de código. Tras el SFT se aplicó una fase de alineación por preferencias con DPO y RPO, usando como negativos ejemplos de incoherencias físicas de estado, tópicos típicos de IA, añadidos de trama no solicitados y comparaciones de segmentación por líneas en blanco. Esta fase cubre tanto el modo con razonamiento activado como desactivado. El modelo conserva el modo dual de pensamiento de Gemma 4: con `enable_thinking=True` genera un bloque de razonamiento previo (etiquetas think) donde esquematiza el estado previo, los nodos del esquema y el orden de avance; con `enable_thinking=False` pasa directamente a la prosa.

## Capacidades

- Generación de prosa narrativa en chino a partir de esquemas detallados, esquemas gruesos o texto previo.
- Expansión de borradores toscos y continuación de escenas con restricciones físicas o de escenario explícitas.
- Coherencia de estado entre escenas: seguimiento de heridas, posiciones, objetos y lógica de personajes a lo largo de la continuación.
- Modo de razonamiento dual (etiquetas think) activable o desactivable según la tarea.
- Comprensión lectora y razonamiento lógico básico en chino, mantenidos mediante datos mixtos de entrenamiento.
- Conversación multi-turno con plantilla de chat oficial de Gemma 4 (`eos_token_id: [1, 106]`).
- Compatibilidad con tool calling y function calling: no disponible (no se menciona en la información proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se menciona en la información proporcionada).
- Capacidades multilingües limitadas a chino e inglés; el entrenamiento de prosa es exclusivamente en chino.
- Capacidades de visión: el módulo visual se congela durante el entrenamiento, por lo que no se entrena para tareas de visión.

## Casos de uso

- Serialización de novelas web: el modelo convierte un esquema detallado de capítulo en 1.500–2.000 caracteres de prosa continua, respetando los nodos de trama indicados. Es su caso de uso principal y para el que fue entrenado de forma explícita.
- Expansión de borradores: a partir de un texto tosco con diálogos y acciones clave, genera una escena completa con descripciones de entorno, ritmo y transiciones, manteniendo los elementos del borrador original.
- Continuación con restricciones físicas: en escenas de acción o con estado de personajes complejo (heridas, posiciones, objetos), el modo de razonamiento activado permite verificar la coherencia antes de escribir, reduciendo incoherencias de continuidad.
- Asistencia a guionistas y autores: integrado en un editor o pipeline de escritura, permite generar variantes de una misma escena ajustando temperatura (0,6 para ceñirse al esquema, 0,85 para soltar la redacción).
- Generación de contenido para plataformas de ficción seriada: con licencia Apache 2.0, puede desplegarse en servicios de generación por capítulos con llama.cpp o vLLM, sirviendo a múltiples usuarios mediante una única instancia en GPU de 24 GB con Q4_K_M.
- Prototipado literario en local: en un Mac con 32 GB de memoria unificada, el Q4_K_M (18,7 GB) permite iterar sobre esquemas y borradores sin depender de la nube, útil para autores que trabajan con material confidencial.
- Evaluación de calidad de prosa: el modo sin razonamiento permite generar texto directo para comparar estilos o medir la naturalidad de la redacción en tareas de investigación sobre generación creativa en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente muestras cualitativas de generación directa (dos ejemplos: expansión de un borrador de emboscada en una casa de té y continuación de una escena de combate con restricciones físicas), sin métricas cuantitativas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB con Q4_K_M, 25,2 GB con Q6_K y 32,6 GB con Q8_0, según los tamaños de archivo indicados en la model card.
- GPU recomendadas: una única GPU de 24 GB (por ejemplo, RTX 4090 o A10G) para Q4_K_M; 32 GB o más (A100 40 GB, RTX 6000 Ada) para Q6_K; 48 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, con Q4_K_M en una RTX 4090 de 24 GB; también en Mac con 32 GB de memoria unificada (Q4_K_M), 48 GB o más (Q6_K) y 64 GB (Q8_0).
- Opciones de despliegue: transformers (BF16), vLLM (`--reasoning-parser gemma4`), llama.cpp (`llama-server` con `--jinja`), Ollama y LM Studio.
- Latencia y throughput estimados: no disponible (no se proporcionan datos en la información).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanWrite-Preview-31B | ~30,7 B | 8.192 tokens | Escritura creativa en chino (novela web) | Apache 2.0 | GGUF en HF; base en safetensors |
| google/gemma-4-31B | ~31 B | no disponible | Modelo generalista multimodal | Términos de Gemma | HF oficial |
| Modelos de escritura creativa en chino de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para prosa en chino; su uso en inglés se limita a las capacidades heredadas del modelo base y no está optimizado.
- No se entrenó con datos de código, por lo que no es adecuado para tareas de programación.
- El autor advierte de que la versión Preview es un "modelo exploratorio" y que está preparando una segunda versión con datos y pipeline de evaluación renovados; pueden aparecer incoherencias de sentido común o física y tópicos de IA residuales.
- Con el razonamiento desactivado, el modelo tiende a tratar tareas de expansión como continuación directa del texto previo, por lo que las tareas de expansión requieren activar el modo de pensamiento.
- Riesgo de alucinación en detalles de continuidad: aunque el entrenamiento con DPO/RPO mitiga las incoherencias de estado, no las elimina por completo.
- El contexto está configurado en 8.192 tokens en los ejemplos de despliegue; textos previos muy largos pueden requerir truncado o resumen.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Gemma 4, cuyos términos de uso originales deben verificarse para despliegues en producción.
- El repositorio GGUF tiene 76,5 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo el archivo de cuantización necesario.
- No se han publicado evaluaciones cuantitativas que permitan estimar su calidad frente a alternativas; la validación debe hacerse con pruebas propias sobre el dominio objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MochiC/CanWrite-Preview-31B-GGUF
- Modelo base (safetensors): https://huggingface.co/MochiC/CanWrite-Preview-31B
- GGUF con imatrix completo (bartowski): https://huggingface.co/bartowski/MochiC_CanWrite-Preview-31B-GGUF
- Foro de discusión y reporte de casos: https://huggingface.co/MochiC/CanWrite-Preview-31B/discussions
- Modelo base original: https://huggingface.co/google/gemma-4-31B
