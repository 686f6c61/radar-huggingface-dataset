# Arkheon/Arkheon-Command-0.8B

## Resumen

Arkheon-Command-0.8B es un modelo de decisión de conjunto cerrado (closed-set decision model) de 752 millones de parámetros desarrollado por Arkheon Technologies. No es un modelo generativo: lee una orden corta, escrita o transcrita, en turco o inglés, y puntúa en una única pasada forward un conjunto cerrado de opciones predefinido en tiempo de ejecución (qué orden es, la unidad de cada número y cada campo de la orden). Cada opción se evalúa con la diferencia de logits entre " yes" y " no" en un slot de veredicto, sin decodificar tokens.

Se trata de un ajuste LoRA sobre la cadena Qwen/Qwen3.5-0.8B → chaoliangUNSW/Jev-Style-0.8B-Decision-v3 → Arkheon-Command-0.8B, con arquitectura no causal (attention_type = NON_CAUSAL en llama.cpp). Su relevancia radica en que demuestra un patrón de despliegue muy eficiente para tareas de interpretación de comandos en productos concretos: inferencia en ~135 ms de mediana en una GPU de portátil (RTX 4080 Laptop) con un GGUF Q6_K de 630 MB, y calibración de umbrales por pregunta para derivar lecturas dudosas a un operador humano.

