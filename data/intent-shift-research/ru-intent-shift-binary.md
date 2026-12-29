# intent-shift-research/ru-intent-shift-binary

## Resumen

`ru-intent-shift-binary` es un clasificador binario de texto en ruso desarrollado por intent-shift-research (Бадыло Федор, Голубев Дмитрий, Марфутенко Петр) y publicado en Hugging Face. Su tarea es determinar si el turno actual del usuario en una conversación introduce un cambio de intención: una tarea separada, un objetivo adicional o una vuelta a un objetivo inactivo. Las etiquetas son `0` (NO_SHIFT) y `1` (SHIFT). El modelo recibe el historial de mensajes de usuario y asistente hasta el turno actual del usuario; el primer turno de usuario queda fuera de la tarea.

Es un fine-tuning de `ai-forever/ruBert-base` con 178.308.866 parámetros, ventana de 512 tokens y licencia Apache 2.0. El entrenamiento se realizó sobre el dataset `intent-shift-research/ru-intent-shift` (v0.1.0) con anotación automática mediante LLM, y la ejecución seleccionada es `optuna-00-seed2026`, época 2, modo de entrada `protected` y límite de 512 tokens.

Su relevancia práctica está en el enrutado de conversaciones: permite detectar en tiempo real cuándo un usuario cambia de tema para reasignar la petición a otro agente, abrir un nuevo hilo o derivar a un modelo más capable. Incluye umbral calibrado (temperatura 1,5404994, umbral 0,613113115809) y soporte opcional de abstención selectiva para sistemas de enrutado con corte de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), fine-tuning de `ai-forever/ruBert-base` |
| Parametros totales | 178.308.866 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión completa; admite cuantización posterior con herramientas estándar, no documentada por el autor) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT con cabeza de clasificación binaria. Hereda la arquitectura de `ai-forever/ruBert-base` (commit `05f37a2ca9e333fd18f30cd0c96c68d274793c69`) y se fine-tunea para clasificación de texto con dos etiquetas. La entrada se construye como un par de secuencias: un prefijo con el historial de mensajes (roles `user` y `assistant`) y una segunda secuencia con el turno actual del usuario, separadas por tokens especiales `[CLS]` y `[SEP]`, con `token_type_ids` diferenciados. La configuración de entrenamiento seleccionada (`optuna-00-seed2026`) usa el modo de entrada `protected`, que reserva presupuesto de tokens para el turno actual y el último mensaje de usuario, y trunca el historial restante por la cola.

El entrenamiento se realizó sobre el dataset `intent-shift-research/ru-intent-shift` v0.1.0; el repo de código y configuración está en https://github.com/FedyaBadyilo/Intent-Shift-Detection. La anotación del dataset fue automática por LLM, por lo que las métricas miden acuerdo con esas etiquetas. Se ajustó temperatura (1,5404994) sobre un conjunto de calibración y se fijó el umbral de decisión calibrado en 0,613113115809. El modelo incluye además cortes opcionales de abstención selectiva (`intent_shift_selective`), definidos con la fórmula de confianza `(p - t) / (1 - t)` en el lado SHIFT y `(t - p) / t` en el lado NO_SHIFT, para que un sistema de enrutado derive a un modelo más fuerte o pida aclaración cuando la confianza es baja.

## Capacidades

- Clasificación binaria de cambio de intención en diálogos en ruso: etiqueta `0` (NO_SHIFT) o `1` (SHIFT).
- Detección de introducción de una tarea separada en el turno actual del usuario.
- Detección de añadido de un objetivo nuevo sobre la conversación previa.
- Detección de retorno a un objetivo inactivo.
- Procesamiento de conversaciones multi-turno con historial de mensajes de usuario y asistente.
- Aceptación de tokens a nivel de chat con formato de roles (`user: ...`, `assistant: ...`).
- Probabilidad calibrada (temperatura 1,5404994) y umbral de decisión configurable (0,613113115809 por defecto).
- Abstención selectiva opcional mediante cortes de confianza para integrarse en enrutadores.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni razonamiento multi-paso.

## Casos de uso

- **Enrutado de conversaciones a nivel de plataforma**: en un asistente virtual con múltiples skills, el modelo detecta si el usuario ha cambiado de tarea para redirigir la sesión a otro agente o abrir un nuevo hilo, usando la probabilidad calibrada y un corte de confianza `intent_shift_selective` para derivar casos dudosos a un modelo mayor o pedir aclaración.
- **Detección de retorno a un objetivo inactivo**: en chat de soporte técnico donde el usuario abre un ticket, consulta otra cosa y vuelve al ticket original, el modelo identifica el retorno (SHIFT) para restaurar el estado y el contexto de la tarea previa.
- **Gestión de varios objetivos en una misma conversación**: en asistentes de e-commerce o banca, el modelo marca cuándo el usuario añade una segunda petición (por ejemplo, consulta de saldo y luego solicitud de transferencia) para separar los hilos y evitar mezclar estados.
- **Priorización y reencaminado en mesas de ayuda**: procesando el log de conversaciones tras el turno del usuario, se agrupan los turnos con SHIFT=1 para análisis de escalado y reasignación automática a agentes humanos o a otros bots especializados.
- **Detección de cambio de tema en logs de Conversational AI**: para analizar sesiones con BERT en pipeline offline (clasificación por lotes), se etiquetan los turnos de usuario y se mide la frecuencia de cambios de intención por dominio, sesión y tipo de usuario.
- **Calidad de diálogo en asistentes rusohablantes**: se usa como filtro previo antes de un modelo generativo mayor, evitando que el LLM principal procese turnos triviales o fuera de dominio (NO_SHIFT) y reservando capacidad para turnos con SHIFT=1 que requieren replanificación.

## Benchmarks y rendimiento

Evaluación held-out publicada por el autor. Las métricas corresponden a acuerdo con las etiquetas anotadas automáticamente por LLM en el dataset.

| Fuente | Ejemplos | SHIFT F1 | Precision | Recall | Average precision |
|---|---:|---:|---:|---:|---:|
| Pooled | 18.805 | 0,8213 | 0,8140 | 0,8287 | 0,9090 |
| WildChat | 12.438 | 0,8087 | 0,7982 | 0,8196 | 0,8929 |
| RussianMultiWOZ | 6.367 | 0,8655 | 0,8708 | 0,8603 | 0,9499 |

Media de SHIFT F1 por fuente: 0,8371. Umbral de decisión común seleccionado en validación; temperatura 1,5404994 ajustada en calibración; umbral calibrado 0,613113115809. Los valores exactos están en `config.json`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 178,3 M de parámetros en fp32 los pesos ocupan aproximadamente 0,7 GB; en fp16/bf16 en torno a 0,36 GB; en int8 aproximadamente 0,18 GB. La memoria total depende del lote y de la longitud, pero por debajo de 2 GB en la mayoría de configuraciones.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100, H100 y T4 funcionan sin problemas. La inferencia en CPU es viable para lotes pequeños.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo reciente, incluso en iGPU modestas para lotes de una o pocas secuencias.
- **Opciones de despliegue**: `transformers` (verificado con Transformers 5.27.1 y PyTorch 2.15.0), servido con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible` en el Hub), además de exportación a ONNX y cuantización con herramientas estándar.
- **Latencia y throughput**: no disponibles en la información proporcionada; con 178 M de parámetros y secuencias de hasta 512 tokens la latencia esperada es baja en GPU, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Benchmark SHIFT F1 |
|---|---|---|---|---|---|
| intent-shift-research/ru-intent-shift-binary | 178,3 M | 512 tokens | Clasificación binaria de cambio de intención (ru) | Apache 2.0 | 0,8213 (Pooled), 0,8087 (WildChat), 0,8655 (RussianMultiWOZ) |
| ai-forever/ruBert-base | ~178 M | 512 tokens | Encoder base ruso (sin cabeza de clasificación) | Apache 2.0 | no aplica |
| Modelos de detección de intención en inglés | no disponible | no disponible | Clasificación de intención/diálogo en inglés | no disponible | no disponible |
| Adaptaciones de ruBERT para otras tareas rusas | no disponible | no disponible | Clasificación diversa en ruso | no disponible | no disponible |

No se dispone de modelos comparables de cambio de intención en ruso en la información proporcionada.

## Limitaciones y advertencias

- Las métricas miden acuerdo con etiquetas anotadas automáticamente por LLM, no con juicio humano; pueden cambiar con el dominio del diálogo, las guías de anotación o la frecuencia de la clase positiva.
- Turnos ambiguos se trataron de forma separada; las peticiones con varios objetivos y las partes incrementales de una misma tarea son difíciles de distinguir.
- Requiere validar la calibración y el umbral sobre conversaciones held-out propias antes de usar las predicciones en un flujo de enrutado.
- Solo está entrenado y documentado para ruso; no se garantiza comportamiento en otros idiomas.
- Ventana de 512 tokens: el historial largo se trunca y parte del contexto previo se pierde, lo que puede afectar la detección en conversaciones extensas.
- El modelo devuelve una probabilidad; no debe usarse como decisión final sin combinar con umbrales y cortes de confianza adecuados al dominio.
- No es un modelo generativo: no produce respuestas ni mantiene estado, solo clasifica el turno actual.
- Licencia Apache 2.0: permite uso comercial siempre que se respeten las condiciones de la licencia (atribución, aviso de cambios, conservación de avisos), pero no hay garantía de idoneidad para dominios no cubiertos en el entrenamiento.
- Sin datos publicados de latencia, throughput ni consumo de memoria medidos por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/intent-shift-research/ru-intent-shift-binary
- Modelo base: https://huggingface.co/ai-forever/ruBert-base/tree/05f37a2ca9e333fd18f30cd0c96c68d274793c69
- Dataset: https://huggingface.co/datasets/intent-shift-research/ru-intent-shift/tree/dff870bcadd4330157495bfbb6eb851f98902ec8
- Código y configuración de entrenamiento: https://github.com/FedyaBadyilo/Intent-Shift-Detection
