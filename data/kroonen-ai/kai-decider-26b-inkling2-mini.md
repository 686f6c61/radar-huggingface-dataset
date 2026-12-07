# kroonen-ai/kai-decider-26b-inkling2-mini

## Resumen

kai-decider-26b-inkling2-mini es un modelo de decisión desarrollado por kroonen-ai, un fine-tune de thinkingmachines/Inkling-2-Mini (revision fcd43a4) mediante LoRA y posterior fusión de pesos. No es un modelo generativo de texto: lee un estado (texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve, para cada opción, la probabilidad extraída de la distribución del siguiente token sobre las etiquetas de opción. Es decir, no escribe texto: produce distribuciones de probabilidad calibradas.

El modelo resuelve el problema de convertir un LLM generalista en un clasificador y decisor probabilístico con calibración explícita. Con 26.386.412.544 parámetros totales (26,4 mil millones) y un repositorio de 52,8 GB en safetensors, está pensado para integrarse en pipelines de decisión automatizada: enrutamiento, veredictos de política, gating de llamadas a herramientas y puntuaciones ordinales. Su relevancia actual radica en que expone una interfaz de decisión estandarizada (`decision.json` y `decision_template.jinja`) consumible desde `transformers` 5.26 o superior y desde `transformers serve` en el endpoint `POST /v1/systemone`.

La licencia es `muse-spark-open` (denominada "other" en Hugging Face), el idioma declarado es únicamente inglés y el pipeline es `text-classification`. El modelo se distribuye con temperaturas de calibración ajustadas por tipo de pregunta (`choice` 0,979; `noul` 0,882; `score` 1,07), lo que permite interpretar las salidas como probabilidades y no solo como puntuaciones relativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Inkling-2-Mini), fine-tune con LoRA fusionado; atencion `inkling2_relative_flex` en entrenamiento |
| Parametros totales | 26.386.412.544 (26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; el conjunto de test incluye filas de hasta 24.766 tokens y el entrenamiento usa secuencias empaquetadas de 8.192 tokens |
| Tipos de cuantizacion | no disponible en el repo principal; existe una version GGUF publicada por rob-x-ai |
| Idiomas soportados | ingles (`en`) |
| Licencia | muse-spark-open (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer sobre el que se aplica un fine-tune supervisado con LoRA de rango 64 y alpha 128 sobre las proyecciones de atención, durante 1 época con tasa de aprendizaje 0,0001 (coseno), secuencias empaquetadas de 8.192 tokens y recorte de gradiente a 1,0, sobre una única GPU H200. El adaptador se fusiona en los pesos base. La pérdida se calcula únicamente sobre el turno de respuesta, de modo que el modelo aprende a asignar masa de probabilidad a las etiquetas de opción en lugar de a generar texto libre. En evaluación se emplea la atención `inkling2_relative_flex` (la misma del entrenamiento), porque `transformers` ejecuta Inkling 2 solo con atención eager y su plano de puntuaciones no cabe en las filas de test más largas.

Los datos de entrenamiento son 117.870 filas publicadas como kroonen-ai/kai-decider-data, organizadas en seis familias: `typed_public` (30.000 filas recastadas de anotaciones de 420 datasets públicos, solo filas de uso comercial), `policy_verdict` (23.999 filas con veredictos bajo una política escrita en el estado, incluyendo pares de intercambio de política), `tool_gating` (23.998 filas de gating de llamadas a herramientas), `routing` (20.000 filas de enrutamiento con tabla en el estado, con cerca del 10% de intenciones no vistas en entrenamiento), `typed` (13.879 filas etiquetadas por construcción) y `policy_severity` (5.994 filas de severidad ordinal de niveles 2 a 10). Cada etiqueta proviene de la anotación gold del dataset o de la construcción de la fila, nunca del juicio de un modelo; el profesor (Muse Spark Open sobre Baseten) redacta el texto de los escenarios sintéticos según una especificación y una segunda llamada descarta los que no coinciden con ella. Se reservan 6.726 filas de test y 1.886 de calibración, separadas por grupo.

## Capacidades

- Decisión tipada: responde preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel más valor esperado).
- Hasta 255 opciones por pregunta, etiquetadas de A a Z y de AA a ZZ.
- Entrada de estado en texto plano o JSON estructurado.
- Salida puramente probabilística: no genera texto, lo que elimina el riesgo de alucinación textual en la respuesta.
- Calibración explícita por tipo de pregunta mediante temperaturas ajustadas sobre un split de calibración reservado.
- Gating de llamadas a herramientas: decidir ejecutar, corregir o bloquear una llamada propuesta, incluyendo instrucciones plantadas en resultados de herramientas y reglas de operador.
- Enrutamiento de mensajes a equipos o escalado, con tabla de enrutamiento en el estado.
- Veredictos de política con sensibilidad al cambio de política (mismo contenido, distinta política, distinto veredicto).
- Puntuación de severidad en escala ordinal.
- Integración con `transformers` 5.26+ vía pipeline `decision` y con `transformers serve` en `POST /v1/systemone`.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje y la tabla de equipos en el estado y devuelve la probabilidad de cada destino, incluida la opción de escalar; el 10% de intenciones no vistas en entrenamiento permite evaluar su robustez ante categorías nuevas.
- Veredicto de moderación bajo política: se inyecta la política vigente en el estado y el modelo devuelve la probabilidad de "flagged" o "allowed"; los pares de intercambio de política del entrenamiento permiten auditar que el modelo responde a la política y no solo al contenido.
- Gating de llamadas a herramientas en agentes: antes de ejecutar una llamada propuesta por un LLM, el modelo decide entre ejecutar, corregir o bloquear, detectando errores de argumentos, llamadas fuera de tarea e instrucciones inyectadas en resultados de herramientas.
- Triaje financiero: con un estado JSON de factura (proveedor, importe, pagado, vencimiento) el modelo devuelve la probabilidad de estado (`paid`, `overdue`, `draft`), la probabilidad de alertar a finanzas y una puntuación de urgencia con valor esperado.
- Puntuación de severidad en contenido: para colas de revisión, el modelo devuelve la distribución sobre niveles ordinales 2 a 10, útil para priorizar revisiones humanas por valor esperado en lugar de por umbral binario.
- Clasificación probabilística en pipelines de decisión existentes: al exponer una API de decisión estandarizada (`POST /v1/systemone`), puede sustituir clasificadores ad hoc en sistemas que necesiten probabilidades calibradas (ECE 0,0076 en el test in-distribution) para umbrales y costes asimétricos.
- Decisión con contexto largo: filas de hasta 24.766 tokens en el conjunto de test indican capacidad de manejar estados extensos (políticas largas, historiales) sin truncar.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test reservado (6.726 filas, in-distribution para este modelo):

| Metrica | Valor |
|---|---|
| Decision score | 81,7 |
| Micro accuracy | 86,0% |
| Error de calibración (ECE) | 0,0076 |

Resultados en benchmarks públicos de decisión, puntuados con el scorer propio de cada benchmark, una petición por caso y las temperaturas calibradas:

| Benchmark | Items | Score | Otras metricas | Posicion |
|---|---:|---|---|---|
| Typed Decisions (test, zero-shot) | 2.000 decisiones | accuracy 0,717 | KL 0,364; Brier 0,1 (dato truncado en la informacion disponible) | no disponible (tabla truncada) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks generativos, coherente con que el modelo no genera texto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 52,8 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB.
- GPU recomendadas: H200 (la usada en entrenamiento y evaluación), A100 80 GB, H100 80 GB.
- En GPU de consumo: no cabe en bfloat16 en una RTX 4090 (24 GB). Requiere cuantización, disponible a través del repositorio GGUF de rob-x-ai para Ollama y llama.cpp; el nivel de cuantización concreto no está disponible en la información proporcionada.
- Opciones de despliegue: pipeline `decision` de `transformers` 5.26+, `transformers serve` (endpoint `POST /v1/systemone`), llama.cpp y Ollama mediante el GGUF, y el runtime Halo (`halo:hopper-1.3.0`) para la atención `inkling2_relative_flex`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini | 26,4 mil millones | no disponible (test hasta 24.766 tokens) | Decision probabilistica tipada | muse-spark-open | Hugging Face (safetensors y GGUF) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base multimodal image-text-to-text | no disponible | Hugging Face |
| Clasificadores supervisados dedicados (p. ej. BERT fine-tune) | 0,1-0,3 mil millones | 512 tokens tipico | Clasificacion binaria/multiclase | variable | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte de otros idiomas, por lo que su uso en castellano u otras lenguas no está validado.
- No genera texto: no sirve como modelo conversacional ni para tareas generativas; su salida es exclusivamente distribuciones sobre etiquetas.
- Las probabilidades calibradas lo están sobre un split de calibración concreto; la calibración puede degradarse fuera de la distribución de entrenamiento (el propio autor señala que el test es in-distribution).
- Riesgo de sesgo heredado de los datasets de origen (civil_comments, measuring-hate-speech, Aegis, etc.) y del modelo base.
- Riesgo de alucinación de etiqueta: al leer la distribución del siguiente token, opciones mal formuladas o ambiguas pueden recibir masa de probabilidad indebida; conviene validar los criterios de cada pregunta.
- Restricciones de licencia: `muse-spark-open` es una licencia propia; deben revisarse sus términos antes de uso comercial, ya que no es una licencia OSI estándar.
- Dependencia de `transformers` 5.26 o superior y de la atención `inkling2_relative_flex` para contextos largos; con atención eager el modelo no procesa las filas más largas.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validación externa prácticamente inexistente.
- Repositorio de 52,8 GB: coste de almacenamiento y despliegue elevado para un modelo de clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Version GGUF (Ollama y llama.cpp): https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- Repositorio Halo: https://github.com/whitecircle/halo
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Benchmark Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
