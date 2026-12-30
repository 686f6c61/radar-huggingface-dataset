# AUVR/sublaser-state-tag-v1

## Resumen

Sub-LAser state-tag-v1 es un adaptador LoRA (PEFT) publicado por AUVR sobre el modelo base `google/gemma-4-E2B-it`. No es un modelo de chat autonómo: su única función es clasificar cada cláusula de una conversación en tres categorías independientes —resultado ya entregado por el asistente (`done`), tarea pendiente del usuario (`todo`) y restricción fijada por el usuario (`constraints`)— para comprimir el estado de conversaciones largas antes de pasar al siguiente turno.

El adaptador se entrenó con QLoRA (r=16, alpha=16, dropout=0.05) sobre la versión cuantizada en 4 bits del modelo base y ocupa unos 110 MiB en `adapter_model.safetensors`. La inferencia no genera texto libre: se realiza una única pasada hacia delante y se leen los logits del último token para decidir entre `是` y `否`, lo que elimina el riesgo de salida mal formada en JSON.

Su relevancia es acotada pero concreta: demuestra un patrón de compresión de estado mediante clasificadores binarios especializados y baratos (8 GB de VRAM) en lugar de pedir a un LLM general que reescriba el resumen de la conversación. Está orientado exclusivamente a chino y requiere el código de ensamblaje del repositorio LAser para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 E2B) con adaptador LoRA/PEFT |
| Parametros totales | No disponible (adaptador de ~110 MiB sobre el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada se compone de system prompt + oración previa de 80 caracteres + cláusula actual) |
| Tipos de cuantizacion | Base cargada en 4 bits (`unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`); adaptador en safetensors |
| Idiomas soportados | Chino (zh) únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre `google/gemma-4-E2B-it` cargado en 4 bits con la conversión de Unsloth. El entrenamiento es QLoRA con rango 16, alpha 16 y dropout 0.05. La tarea es de clasificación binaria triple: para cada cláusula se construye un prompt cuyo mensaje de sistema define las tres preguntas, y el mensaje de usuario incluye la oración anterior (hasta 80 caracteres), la cláusula actual y una de las tres preguntas. La salida se obtiene leyendo los logits del último token correspondiente a `是` o `否`, sin decodificación generativa.

No se publica información sobre el número de tokens de entrenamiento ni sobre la composición del dataset. El autor indica que el adaptador se evalúa sobre un conjunto de 52 conversaciones multi-turno escritas a mano con 246 anotaciones gold, pero ese conjunto no se distribuye en el repositorio. La lógica de deduplicación, sobrescritura por correcciones del usuario, revocaciones y recorte por presupuesto de longitud reside fuera del modelo, en `tools/state_tags.py`, de modo que el adaptador no produce JSON y no puede fallar por formato.

## Capacidades

- Clasificación binaria de cláusulas en tres etiquetas independientes y no excluyentes (`done`, `todo`, `constraints`), pudiendo activarse varias a la vez.
- Compresión de estado de conversaciones largas en tres bloques estructurados antes de cada turno.
- Inferencia de un solo paso hacia adelante sin generación de texto, con latencia mínima por cláusula.
- No soporta tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales ni de visión o audio.
- Solo está evaluada en chino; el inglés no se ha probado sistemáticamente.

## Casos de uso

- Memoria de trabajo en asistentes conversacionales de larga duración: cada turno se itera sobre las cláusulas del usuario y del asistente y se clasifican para actualizar los bloques `done`, `todo` y `constraints`, sustituyendo un resumen generado por un LLM por una operación determinista.
- Sistemas de tareas pendientes integrados en chat: las cláusulas marcadas como `todo` alimentan una lista de acciones abiertas que el asistente consulta en el siguiente turno, con el umbral de 0.95 priorizando el recuerdo sobre la precisión.
- Extracción de restricciones contractuales o de estilo: las cláusulas marcadas como `constraints` se acumulan para condicionar la siguiente respuesta (tono, formato obligatorio, límites de longitud, prohibiciones).
- Gestión de correcciones y revocaciones: el adaptador detecta nuevas cláusulas que contradicen una restricción previa y el código de ensamblaje sobrescribe la anterior, evitando que el estado crezca indefinidamente.
- Pipelines de agentes con presupuesto de contexto ajustado: al reemplazar el historial completo por tres listas cortas se libera ventana de contexto para instrucciones y herramientas, con recorte por prioridad cuando se excede el presupuesto.
- Servicio local en hardware modesto: por sus 3-5 GB de VRAM y 8 GB de RAM en servicio, encaja en portátiles y estaciones de trabajo sin GPU de gama alta para aplicaciones de escritorio.
- Telemetría y análisis de conversaciones: las etiquetas generadas por cláusula permiten medir tasas de resolución (`done`), tareas abandonadas (`todo`) y restricciones incumplidas en conjuntos de transcripciones en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente métricas sobre su propio conjunto de 52 conversaciones multi-turno con 246 anotaciones gold, con umbrales `done 0.10 / todo 0.95 / constraints 0.05`:

