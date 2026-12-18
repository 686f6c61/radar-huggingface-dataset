# decido-ai/decido-conversation-1

## Resumen

Decido Conversation 1 es un modelo pequeño de clasificación de texto desarrollado por decido-ai, diseñado específicamente para tomar decisiones en tiempo real dentro de agentes de voz. No genera texto: recibe una conversación y una o varias preguntas en lenguaje natural, y devuelve probabilidades para cada pregunta, lo que permite construir políticas de turno (responder, emitir un "mm-hmm" o permanecer en silencio) sin necesidad de un LLM grande.

Se inicializa a partir del encoder multilingüe intfloat/multilingual-e5-small (6 capas) y añade capas de cross-attention específicas para cada pregunta, de modo que las preguntas pueden ser texto libre y no requieren reentrenamiento. Su propuesta de valor es la latencia: unos 6 ms en CPU de portátil (Apple M4 Pro) y unos 29 ms en un Xeon de servidor, con un consumo de memoria de aproximadamente 1 GB y sin GPU.

Es relevante ahora porque los agentes de voz en producción necesitan decidir cuándo hablar con latencias de milisegundos, y este modelo ofrece una alternativa determinista y local (sin llamadas de red tras la descarga) frente a usar un LLM de 26B o una API externa, con una precisión superior en la tarea de política de turno según los resultados publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 6 capas (inicializado desde multilingual-e5-small) + 2 capas compartidas de pregunta + 3 capas de cross-attention sobre la conversación |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 142 tokens de conversación reciente (aprox. 3-6 turnos); ~30 tokens por pregunta y ~14 tokens por opción |
| Tipos de cuantizacion | Pesos ONNX con cómputo fp32; solo la tabla de embeddings en int8 |
| Idiomas soportados | Multilingüe: en, de, it, es, fr, hi (la model card cita en, de, it en los tests) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecución con onnxruntime en CPU) |

## Arquitectura y entrenamiento

El modelo es un encoder de 6 capas inicializado desde intfloat/multilingual-e5-small que lee la conversación una sola vez. Cada pregunta (o cada opción de una pregunta de opción múltiple) pasa después por 2 capas compartidas de pregunta y 3 capas pequeñas de cross-attention sobre la representación de la conversación. Los pesos se distribuyen en ONNX con cómputo fp32, salvo la búsqueda de embeddings en int8, y se ejecutan con onnxruntime sobre CPU.

La model card no detalla el número de tokens de entrenamiento ni la composición completa del dataset. Sí indica que la mezcla de entrenamiento incluyó ejemplos sintéticos de política de turno (conversaciones sintéticas en en/de/it) y que los benchmarks de diálogo se evaluaron sobre datasets excluidos del entrenamiento. No se menciona RLHF ni DPO; el modelo se entrena como clasificador supervisado con preguntas de tres tipos: sí/no, opción múltiple (hasta 32 opciones) y escala.

## Capacidades

- Clasificación de texto con preguntas en lenguaje libre: sí/no, opción múltiple (hasta 32 opciones) y escalas de puntuación.
- Detección de fin de turno del interlocutor ("¿ha terminado de hablar?").
- Detección de interrupciones (barge-in) y de peticiones de espera ("hold on").
- Detección de señales de escucha ("mm-hmm") cuando se formula una pregunta específica y detallada.
- Soporte multilingüe (en, de, it, es, fr, hi).
- Ejecución local en CPU sin red tras la descarga, con salidas deterministas y bit-idénticas entre llamadas en la misma máquina.
- No soporta tool calling, agentes multi-paso, visión, audio ni prosodia: es un clasificador de texto puro.

## Casos de uso

- Política de turno en agentes de voz: el modelo decide si el agente debe responder, emitir un "mm-hmm" o callar, con dos preguntas sí/no en una sola llamada y ~5 ms de latencia mediana en CPU de portátil, lo que encaja en el bucle de tiempo real de una llamada.
- Detección de barge-in en atención al cliente: preguntar "¿está interrumpiendo el cliente?" permite al agente pausar su respuesta y escuchar, usando la ventana de 142 tokens que cubre los últimos 3-6 turnos.
- Enrutado de intención en IVR: una pregunta de opción múltiple con opciones como book/cancel/billing/other clasifica la petición del llamante sin reentrenar el modelo, cambiando solo el texto de las opciones.
- Gestión de pausas y "hold": detectar cuándo el usuario pide esperar ("hang on, let me find it") evita que el agente responda prematuramente, un caso frecuente en trámites con número de cuenta o DNI.
- Clasificación de conversaciones almacenadas: al ser un clasificador multilingüe con probabilidades calibradas en preguntas de turno, puede etiquetar transcripciones por tema o resultado en lotes sobre CPU de servidor (~29 ms por llamada en Xeon).
- Control de calidad de agentes de voz: evaluar si la política de turno de un agente existente acierta en un conjunto etiquetado, usando las probabilidades como ranking y fijando un umbral propio.
- Filtro previo antes de un LLM grande: usar el modelo para descartar turnos en los que el agente no debe hablar y reservar el LLM de 26B solo para los turnos en los que sí hay que generar respuesta.

