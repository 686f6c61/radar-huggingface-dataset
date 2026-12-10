# kroonen-ai/kai-decider-26b-inkling2-mini

## Resumen

kai-decider-26b-inkling2-mini es un modelo de decisión desarrollado por kroonen-ai a partir de un ajuste fino (LoRA fusionado) de thinkingmachines/Inkling-2-Mini. No es un modelo generativo de texto al uso: lee un estado (texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones. No escribe texto libre. Está pensado para tareas de clasificación y toma de decisiones estructurada con salida probabilística calibrada.

El modelo se presenta en el marco de la White Circle Halo Competition y se construyó con la herramienta Halo. Su relevancia radica en el enfoque: en lugar de generar respuestas en lenguaje natural, expone directamente una distribución calibrada sobre opciones discretas (hasta 255 por pregunta), lo que lo hace adecuado para integrarse en pipelines de decisión automatizada donde se necesita una probabilidad accionable y no una cadena de texto.

Con 26.386.412.544 parámetros totales y un repositorio de 52,8 GB, el modelo se distribuye en formato safetensors para transformers y cuenta con conversiones a GGUF y MLX publicadas por terceros. La licencia es propietaria (muse-spark-open), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA fusionado de thinkingmachines/Inkling-2-Mini, tag `inkling2_loop`) |
| Parametros totales | 26.386.412.544 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (repositorio principal); GGUF (llama.cpp/Ollama); MLX 4-bit y 8-bit |
| Idiomas soportados | en |
| Licencia | muse-spark-open (propietaria, licencia `other`) |
| Formato de pesos | safetensors (transformers); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini (revisión `fcd43a4`) y se ajusta mediante LoRA con r 64 y alpha 128 sobre las proyecciones de atención, durante 1 época con tasa de aprendizaje 0,0001 (coseno), secuencias empaquetadas de 8.192 tokens y recorte de gradiente a 1,0, sobre una única GPU H200. El adaptador se fusiona en los pesos base. La pérdida se calcula únicamente sobre el turno de respuesta. La arquitectura subyacente es un transformer; el tag `inkling2_loop` sugiere una variante con bucle o iteración interna, aunque la model card no detalla esa innovación.

El entrenamiento usa 117.870 filas en seis familias de datos, publicadas como kroonen-ai/kai-decider-data: typed_public (30.000), policy_verdict (23.999), tool_gating (23.998), routing (20.000), typed (13.879) y policy_severity (5.994). Todas las etiquetas provienen de anotaciones gold de datasets públicos o de construcción (el código que genera la fila fija su etiqueta); ninguna es un juicio de modelo. El profesor Muse Spark Open escribe el texto de los escenarios sintéticos según una especificación y una segunda llamada descarta los escenarios cuyo texto no coincide con ella. Se reservan 6.726 filas de test y 1.886 de calibración, divididas por grupo, con tipos de escenario e intenciones que el entrenamiento no ve.

## Capacidades

- Toma de decisiones tipada: responde preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Salida probabilística calibrada: temperaturas por tipo de pregunta ajustadas en un split de calibración (`choice` 0,979, `noul` 0,882, `score` 1,07).
- Soporte de estados en texto y JSON.
- Hasta 255 opciones por pregunta, etiquetadas de A a Z y de AA a ZZ.
- Clasificación de contenido bajo políticas explícitas (policy_verdict) con pares de intercambio de política.
- Gating de llamadas a herramientas: ejecutar, corregir o bloquear una llamada propuesta, incluidas instrucciones plantadas en resultados de herramientas.
- Enrutamiento de mensajes a equipos o escalado, con tabla de enrutamiento en el estado.
- Puntuación de severidad en escala ordinal (niveles 2 a 10).
- Servicio HTTP vía `POST /v1/systemone` con `transformers serve`.
- No genera texto libre; no soporta visión ni audio pese al tag `image-text-to-text` del repo (la model card no lo describe).

## Casos de uso

