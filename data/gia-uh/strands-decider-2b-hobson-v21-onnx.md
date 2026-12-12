# gia-uh/strands-decider-2b-hobson-v21-ONNX

## Resumen

Strands Decider 2B — hobson v21 (ONNX) es una exportación ONNX fusionada del modelo StrandsAgents/strands-decider-2B-hobson-v21, desarrollado por Strands Labs y convertido por GIA-UH / decision-toolkit. Se trata de un modelo de decisión tipado construido sobre Qwen3.5-2B-Base al que se le ha incorporado un adaptador LoRA de rango 16 y una cabeza pointer. No genera texto: dada una pregunta con opciones explícitas, devuelve una distribución de probabilidad sobre cada opción.

El modelo responde tres tipos de pregunta —elección entre opciones (choice), sí/no (noul) y puntuación ordinal (score)— a partir de un único prompt por pregunta, con el objetivo de ofrecer decisión estructurada y de baja latencia en lugar de razonamiento generativo. Es relevante para pipelines de agentes que necesitan enrutar, clasificar o puntuar sin invocar un LLM generativo completo, con la ventaja de que la versión ONNX se ejecuta en CPU con ONNX Runtime.

La arquitectura subyacente es un transformer Qwen3.5 de 2B parámetros con contexto de 4096 tokens. La exportación publicada es una única variante q4f16 de 1,11 GB, verificada contra el motor PyTorch original con una concordancia top-1 del 100 % en el conjunto de pruebas de paridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-2B-Base con adaptador LoRA rango 16 (alpha 32) y cabeza pointer |
| Parámetros totales | 2B (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | q4f16 (única variante publicada); pesos MatMul re-cuantizados desde fp32 fusionado; cabeza pointer en fp32 |
| Idiomas soportados | multilingual, en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx` + `.onnx_data` externo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B-Base (revisión `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`) y le superpone un adaptador LoRA de rango 16 con alpha 32 entrenado por Strands Labs (revisión `5c9d44fdeb3bc2de8f0d0340f79b7b801671315b`). Sobre la representación del último token se aplica una cabeza pointer que proyecta las posiciones de cada opción a logits, de modo que el modelo produce una probabilidad por opción en lugar de tokens de texto. El prompt sigue la plantilla Strands con estado, pregunta tipada y bloque de opciones, cerrado por la etiqueta answer.

La exportación ONNX fusiona los pesos LoRA en los pesos HF en fp32, los mapea sobre los grafos ONNX de `onnx-community/Qwen3.5-2B-ONNX-OPT` (decoder y embedding q4f16), elimina el `lm_head` base y expone `last_hidden_state`, sobre el que se injerta la cabeza pointer. Los pesos de las MatMul de 4 bits se re-cuantizan desde los pesos fusionados, no se copian del export base. El contrato de entrada es `input_ids`, `attention_mask`, `answer_pos` y `option_pos`; la salida son logits `[batch, options]`. El adaptador `strands-decider` de `decision-toolkit` construye el prompt, localiza las posiciones de opción con offsets del tokenizador y aplica la temperatura por tipo de pregunta antes del softmax. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Decisión de elección: selecciona entre opciones etiquetadas con descripción y devuelve probabilidad por opción.
- Preguntas sí/no (noul): clasificación binaria con probabilidad calibrada.
- Puntuación ordinal (score): asigna probabilidad a niveles ordenados (por ejemplo, Routine, Soon, Today).
- Salida tipada sin generación de texto: no produce tokens libres, solo distribuciones.
- Soporte multilingüe declarado, con un caso multilingüe incluido en las pruebas de paridad.
- Integración con `decision-toolkit` mediante `DecisionModel`, `choice`, `noul` y `score`.
- Ejecución en CPU con ONNX Runtime (probada con la versión 1.31.0).
- No soporta tool calling, function calling ni razonamiento multi-paso generativo.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo decide a qué equipo asignar una solicitud (devoluciones, facturación, técnico) a partir del estado y la descripción, devolviendo la opción más probable con su probabilidad para umbralizar derivaciones manuales.
- Clasificación de intención en agentes: dentro de un pipeline de agentes, sustituye a un LLM generativo para decidir el siguiente paso entre un conjunto cerrado de acciones, reduciendo coste y latencia.
- Verificación de condiciones: preguntas sí/no como "¿tiene el cliente un recibo?" permiten validar precondiciones antes de ejecutar una acción automática.
- Priorización por urgencia: la pregunta de tipo score asigna probabilidad a niveles ordenados, útil para triaje de incidencias con umbrales configurables.
- Moderación y filtrado por categorías: clasificación de contenido en categorías predefinidas con probabilidad por clase, aprovechando la salida calibrada (ECE 0.064 en el conjunto publicado).
- Extracción de decisiones en formularios estructurados: convertir pares pregunta/opciones de encuestas o cuestionarios en distribuciones de respuesta para análisis agregado.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime (p50 de 785,6 ms por pregunta en un i7-13620H a 4 hilos), encaja en servicios de decisión de bajo coste donde no hay acelerador disponible.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| JevBench public (4096 tokens) | 176/231 (76,19 %) |
| Exactitud macro | 0,773 |
| ECE (calibración) | 0,064 |
| MAE ordinal | 0,472 |
| Paridad ONNX vs PyTorch: delta máximo de probabilidad | 0,0751 |
| Paridad ONNX vs PyTorch: concordancia top-1 | 12/12 |
| Latencia CPU p50 (q4f16, i7-13620H, 4 hilos) | 785,6 ms por pregunta |
| Latencia motor fuente (PyTorch) | 63 ms p50 en su runtime de evaluación |

Ejemplo de la model card sobre el grafo ONNX: `returns` 0,982, `receipt` 0,944, `Today` 0,560; PyTorch devuelve 0,984, 0,948 y 0,544. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la variante publicada, que está pensada para CPU; el grafo q4f16 ocupa 1,11 GB en disco.
- GPU recomendadas: no se especifican; al ser un grafo ONNX q4f16 puede ejecutarse en GPU con ONNX Runtime, pero no hay datos de rendimiento publicados.
- Cabe en cualquier equipo consumer: la variante q4f16 se ejecuta en CPU (medición sobre Intel Core i7-13620H).
- Opciones de despliegue: ONNX Runtime con `decision-toolkit`; no se publican builds fp32 ni q8 (los grafos fp32 base son de 7,5 GB).
- Latencia y throughput: p50 de 785,6 ms por pregunta en CPU; una llamada de tres preguntas ejecuta el grafo tres veces (~2,3 s en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strands Decider 2B hobson v21 (ONNX) | 2B | 4096 | Decisión tipada sobre opciones, salida probabilística | Apache-2.0 | ONNX q4f16 en HF |
| Strands Decider 2B hobson v21 (PyTorch) | 2B | 4096 | Igual, motor fuente | Apache-2.0 | Pesos + adaptador en HF |
| Qwen3.5-2B-Base | 2B | no disponible | LLM generativo base | Apache-2.0 | HF |
| Clasificadores encoder tipo BERT | 0,1–0,3B típico | 512 típico | Clasificación de etiqueta única | variable | HF |

La comparación con clasificadores encoder es cualitativa: Strands Decider ofrece salida probabilística por opción sobre opciones definidas en el prompt, mientras que un encoder requiere una cabeza entrenada por conjunto de etiquetas. No hay datos de benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- No es un modelo de chat ni un razonador: solo devuelve una distribución sobre las opciones proporcionadas.
- Una ejecución por pregunta: una llamada con tres preguntas ejecuta el grafo tres veces, con el coste de latencia asociado.
- Contexto limitado a 4096 tokens; los estados más largos se recortan en el adaptador, preservando las líneas de opción.
- La cuantización q4f16 desplaza las probabilidades hasta 0,075 en las pruebas realizadas, aunque la opción top-1 coincidió en todas las preguntas evaluadas.
- La exactitud reportada (76,19 % en JevBench public) procede del conjunto propio del autor y no es una garantía para otros dominios.
- No se publican builds fp32 ni q8; solo existe la variante q4f16 verificada.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al no generar texto, el riesgo de alucinación se traslada a la calibración de probabilidades.
- Licencia Apache-2.0 permite uso comercial; el adaptador y la cabeza son Copyright 2026 Strands Labs, con atribución recogida en NOTICE y provenance.json.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gia-uh/strands-decider-2b-hobson-v21-ONNX
- Modelo base del adaptador: https://huggingface.co/StrandsAgents/strands-decider-2B-hobson-v21
- Modelo base Qwen3.5-2B-Base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Grafos ONNX base: https://huggingface.co/onnx-community/Qwen3.5-2B-ONNX-OPT
