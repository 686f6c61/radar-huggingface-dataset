# gia-uh/kivok-0.3b-ONNX

## Resumen

Kivok 0.3B ONNX es la exportación fusionada a formato ONNX del modelo `smolnikov/kivok-0.3b`, un clasificador de decisiones tipadas (typed-decision model) entrenado para ruso e inglés y construido sobre el encoder Laya multilingual. No genera texto: recibe un estado (por ejemplo, el texto de una consulta o incidencia) y un conjunto de preguntas tipadas —`choice` (elegir entre opciones), `noul` (sí/no) y `score` (puntuación ordinal)— y devuelve una distribución de probabilidad sobre cada opción. Está pensado como un "sistema uno": un componente rápido y determinista de enrutamiento y clasificación dentro de pipelines de agentes, no un razonador.

El modelo base parte de un encoder estilo ModernBERT (mmBERT-base, vocabulario de 256k tokens) con una cabeza de decisión propia de Laya, y se ha ajustado con datos operativos mayoritariamente en ruso. Esta versión ONNX fusiona encoder y cabeza en un único grafo con ejes dinámicos de batch, secuencia y marcadores, y se distribuye en dos variantes: `fp16` (644 MB, por defecto) y `fp32` (1,29 GB, más próxima a la referencia PyTorch).