- Gestión de facturas y cuentas por pagar: dado un estado JSON con proveedor, importe, estado de pago y vencimiento, devuelve la probabilidad de cada estado de la factura y la urgencia esperada, integrable en un flujo de aprobación automática.
- Moderación de contenido bajo política: el modelo evalúa si un texto debe marcarse según una política escrita en el estado, con pares de intercambio que permiten verificar que la decisión depende de la política y no del contenido.
- Gating de agentes y tool calling: antes de ejecutar una llamada propuesta por un LLM, el modelo devuelve la probabilidad de ejecutar, corregir o bloquear, detectando errores de argumentos, llamadas fuera de tarea e instrucciones inyectadas en resultados de herramientas.
- Enrutamiento de tickets y mensajes: con la tabla de equipos en el estado, asigna un mensaje al equipo correcto o escala, útil en mesas de ayuda con intenciones no vistas en entrenamiento.
- Priorización de alertas de seguridad: con la escala `score`, obtiene la probabilidad de cada nivel de severidad y el valor esperado, lo que permite ordenar colas de revisión por riesgo.
- Decisión con umbral calibrado: al estar calibrado (ECE 0,0076 en test), permite fijar umbrales de probabilidad para automatizar decisiones de bajo riesgo y derivar el resto a revisión humana.
- Clasificación estructurada en pipelines de datos: sustituye clasificadores ad hoc por un único modelo que acepta estados JSON y devuelve distribuciones sobre opciones, simplificando el mantenimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test retenido (6.726 filas):

| Metrica | Valor |
|---|---|
| Decision score | 81,7 |
| Micro accuracy | 86,0% |
| Calibration error (ECE) | 0,0076 |

No se han publicado en la informacion disponible comparaciones con otros modelos ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 53 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB.
- GPU recomendadas: H200 (usada en entrenamiento), H100 80 GB, A100 80 GB. En GPUs de 24 GB no cabe en bfloat16.
- Consumer GPU: solo mediante cuantización GGUF o MLX (4-bit/8-bit) en equipos con suficiente memoria unificada o VRAM; el repositorio principal no cabe en una RTX 4090 de 24 GB.
- Despliegue: transformers 5.26 o superior con pipeline `decision` y `transformers serve`; Ollama y llama.cpp (CPU, Apple silicon, NVIDIA) con los GGUF de rob-x-ai; MLX en Apple silicon con las conversiones 4-bit y 8-bit.
- vLLM 0.35.0 y SGLang 1.0.0 no cargan este checkpoint según la model card; en NVIDIA se recomienda Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini | 26,4B | no disponible | Decision probabilistica tipada | muse-spark-open (propietaria) | HF, Ollama, GGUF, MLX |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Modelo generativo multimodal | no disponible | HF |
| Clasificadores supervisados ad hoc | variable (mucho menor) | limitado | Clasificacion por etiqueta fija | variable | variable |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No genera texto: no sirve para tareas generativas, resumen, diálogo libre ni razonamiento en cadena visible.
- Riesgo de alucinación reducido en la forma (no inventa texto), pero las probabilidades pueden ser erróneas en estados o tipos de escenario fuera de la distribución de entrenamiento.
- El conjunto de test incluye tipos de escenario e intenciones no vistos en entrenamiento, pero el rendimiento en dominios muy distintos no está documentado.
- Licencia propietaria muse-spark-open: es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial; no es una licencia open source estándar.
- El tag `image-text-to-text` del repositorio no se corresponde con capacidades descritas en la model card; no asumir visión.
- vLLM y SGLang no lo cargan en las versiones indicadas, lo que limita el despliegue de alto throughput en producción.
- El modelo depende de transformers 5.26 o superior para leer `decision.json` y `decision_template.jinja`; versiones anteriores no funcionarán.
- Las conversiones GGUF y MLX son de terceros (rob-x-ai) y no están avaladas por el autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Herramienta Halo: https://github.com/whitecircle/halo
- Ollama: https://ollama.com/kroonen-ai/kai-decider-26b-inkling2-mini
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit
