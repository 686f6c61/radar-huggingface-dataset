# internlm/Sage-Decision-1.5-27B

## Resumen

Sage-Decision-1.5-27B es un modelo multimodal de decisión estructurada desarrollado por InternLM, afinado a partir de Qwen/Qwen3.8-27B y publicado bajo licencia Apache 2.0. A diferencia de un modelo generativo convencional, no produce texto libre: recibe un `state` compartido, un esquema de preguntas con nombre y, opcionalmente, imágenes, y devuelve en un único forward pass una distribución de probabilidad calibrada para cada pregunta del esquema. Forma parte de la familia Sage-Decision-1.5, que cubre escalas de 0,8B, 2B, 4B, 9B y 27B.

La relevancia del modelo reside en su enfoque de puntuación estructurada: el motor de inferencia renderiza un esqueleto JSON con marcadores `<decision>`, ejecuta una pasada con atención bidireccional en las capas full-attention y atención causal en las capas Gated DeltaNet, y lee los logits en la posición inmediatamente anterior a cada marcador para aplicar softmax sobre los símbolos candidatos permitidos. Esto elimina la necesidad de `generate()` y de muestreo de texto libre, y permite obtener respuestas tipadas y calibradas en una sola pasada.

Con 27B parámetros, una ventana de contexto por defecto de 32.768 tokens y soporte de entrada imagen-texto, el modelo está orientado a tareas de clasificación, puntuación, enrutamiento y decisión multi-campo sobre estados complejos, tanto textuales como multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 16 capas full-attention bidireccionales (no causales) + 48 capas Gated DeltaNet causales; base Qwen3.8-27B |
| Parametros totales | 27B (según denominación del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por defecto (configurable mediante `max_length`; las entradas que lo exceden se rechazan sin truncar) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el motor usa `bfloat16` por defecto) |
| Idiomas soportados | no disponible (el modelo admite símbolos de respuesta CJK además de ASCII, hasta 1.203 opciones por pregunta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; tamaño del repo 53,9 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.8-27B mediante fine-tuning. Su arquitectura combina 16 capas de full-attention con máscara bidireccional (no causal) y 48 capas de Gated DeltaNet con atención causal. La configuración se declara en `config.json` bajo la clave `sage_decision_attention`, y el motor de inferencia activa automáticamente la atención bidireccional en las capas full-attention. El autor advierte explícitamente de que servir estos pesos con un wrapper causal-only degrada la precisión.

El procedimiento de inferencia es parte integral del diseño: se preserva el orden de preguntas y opciones, se mapean las opciones a símbolos de un solo token (A–Z, a–z, 0–9 y símbolos CJK existentes, hasta 1.203 opciones), se renderiza el prompt de sistema con el `state`, el esquema de decisión y un esqueleto JSON de asistente con un marcador `<decision>` por campo, y se leen los logits en la posición inmediatamente anterior a cada marcador. Después se aplica softmax restringido a los logits de los símbolos candidatos permitidos para ese campo y se aplica la temperatura de calibración del checkpoint. No se insertan respuestas gold en el prompt y el compilador de inferencia solo utiliza `state`, `questions` e `images`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisión estructurada multi-campo en una sola pasada: el modelo devuelve una distribución de probabilidad calibrada por cada pregunta del esquema, con tipos `choice`, `score` y `noul` (booleano).
- Puntuación de candidatos restringida a un conjunto de opciones predefinido, con mapeo a símbolos de un solo token y soporte de hasta 1.203 opciones por pregunta.
- Entrada multimodal imagen-texto: acepta `images` opcionales junto con el `state` textual.
- Procesamiento por lotes de peticiones independientes mediante `predict_many`, que puntúa en orden y devuelve una respuesta por entrada.
- Salida JSON serializable compatible con el formato Jev, con respuestas tipadas.
- Soporte de contexto largo de hasta 32.768 tokens, adecuado para estados extensos y esquemas con muchas preguntas.
- No genera texto libre ni llama a `generate()`; no es un modelo conversacional de propósito general.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el texto del ticket como `state` y un esquema con preguntas como `team` (choice entre billing, delivery, etc.) y `urgency` (score Low/Medium/High), y devuelve la asignación de equipo y la prioridad calibradas en una sola pasada. Es adecuado porque evita generar texto libre y produce etiquetas tipadas directamente consumibles por el sistema de ticketing.
- Clasificación de solicitudes de reembolso: con una pregunta `noul` del tipo "¿el cliente pide un reembolso?" y un `score` de urgencia, el modelo devuelve probabilidades calibradas que pueden umbralizarse para activar flujos automáticos de devolución o escalado a revisión humana.
- Moderación y triaje de contenido multimodal: al aceptar imágenes junto con el `state`, el modelo puede puntuar simultáneamente categorías de riesgo y severidad sobre publicaciones con imagen y texto, usando un esquema de varias preguntas en un único forward pass.
- Evaluación de calidad en pipelines de datos: el modelo puede puntuar lotes de ejemplos mediante `predict_many`, asignando scores de calidad, relevancia o corrección según un esquema fijo, lo que permite filtrar datasets a gran escala sin generar texto.
- Sistemas de recomendación y ranking con criterios múltiples: con preguntas de tipo `score` para relevancia, diversidad y adecuación, el modelo produce distribuciones calibradas por criterio que pueden combinarse en una función de ranking.
- Automatización de formularios y extracción de decisiones en documentos: a partir de un `state` con el contenido del documento y un esquema de preguntas de opción múltiple, el modelo devuelve las respuestas tipadas correspondientes, útil para validación de solicitudes o cumplimiento normativo.
- Decisión en agentes con esquemas dinámicos: el motor acepta múltiples campos por petición y no inserta respuestas gold, por lo que puede integrarse como componente de decisión en agentes que necesitan elegir acciones o parámetros según un esquema definido en tiempo de ejecución.

## Benchmarks y rendimiento

Resultados publicados por el autor en Public Decision Index 0.3 (37 benchmarks públicos, 5 áreas, 110.087 peticiones) y Public Vision Decision Index 0.3 (11 benchmarks multimodales, 12.210 peticiones), con prompts idénticos y scorers oficiales:

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47,34 | 59,89 | 31,34 | 51,06 | 49,37 | 68,05 | 37,13 |
| Microsoft Decision 1.1 | 60,78 | 68,71 | 50,32 | 63,51 | 65,28 | 75,90 | 44,07 |
| Gemini Decision 1 | 60,82 | 73,34 | 51,06 | 63,50 | 65,93 | 75,87 | 41,37 |
| Jev 1.14 | 60,70 | 74,08 | 57,12 | 61,18 | 63,53 | 73,78 | 39,16 |
| Intern-Decision-0.8B | 8,45 | 38,82 | 6,87 | 9,92 | 1,56 | 16,67 | 7,48 |
| Intern-Decision-2B | 14,99 | 53,40 | 11,50 | 18,98 | 10,81 | 19,33 | 14,17 |
| Intern-Decision-4B | 25,48 | 61,83 | 22,94 | 36,29 | 11,43 | 28,15 | 27,35 |
| Sage-Decision-1.5-0.8B | 50,82 | 58,71 | 26,50 | 53,51 | 66,14 | 71,82 | 37,64 |
| Sage-Decision-1.5-2B | 59,18 | 68,62 | 35,42 | 61,96 | 69,75 | 82,26 | 50,05 |
| Sage-Decision-1.5-4B | 68,63 | 75,61 | 51,59 | 71,58 | 74,28 | 88,20 | 58,00 |
| Sage-Decision-1.5-9B | 70,60 | 76,24 | 55,79 | 73,39 | 75,26 | 88,29 | 60,04 |
| **Sage-Decision-1.5-27B** | **73,76** | **79,35** | **62,99** | **76,03** | **76,14** | **89,01** | **63,11** |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra oficial. Con 27B parámetros en `bfloat16` (2 bytes por parámetro), los pesos ocupan aproximadamente 54 GB, por lo que se requiere al menos una GPU de 80 GB para cargar el modelo completo en bfloat16 sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. El motor por defecto usa `device="cuda"` y `dtype="bfloat16"`.
- GPU de consumo: no se documenta soporte ni viabilidad en GPU de consumo (RTX 4090 de 24 GB, etc.) para el checkpoint de 27B en bfloat16. No se ofrecen pesos cuantizados en la información disponible.
- Opciones de despliegue: el autor proporciona `inference.py` con la clase `DecisionEngine` sobre Hugging Face Transformers, con `attn_implementation` configurable entre `sdpa` (por defecto), `flash_attention_2` y `eager`. Se recomienda instalar `flash-linear-attention` y `causal-conv1d` en GPU CUDA para habilitar kernels fusionados de Gated DeltaNet; en su defecto, Transformers ejecuta la implementación de referencia en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el autor advierte de no servir estos pesos con un wrapper causal-only.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Decision-1.5-27B | 27B | 32.768 | 73,76 | 79,35 | Apache 2.0 | Hugging Face (internlm) |
| Sage-Decision-1.5-9B | 9B | no disponible | 70,60 | 76,24 | no disponible | Hugging Face (familia Sage-Decision-1.5) |
| Sage-Decision-1.5-4B | 4B | no disponible | 68,63 | 75,61 | no disponible | Hugging Face (familia Sage-Decision-1.5) |
| Intern-Decision-4B | 4B | no disponible | 25,48 | 61,83 | no disponible | Hugging Face (familia Intern-Decision) |
| Microsoft Decision 1.1 | no disponible | no disponible | 60,78 | 68,71 | no disponible | no disponible |
| Gemini Decision 1 | no disponible | no disponible | 60,82 | 73,34 | no disponible | no disponible |

La comparativa se limita a los datos del índice publicado por el autor; no se dispone de información sobre parámetros, contexto o licencia de los modelos de referencia de terceros.

## Limitaciones y advertencias

- El modelo no es generativo: no debe usarse con `generate()` ni para producir texto libre; está diseñado exclusivamente para puntuación estructurada de candidatos.
- La atención bidireccional en las 16 capas full-attention es obligatoria; servir los pesos con un wrapper causal-only degrada la precisión de forma significativa, según advierte el autor.
- Las entradas que superan `max_length` (32.768 tokens por defecto) se rechazan sin truncar, lo que puede provocar fallos en producción si no se gestiona el tamaño de las peticiones.
- El orden de preguntas y opciones debe preservarse, y las opciones deben mapearse a símbolos de un solo token; un mapeo incorrecto invalida la puntuación.
- No se han publicado datos sobre sesgos conocidos, riesgo de alucinación (limitado por el diseño de puntuación restringida), idiomas soportados ni composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales específicas del checkpoint.
- El tamaño del repo (53,9 GB) y la ausencia de pesos cuantizados publicados limitan el despliegue fuera de GPU de 80 GB o configuraciones multi-GPU.
- El modelo se publicó el 15 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-Decision-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
