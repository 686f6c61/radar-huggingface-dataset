# kroonen-ai/kai-decider-26b-inkling2-mini

## Resumen

kai-decider-26b-inkling2-mini es un modelo de decisión desarrollado por kroonen-ai, construido como un fine-tuning con LoRA del modelo base thinkingmachines/Inkling-2-Mini (revision fcd43a4). No es un generador de texto: lee un estado (texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción de cada pregunta, extraída de la distribución del siguiente token sobre las etiquetas de las opciones. El modelo no escribe texto en la respuesta.

El modelo tiene 26.386.412.544 parámetros (unos 26,4 mil millones) y se distribuye en formato safetensors con un repositorio de 52,8 GB. Su propósito es convertir un LLM en un clasificador de decisiones calibrado: en lugar de generar una respuesta en lenguaje natural, produce probabilidades calibradas por tipo de pregunta (temperaturas `choice` 0,979, `noul` 0,882, `score` 1,07, ajustadas sobre un split de calibración reservado).

Es relevante porque aborda un problema práctico en producción: obtener decisiones estructuradas y calibradas (veredictos de política, gating de llamadas a herramientas, enrutado, severidad) a partir de estados JSON, con hasta 255 opciones por pregunta y etiquetas A–Z y AA–ZZ. Fue creado para la White Circle Halo Competition y se distribuye bajo la licencia muse-spark-open.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA del base thinkingmachines/Inkling-2-Mini; tag de arquitectura inkling2_loop) |
| Parametros totales | 26.386.412.544 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con secuencias empaquetadas de 8.192 tokens) |
| Tipos de cuantizacion | bfloat16 (repositorio principal); GGUF (Ollama/llama.cpp); MLX 4-bit y 8-bit |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors (transformers); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini (tag de arquitectura `inkling2_loop`) y se obtiene mediante supervised fine-tuning con LoRA de rango 64 y alpha 128 sobre las proyecciones de atención, 1 época con learning rate 0,0001 (coseno), secuencias empaquetadas de 8.192 tokens y gradient clipping a 1,0, sobre una única GPU H200. La pérdida se calcula solo sobre el turno de respuesta. El adaptador se fusiona en los pesos base. La inferencia se realiza leyendo la distribución del siguiente token sobre las etiquetas de las opciones, con una temperatura de calibración por tipo de pregunta almacenada en `decision.json`.

El entrenamiento usó 117.870 filas en seis familias, publicadas en el dataset kroonen-ai/kai-decider-data. Cada etiqueta proviene de la anotación gold de un dataset o de construcción (el código que genera la fila fija su etiqueta); ninguna es el juicio de un modelo. Las familias son: typed_public (30.000 filas, recast de anotaciones de datasets públicos con opciones hasta 255), policy_verdict (23.999, veredictos bajo política con pares de intercambio de política), tool_gating (23.998, gating de llamadas a herramientas), routing (20.000, enrutado a equipos o escalado, con ~10% de intenciones no vistas en entrenamiento), typed (13.879) y policy_severity (5.994, escala ordinal de niveles 2 a 10). El teacher, Muse Spark Open sobre Baseten, escribe el texto de los escenarios sintéticos según una especificación y una segunda llamada descarta escenarios cuyo texto no coincide con la especificación. Se reservaron 6.726 filas de test y 1.886 de calibración, divididas por grupo, con tipos de escenario e intenciones no vistos en entrenamiento.

## Capacidades

- Decisiones tipadas: responde preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Hasta 255 opciones por pregunta, etiquetadas de A a Z y de AA a ZZ.
- Procesa estados en texto o JSON.
- Probabilidades calibradas por tipo de pregunta mediante temperaturas ajustadas.
- Gating de llamadas a herramientas: decidir si ejecutar, corregir o bloquear una llamada propuesta (errores de argumentos, llamadas fuera de tarea, instrucciones inyectadas en resultados de herramientas, reglas de operador).
- Enrutado de mensajes a equipos o escalado, con la tabla de enrutado en el estado.
- Veredictos de política (flagged o no) con intercambio de política, y severidad en escala ordinal de 2 a 10.
- No genera texto: la respuesta es siempre una distribución de probabilidad.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio ni tool calling generativo; el modelo es un clasificador de decisiones, no un agente.

## Casos de uso

