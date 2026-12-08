# ipartzix/qwen3-0.6b-banking-intent

## Resumen

Qwen3-0.6B Banking Intent es un ajuste fino del modelo base Qwen/Qwen3-0.6B realizado por el autor ipartzix para una tarea concreta: la clasificación de intenciones en mensajes de clientes bancarios. El modelo parte de los pesos de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 con aproximadamente 596 millones de parámetros, y ha sido especializado mediante LoRA sobre el dataset PolyAI/banking77, fusionando después los adaptadores en los pesos base. El resultado es un modelo de generación de texto que responde con una única etiqueta de intención, en lugar de texto libre.

La relevancia de esta ficha es doble. Por un lado, ejemplifica el patrón de especialización de modelos pequeños para tareas de clasificación estructurada con ventanas de contexto amplias y coste de inferencia bajo. Por otro, el autor publica métricas concretas sobre un conjunto fijo de 400 mensajes de test, con intervalos de confianza, y una comparación directa contra un modelo propietario (Gemini 3.5 Flash-Lite) en la misma tarea. El modelo predice 78 etiquetas: las 77 intenciones de Banking77 más una etiqueta adicional `out_of_scope` entrenada con 369 mensajes escritos a mano.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con un tamaño de repositorio de 1,2 GB. No se han publicado datos sobre idiomas soportados más allá del inglés implícito del dataset Banking77, ni resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizaciones habituales como GGUF/AWQ, pero no se documentan en esta ficha) |
| Idiomas soportados | no disponible (el dataset de entrenamiento Banking77 es en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de intenciones (78 etiquetas: 77 de Banking77 + `out_of_scope`) |
| Dataset de entrenamiento | PolyAI/banking77 (CC BY 4.0) + 369 mensajes out-of-scope escritos a mano |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamano del repositorio | 1,2 GB |
| Pipeline declarado | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El entrenamiento se realizó con LoRA sobre el dataset Banking77, que contiene mensajes de clientes bancarios etiquetados con 77 intenciones, y los adaptadores se fusionaron posteriormente en los pesos base, de modo que el artefacto publicado es un modelo denso estándar cargable con `transformers`. El autor añadió 369 mensajes out-of-scope escritos a mano (367 únicos) para enseñar al modelo a rechazar mensajes que no encajan en ninguna de las 77 intenciones, dando lugar a una etiqueta número 78: `out_of_scope`.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de Banking77 y los mensajes añadidos, ni si hubo fases de RLHF o DPO. Tampoco se detallan hiperparámetros de LoRA (rango, alpha, capas objetivo) ni la estrategia de decodificación. La innovación técnica destacable es el formato de prompt estricto que fuerza al modelo a responder con una única etiqueta y detenerse, lo que convierte un modelo generativo en un clasificador de salida controlada sin necesidad de cabezas de clasificación adicionales.

## Capacidades

- Clasificación de intenciones bancarias en 78 etiquetas (77 de Banking77 más `out_of_scope`).
- Generación de una única etiqueta de salida seguida de parada, según el formato de prompt documentado.
- Detección de mensajes fuera de alcance mediante la etiqueta `out_of_scope`, con recall reportado del 96,1 % y 98,2 % en dos conjuntos off-topic y del 84,4 % en mensajes que suenan bancarios pero no están soportados.
- Capacidad de generación de texto heredada del modelo base Qwen3-0.6B, aunque no es el uso previsto ni está evaluada en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está especializado en una tarea de un solo paso.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó sobre un dataset en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Enrutamiento de tickets en atención al cliente bancaria: el modelo recibe el texto del cliente y devuelve una de las 77 intenciones, que se usa para dirigir el ticket al equipo o al flujo automatizado correspondiente. Su tamaño de 0,6 B permite desplegarlo en CPU o GPU de gama baja con latencia baja por petición.
- Filtrado previo de mensajes fuera de alcance: antes de invocar un agente conversacional más caro, el modelo clasifica el mensaje como `out_of_scope` si no encaja en ninguna intención soportada, evitando respuestas erróneas o derivaciones innecesarias.
- Análisis de volumen de contactos: procesar en lote los mensajes históricos de un centro de contacto para agregar la distribución de intenciones por periodo, canal o segmento de cliente, usando la etiqueta predicha como variable de análisis.
- Etiquetado asistido para humanos: generar una etiqueta propuesta que un revisor humano valida o corrige, reduciendo el coste de anotación en la construcción de datasets propios de intenciones bancarias.
- Clasificación en el borde (edge) o en entornos con recursos limitados: al ser un modelo de 0,6 B con pesos de 1,2 GB, puede ejecutarse en dispositivos con poca memoria o en contenedores pequeños, útil cuando no se quiere depender de una API externa por motivos de privacidad de datos financieros.
- Detección de consultas mal formuladas o ambiguas: la combinación de intención predicha y etiqueta `out_of_scope` permite identificar mensajes que requieren aclaración antes de procesarse, como parte de un pipeline de calidad de entrada.
- Prototipado rápido de clasificadores de dominio: sirve como línea base para evaluar si un enfoque de ajuste fino de un modelo pequeño supera a un LLM propietario con prompt, como hace el autor comparando contra Gemini 3.5 Flash-Lite.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 400 mensajes fijos del test de Banking77 (una sola semilla de entrenamiento):

| Metrica | Resultado |
|---|---|
| Precision in-scope | 92,5 % (370/400), IC 95 % 89,5–94,7 |
| Version anterior sin `out_of_scope` | 91,25 % (sin regresion segun el autor) |
| Falsos `out_of_scope` en mensajes in-scope | 1/400 |
| Gemini 3.5 Flash-Lite con las 77 etiquetas en el prompt (mismos mensajes) | 77,75 % |

Recall de la etiqueta `out_of_scope`:

| Conjunto | n | Recall |
|---|---|---|
| Mensajes off-topic | 51 | 96,1 % |
| Mensajes off-topic, segundo conjunto | 55 | 98,2 % |
| Mensajes que suenan bancarios pero no soportados (escritos a mano, congelados antes de puntuar) | 32 | 84,4 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte de que los conjuntos son pequeños y escritos por él mismo, por lo que las cifras deben tratarse como indicativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16, aproximadamente 1,2 GB solo para pesos; en la práctica, entre 2 y 3 GB de VRAM incluyendo caché de activaciones y contexto, dependiendo de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para esta tarea. También es viable en CPU para cargas moderadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna con 4 GB o más de VRAM, e incluso en iGPU con memoria compartida para lotes pequeños.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag del repositorio), y opciones habituales para modelos Qwen3 como vLLM, llama.cpp u Ollama, aunque estas últimas no se documentan explícitamente en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de decenas de milisegundos por petición en GPU y throughput alto en lote, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Precision reportada | Licencia |
|---|---|---|---|---|---|
| Qwen3-0.6B Banking Intent (este) | 0,6 B | no disponible | Clasificacion de 78 intenciones bancarias | 92,5 % in-scope; 84,4–98,2 % recall out-of-scope | Apache 2.0 |
| Qwen3-0.6B (base) | 0,6 B | no disponible | Generacion de texto general | no evaluado en esta tarea | Apache 2.0 |
| Gemini 3.5 Flash-Lite (con prompt de 77 etiquetas) | no disponible (propietario) | no disponible | Clasificacion de 77 intenciones bancarias | 77,75 % en los mismos 400 mensajes | propietaria |

No se dispone de información sobre otros ajustes finos públicos de Banking77 comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea y formato de prompt; fuera de ese formato o de mensajes bancarios, su comportamiento no está garantizado ni evaluado.
- El autor documenta fallos confiados: por ejemplo, una pregunta sobre impuestos en intereses de depósito a plazo se etiquetó como una intención de comisión de recarga. En producción conviene añadir umbrales de confianza o revisión humana.
- Las métricas provienen de conjuntos pequeños y escritos por el propio autor, con una sola semilla de entrenamiento; deben tratarse como indicativas y no como garantía de generalización.
- Dos etiquetas de Banking77 tienen peculiaridades de formato: `Refund_not_showing_up` (R mayúscula) y `reverted_card_payment?` (signo de interrogación final). Hay que mapear las salidas contra `labels.json` antes de comparar.
- El entrenamiento se realizó sobre un dataset en inglés; no hay información sobre el rendimiento en otros idiomas, por lo que no debe asumirse capacidad multilingüe.
- No se documentan sesgos específicos del modelo, pero al derivar de un LLM general y de un dataset bancario concreto puede heredar sesgos de ambos.
- Riesgo de alucinación: aunque el formato de salida de una sola etiqueta reduce la generación libre, el modelo puede producir etiquetas inventadas o mal formadas; conviene validar la salida contra la lista de etiquetas.
- Licencia Apache 2.0 permite uso comercial, pero el dataset Banking77 es CC BY 4.0 y el modelo base Qwen3-0.6B es Apache 2.0; conviene revisar las condiciones de atribución del dataset si se redistribuye.
- No hay información sobre el contexto máximo efectivo tras el ajuste fino; no se debe asumir que se mantiene intacto el del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipartzix/qwen3-0.6b-banking-intent
- Codigo y resultados: https://github.com/ipartzix/banking-intent-intelligence
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