Su relevancia práctica está en que permite ejecutar decisiones estructuradas y calibradas en CPU con latencias del orden de 125-131 ms en hardware de consumo, sin necesidad de GPU ni de un LLM generativo. Es una conversión, no un modelo nuevo: los pesos son idénticos al checkpoint original y solo cambia el empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer estilo ModernBERT (mmBERT-base) + cabeza de decisión Laya, fusionados en un grafo ONNX |
| Parametros totales | 0,3B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_len`); estados más largos se truncan |
| Tipos de cuantizacion | fp16 (por defecto) y fp32; int8 dinámico probado pero no publicado por desviación de probabilidad de hasta 0,15 |
| Idiomas soportados | Ruso (principal) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18) con datos externos en `.onnx_data`; tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de la familia ModernBERT (el encoder mmBERT-base, con vocabulario de 256.000 tokens) sobre el que Laya añade una cabeza de decisión. La exportación ONNX fusiona `DecisionModel.forward` (encoder + cabeza) en un único grafo con ejes dinámicos de batch, secuencia y marcadores. La entrada consta de cinco tensores: `input_ids`, `attention_mask`, `marker_pos` (posición del `[MASK]` de cada opción), `marker_mask` y `qtype` (`choice=0`, `score=1`, `noul=2`). La salida son `logits` (un logit por opción) y `act_logits` (cabeza act/escalate de Laya). Los slots enmascarados se fijan a `-1e4` y debe aplicarse la temperatura por pregunta de Laya antes del softmax.

El ajuste del modelo base se realizó sobre datos operativos mayoritariamente en ruso, con el objetivo de producir decisiones tipadas calibradas (el autor original reporta ECE 0,013 en su propio test). La conversión se hizo con `laya` 0.6.0, PyTorch 2.9.0, ONNX 1.23.2 y el exportador TorchScript (el exportador `dynamo` rechaza la ruta rápida de CPU con batch 1). La paridad verificada es alta: frente a PyTorch, `fp32` presenta un error máximo de `|dlogit|` de 8,2e-6 con argmax idéntico en cuatro casos; `fp16` frente a `fp32` desvía la probabilidad como máximo 1,4e-4, también con argmax idéntico.

## Capacidades

- Clasificación de decisiones tipadas: preguntas `choice` (selección entre opciones con descripción), `noul` (sí/no) y `score` (puntuación ordinal sobre una escala dada).
- Devuelve una distribución de probabilidad por opción, no texto generado.
- Enrutamiento y triaje: asignación de consultas a departamentos, categorías o colas.
- Detección binaria de condiciones (por ejemplo, si el usuario pide un reembolso).
- Puntuación de urgencia o severidad sobre escalas definidas.
- Multilingüe limitado a ruso e inglés, con claro sesgo hacia el ruso.
- Expone `act_logits` (probabilidad de acción/escalado de Laya) además de las decisiones tipadas.
- No soporta tool calling, agentes multi-paso ni generación de texto; su función es ser un componente dentro de un agente mayor.
- Compatible con Text Embeddings Inference y endpoints según los tags del repositorio.

## Casos de uso

- Triaje de tickets de soporte: dado el texto de una incidencia, una pregunta `choice` asigna el departamento (facturación, técnico, devoluciones) con una probabilidad por opción, lo que permite enrutar automáticamente y derivar a revisión humana cuando la confianza es baja.
- Detección de intención binaria: preguntas `noul` del tipo "¿el usuario pide un reembolso?" o "¿el mensaje es spam?" para filtrar y clasificar mensajes antes de pasarlos a un LLM generativo.
- Priorización por urgencia: una pregunta `score` sobre una escala ("Routine", "Soon", "Today") permite ordenar colas de trabajo con una puntuación calibrada, útil en atención al cliente o gestión de incidencias.
- Enrutamiento en pipelines de agentes: como "sistema uno" rápido en CPU, decide qué herramienta o subagente debe atender una consulta, reservando el modelo generativo para el paso costoso.
- Moderación y seguridad de contenido: clasificación de mensajes (spam, seguridad de comandos shell, según los casos de paridad citados) con latencia de unos 130 ms en CPU.
- Clasificación por lotes en servidores sin GPU: al ejecutarse en ONNX Runtime sobre CPU con 4 hilos, encaja en despliegues de bajo coste donde no hay acelerador disponible.
- Preetiquetado y anotación asistida: generar distribuciones de decisión sobre grandes volúmenes de texto ruso para revisión posterior por anotadores humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de latencia y paridad numérica:

| Metrica | fp16 | fp32 |
|---|---|---|
| Tamano | 644 MB | 1,29 GB |
| Latencia p50 en CPU (i7-13620H, 4 hilos) | 131,5 ms | 125,7 ms |
| Error maximo frente a PyTorch | `|dprob|` 1,4e-4 (frente a fp32) | `|dlogit|` 8,2e-6 |
| Argmax identico | Si | Si |

Medición con `decision-toolkit` y ONNX Runtime 1.31.0, un estado y tres preguntas (choice + noul + score), sesiones calientes. La model card original reporta unos 50 ms por decisión en su propio runtime; el grafo fusionado más la tokenización es más lento en esta CPU.

## Requisitos de hardware

- VRAM: no requiere GPU; está diseñado para inferencia en CPU.
- Memoria RAM estimada: en torno a 1-2 GB para `fp16` y 2-3 GB para `fp32`, incluyendo runtime y tokenizer (estimación orientativa).
- GPU recomendadas: no necesarias; cualquier GPU con soporte ONNX Runtime puede usarse, pero el modelo está optimizado para CPU.
- Cabe en cualquier equipo de consumo: el ejemplo medido usa un Intel Core i7-13620H con 4 hilos.
- Despliegue: ONNX Runtime (versión probada 1.31.0), `decision-toolkit` como envoltorio de alto nivel, y compatible con Text Embeddings Inference y endpoints según los tags.
- Latencia: p50 de 131,5 ms (`fp16`) y 125,7 ms (`fp32`) para un estado y tres preguntas en CPU de 4 hilos; el throughput escala con el batch dinámico del grafo.
- Cuantización int8 disponible técnicamente pero no recomendada sin calibración (desviación de probabilidad de hasta 0,15).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Kivok 0.3B ONNX | 0,3B | 1024 | Decisiones tipadas (choice/noul/score) | Apache-2.0 | ONNX |
| smolnikov/kivok-0.3b | 0,3B | 1024 | Decisiones tipadas | Apache-2.0 | PyTorch (checkpoint original) |
| Encoders de clasificación tipo ModernBERT-base | ~0,15B | variable | Clasificación de texto genérica | MIT/Apache-2.0 según variante | PyTorch, ONNX |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas. La comparación relevante es frente al checkpoint original en PyTorch: misma arquitectura y pesos, con la diferencia de empaquetado ONNX y latencia dependiente del runtime.

## Limitaciones y advertencias

- Modelo centrado en ruso: el inglés funciona, pero el entrenamiento se hizo mayoritariamente con datos operativos en ruso, por lo que el rendimiento en inglés puede ser inferior.
- Contexto limitado a 1024 tokens; los estados más largos se truncan, lo que puede perder información relevante en documentos extensos.
- No es un razonador ni un modelo de chat: solo devuelve una distribución sobre las opciones proporcionadas; no genera explicaciones ni texto.
- Las probabilidades no se recalibraron en esta conversión; se heredan del modelo original (ECE 0,013 reportado por el autor en su propio test).
- La cuantización int8 no está publicada por desviaciones de probabilidad de hasta 0,15, inaceptables para un modelo de decisión sin calibración.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con confianza alta; conviene usar umbrales y revisión humana en decisiones críticas.
- Licencia Apache-2.0 permite uso comercial; el encoder mmBERT-base subyacente es MIT y el modelo base Apache-2.0, con atribución recogida en `NOTICE` y `provenance.json`.
- Es una conversión, no un modelo nuevo: cualquier limitación del checkpoint original se mantiene.

## Enlaces

- Repositorio ONNX: https://huggingface.co/gia-uh/kivok-0.3b-ONNX
- Modelo base: https://huggingface.co/smolnikov/kivok-0.3b
- Encoder Laya multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Scripts de conversión: carpeta `conversion/` del repositorio
- Atribución upstream: `NOTICE` y `provenance.json` del repositorio
