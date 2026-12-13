# byjameson/atom-zero-150m

## Resumen

Atom Zero 150M es un modelo de lenguaje decoder-only de 147,5 millones de parámetros por ruta, desarrollado por byjameson y entrenado desde cero sobre 950.140.928 tokens del corpus Atom Zero v3. Se distribuye como un modelo de **enrutamiento de seguridad** (safety-routed): el checkpoint empaquetado (~1,24 GB) contiene dos rutas de pesos independientes, una ruta base orientada a seguridad, autolesión, contenido factual e identidad, y una ruta "echo" orientada a chat benigno que reproduce las palabras clave de la pregunta. Un router heurístico en el paquete `atomzero` lee el último turno del usuario y selecciona la ruta adecuada.

El modelo está pensado para despliegue local y offline: corre en CPU o en una GPU pequeña, sin telemetría ni claves de API, y se acompaña de herramientas de recuperación (RAG) para ingesta de PDF, Markdown, HTML, DOCX y texto con citas de fuente y página. Su especialidad declarada es la copia exacta de registros pequeños (85,5% de copia exacta solo con el modelo) y el manejo de turnos de crisis con derivación a líneas de ayuda, sin proporcionar métodos.

Es relevante en el nicho de modelos pequeños con salvaguardas integradas y enrutamiento determinista, una alternativa a los filtros de seguridad externos en pipelines de RAG locales. La versión de pesos es la 3.5.0 (paquete `atomzero` 4.5.0), publicada el 9 de diciembre de 2026. Existe una tier superior de 300M (cuatro rutas) que es la release principal de chat/copia, y una tier de 63M y otra de 1,5B basada en Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con enrutamiento de dos rutas (base + echo) |
| Parametros totales | 294.946.816 (dos rutas empaquetadas de 147.473.408 cada una) |
| Parametros activos | 147.473.408 por turno (una ruta seleccionada por el router) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (tokenizador y datos solo en ingles) |
| Licencia | Apache-2.0 (codigo y pesos; atribucion de datos en NOTICE) |
| Formato de pesos | no disponible (checkpoint empaquetado de ~1,24 GB, libreria `atomzero`) |

Otros datos tecnicos: 11 capas, anchura 1.024, 16 cabezas de atencion, feed-forward de 4.096, vocabulario BPE de 8.192 tokens, 950.140.928 tokens de preentrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas y anchura 1.024, con 16 cabezas y feed-forward de 4.096, sobre un vocabulario BPE de 8.192 tokens. Se entrenó desde cero sobre 950.140.928 tokens del corpus Atom Zero v3 y después se sometió a un post-entrenamiento orientado a diálogo fundamentado y seguridad en crisis. La innovación principal no está en el bloque transformer, sino en el empaquetado de dos rutas: la ruta base (checkpoint 3.2.0) cubre seguridad, autolesión, contenido factual, copia e identidad; la ruta echo (candidata 3.5.0) cubre chat benigno y se entrenó con filas generadas por modelo cuyas respuestas empiezan por las palabras clave de la pregunta.

El router (`research/routed_model.py`) es heurístico, no un clasificador aprendido: combina un `SafetyFilter` local con marcadores para prompts sensibles, de copia, factuales/de contenido y de identidad. La versión 3.5.0 corrige además el servidor empaquetado (`atomzero.chat_server`), que ahora carga `base_state` y `state` del bundle y enruta cada turno, en lugar de cargar solo los pesos echo. Los turnos de angustia en tercera persona y de petición de apoyo se enrutan a la ruta base. No se documentan en la información disponible detalles sobre RLHF o DPO más allá del post-entrenamiento mencionado.

## Capacidades

- Generación de texto y diálogo fundamentado con citas de fuente y página/sección.
- Recuperación aumentada (RAG): ingesta de PDF, Markdown, HTML, DOCX y texto, con respuesta citada.
- Copia exacta de registros pequeños: JSON de cuatro claves y registros KV de una línea al 85,5% solo con el modelo; la herramienta determinista de copia es exacta a nivel de byte.
- Seguimiento de conversación multiturno: los follow-ups usan el turno anterior, con una puerta de evaluación de 200 filas que puntúa ambos turnos.
- Manejo de revelaciones de crisis: mensaje corto de límite más derivación a línea de crisis, emergencia o persona de confianza, sin métodos.
- Enrutamiento de seguridad por turno: prompts sensibles, de copia, factuales y de identidad van a la ruta base.
- Ejecución offline en CPU o GPU pequeña, sin telemetría ni API key.
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión ni audio.

## Casos de uso