## Benchmarks y rendimiento

Política de turno de agente de voz (test multilingüe de 100 ítems en en/de/it, 70 ítems de test tras 30 de desarrollo):

| Sistema | Acciones correctas (70 ítems) | Todos los 100 ítems | Latencia mediana (2 preguntas) |
|---|---|---|---|
| Decido Conversation 1 | 51 (73%) | 74 | 5 ms (CPU de portátil) |
| Jev 1.14 (reejecutado 2026-12-09) | 36 (51%) | 53 | 94 ms (API) |
| Decido-1 (26B) | 36 (51%) | 48 | ~4 s (CPU de portátil) |
| Siempre en silencio | 29 (41%) | 38 | – |

Tests más amplios (AUC media; Decido-1 26B como referencia):

| Tarea | Este modelo | Decido-1 (26B) |
|---|---|---|
| Benchmarks de turn-taking de voz (fin de turno, barge-in, hold, backchannel) | 0.743 | 0.742 |
| Preguntas de diálogo de datasets fuera de entrenamiento | 0.853 | 0.967 |

Tiempos de ejecución (3 preguntas sí/no + 1 de opción múltiple con 4 opciones, 4 hilos):

| Máquina | Mediana | p95 | Primera vez que se pregunta (mediana / p95) |
|---|---|---|---|
| Apple M4 Pro | 6 ms | 7 ms | 7 / 10 ms |
| Intel Xeon Platinum 8339HC | 29 ms | 34 ms | 40 / 44 ms |

Cada pregunta sí/no adicional añade ~1-2 ms en el Xeon y menos en el M4. Memoria aproximada: 1 GB.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU con onnxruntime.
- Memoria RAM: aproximadamente 1 GB.
- GPU recomendadas: no aplica; el autor destaca ejecución en CPU (Apple M4 Pro, Intel Xeon Platinum 8339HC).
- Cabe en cualquier portátil consumer: ~6 ms de mediana en Apple M4 Pro.
- Opciones de despliegue: onnxruntime en CPU, a través del paquete `decido-ai` (versión 1.6.2 o superior para el formato de objeto con historial). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6 ms de mediana (p95 7 ms) en M4 Pro; 29 ms de mediana (p95 34 ms) en Xeon; la primera vez que se formula una pregunta añade ~7 ms en M4 y ~40 ms en Xeon. Las salidas son bit-idénticas entre llamadas en la misma máquina.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en política de turno | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decido Conversation 1 | Clasificador ONNX sobre encoder de 6 capas | no disponible | 142 tokens de conversación | 51/70 (73%), 5 ms en CPU | Apache 2.0 | Hugging Face, paquete `decido-ai` |
| Decido-1 (26B) | LLM generativo | 26B | no disponible | 36/70 (51%), ~4 s en CPU | no disponible | mencionado por el autor |
| Jev 1.14 | Servicio API | no disponible | no disponible | 36/70 (51%), 94 ms vía API | no disponible | API externa |
| intfloat/multilingual-e5-small | Encoder de embeddings | ~118M (referencia habitual del modelo base) | 512 tokens | no es un clasificador de turno | MIT (según el modelo base) | Hugging Face |

La comparación con Decido-1 y Jev proviene de la propia model card del autor y debe tratarse como resultado in-domain, ya que la mezcla de entrenamiento incluyó ejemplos sintéticos de este tipo de política. En preguntas de diálogo fuera de entrenamiento, Decido-1 (26B) obtiene mejor AUC (0.967 frente a 0.853).

## Limitaciones y advertencias

- Solo texto: no usa audio ni prosodia, por lo que no detecta entonación ni pausas acústicas.
- Ventana corta: lee los últimos 142 tokens de conversación (3-6 turnos) y descarta el resto; las preguntas se truncan a ~30 tokens y las opciones a ~14, así que la parte importante debe ir al principio.
- La pregunta genérica "¿debería el agente decir mm-hmm?" está cerca del azar en datos públicos; hace falta una pregunta detallada (AUC 0.92-0.99 con la pregunta específica del test).
- Es más débil en preguntas abiertas alejadas de llamadas ("¿es esto un saludo?") y en peticiones educadas de transferencia a un humano.
- Calibración: razonable en preguntas de turn-taking, menos fiable en preguntas desconocidas; conviene ordenar por probabilidad o fijar un umbral propio con unos pocos ejemplos etiquetados.
- El resultado principal (73% en 70 ítems) es in-domain y con solo 70 ítems de test; el margen frente a "siempre en silencio" (41%) es claro, pero la muestra es pequeña.
- Licencia Apache 2.0 para los pesos; el modelo base es intfloat/multilingual-e5-small (revisar su licencia para obligaciones adicionales).
- Requiere `decido-ai` 1.6.2 o superior para leer objetos con historial; versiones anteriores los tratan como JSON crudo y el rendimiento empeora.
- La model card está truncada en la sección de licencia, por lo que no se pudo verificar el texto completo de atribución al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/decido-ai/decido-conversation-1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
