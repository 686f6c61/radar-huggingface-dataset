# kroonen-ai/kai-decider-26b-inkling2-mini

## Resumen

kai-decider-26b-inkling2-mini es un modelo de decisión derivado de thinkingmachines/Inkling-2-Mini (revisión `fcd43a4`), afinado mediante LoRA y publicado por kroonen-ai. A diferencia de un modelo generativo convencional, no escribe texto: lee un estado (texto o JSON) junto con una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve, para cada opción de cada pregunta, la probabilidad extraída de la distribución del siguiente token sobre las etiquetas de las opciones. Las opciones se etiquetan de A a Z y luego AA a ZZ, hasta 255 por pregunta.

El modelo está pensado para tareas de clasificación y enrutado con salida probabilística calibrada: `decision.json` almacena una temperatura por tipo de pregunta (`choice` 0,979, `noul` 0,882, `score` 1,07), ajustada sobre una partición de calibración reservada. Se distribuye con licencia `muse-spark-open` (etiqueta `other` en Hugging Face) y soporte únicamente para inglés. Su relevancia actual radica en que ofrece una interfaz de decisión estructurada y calibrada sobre un modelo base de 26b, integrable en pipelines de agentes, moderación y enrutado sin necesidad de parsear texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base thinkingmachines/Inkling-2-Mini, tag `inkling2_loop`); no se detalla la arquitectura interna |
| Parametros totales | 26b (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el empaquetado de entrenamiento usa 8.192 tokens) |
| Tipos de cuantizacion | bfloat16 (referencia), GGUF (llama.cpp/Ollama), MLX 4-bit y MLX 8-bit |
| Idiomas soportados | inglés (`en`) |
| Licencia | `muse-spark-open` (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, revisión `fcd43a4`, y se afina con LoRA (r 64, alpha 128 sobre las proyecciones de atención), 1 época, tasa de aprendizaje 0,0001 con decaimiento coseno y empaquetado de secuencias de 8.192 tokens. La pérdida se calcula únicamente sobre el turno de respuesta. El adaptador se fusiona en el checkpoint final. La inferencia no genera texto: se lee la distribución del siguiente token sobre las etiquetas de opciones (A–Z, AA–ZZ, hasta 255), lo que convierte al modelo en un clasificador probabilístico de opciones tipadas.

El conjunto de entrenamiento contiene 117.870 filas repartidas en seis familias: `typed_public` (30.000 filas, decisiones tipadas recastadas de anotaciones de 420 datasets públicos), `policy_verdict` (23.999 filas, veredictos de política con pares de intercambio de política), `tool_gating` (23.998 filas, decisión de ejecutar, corregir o bloquear una llamada a herramienta), `routing` (20.000 filas, enrutado a equipos con ~10 % de intenciones no vistas en entrenamiento), `typed` (13.879 filas sintéticas etiquetadas por construcción) y `policy_severity` (5.994 filas, severidad ordinal de 2 a 10). Todas las etiquetas provienen de anotación gold o de construcción, no de juicios de un modelo. El profesor Muse Spark Open (Baseten) redacta los escenarios sintéticos a partir de una especificación y una segunda llamada descarta los que no coinciden con ella. Se reservan 6.726 filas de test y 1.886 de calibración, divididas por grupo, con tipos de escenario e intenciones no vistos en entrenamiento.

## Capacidades

- Decisiones tipadas con salida probabilística: `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Hasta 255 opciones por pregunta, etiquetadas de A a Z y de AA a ZZ.
- Entrada en texto libre o en JSON estructurado, con la política o tabla de enrutado embebida en el estado.
- Veredictos de política con pares de intercambio de política (mismo contenido, distinta política).
- Gating de llamadas a herramientas: ejecutar, corregir o bloquear, incluyendo detección de instrucciones plantadas en resultados de herramientas.
- Enrutado de mensajes a equipos o escalado, con ~10 % de intenciones no vistas en entrenamiento.
- Severidad en escala ordinal de 2 a 10.
- Calibración de probabilidades por tipo de pregunta mediante temperaturas ajustadas en una partición reservada.
- No genera texto libre; no se documentan capacidades de visión, audio ni razonamiento multi-paso autónomo, pese a que el tag de pipeline incluya `image-text-to-text`.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el mensaje y la tabla de enrutado en el estado y devuelve la probabilidad de cada equipo o de escalado; el ~10 % de intenciones no vistas en entrenamiento lo hace adecuado para colas con tráfico abierto.
- Moderación de contenido con política variable: los pares de intercambio de política permiten aplicar una política escrita en el estado y obtener la probabilidad de "flagged" sin reentrenar.
- Gating de agentes basados en herramientas: antes de ejecutar una llamada propuesta, el modelo puntúa si debe ejecutarse, corregirse o bloquearse, incluyendo llamadas con instrucciones inyectadas en resultados de herramientas.
- Priorización de facturas y alertas financieras: con un estado JSON (proveedor, importe, vencimiento, pagado), las preguntas `choice`, `noul` y `score` devuelven estado, necesidad de alerta y urgencia esperada.
- Triaje de severidad en plataformas de contenido: la salida `score` con niveles ordinales 2–10 y valor esperado permite ordenar la cola de revisión humana.
- Clasificación de alta cardinalidad: hasta 255 opciones por pregunta lo hacen apto para taxonomías de intenciones o categorías amplias donde un clasificador clásico requeriría salida estructurada adicional.
- Calibración de umbrales en producción: al estar calibradas las probabilidades, los umbrales de aceptación o derivación a humano se pueden fijar por tipo de pregunta sin recalibrar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de una partición de test de 6.726 filas y de calibración de 1.886 filas, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- El tamaño del repo es de 52,8 GB, coherente con pesos en bfloat16 de un modelo de 26b; la VRAM de inferencia en bfloat16 se estima en torno a 55–60 GB, aunque no se publica una cifra oficial.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se documentan requisitos exactos.
- En consumer GPU: las variantes GGUF (llama.cpp/Ollama) y MLX 4-bit/8-bit permiten ejecución en Apple silicon y en GPUs NVIDIA de consumo, sin cifras de VRAM publicadas.
- Despliegue: `transformers` 5.26 o posterior (que lee `decision.json` y `decision_template.jinja`), `transformers serve` con el endpoint `POST /v1/systemone`, Ollama (`ollama pull kroonen-ai/kai-decider-26b-inkling2-mini`), llama.cpp (GGUF de rob-x-ai) y MLX en Apple silicon. vLLM 0.35.0 y SGLang 1.0.0 no cargan todavía este checkpoint (comprobado por el autor).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini | 26b (no verificado) | no disponible | Decisión tipada calibrada (choice/noul/score) | muse-spark-open | HF, Ollama, GGUF, MLX |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base generativo | no disponible | HF |
| Clasificadores de texto clásicos (p. ej. basados en BERT) | típicamente <1b | típicamente 512 tokens | Clasificación de etiqueta única | variable | amplia |

No se dispone de datos de rendimiento del modelo base ni de alternativas de decisión tipada comparables en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- No genera texto: cualquier caso de uso que requiera explicaciones o salida libre queda fuera de su diseño.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades dependen de la calidad de las etiquetas de opción y de la formulación de los criterios; no se publican métricas de calibración en test.
- La licencia `muse-spark-open` (etiqueta `other`) impone condiciones que deben revisarse antes de uso comercial; el enlace a la licencia está en el repo.
- La longitud de contexto no está documentada; el empaquetado de entrenamiento a 8.192 tokens no garantiza ese límite en inferencia.
- El recuento de parámetros del nombre (26b) no está verificado y no debe usarse para estimar VRAM.
- vLLM 0.35.0 y SGLang 1.0.0 no cargan el checkpoint; en NVIDIA hay que usar Ollama o llama.cpp.
- El modelo se publicó para la White Circle Halo Competition; su mantenimiento y soporte a largo plazo no están garantizados.
- El pipeline declarado en Hugging Face es `text-classification`, pero los tags incluyen `image-text-to-text`; no hay evidencia de capacidades de visión en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Writeup: https://huggingface.co/spaces/kroonen-ai/kai-decider-writeup-inkling2-mini
- Código (rama `ft-inkling`): https://github.com/rob-x-ai/halo/tree/ft-inkling/kai-decider
- Repositorio Halo: https://github.com/whitecircle/halo
- Ollama: https://ollama.com/kroonen-ai/kai-decider-26b-inkling2-mini
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit
