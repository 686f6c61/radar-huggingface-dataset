# ahalt/qwen3.5-event-extraction-0.8b

## Resumen

El modelo `ahalt/qwen3.5-event-extraction-0.8b` es un ajuste fino de Qwen/Qwen3.5-0.8B, desarrollado por el usuario ahalt, especializado en la extracción estructurada de eventos políticos a partir de documentos periodísticos. Forma parte del pipeline NGEC (Next Generation Event Coder), una herramienta para generar datasets de eventos políticos personalizados. El modelo recibe un documento de noticias junto con la definición de un tipo de evento político y devuelve todas las instancias de ese evento en formato JSON, incluyendo cita ancla, actor, receptor, fecha, localización y atributos adicionales como víctimas mortales o heridos.

Con 873 millones de parámetros, es un modelo compacto que sustituye a la versión anterior `ahalt/qwen3-event-extraction-exp5.1`, con una mejora sustancial: en un conjunto de 500 documentos de Voice of America, encuentra el 71% de los eventos frente al 22% del modelo anterior, con un F1 medio de 71,7 frente a 54,7. Su relevancia actual radica en que permite a investigadores en ciencias sociales computacionales codificar eventos políticos de forma automática y personalizada, sin depender de ontologías cerradas predefinidas.

El modelo está entrenado exclusivamente en inglés, se distribuye bajo licencia Apache 2.0 y su tamaño reducido lo hace viable para inferencia en CPU mediante la versión GGUF Q8_0 disponible en el repositorio complementario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, detalles de capas y atención no disponibles) |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (documentos de entrenamiento de hasta ~1.000 palabras) |
| Tipos de cuantización | Q8_0 (GGUF disponible en repositorio separado); otros no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (Q8_0) en repositorio complementario |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del modelo base Qwen/Qwen3.5-0.8B, un transformer de 873 millones de parámetros. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El entrenamiento se orientó a una tarea concreta de extracción de atributos: dado un documento y una definición de tipo de evento, generar una lista JSON de instancias con spans verbatim.

Una innovación destacable es el diseño del formato de prompt y salida. El mensaje de sistema es fijo e incluye un esquema de registro JSON con claves para `event_type`, `mode`, `anchor_quote`, `actor`, `recipient`, `date` y `location`, más atributos opcionales (`killed`, `injured`, `reporter`). Los atributos de víctimas (`killed`, `injured`) se activan siempre para los tipos ASSAULT, PROTEST y COERCE, y se desactivan para el resto. El atributo `reporter` está desactivado por defecto y puede activarse para cualquier tipo. El modelo fue entrenado con el codebook PLOVER, y el repositorio incluye un `definitions.json` con las cadenas de definición exactas vistas en entrenamiento, una por tipo de evento y una por subevento (`mode`). Los documentos de entrenamiento eran artículos periodísticos de hasta aproximadamente 1.000 palabras, con el titular al principio seguido de un punto. La salida usa listas JSON para múltiples spans de un atributo, en lugar de cadenas separadas por punto y coma como la versión anterior.

## Capacidades