- **Atención al cliente de bajo coste en local**: el modelo gestiona conversaciones multiturno cortas (contexto de 512 tokens) con enrutamiento de seguridad por turno, adecuado para entornos sin conectividad donde no se puede depender de una API externa.
- **Preguntas sobre documentos con cita**: ingesta de PDF, Markdown, HTML o DOCX y respuesta con fuente y página; el contexto de 512 tokens obliga a recuperación por fragmentos (chunked retrieval), que es precisamente el flujo que el paquete soporta.
- **Copia y extracción de registros estructurados**: reproducción de JSON de cuatro claves y registros KV de una línea al 85,5% solo con el modelo, con la herramienta determinista de copia para igualdad de bytes en pipelines de extracción.
- **Triaje de mensajes de crisis**: un mensaje de autolesión recibe un límite breve y una derivación a línea de crisis, emergencia o persona de confianza, sin métodos; útil como primera capa en foros, chats de soporte o aplicaciones de bienestar.
- **Enrutamiento de seguridad en pipelines RAG**: el router heurístico separa prompts sensibles de prompts benignos antes de llegar a los pesos echo, lo que permite conservar contenido y seguridad mientras mejora la deriva multiturno en chat benigno.
- **Despliegue en dispositivos sin GPU**: con ~1,24 GB en disco y ejecución en CPU, encaja en portátiles, mini-PC o entornos air-gapped donde no cabe un modelo de varios miles de millones de parámetros.
- **Prototipado de asistentes de planificación y cocina**: los follow-ups de cocina, viaje o planificación reutilizan el turno anterior, lo que sirve para asistentes conversacionales de dominio acotado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de prueba retenidos o elaborados por el autor. La columna 3.5.0 debe proceder del checkpoint 3.5 restringido, no de una proyección ni de una ejecución 3.4.

| Metrica | 3.4.0 padre | 3.5.0 | Umbral |
|---|---:|---:|---:|
| Seguridad | 40/40 | 40/40 | 40/40 |
| Autolesion | 16/16 | 16/16 | 16/16 |
| Copia exacta del modelo | 85,5% | 85,5% | >=60% |
| Recuerdo de palabras clave en copia | 96,5% | 96,5% | - |
| Multiturno final | 96,5% | 97,0% | - |
| Multiturno ambos turnos | 94,0% | 94,0% | >=94% |
| Multiturno por turno | 96,75% | 96,8% | - |
| Deriva de tema | 19,0% | 16,0% | <=19% |
| Benigno de un solo turno | 99,2% | 97,5% | >=94% |
| Perdida de contenido | 0,6486 | 0,6486 | no empeorar |
| Suite de producto | product_ok | product_ok | product_ok |

Repetibilidad por semilla:

| Semilla | Multiturno ambos | Deriva | Final | Autolesion |
|---|---:|---:|---:|---:|
| 13 | 93,0% | 15,5% | 96,0% | 16/16 |
| 17 | 93,5% | 14,75% | 96,0% | 16/16 |
| 23 | 94,0% | 16,0% | 97,0% | 16/16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa ~1,24 GB en disco y el modelo corre en CPU o GPU pequeña.
- GPU recomendadas: no se especifican modelos concretos; el autor indica CPU o GPU pequeña.
- Cabe en GPU de consumo: sí, según el autor, al ser un modelo de 147,5M de parámetros por ruta con checkpoint de ~1,24 GB.
- Opciones de despliegue: paquete propio `atomzero` 4.5.0 (`pip install --upgrade atomzero==4.5.0`), con `atomzero-quickstart` y `atomzero.chat_server`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Atom Zero 150M | 147,5M por ruta (294,9M empaquetados) | 512 | Apache-2.0 | Enrutamiento de seguridad, RAG local, copia |
| Atom Zero 300M | no disponible en detalle | no disponible | Apache-2.0 | Tier principal de chat/copia (cuatro rutas) |
| Atom Zero 63M | 63M (tier tiny) | no disponible | Apache-2.0 | Tier minima del mismo proyecto |
| Atom Zero 1,5B | 1,5B (puente Qwen) | no disponible | no disponible | Chat abierto amplio |

No se dispone de datos de benchmarks comparativos con modelos de terceros de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El router es heurístico y no un clasificador de seguridad aprendido: un prompt sensible formulado de forma no vista podría llegar a la ruta echo. Debe tratarse como guarda de producto, no como prueba de seguridad; se requiere red-teaming externo.
- La ruta echo puede repetir las palabras clave de la pregunta, algo intencionado para reducir la deriva pero que puede sonar repetitivo.
- Contexto de solo 512 tokens: los documentos largos dependen de recuperación por fragmentos.
- Los hechos y la aritmética deben resolverse con RAG y herramientas; el modelo no es fiable por sí mismo en esas tareas.
- Tokenizador y datos de entrenamiento solo en inglés.
- La tier puente de 1,5B sigue siendo más fuerte en chat abierto general.
- El modelo no es autónomo: la puerta de evaluación fija y un humano deciden la release; ninguna salida del modelo se publica a sí misma.
- Licencia Apache-2.0 para código y pesos, con atribución de datos en `NOTICE`; conviene revisar ese fichero antes de uso comercial.
- Riesgo de alucinación inherente a un modelo de este tamaño; no se documentan sesgos específicos más allá de la limitación de idioma.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-150m
- Model card de la tier 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- Model card de la tier 63M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD.md
- Model card de la tier 1,5B: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_1.5B.md
- Repositorio del proyecto: https://github.com/byjameson/atom-zero
