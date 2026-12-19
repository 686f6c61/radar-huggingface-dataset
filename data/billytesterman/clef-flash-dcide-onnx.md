# billytesterman/clef-flash-dcide-ONNX

## Resumen

clef-flash-dcide-ONNX es una exportación cuantizada a ONNX del modelo Cloudflare/clef-flash, un modelo de decisión basado en un backbone Qwen3.5 de 9.000 millones de parámetros con una cabeza de esquema conjunta (joint schema head). Lo publica el usuario billytesterman y está pensado para su uso con dcide, una herramienta que consume grafos ONNX Runtime con operadores contrib `com.microsoft`.

El modelo no genera texto libre: recibe preguntas y opciones serializadas como tensores y devuelve un logit por opción, de modo que la respuesta a cada pregunta es el softmax de los logits de sus opciones. Esta orientación a decisión estructurada lo hace adecuado para tareas de selección entre alternativas (tipo test, puntuación o elección) en lugar de para chat o generación abierta.

La relevancia práctica de esta variante está en la cuantización: el grafo original en fp32 se reescribe con matrices `MatMulNBits` (bloque de 32, asimétrico, nivel de precisión 4), con 4 bits en las proyecciones gate y up del MLP y 8 bits en el resto de proyecciones, manteniendo embeddings, LM head, normas, convoluciones cortas y la cabeza de esquema en bf16. Según el autor, el desplazamiento máximo de probabilidad frente al grafo fp32 es de 0,017 sin cambios en las respuestas, y el tiempo por petición baja a unos 5 s en CPU de escritorio frente a 6-17 s del fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Qwen3.5 (9B) y cabeza de esquema conjunta (joint schema head); incluye proyecciones de atención lineal y convoluciones cortas |
| Parametros totales | 9B (backbone Qwen3.5) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la entrada `input_ids` es [1, seq] con padding a múltiplo de 64) |
| Tipos de cuantizacion | 4 bits (gate y up del MLP), 8 bits (down del MLP, proyecciones de atención y atención lineal), bf16 (embeddings, LM head, normas, convoluciones cortas y cabeza de esquema); `MatMulNBits` bloque 32 asimétrico, accuracy level 4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime, operadores contrib `com.microsoft`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Cloudflare/clef-flash: un backbone Qwen3.5 de 9B parámetros acompañado de una cabeza de esquema conjunta que produce logits por opción. El grafo ONNX parte de la exportación fp32 de ollaya-dev/clef en el commit `17f0b0ad64efb65d273590632833508766b2aae6`, cuyos autores la validaron frente al modelo PyTorch de Cloudflare con una diferencia máxima de 4,3e-5. Sobre ese grafo, el repositorio reescribe las matrices del backbone como `MatMulNBits` con cuantización asimétrica por bloques de 32 y nivel de precisión 4.

