# FrontiersMind/Lumma-fev-0.1b

## Resumen

Lumma-Fev-0.1B es un modelo de decisión (decision model) desarrollado por FrontiersMind. No es un modelo generativo: recibe un documento de estado (state) y un conjunto de preguntas tipadas, y devuelve en un único forward pass una distribución de probabilidad para cada pregunta. Al no generar texto, no hay salida que parsear ni margen para la alucinación en el sentido habitual de un LLM. Está afinado a partir de Nandi-Mini-150M, un modelo base preentrenado desde cero por el mismo equipo.

El modelo resuelve el problema de la clasificación estructurada y el enrutamiento de decisiones: en lugar de pedir a un LLM que responda en formato JSON y validar la salida, Lumma-Fev expone directamente una cabeza de puntero (pointer head) sobre las opciones definidas por el usuario. Admite tres tipos de pregunta: `noul` (sí/no), `choice` (entre 1 y 255 opciones) y `score` (entre 1 y 255 niveles ordenados).

Con 154 millones de parámetros, contexto de hasta 1024 tokens de estado y 2048 tokens por fila de pregunta, está pensado para ejecutarse en hardware de consumo. La model card muestra una demo del modelo de 150M jugando a Super Mario en tiempo real en un MacBook Air M2, lo que ilustra su vocación de inferencia local de baja latencia (35,6 ms de P50 según los datos del autor).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal, prefill-only; cada pregunta lee solo el estado y sus propios tokens; readout por pointer head |
| Parámetros totales | 154.102.848 (154M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1024 tokens de estado; una fila de pregunta (estado + pregunta) hasta 2048 tokens |
| Tipos de cuantización | no disponible (pesos almacenados en bf16, cabeza de puntero en fp32) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal en modo prefill-only: no hay decodificación autoregresiva. Cada pregunta se procesa de forma independiente, leyendo el estado y sus propias instrucciones y opciones, sin ver las demás preguntas. La salida se produce mediante una pointer head de 512 dimensiones que asigna probabilidad a cada opción definida en la pregunta, lo que permite manejar entre 1 y 255 opciones o niveles sin generar tokens.

El modelo parte de Nandi-Mini-150M (revisión `31c8aceaa16e`), preentrenado desde cero por FrontiersMind, y se somete a un fine-tune completo. Los pesos del backbone se almacenan en bf16 y la cabeza de puntero en fp32. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que la familia incluye variantes de 0.6B, 4B y 9B, pero no aporta detalles adicionales sobre el proceso de entrenamiento de esta versión de 0.1B.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de tipo `noul` (probabilidad de sí), `choice` (opción más probable con confianza y distribución completa) y `score` (nivel esperado con leyenda y probabilidades por nivel).
- Enrutamiento de tickets y documentos: asignación a departamentos o categorías definidas por el usuario mediante criterios descriptivos.
- Entrada de estado flexible: acepta texto, objetos JSON o arrays como documento de estado.
- Sin generación de texto: la salida es siempre una distribución de probabilidad sobre opciones predefinidas, lo que elimina el parseo de respuestas.
- Independencia entre preguntas: cada pregunta se evalúa por separado, lo que permite formular múltiples decisiones sobre el mismo estado.
- Inferencia local: compatible con CPU, CUDA y MPS (Apple Silicon).
- Servidor de API compatible con el contrato TypeSafe `POST /v1/systemone`, con soporte opcional de API key y CORS.
- Integración con el SDK de TypeSafe (`typesafe-sdk`) y el paquete `lumma-fev`.
- Capacidad demostrada de control en tiempo real: la model card muestra al modelo de 150M tomando decisiones de acción en Super Mario en un MacBook Air M2.
- No dispone de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta `choice` con los departamentos disponibles (returns, shipping, billing) y sus descripciones; devuelve la opción más probable con su confianza, lo que permite derivar automáticamente sin parsear JSON.
- Moderación y triaje de contenido: con preguntas `noul` encadenadas (por ejemplo, "¿es spam?", "¿contiene datos personales?"), se obtiene una probabilidad por criterio en un solo forward pass, adecuado para prefiltrar antes de una revisión humana.
- Análisis de sentimiento y emoción: preguntas de tipo `score` sobre niveles ordenados permiten obtener un valor esperado y su distribución, útil para paneles de voz del cliente.
- Clasificación de intenciones en asistentes conversacionales: con contexto de hasta 1024 tokens de estado, puede clasificar la intención de un turno o de una conversación corta antes de derivar a un LLM generativo, reduciendo coste y latencia.
- Extracción de metadatos de documentos: dado un JSON o texto como estado, se formulan preguntas `choice` para campos cerrados (tipo de documento, prioridad, idioma declarado), con distribución de probabilidad auditable.
- Control de agentes en entornos simulados: la demo de Super Mario muestra el patrón de observar el estado y elegir la siguiente acción entre un conjunto finito, aplicable a juegos, robótica sencilla o automatización de flujos con estados discretos.
- Filtrado previo en pipelines RAG: decidir si un fragmento recuperado responde a la consulta (`noul`) antes de pasarlo a un modelo generativo, con latencia de decenas de milisegundos.
- Procesamiento en el borde: al caber en hardware de consumo y soportar MPS, puede desplegarse en portátiles Apple Silicon para clasificación local sin conexión.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Benchmark / métrica | TypeSafe Jev 1.13.0 | Laya | Gliner2.5-Decide | Lumma-Fev-0.15B | Lumma-Fev-0.6B | Lumma-Fev-4B | Lumma-Fev-9B |
|---|---|---|---|---|---|---|---|
| Typed-decisions | 0,72 | 0,76 | 0,46 | 0,49 | 0,64 | 0,78 | 0,81 |
| AG News | 0,91 | 0,95 | 0,48 | 0,89 | 0,84 | 0,93 | 0,95 |
| DAIR Emotion | 0,48 | 0,595 | 0,55 | 0,68 | 0,89 | 0,94 | 0,94 |
| Banking77 | 0,87 | 0,425 | 0,68 | 0,47 | 0,90 | 0,93 | 0,94 |
| Media | 0,75 | 0,68 | 0,54 | 0,63 | 0,82 | 0,90 | 0,91 |
| Latencia P50 | 256 ms | 32,8 ms | 99,85 ms | 35,576 ms | 45,82 ms | 175,93 ms | 269,39 ms |
| Pesos | Cerrados | Abiertos | Abiertos | Abiertos | Abiertos | Abiertos | Abiertos |
| Coste | 0,042 $ / 1M tokens | 0 $ autoalojado | 0 $ autoalojado | 0 $ autoalojado | 0 $ autoalojado | 0 $ autoalojado | 0 $ autoalojado |

Nota: la model card etiqueta la fila de media como "Media" en la tabla original; se reproduce el valor tal cual. Los resultados corresponden a la familia Lumma-Fev; la columna 0.15B es la más cercana a esta versión de 0.1B, aunque el autor no publica una columna específica para 0.1B.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 para los 154M de parámetros (el repo ocupa 0,3 GB); en fp32, alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU y en Apple Silicon vía MPS. La demo del autor se ejecuta en un MacBook Air M2.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en portátiles con GPU integrada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, paquete `lumma-fev` (selección automática de cuda, mps o cpu) y servidor `lumma-fev-serve` que expone el contrato TypeSafe `POST /v1/systemone`.
- Latencia: P50 de 35,576 ms según la model card (para la variante 0.15B; no se publica latencia específica de 0.1B). Throughput no disponible.
- No se documentan requisitos de vLLM, llama.cpp, Ollama ni TGI; la librería indicada es `transformers` con código personalizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Typed-decisions | AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lumma-Fev-0.1B | 154M | 1024 tokens de estado / 2048 por pregunta | no disponible para 0.1B (0,49 en 0.15B) | no disponible para 0.1B (0,89 en 0.15B) | Apache 2.0 | Abierto en Hugging Face |
| Lumma-Fev-0.15B | ~150M | no disponible | 0,49 | 0,89 | Abierto | Abierto |
| Gliner2.5-Decide | no disponible | no disponible | 0,46 | 0,48 | Abierto | Abierto |
| TypeSafe Jev 1.13.0 | no disponible | no disponible | 0,72 | 0,91 | Cerrado | Comercial (0,042 $/1M tokens) |
| Laya | no disponible | no disponible | 0,76 | 0,95 | Abierto | Abierto |

La comparativa se limita a los datos publicados por el autor; no se dispone de parámetros ni contexto de los modelos competidores.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano no está documentado.
- Contexto corto: el estado se limita a 1024 tokens y cada fila de pregunta a 2048 tokens, insuficiente para documentos largos sin troceado.
- Las preguntas son independientes entre sí: no hay razonamiento conjunto ni dependencias entre decisiones, lo que impide modelar decisiones condicionadas unas de otras en una sola pasada.
- Riesgo de calibración deficiente: al devolver probabilidades, la confianza puede no estar bien calibrada en dominios alejados de los datos de entrenamiento; conviene validar con datos propios.
- Rendimiento modesto en esta variante: en la tabla del autor, la variante de 0.15B obtiene 0,47 en Banking77 y 0,49 en typed-decisions, por debajo de alternativas como TypeSafe Jev o Laya; la versión de 0.1B no tiene métricas publicadas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene fijar una revisión concreta (`revision="<commit>"`) y auditar el código antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte.
- No apto para generación de texto, resumen, traducción ni tareas abiertas; su uso está acotado a decisión sobre opciones predefinidas.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrontiersMind/Lumma-fev-0.1b
- Modelo base Nandi-Mini-150M: https://huggingface.co/FrontiersMind/Nandi-Mini-150M
- Blog del autor: https://www.frontiersmind.ai/blog/lumma-fev/index.html
- Vídeo demo (Super Mario en MacBook Air M2): https://huggingface.co/FrontiersMind/Lumma-fev-0.1b/resolve/main/lumma-01b-playing-mario.mov
- Paquete `lumma-fev`: no disponible (referenciado como `pip install lumma-fev`, sin URL en la información proporcionada)
- SDK TypeSafe: no disponible (referenciado como `pip install typesafe-sdk`, sin URL en la información proporcionada)