- Extracción de eventos políticos: identifica todas las instancias de un tipo de evento en un documento y las devuelve como lista JSON.
- Extracción de atributos con spans verbatim: actor, receptor, fecha y localización deben ser subcadenas exactas del documento.
- Atributos de víctimas: extrae personas o grupos muertos (`killed`) y heridos (`injured`) en eventos de tipo ASSAULT, PROTEST y COERCE.
- Atributo de fuente (`reporter`): identifica la fuente a la que el documento atribuye el informe (medio, declaración oficial, testigos, portavoz), activable para cualquier tipo de evento.
- Codificación de tipos de evento personalizados: acepta definiciones de eventos no vistos en entrenamiento, con precisión comparable en eventos detectados pero menor recall.
- Manejo de subeventos (`mode`): acepta la definición de un subevento concreto y rellena el campo `mode`; no identifica subeventos nuevos.
- Retorno de lista vacía (`[]`) cuando el tipo de evento no ocurre en el documento.
- No se mencionan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Generación de datasets de eventos políticos: el modelo permite codificar automáticamente corpus de noticias en eventos estructurados (actor, receptor, fecha, localización), sustituyendo la codificación manual en proyectos de ciencias sociales computacionales.
- Investigación en ciencias políticas: investigadores pueden definir tipos de evento personalizados y extraer instancias de un corpus histórico para análisis de conflictos, protestas o coerción estatal.
- Monitorización de medios: procesar flujos de noticias para detectar eventos de violencia, protestas o coerción con atributos de víctimas, alimentando paneles de seguimiento.
- Análisis de cobertura mediática: el atributo `reporter` permite estudiar a qué fuentes se atribuyen los informes, útil para análisis de sesgo o de cadena de atribución informativa.
- Construcción de bases de datos de eventos para modelos estadísticos: la salida JSON estructurada con spans verbatim facilita la validación y el enlace con otras fuentes.
- Despliegue en entornos con recursos limitados: con 873 millones de parámetros y una versión GGUF Q8_0, puede ejecutarse en CPU con llama.cpp, adecuado para proyectos académicos sin acceso a GPU.
- Evaluación comparativa de ontologías: al aceptar definiciones de eventos no entrenados, permite probar cómo distintas definiciones de un mismo fenómeno afectan a la extracción.

## Benchmarks y rendimiento

| Métrica | Este modelo | qwen3-event-extraction-exp5.1 |
|---|---|---|
| Recall de eventos (500 documentos VOA) | 71% | 22% |
| F1 medio en eventos detectados | 71,7 | 54,7 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 873 millones de parámetros, en fp16 requeriría aproximadamente 1,7 GB de pesos, y en Q8_0 alrededor de 0,9 GB, aunque estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (873 millones de parámetros), aunque no se confirma oficialmente.
- Opciones de despliegue: llama.cpp mediante la versión GGUF Q8_0 (confirmado); otras opciones como vLLM o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ahalt/qwen3.5-event-extraction-0.8b | 873 M | no disponible | Extracción de eventos políticos | Apache 2.0 | Hugging Face |
| ahalt/qwen3-event-extraction-exp5.1 | no disponible | no disponible | Extracción de eventos políticos | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Modelo generalista | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables especializados en extracción de eventos políticos en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza su funcionamiento en otros idiomas.
- Entrenado con documentos de hasta aproximadamente 1.000 palabras; documentos más largos pueden degradar el rendimiento o superar la ventana de contexto (no especificada).
- El recall en tipos de evento no vistos en entrenamiento es menor que en los vistos, aunque la precisión en eventos detectados es comparable.
- El modelo no identifica subeventos o modos nuevos; solo rellena el campo `mode` con el subevento solicitado.
- Riesgo de alucinación en la extracción de spans: aunque se exige que los spans sean subcadenas verbatim, no se documenta una validación automática que lo garantice.
- Puede declinar extraer para un modo concreto para compensar errores en el paso previo de detección de eventos del pipeline.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia para uso comercial más allá de la licencia Apache 2.0.
- El modelo está diseñado como componente de un pipeline (NGEC) y depende de un paso previo de detección de eventos; su uso aislado puede requerir adaptaciones del prompt.
- La versión inicial del repositorio (septiembre de 2026) era un entrenamiento anterior, disponible en la etiqueta de revisión `prepfix-2026-09-24`; ambas usan el mismo prompt y formato de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahalt/qwen3.5-event-extraction-0.8b
- Versión GGUF Q8_0: https://huggingface.co/ahalt/qwen3.5-event-extraction-0.8b-GGUF
- Modelo anterior: https://huggingface.co/ahalt/qwen3-event-extraction-exp5.1
- Repositorio NGEC: https://github.com/ahalterman/NGEC-2025
- Paper de referencia (Halterman and Keith 2026): https://aclanthology.org/2026.acl-long.92/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