Es importante señalar que el checkpoint está especializado en la tabla de órdenes de un producto concreto (el modo Command de una simulación). Las opciones provienen de esa tabla en tiempo de ejecución, por lo que no es un modelo de decisión zero-shot general; para ese caso el autor remite al modelo upstream Jev-Style-0.8B-Decision-v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no causal (non-causal), derivado de Qwen3.5-0.8B con ajuste LoRA; lectura por slot de veredicto sin generacion de tokens |
| Parametros totales | 752 M (752M-parameter, segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (GGUF); no se indican otras cuantizaciones publicadas |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Arkheon-Command-0.8B-Q6_K.gguf`, 630 MB, `--no-mtp`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta mediante LoRA sobre el checkpoint intermedio chaoliangUNSW/Jev-Style-0.8B-Decision-v3, que a su vez es un modelo de decisión de estilo "Jev". La innovación principal es el paradigma de lectura no causal: en lugar de generar texto, el modelo puntúa cada opción candidata en un slot `" ->"` comparando `logit(" yes") - logit(" no")` en una sola pasada forward. Esto elimina la decodificación autoregresiva y reduce la latencia a una mediana de 135 ms (p95 de 203 ms), con una mediana de 2 llamadas al scorer y 5 decodes por lectura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el modelo se ajustó sobre un conjunto de preguntas distinto al de su hermano Arkheon-Verdict-0.8B, y que las opciones de lectura provienen en tiempo de ejecución de la tabla de órdenes del modo Command de un producto de simulación. Se menciona también un conjunto de calibración separado de 613 casos para ajustar umbrales por pregunta a un objetivo del 1 %.

## Capacidades

- Lectura de órdenes cortas en inglés y turco hacia un conjunto cerrado de opciones (identificación de la orden, unidad de cada número y campos de la orden).
- Puntuación de opciones mediante diferencia de logits en slot de veredicto, sin generación de tokens.
- Clasificación de texto (pipeline_tag: text-classification) con salida estructurada por campo: orden, unidad, ubicación ("where"), dirección y objetivo ("target").
- Umbrales por pregunta calibrados para derivar lecturas de baja confianza a un operador humano.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo conversacional ni de chat.
- Capacidad multilingüe limitada a inglés y turco.

## Casos de uso

- Interpretación de comandos en interfaz de simulación: el modelo lee una orden dictada o transcrita (por ejemplo, "mueve la unidad tres 200 metros al norte") y la mapea a la orden, unidad, ubicación y dirección dentro de la tabla de opciones del producto, con latencia de ~135 ms por lectura.
- Transcripción a acción en productos con entrada de voz: combinado con un ASR, el modelo convierte la transcripción en una lectura estructurada que el sistema ejecuta, y las lecturas por debajo del umbral calibrado se presentan al operador como elección en lugar de ejecutarse automáticamente.
- Control por voz de aplicaciones con un vocabulario cerrado de órdenes: al no generar tokens y puntuar solo opciones de la tabla, evita respuestas libres y reduce el riesgo de comandos alucinados.
- Enrutamiento de peticiones en atención al cliente con dominios acotados: clasificar una frase del usuario en una de N órdenes predefinidas (en inglés o turco) antes de despachar al flujo correspondiente.
- Extracción de campos estructurados de formularios o mensajes breves: identificar unidad, dirección y objetivo en mensajes cortos con un esquema fijo, útil en pipelines de ingesta donde el esquema es estable.
- Filtro de seguridad o validación previa: usar la puntuación por opción para marcar lecturas ambiguas (2,5 % y 3,5 % de lecturas erróneas sin elección en los dos conjuntos ciegos) y derivarlas a revisión humana.
- Despliegue en hardware modesto: con 630 MB en Q6_K y ejecución en una RTX 4080 Laptop, es viable en portátiles y equipos de borde para tareas de decisión de baja latencia.

## Benchmarks y rendimiento

El autor publica resultados en dos conjuntos de test ciegos y bilingües, nunca usados en entrenamiento, evaluados con el archivo Q6_K en una RTX 4080 Laptop. Una lectura se considera correcta solo si todos los campos de la orden son correctos.

| Conjunto | Casos | Lectura completa correcta | Intervalo 95 % |
|---|---:|---:|---|
| Blind set 1 | 968 | 90,6 % | 88,6 – 92,3 % |
| Blind set 2 (más difícil: varios objetivos, offsets, posiciones escritas, peticiones deícticas) | 315 | 87,0 % | 82,8 – 90,3 % |

Por pregunta en el blind set 2: orden 97,1 %, unidad 98,8 %, ubicación 96,4 %, dirección 97,1 %, objetivo 97,8 %. Con umbrales por pregunta ajustados en un conjunto de calibración separado (613 casos) a un objetivo del 1 %, las lecturas ejecutadas sin ofrecer elección al operador y aun así erróneas son del 2,5 % y el 3,5 % en los dos conjuntos ciegos. Latencia por lectura: mediana 135 ms, p95 203 ms (mediana de 2 llamadas al scorer y 5 decodes).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 630 MB; con overhead de contexto y runtime de llama.cpp, el consumo cabe holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: el autor reporta ejecución en una RTX 4080 Laptop; por tamaño, cualquier GPU consumer con ≥4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4070, RTX 4080, RTX 4090).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp con `attention_type = NON_CAUSAL` y lectura de `logit(" yes") - logit(" no")` en el slot `" ->"` de cada opción; el autor remite a los `scripts/` del modelo hermano Arkheon-Verdict-0.8B para el formato de entrada y el readout. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: mediana de 135 ms y p95 de 203 ms por lectura en RTX 4080 Laptop con Q6_K; no se publica throughput en lecturas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkheon-Command-0.8B | 752 M | No disponible | 90,6 % / 87,0 % en dos conjuntos ciegos (lectura completa correcta) | Apache-2.0 | GGUF Q6_K en Hugging Face |
| Arkheon-Verdict-0.8B | No disponible (hermano del mismo tamaño, 0.8B) | No disponible | No disponible en la informacion proporcionada | Apache-2.0 (segun model card del hermano) | Hugging Face |
| chaoliangUNSW/Jev-Style-0.8B-Decision-v3 | No disponible (0.8B por nombre) | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face (upstream) |
| Qwen/Qwen3.5-0.8B | No disponible (0.8B por nombre) | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa más allá de la cadena de derivación.

## Limitaciones y advertencias

- Especialización extrema: el checkpoint está ajustado para la tabla de órdenes de un producto concreto (modo Command de una simulación); no es un modelo de decisión zero-shot general. Para uso general el autor recomienda el modelo upstream Jev-Style-0.8B-Decision-v3.
- No es un modelo de chat ni generativo: no produce texto libre; cualquier uso fuera del esquema de opciones cerradas y del readout por logits no está soportado.
- Idiomas limitados a inglés y turco; no hay datos de rendimiento en otros idiomas.
- Riesgo de error en lecturas: entre el 2,5 % y el 3,5 % de las lecturas ejecutadas sin elección al operador fueron erróneas en los conjuntos ciegos; se recomienda usar los umbrales calibrados por pregunta para derivar casos dudosos.
- El conjunto ciego 2 es más difícil (varios objetivos, offsets, posiciones escritas, peticiones deícticas) y baja la precisión al 87,0 %.
- Requiere configuración específica de runtime (`attention_type = NON_CAUSAL` y lectura en el slot `" ->"`); no funciona como un modelo estándar de llama.cpp sin ese ajuste.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni contexto máximo.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud / Qwen, TypeSafe, Jev ni Laya; revisar los NOTICE y LICENSE para obligaciones de atribución de los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/Arkheon/Arkheon-Command-0.8B
- Modelo hermano Arkheon-Verdict-0.8B: https://huggingface.co/Arkheon/Arkheon-Verdict-0.8B
- Modelo upstream Jev-Style-0.8B-Decision-v3: https://huggingface.co/chaoliangUNSW/Jev-Style-0.8B-Decision-v3
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