La interfaz de entrada es específica de tareas de decisión: `input_ids` ([1, seq], con padding de 248044 a múltiplo de 64), `token_positions`, `question_spans`, `question_types` (0 para noul, 1 para choice, 2 para score), `option_spans` y `option_question`. La salida es `logits`, uno por opción. Las peticiones se serializan con `encode_record` de `joint_schema_model.py` de Cloudflare. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión estructurada entre opciones: devuelve un logit por opción y la respuesta es el softmax de los logits de la pregunta correspondiente.
- Soporte de tres tipos de pregunta: noul (0), choice (1) y score (2).
- Procesamiento por lotes de varias preguntas y opciones en una misma petición mediante los tensores `question_spans`, `option_spans` y `option_question`.
- Ejecución en ONNX Runtime con operadores contrib `com.microsoft`, lo que permite despliegue en CPU y en entornos con ONNX Runtime.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento extendido; la model card describe exclusivamente la tarea de decisión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación automática de exámenes tipo test: el modelo recibe el enunciado y las opciones como tensores (`question_spans` y `option_spans`) y devuelve logits por opción; el softmax permite obtener la alternativa más probable y una confianza calibrada.
- Puntuación de respuestas candidatas: con `question_types` en modo score (2), se pueden ordenar múltiples respuestas generadas por otro sistema y seleccionar la mejor sin necesidad de un juez generativo adicional.
- Enrutado de decisiones en pipelines: dado un conjunto de acciones o etiquetas, el modelo elige la opción más probable, lo que sirve para clasificación multi-etiqueta o selección de herramienta cuando las opciones se conocen de antemano.
- Despliegue en CPU sin GPU: al estar en ONNX Runtime y cuantizado, se ejecuta en CPU de escritorio con unos 5 s por petición, adecuado para entornos sin acelerador o para procesos por lotes.
- Integración en dcide: el repositorio está construido específicamente para esta herramienta, que verifica que la serialización de peticiones coincide token a token con `encode_record`.
- Sistemas de anotación y validación de datos: el modelo puede asignar una etiqueta entre opciones predefinidas a registros de un conjunto, con la ventaja de que la salida es directamente comparable con anotaciones humanas.
- Servicio de decisión de bajo coste en producción: la reducción de 6-17 s a unos 5 s por petición frente al grafo fp32 mejora el throughput en despliegues con CPU y permite procesar más peticiones por nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad frente al grafo fp32 de referencia:

| Metrica | Valor |
|---|---|
| Desplazamiento maximo de probabilidad frente a fp32 | 0,017 |
| Respuestas modificadas | 0 |
| Tiempo por peticion (CPU de escritorio) | ~5 s |
| Tiempo por peticion del grafo fp32 | 6-17 s |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 10,7 GB, pero la model card no desglosa el tamaño del grafo cuantizado ni la memoria de inferencia; no disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Ejecución en GPU de consumo: no se indica; el autor reporta tiempos en CPU de escritorio, lo que sugiere que el objetivo principal es CPU.
- Opciones de despliegue: ONNX Runtime con los operadores contrib `com.microsoft`; el modelo está pensado para dcide. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 5 s por petición en CPU de escritorio, frente a 6-17 s del grafo fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| billytesterman/clef-flash-dcide-ONNX | 9B (backbone Qwen3.5) | no disponible | ONNX cuantizado (4/8 bits + bf16) | Apache-2.0 | Variante cuantizada para dcide y ONNX Runtime |
| Cloudflare/clef-flash | 9B (backbone Qwen3.5) | no disponible | PyTorch | Apache-2.0 | Modelo base original con cabeza de esquema conjunta |
| ollaya-dev/clef | 9B (backbone Qwen3.5) | no disponible | ONNX fp32 | no disponible | Exportación fp32 de clef-flash; referencia de precisión |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la fidelidad y los tiempos de inferencia reportados.

## Limitaciones y advertencias

- El modelo está especializado en decisión estructurada; no es un modelo de chat ni de generación de texto libre, por lo que no debe emplearse fuera de ese esquema de entradas y salidas.
- La cuantización introduce un desplazamiento de probabilidad de hasta 0,017 frente al grafo fp32; en casos límite con opciones muy próximas en probabilidad, la elección podría variar respecto al modelo original.
- El padding de `input_ids` con el token 248044 a múltiplo de 64 es un requisito de la interfaz; un preprocesado incorrecto invalida las salidas.
- La serialización de peticiones debe coincidir token a token con `encode_record` de `joint_schema_model.py`; dcide lo verifica, pero otras integraciones deben replicarlo.
- Requiere ONNX Runtime con los operadores contrib `com.microsoft`; entornos sin esa extensión no podrán cargar el grafo.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero se mantiene la `LICENSE` de Cloudflare y conviene revisar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes y se creó en diciembre de 2026; no hay evidencia de uso en producción ni de validación externa.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de una tarea de selección entre opciones, el riesgo se manifiesta como elección incorrecta más que como texto inventado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/billytesterman/clef-flash-dcide-ONNX
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Exportación fp32 de referencia: https://huggingface.co/ollaya-dev/clef
- Repositorio dcide: https://github.com/xen0bit/dcide
