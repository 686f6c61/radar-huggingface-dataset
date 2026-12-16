# blackboxai-org/BLACKBOX-Tool-4B

## Resumen

BLACKBOX Tool 4B es un ajuste fino (finetune) del modelo Qwen/Qwen3-4B desarrollado por blackboxai-org, especializado en uso de herramientas (tool use) y llamada a funciones (function calling). Su objetivo principal es mejorar la deteccion de irrelevancia en escenarios de function calling: es decir, que el modelo determine correctamente cuando ninguna herramienta disponible puede satisfacer la peticion del usuario y, por tanto, no proponga una llamada innecesaria. El modelo tiene 4.022.468.096 parametros y un tamano de repositorio de 8,1 GB en formato safetensors.

El modelo se presenta como un nuevo estado del arte en la categoria de modelos de 4B o menos en la tarea de deteccion de irrelevancia del benchmark BFCL V4 Live, con una precision del 87,63% (5,62 puntos por encima de la mejor puntuacion publicada en la categoria) y un 47,7% menos de llamadas innecesarias a herramientas. Se distribuye bajo la licencia Apache 2.0 heredada de Qwen3-4B. Su relevancia actual radica en que aborda un problema practico frecuente en agentes basados en LLM: la sobre-llamada a herramientas cuando estas no son aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B, no se detalla mas) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona un limite de 4.096 tokens en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (heredada de Qwen3-4B) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer de 4.022 millones de parametros, y se obtiene mediante un ajuste fino supervisado. Segun la model card, el entrenamiento se realizo con LoRA de rango 16 con inicializacion CorDA, durante tres epocas, sobre las peticiones originales (sin la pista de muestreo). El procedimiento de BLACKBOX AutoRL consistio en que dos agentes probaron cinco configuraciones en seis ensayos a lo largo de tres rondas; para la receta ganadora, el modelo muestreo ocho respuestas por prompt de entrenamiento, un programa verifico cada llamada propuesta y se seleccionaron 1.550 ejemplos de 1.783 prompts.

Los datos de entrenamiento combinaron tareas construidas de BFCL no-Live con ejemplos adaptados del dataset MadeAgents/xlam-irrelevance-7.5k (licencia CC BY 4.0), con los esquemas de herramientas convertidos y los ejemplos filtrados. La innovacion tecnica destacable es el enfoque de deteccion de irrelevancia: el modelo verifica si una herramienta puede hacer exactamente lo que pide el usuario antes de proponer una llamada, reduciendo las llamadas innecesarias.

## Capacidades

- Generacion de texto conversacional en ingles.
- Llamada a funciones (function calling) y uso de herramientas (tool use).
- Deteccion de irrelevancia: identificar cuando ninguna herramienta disponible se ajusta a la peticion y abstenerse de proponer llamadas.
- Modo de razonamiento con etiquetas think (la evaluacion se realizo con thinking habilitado).
- Razonamiento multi-paso orientado a agentes (segun el uso previsto de tool calling).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Agentes de atencion al cliente con catalogo de herramientas: el modelo decide si debe invocar una funcion (consulta de pedido, cambio de direccion) o responder directamente cuando la peticion no requiere herramienta, evitando llamadas erroneas.
- Asistentes de escritura que no deben ejecutar acciones: en peticiones como "redacta un correo", el modelo redacta el texto y no propone pulsar "enviar" ni invocar herramientas de envio, gracias a su deteccion de irrelevancia.
- Orquestacion de herramientas en pipelines de agentes: con 47,7% menos de llamadas innecesarias, reduce coste y latencia en sistemas que encadenan function calling.
- Automatizacion de tareas internas con APIs: el modelo puede integrarse en flujos donde debe elegir entre varias funciones disponibles o abstenerse si ninguna encaja.
- Evaluacion y filtrado de datos de tool use: util como componente para generar o validar ejemplos de function calling en pipelines de datos de entrenamiento.
- Chatbots de dominio acotado: en entornos con un conjunto limitado de herramientas, el modelo evita invocaciones fuera de dominio y mantiene respuestas conversacionales.

## Benchmarks y rendimiento

La model card publica resultados en el benchmark Berkeley Function Calling Leaderboard (BFCL) V4 Live. Los datos son promediados de tres ejecuciones locales sobre el mismo conjunto de peticiones, con thinking habilitado.

| Modelo | Precision en deteccion de irrelevancia (BFCL V4 Live) |
|---|---:|
| BLACKBOX Tool 4B | 87,63% |
| Nanbeige4-3B-Thinking-2511 (FC) | 82,01% |
| Qwen3-4B | 76,36% |

Resultados adicionales sobre 2.251 tareas Live (tres ejecuciones, 6.753 decisiones en total):

| Metrica | BLACKBOX Tool 4B | Qwen3-4B |
|---|---:|---:|
| Decisiones correctas | 5.638 / 6.753 | 5.400 / 6.753 |
| Precision agrupada | 83,49% | 79,96% |
| Llamadas innecesarias propuestas | 328 | 627 |
| Precision con penalizacion por limite de 4.096 tokens | 85,78% | 73,34% |

En dos ejecuciones independientes de reentrenamiento el modelo obtuvo 88,01% y 87,56% de precision en deteccion de irrelevancia, saltando correctamente la herramienta en 778 y 774 de 884 peticiones respectivamente. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Para un modelo de 4.022 millones de parametros en bf16 se requiere aproximadamente el doble del tamano en bytes de los pesos (del orden de 8 GB solo en pesos), por lo que la informacion de cuantizacion no permite estimaciones exactas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de 4B en bf16 es compatible con GPU de gama alta consumer y profesional; la model card no especifica modelos concretos.
- Compatibilidad con GPU consumer: no confirmada en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag de la model card) y endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision irrelevancia BFCL V4 Live | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLACKBOX Tool 4B | 4.022 M | no disponible | 87,63% | Apache 2.0 | Hugging Face (blackboxai-org) |
| Qwen3-4B | 4.000 M (aprox., segun nombre) | no disponible | 76,36% | Apache 2.0 | Hugging Face (Qwen) |
| Nanbeige4-3B-Thinking-2511 (FC) | 3.000 M (aprox., segun nombre) | no disponible | 82,01% | no disponible | Hugging Face |

Los datos de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada, salvo la licencia Apache 2.0 de Qwen3-4B indicada en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; en tareas de function calling el modelo puede proponer llamadas incorrectas, aunque el ajuste reduce las llamadas innecesarias.
- Limitaciones de contexto e idioma: el modelo esta entrenado y declarado solo para ingles; la longitud de contexto oficial no se especifica y la evaluacion usa un limite de 4.096 tokens, penalizando las respuestas que lo alcanzan.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; los datos de entrenamiento adaptados de MadeAgents/xlam-irrelevance-7.5k estan bajo CC BY 4.0, lo que requiere atribucion.
- Caveats para produccion: los resultados de benchmarks provienen de ejecuciones locales del autor (promediadas de tres ejecuciones) y no de una evaluacion independiente; el modelo tiene 86 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada. La arquitectura y los detalles de contexto no estan documentados en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-4B
- Licencia (Apache 2.0): https://huggingface.co/blackboxai-org/BLACKBOX-Tool-4B/blob/main/LICENSE
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset MadeAgents/xlam-irrelevance-7.5k: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- Resultados BFCL V4 Live: https://gorilla.cs.berkeley.edu/data_live.csv
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