- Veredicto de moderación bajo política: dado un contenido y una política escrita en el estado, el modelo devuelve la probabilidad de que se marque; los pares de intercambio de política permiten evaluar el mismo contenido bajo reglas distintas, útil para auditar sistemas de moderación.
- Gating de llamadas a herramientas en agentes: antes de ejecutar una llamada propuesta por un LLM, el modelo decide si ejecutarla, corregirla o bloquearla, detectando errores de argumentos e instrucciones inyectadas en resultados de herramientas.
- Enrutado de tickets de soporte: con la tabla de enrutado en el estado, el modelo asigna un mensaje al equipo adecuado o decide escalar, incluso con intenciones no vistas en entrenamiento (~10% del conjunto de routing).
- Priorización de facturas y alertas financieras: el ejemplo de la model card muestra un estado JSON de factura con preguntas `choice` (estado), `noul` (alertar a finanzas) y `score` (urgencia), devolviendo probabilidades y valor esperado para priorizar colas de trabajo.
- Clasificación de severidad en contenido dañino: con una escala ordinal de 2 a 10, el modelo produce la probabilidad por nivel y el valor esperado, adecuado para colas de revisión con umbrales configurables.
- Extracción de decisiones estructuradas en pipelines: integrado vía `transformers` 5.26 o superior (pipeline "decision" o `POST /v1/systemone` con `transformers serve`), permite sustituir clasificadores ad hoc por un único modelo calibrado sobre estados JSON.
- Evaluación de calibración en investigación: las temperaturas por tipo de pregunta y el split de calibración reservado permiten estudiar la fiabilidad de las probabilidades en decisiones de producción.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado de 6.726 filas, comparados con el modelo base:

| Metrica | kai-decider-26b-inkling2-mini | Base (Inkling-2-Mini) |
|---|---|---|
| Decision score | 81,79 | 73,56 |
| Micro accuracy | 86,1% | 78,0% |
| Calibración | no disponible (dato truncado en la model card) | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 53 GB para los pesos (repositorio de 52,8 GB), más overhead de activaciones y KV cache; se recomienda GPU con 80 GB (A100, H100, H200) para bfloat16.
- Cuantizaciones GGUF para Ollama y llama.cpp: permiten ejecución en CPU, Apple silicon y GPUs NVIDIA con requisitos de VRAM menores según el nivel de cuantización (no se detallan tamaños por cuantización en la información disponible).
- MLX 4-bit y 8-bit para Apple silicon (repositorios rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit y -MLX-8bit).
- Cabe en GPU de consumo solo mediante cuantización (GGUF o MLX); no se especifican modelos concretos de GPU de consumo ni VRAM exacta.
- Despliegue: transformers 5.26 o superior (pipeline "decision", `transformers serve` con `POST /v1/systemone`), Ollama, llama.cpp, MLX. vLLM 0.35.0 y SGLang 1.0.0 no cargan este checkpoint (comprobado por el autor); en GPUs NVIDIA se recomienda Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini | 26,4 B | no disponible | Modelo de decisión calibrado (choice/noul/score) | muse-spark-open | Hugging Face, Ollama, GGUF, MLX |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | LLM generativo multimodal (image-text-to-text) | no disponible | Hugging Face |
| Clasificadores BERT/RoBERTa ajustados | ~0,1–0,4 B | 512 tokens típicamente | Clasificación de texto supervisada | MIT/Apache-2.0 habitualmente | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (modelos de decisión calibrados) en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- No genera texto: no sirve para tareas generativas, resumen, diálogo ni código.
- Riesgo de alucinación estructural: las probabilidades se leen de la distribución del siguiente token sobre etiquetas; si el estado o las instrucciones son ambiguos, la distribución puede no reflejar la incertidumbre real.
- La calibración se ajustó sobre un split reservado concreto; puede degradarse con distribuciones de entrada distintas a las del entrenamiento.
- El 10% de intenciones del conjunto de routing no aparecen en entrenamiento; el rendimiento en intenciones totalmente nuevas no está cuantificado en la información disponible.
- Licencia muse-spark-open (license: other): es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de uso comercial; no se detallan restricciones en la información proporcionada.
- vLLM 0.35.0 y SGLang 1.0.0 no cargan el checkpoint, lo que limita el despliegue en esos servidores de alto rendimiento.
- Requiere transformers 5.26 o superior para leer `decision.json` y `decision_template.jinja`.
- Sesgos conocidos: no documentados en la información disponible; los datos de policy_verdict y policy_severity provienen de datasets de moderación que pueden incorporar sesgos de anotación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio Halo: https://github.com/whitecircle/halo
- Ollama: https://ollama.com/kroonen-ai/kai-decider-26b-inkling2-mini
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit
