# kroonen-ai/kai-decider-31b-gemma4

## Resumen

kai-decider-31b-gemma4 es un modelo de decisión desarrollado por kroonen-ai, construido a partir de google/gemma-4-31B-it mediante un ajuste fino con LoRA y posterior fusión de pesos. A diferencia de un modelo conversacional, no genera texto libre: lee un estado (texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción de cada pregunta, extraida de la distribución del siguiente token sobre las etiquetas de las opciones. El resultado es una señal estructurada y calibrada, no una respuesta en lenguaje natural.

El modelo resuelve un problema concreto: convertir un LLM de 31.000 millones de parámetros en un cabezal de decisión probabilístico reutilizable para tareas de clasificación, enrutado, veredictos de política y gating de llamadas a herramientas. Con 117.870 filas de entrenamiento en seis familias de tareas y temperaturas de calibración por tipo de pregunta, ofrece probabilidades calibradas (ECE 0,0106 en el conjunto de test retenido) en lugar de etiquetas duras.

Es relevante para desarrolladores que necesitan integrar decisiones auditables en pipelines de producción: al devolver probabilidades en vez de texto, el modelo es más fácil de umbralizar, monitorizar y encadenar. Está publicado bajo licencia muse-spark-open, solo en inglés, y su uso requiere transformers 5.26 o superior para leer los ficheros `decision.json` y `decision_template.jinja`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de google/gemma-4-31B-it, con cabezal de decisión superpuesto |
| Parámetros totales | 31.273.086.512 |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; existe una versión GGUF publicada por un tercero (rob-x-ai/kai-decider-31b-gemma4-GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia "other", enlace en el repo) |
| Formato de pesos | safetensors (repo de 62,6 GB), GGUF en repo de terceros |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it en la revisión `842da37`, un transformer multimodal de 31.000 millones de parámetros. El ajuste se realizó con LoRA de rango 64 y alpha 128 sobre las proyecciones de atención y MLP, con una única época, learning rate 0,0001 con decaimiento coseno, secuencias empaquetadas de 8.192 tokens, clipping de gradiente a 1,0 y 8 GPUs B200. El adaptador se fusionó en los pesos base. La pérdida se calcula solo sobre el turno de respuesta.

Los datos de entrenamiento son 117.870 filas en seis familias (typed_public, policy_verdict, tool_gating, routing, typed, policy_severity), publicadas como kroonen-ai/kai-decider-data. Cada etiqueta procede de la anotación gold de un dataset público o de la construcción de la fila, nunca del juicio de un modelo. El teacher Muse Spark Open escribe el texto de los escenarios sintéticos a partir de una especificación, y una segunda llamada descarta los escenarios cuyo texto no coincide con su spec. Se retuvieron 6.726 filas de test y 1.886 de calibración, divididas por grupo y con tipos de escenario e intenciones no vistos en entrenamiento.

La innovación principal es la calibración por tipo de pregunta: `decision.json` guarda una temperatura por tipo (`choice` 1,02, `noul` 0,938, `score` 0,88), ajustada sobre un split de calibración retenido. El modelo admite hasta 255 opciones por pregunta, etiquetadas de A a Z y luego AA a ZZ.

## Capacidades

- Decisiones tipadas: preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Estados de entrada en texto o JSON, incluyendo tablas de enrutado y políticas escritas dentro del propio estado.
- Veredictos de política: marcar o no contenido bajo una política dada, con pares de intercambio de política que marcan el mismo contenido bajo una y lo permiten bajo otra.
- Gating de llamadas a herramientas: decidir ejecutar, corregir o bloquear una llamada propuesta, detectando errores de argumentos, llamadas fuera de tarea e instrucciones inyectadas en resultados de herramientas.
- Enrutado de mensajes a equipos o escalado, con aproximadamente un 10% de intenciones que nunca aparecen en entrenamiento.
- Severidad ordinal en escalas de niveles 2 a 10.
- Salida probabilística calibrada, apta para umbralización y agregación.
- No genera texto libre: la salida es siempre una distribución sobre opciones.
- Soporte de servicio vía `transformers serve` en `POST /v1/systemone`.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el mensaje y la tabla de equipos en el estado y devuelve la probabilidad de cada equipo destino, lo que permite umbralizar el escalado a un humano cuando la confianza es baja.
- Moderación de contenido con política configurable: usando veredictos de política, el mismo contenido puede evaluarse bajo distintas políticas sin reentrenar, útil para equipos que operan en varias jurisdicciones.
- Gating de llamadas a herramientas en agentes: antes de ejecutar una llamada generada por un LLM, el modelo decide si ejecutarla, corregirla o bloquearla, detectando argumentos erróneos e inyecciones en resultados de herramientas.
- Validación de facturas y estados financieros: a partir de un estado JSON con datos de factura, devuelve la probabilidad de estado (pagada, vencida, borrador) y una puntuación de urgencia con valor esperado.
- Triaje de severidad en colas de revisión: con la escala ordinal de 2 a 10, prioriza casos según severidad estimada y su incertidumbre asociada.
- Clasificación por lotes con probabilidades auditables: al no generar texto, el coste por decisión es menor y la salida es directamente agregable en dashboards y sistemas de alerta.
- Enrutado de intenciones en asistentes de banca: el modelo se entrenó con datos de banking77 y clinc_oos, adecuado para clasificar consultas financieras con probabilidad por categoría.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (6.726 filas), según la model card:

| Métrica | Ejecución propia | Imagen pública Halo (H200) |
|---|---|---|
| Decision score | 84,01 | 84,17 |
| Exactitud micro | 88,2% | 88,27% |
| Error de calibración (ECE) | 0,0106 | 0,0091 |

La model card indica que 50 filas de test caen en un casi-empate en los logits bf16 y cambian entre ambas ejecuciones, por lo que cada cifra mostrada es la menos favorable de las dos. El conjunto de test es in-distribution para este modelo. La model card menciona benchmarks de decisión públicos puntuados con el scorer propio de cada benchmark, pero la tabla correspondiente no está completa en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,6 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- GPU recomendadas: H100, H200, A100 de 80 GB; el entrenamiento se realizó en 8 B200.
- No cabe en GPUs de consumo en bf16; la versión GGUF de terceros (rob-x-ai/kai-decider-31b-gemma4-GGUF) permite cuantización para llama.cpp y Ollama, aunque no se especifican los niveles disponibles.
- Opciones de despliegue: transformers 5.26 o superior con `pipeline("decision")`, `transformers serve` en `POST /v1/systemone`, y llama.cpp u Ollama mediante la versión GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4 | 31,3 B | no disponible | Decisión probabilística tipada sobre gemma-4-31B-it | muse-spark-open | Hugging Face, GGUF de terceros |
| google/gemma-4-31B-it (base) | 31 B | no disponible | Generación multimodal image-text-to-text | licencia de Gemma | Hugging Face |
| Modelos de clasificación dedicados (p. ej. BERT) | 0,1-0,3 B | 512 tokens típicamente | Clasificación supervisada de etiqueta única | variable | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos de decisión calibrados sobre LLM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- No genera texto: no puede usarse como modelo conversacional ni para resúmenes o generación libre.
- El conjunto de test es in-distribution; el rendimiento fuera de las seis familias de tareas entrenadas no está caracterizado.
- La licencia muse-spark-open es "other" y debe revisarse antes de uso comercial; no se detallan sus restricciones en la información disponible.
- El pipeline `decision` requiere transformers 5.26 o superior; cargar el modelo con `pipeline("decision", model=...)` sin pasar el modelo construye un cabezal sin entrenar.
- Riesgo de alucinación no aplica en el sentido habitual (no hay texto generado), pero las probabilidades pueden ser poco fiables en estados malformados o en tipos de pregunta no vistos.
- Sesgos conocidos: no documentados en la información proporcionada; los datasets de origen (civil_comments, measuring-hate-speech, Aegis) pueden introducir sesgos propios.
- El límite de 255 opciones por pregunta y el etiquetado A-Z, AA-ZZ restringen la granularidad de las decisiones.
- La versión GGUF es mantenida por un tercero (rob-x-ai) y no está verificada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Versión GGUF de terceros: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Licencia muse-spark-open: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio Halo: https://github.com/whitecircle/halo