| Campo | Recall |
|---|---|
| done | 97,5 % (78/80) |
| todo | 92,3 % (36/39) |
| constraints | 89,0 % (113/127) |
| Total | 92,3 % (227/246) |

La precisión global comunicada es del 55,1 % y el número de cifras fabricadas es 0. Este equilibrio está declarado como una elección deliberada: se prefiere un falso positivo a un falso negativo, ya que el coste de perder una tarea pendiente o una restricción es mayor que el de conservar una entrada innecesaria, que después se recorta por longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: 3-5 GB en servicio con la base cuantizada a 4 bits y el adaptador cargado.
- Memoria del sistema: aproximadamente 8 GB de RAM en servicio permanente.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; funciona en tarjetas de gama de entrada con 8 GB.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM.
- Opciones de despliegue: carga directa con `transformers` y `peft` (ejemplo en la model card), o servicio local `tools/state_service.py` del repositorio LAser. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la operación es de clasificación por logits y no de generación de texto.
- Latencia y throughput: no disponibles de forma explícita; la model card destaca el coste reducido de una única pasada hacia delante por cláusula.

## Comparativa con modelos similares

No se conoce un modelo comparable publicado de clasificación de estado conversacional en tres binarios sobre base Gemma. Se compara con el modelo base y con adaptadores de la misma familia:

| Modelo | Tipo | Tamaño | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AUVR/sublaser-state-tag-v1 | Adaptador LoRA PEFT | ~110 MiB (sobre Gemma 4 E2B en 4 bits) | No disponible | Recall 92,3 % / precisión 55,1 % en conjunto propio | Apache 2.0 | Hugging Face + GitHub PTAVUR/LAser-public |
| AUVR failure-v2 | Adaptador LoRA PEFT | No disponible | No disponible | Clasificación de fallos en 7 clases; sin métricas publicadas en la ficha | No disponible | Repositorio LAser-public |
| google/gemma-4-E2B-it | Modelo base instruido | E2B (tamaño efectivo E2B; no disponible el total exacto) | No disponible | No disponible | Apache 2.0 | Hugging Face (Google) |

## Limitaciones y advertencias

- No es un modelo de chat y no se puede cargar de forma aislada: requiere `google/gemma-4-E2B-it` (preferiblemente la versión 4 bits de Unsloth) y el código de ensamblaje de LAser.
- La evaluación se realizó únicamente en chino; el autor declara que el inglés no se ha probado sistemáticamente.
- Cada cláusula se evalúa con solo 80 caracteres de contexto previo, por lo que las restricciones que solo se sostienen viendo varios turnos pueden escaparse.
- Cuando una cláusula contiene varias restricciones a la vez, el modelo tiende a extraer únicamente la más saliente.
- Sensibilidad a los umbrales: el valor 0.95 del umbral de `todo` es crítico; bajarlo satura la lista de pendientes y subirlo incrementa las omisiones.
- Riesgo de alucinación bajo en cifras (0 números fabricados en evaluación), pero la precisión del 55,1 % implica que aproximadamente una etiqueta de cada dos es un falso positivo.
- El conjunto de evaluación no se publica, por lo que las métricas no son verificables de forma independiente.
- La licencia Apache 2.0 del adaptador no modifica los términos del modelo base de Google ni la marca Gemma; la licencia MIT del código LAser no se extiende al adaptador ni al modelo base.
- Para uso en producción debe integrarse con la lógica de deduplicación, sobrescritura y recorte por longitud del repositorio; usarlo de forma aislada produce estado sin depurar.

## Enlaces

- Hugging Face: https://huggingface.co/AUVR/sublaser-state-tag-v1
- Repositorio principal de LAser: https://github.com/PTAVUR/LAser-public
- Issues y soporte: https://github.com/PTAVUR/LAser-public/issues
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base en 4 bits (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
