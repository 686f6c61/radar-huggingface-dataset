# MochiC/CanWrite-Preview-31B-GGUF

## Resumen

CanWrite-Preview-31B (denominado comercialmente "会写？") es un modelo de lenguaje de 30.697.345.596 parámetros (aproximadamente 31B) desarrollado por el usuario MochiC y especializado en escritura creativa de novelas web en chino. Se construye mediante ajuste fino supervisado y alineación por preferencias sobre el modelo base `google/gemma-4-31B`, partiendo directamente del checkpoint base para evitar los sesgos conversacionales y las fórmulas de asistente que introducen las fases de RLHF en los modelos de chat genéricos.

El modelo aborda un problema concreto: los LLM actuales producen texto chino correcto y comprensible, pero no alcanzan la calidad literaria que exige la escritura de webnovel, un género con convenciones estilísticas muy marcadas. CanWrite-Preview está diseñado para trabajar a partir de esquemas detallados (细纲), borradores toscos o texto previo, y no tanto para inventar una historia desde cero. Esta orientación lo hace útil en flujos de trabajo donde el autor humano controla la estructura narrativa y el modelo se encarga de la prosa.

Esta ficha documenta la versión cuantizada en GGUF publicada en `MochiC/CanWrite-Preview-31B-GGUF`, con 6.898 descargas y licencia Apache 2.0. El modelo declara soporte únicamente para chino e inglés, con una orientación práctica hacia el primero. El autor lo describe explícitamente como una versión preliminar ("Preview") y anuncia una futura iteración con datos y pipeline de evaluación renovados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-31B`); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada; los ejemplos de despliegue usan `--max-model-len 8192` y `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (17,40 GB), Q6_K (23,47 GB), Q8_0 (30,39 GB); el modelo base en BF16 también está disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors en el repositorio base `MochiC/CanWrite-Preview-31B` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B` y se ajusta desde el checkpoint base puro, sin pasar por una fase previa de alineación conversacional. El entrenamiento se organiza en dos etapas. La primera es un SFT con LoRA en BF16 (`r=32`, `alpha=64`) sobre la capa lingüística, manteniendo congelados el módulo visual y el vocabulario regular, y entrenando únicamente los embeddings de seis tokens de control de diálogo propios de Gemma 4. La cobertura de esta fase incluye continuación multi-turno, redacción de cuerpo de texto a partir de esquemas detallados, expansión de borradores coloquiales, desarrollo de esquemas gruesos y verificación de coherencia de estado entre pasajes.

La segunda etapa combina DPO y RPO con ejemplos negativos específicos: incoherencias de estado físico a corto plazo, fórmulas vacías típicas de IA y adiciones argumentales no solicitadas, además de pares de comparación sobre segmentación en párrafos. Esta alineación cubre tanto el modo con razonamiento activado como desactivado. La supervisión de prosa proviene exclusivamente de novelas chinas escritas por autores humanos: no se destiló texto de ningún modelo grande. Se mezclaron además datos de lógica y comprensión lectora en chino para preservar las capacidades de razonamiento básicas, y el conjunto no incluye datos de código.

El modelo hereda de Gemma 4 el modo de razonamiento conmutable mediante `enable_thinking`. Con el modo activo, el modelo genera primero un bloque `<|channel>thought` donde sintetiza el estado previo, los nodos del esquema y el orden de progresión antes de redactar el cuerpo. Con el modo desactivado, pasa directamente a la prosa, lo que según el autor provoca que en tareas de expansión el modelo tienda a tratar el borrador como texto previo y continúe escribiendo en lugar de expandirlo.

## Capacidades

- Generación de prosa narrativa en chino a partir de esquemas detallados, esquemas gruesos, borradores toscos o texto previo.
- Expansión de borradores coloquiales a prosa literaria con continuidad de escena y personajes.
- Continuación multi-turno de texto manteniendo coherencia de estado físico y lógico entre pasajes.
- Modo de razonamiento conmutable (`enable_thinking=True/False`) con bloque de pensamiento previo a la redacción.
- Verificación explícita de coherencia de estado previo antes de escribir (incluida en la fase de SFT).
- Comprensión lectora y razonamiento lógico básico en chino, preservados mediante datos mixtos de entrenamiento.
- Soporte de plantilla de chat oficial de Gemma 4 (`eos_token_id: [1, 106]`), compatible con `transformers`, vLLM, llama.cpp, Ollama y LM Studio.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión operativa ni audio en la información disponible, pese a que el modelo base Gemma 4 incorpora un módulo visual que aquí se mantiene congelado.

## Casos de uso

- Redacción de capítulos de webnovel a partir de un esquema detallado: el autor proporciona los nodos argumentales y los anclajes de trama, y el modelo genera entre 1.500 y 2.000 caracteres de prosa coherente con `max_new_tokens=4096`, que es el rango que el autor indica como objetivo de una sola generación.
- Expansión de borradores toscos: a partir de un texto coloquial con la estructura de la escena, el modelo produce una versión literaria pulida. Requiere obligatoriamente `enable_thinking=True` para evitar que trate el borrador como texto previo y continúe en lugar de expandir.
- Continuación de escenas con restricciones físicas explícitas: el modo de razonamiento permite al modelo verificar el estado de los personajes (por ejemplo, un combatiente con un brazo amputado o una herida incapacitante) antes de escribir la acción, lo que reduce las incoherencias físicas en escenas de combate.
- Escritura por capítulos con continuidad multi-turno: el modelo fue entrenado para continuación multi-turno y verificación de estado entre pasajes, lo que permite mantener una sesión larga de redacción capítulo a capítulo con el mismo contexto.
- Asistencia a autores de novela web en plataformas de publicación seriada: dado que el modelo no destila prosa de otros LLM y se entrenó solo con texto humano, encaja en flujos donde el autor quiere una voz narrativa sin las fórmulas de asistente.
- Despliegue local en estación de trabajo: la cuantización Q4_K_M (17,40 GB) permite ejecución en una GPU de 24 GB o en un Mac con 32 GB de memoria unificada, lo que habilita un flujo de escritura asistida sin conexión y sin enviar manuscritos a servicios externos.
- Generación de variantes de una misma escena para selección editorial: con `temperature` entre 0,6 y 0,85 el autor puede ajustar la fidelidad al esquema o la libertad de redacción y producir varias versiones de un pasaje para elegir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K ni evaluaciones específicas de escritura creativa) ni comparaciones numéricas con otros modelos. El autor menciona únicamente ejemplos cualitativos de generación directa sin edición humana.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB con Q4_K_M según el autor (el archivo ocupa 17,40 GB); 23,47 GB con Q6_K; 30,39 GB con Q8_0; el modelo en BF16 requiere del orden de 62 GB solo para pesos.
- GPU recomendadas: una GPU de 24 GB de VRAM para Q4_K_M; 32 GB o más para Q6_K; 48 GB o más para Q8_0. El autor no especifica modelos concretos de GPU.
- Compatibilidad con GPU de consumo: sí, Q4_K_M cabe en tarjetas de 24 GB (categoría RTX 3090/4090) y en Mac con 32 GB de memoria unificada. Q6_K requiere 48 GB o más de memoria unificada en Mac.
- Opciones de despliegue: `transformers` (con `device_map="auto"` y `dtype=torch.bfloat16`), vLLM (`--dtype bfloat16 --max-model-len 8192 --reasoning-parser gemma4`), llama.cpp (`llama-server` con `--jinja -ngl 99 -c 8192`), Ollama y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados por el autor: `temperature=0.75`, `top_p=0.92`, `top_k=50`, `repetition_penalty=1.05`, `max_new_tokens=4096`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (escritura creativa en chino sobre base Gemma). La comparación cuantitativa con alternativas requeriría benchmarks que la model card no publica.

## Limitaciones y advertencias

- Versión preliminar: el autor la describe explícitamente como un "Preview" de exploración y anuncia una futura `CanWrite-Preview-2` con datos y pipeline de evaluación renovados. No debe tratarse como un modelo estable para producción crítica.
- Orientación a la expansión, no a la invención: el modelo está diseñado para desarrollar un esquema o un borrador, no para crear una historia desde cero. El propio autor señala que una buena novela requiere una buena planificación previa.
- Modo sin razonamiento problemático en expansión: con `enable_thinking=False`, el modelo tiende a interpretar el borrador como texto previo y continuar la escritura en lugar de expandirlo. Las tareas de expansión exigen el modo de razonamiento activo.
- Riesgo de incoherencias de estado físico: el autor reconoce que pueden aparecer "穿帮" (fallos de continuidad) de sentido común o de física, y solicita a la comunidad que los reporte con el nivel de cuantización y el bloque de pensamiento original.
- Fórmulas vacías residuales: pese al entrenamiento DPO/RPO contra ellas, el autor admite la posibilidad de que se cuelen "套话" (fórmulas típicas de IA) no detectadas.
- Cobertura lingüística limitada: solo chino e inglés declarados; no hay evidencia de calidad en castellano ni en otros idiomas.
- Sin datos de código en el entrenamiento: no es adecuado para tareas de programación.
- Sin datos publicados de sesgos: la model card no documenta evaluaciones de sesgo, toxicidad ni alineación de seguridad.
- Riesgo de alucinación: no cuantificado en la información disponible; en generación creativa el riesgo se traslada a incoherencias narrativas y de continuidad más que a afirmaciones factuales.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la compatibilidad con los términos del modelo base `google/gemma-4-31B`, que la información proporcionada no detalla.
- Longitud de contexto: no declarada en la model card; los ejemplos de despliegue configuran 8.192 tokens, por lo que no debe asumirse una ventana mayor sin verificación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MochiC/CanWrite-Preview-31B-GGUF
- Modelo base (safetensors): https://huggingface.co/MochiC/CanWrite-Preview-31B
- GGUF con imatrix completo (bartowski): https://huggingface.co/bartowski/MochiC_CanWrite-Preview-31B-GGUF
- Foro de discusión y reporte de casos: https://huggingface.co/MochiC/CanWrite-Preview-31B/discussions
- Modelo base de Google: `google/gemma-4-31B` (no se proporciona URL directa en la información disponible)
