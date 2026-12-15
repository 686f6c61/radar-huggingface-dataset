# GyrTech/saif-27b-r3

## Resumen

Saif 27B r3 es un modelo de "decisión tipada" (typed-decision model) publicado por GyrTech bajo licencia Apache-2.0. A diferencia de un modelo generativo convencional, no produce texto: recibe un estado (un correo electrónico, ticket, factura, log de chat, traza de agente o fila tabular) junto con una o varias preguntas de tipo `choice` o `noul`, y devuelve probabilidades calibradas para cada opción en un único forward pass. El modelo se construye mediante técnicas avanzadas de merge (extrapolación de task vectors) aplicadas sobre varios modelos de decisión entrenados de forma independiente, todos ellos Apache-2.0.

El backbone es Qwen3.8-27B, con 64 capas, dimensión oculta de 5120, embeddings de salida no atados (untied) y pesos en bfloat16. El repositorio ocupa 53,8 GB en formato safetensors. El autor reporta una puntuación de 78,25 en el panel público de Decision Index 0.3 (score bruto 83,21, sobre 140.178 peticiones puntuadas con `complete: true`), medido con el motor de decisión incluido en el propio repositorio (`engine/saif_di_panel_engine.py`).

La relevancia de este modelo radica en su enfoque: en lugar de generar texto y parsear la respuesta, expone logits de lenguaje y requiere un motor externo que renderiza un prompt por pregunta y puntúa cada opción mediante el logit de su código de opción de un solo token en la última posición. Es un caso poco habitual de modelo empaquetado como `text-classification` sobre un backbone causal de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (backbone Qwen3.8: 64 capas, 5120 hidden, untied output embeddings) |
| Parametros totales | 27B (según el identificador del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de varios modelos de decisión entrenados de forma independiente, combinados mediante extrapolación de task vectors que amplifica la contribución conjunta de todas las fuentes más allá de un promedio simple. No se documenta el número de modelos fuente, el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; tampoco se detalla el dataset de entrenamiento. El backbone subyacente es Qwen3.8-27B, con 64 capas, dimensión oculta de 5120 y embeddings de salida no atados, en bfloat16.

La innovación técnica principal no está en el entrenamiento sino en el mecanismo de inferencia: el modelo emite logits de modelado de lenguaje y un motor de decisión (`engine/saif_di_panel_engine.py`) renderiza un prompt de chat por pregunta, permite que las capas de atención completa lean todo el prompt y puntúa cada opción mediante el logit de su código de opción de un solo token en la última posición. No se trunca nada y no se descarta ninguna opción: un prompt que exceda el contexto del modelo se reporta como no soportado en lugar de responderse.

## Capacidades

- Toma de decisiones tipada: responde preguntas `choice` (selección entre opciones) y `noul` sobre un estado de entrada.
- Salida de probabilidades calibradas por opción en un único forward pass (softmax plano sobre los códigos de opción; no se incluyen ficheros de calibración ni de temperatura).
- Procesamiento de estados heterogéneos: correos, tickets, facturas, logs de chat, trazas de agente y filas tabulares.
- No genera texto: el modelo solo produce logits de lenguaje que el motor de decisión convierte en decisiones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa; el modelo puede consumir trazas de agente como estado de entrada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un ticket como estado y una pregunta `choice` con las colas o equipos disponibles como opciones, el modelo devuelve la probabilidad de cada destino en un solo forward pass, lo que permite umbralizar y escalar automáticamente.
- Clasificación de correo entrante: con el cuerpo y la cabecera del correo como estado, se pregunta por categoría (factura, incidencia, consulta comercial, spam) y se obtienen probabilidades por clase sin necesidad de parsear texto generado.
- Validación de facturas: a partir de una fila tabular o del texto extraído de una factura, se formulan preguntas `choice` sobre si los campos son coherentes, si falta información o si requiere revisión manual.
- Triaje en trazas de agente: usando el log de un agente como estado, el modelo puntúa opciones como "continuar", "replanificar" o "abortar", integrándose en un bucle de control que decide el siguiente paso.
- Moderación y etiquetado de conversaciones: sobre logs de chat, se pregunta por categorías de riesgo o por la siguiente acción del moderador, aprovechando que las probabilidades permiten fijar umbrales por política.
- Enrutamiento de consultas en pipelines RAG: dado el historial de conversación y la consulta, se decide entre recuperar documentos, responder directamente o pedir aclaración, con la ventaja de que la decisión es una distribución de probabilidad auditable.
- Puntuación de opciones en formularios estructurados: para filas tabulares con campos categóricos, el modelo puede asignar la probabilidad de cada valor posible, útil en procesos de limpieza o imputación asistida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Decision Index 0.3, panel público (motor del autor) | 78,25 | Ejecución propia del autor con el motor incluido en el repositorio |
| Decision Index 0.3, score bruto | 83,21 | Misma ejecución |
| Peticiones puntuadas | 140.178 | `complete: true` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La puntuación de Decision Index es una evaluación propia del autor con su propio motor, no una comparación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un backbone de 27B en bfloat16 requiere del orden de 54 GB solo para pesos, más overhead de activaciones y KV cache; no se documenta la longitud de contexto, por lo que no puede estimarse el tamaño de la KV cache.
- GPU recomendadas: no disponibles en la documentación. Por tamaño de pesos en bfloat16, el modelo no cabe en GPUs de consumo de 24 GB sin cuantización; encajaría en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en consumer GPU: no en bfloat16. No se publican cuantizaciones (GGUF, AWQ, GPTQ) que permitan ejecutarlo en GPUs de consumo.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="cuda"` (según el ejemplo de la model card). El motor de decisión se ejecuta con el repositorio `decision-index` (`PYTHONPATH=../saif-27b-r3/engine python -m decision_index run --engine saif_di_panel_engine:Qwen35SoupEngine --model GyrTech/saif-27b-r3 --edition 0.3`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un caso atípico (merge de modelos de decisión sobre un backbone de 27B empaquetado como `text-classification`), y no se han publicado comparativas frente a alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Saif 27B r3 | 27B (no verificado) | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) | Merge de modelos de decisión; requiere motor externo |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias

- El modelo no genera texto: sin el motor de decisión incluido en el repositorio no produce decisiones utilizables, solo logits de lenguaje.
- No se incluyen ficheros de calibración ni de temperatura; las probabilidades son un softmax plano sobre los códigos de opción, lo que puede afectar a la calibración real en producción.
- Al ser un merge de modelos existentes, hereda su comportamiento, incluidos los sesgos que estos arrastren.
- Solo soporta inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- La longitud de contexto no está documentada; los prompts que excedan el contexto se reportan como no soportados en lugar de responderse, lo que puede provocar fallos silenciosos si no se gestiona el error.
- La puntuación de Decision Index 0.3 (78,25) es una evaluación propia del autor con su propio motor, no una validación independiente.
- El recuento de parámetros no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM necesaria.
- Licencia Apache-2.0 para los pesos, pero los modelos fuente del merge se listan en NOTICE; si alguno tuviera términos distintos, aplicarían a las partes derivadas de ellos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GyrTech/saif-27b-r3
- Repositorio del motor de evaluación: https://github.com/apolinario/decision-index
