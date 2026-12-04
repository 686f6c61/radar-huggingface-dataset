# kami-Rifer/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 es un fine-tune por edición de pesos (abliteration) del modelo multimodal DeepSeek-V4.1-Flash-1017 de DeepSeek, publicado por el usuario kami-Rifer (con créditos a @dealignai en la model card). El objetivo declarado es eliminar el comportamiento de rechazo del modelo base manteniendo intactas todas las capacidades originales: visión, vídeo, niveles de esfuerzo de razonamiento, tool calling, decodificación especulativa DSpark y contexto nativo de 1M de tokens.

Se distribuye en precisión nativa FP8 (e4m3) con escalas de bloque ue8m0 y expertos MoE en FP4, en 48 shards de safetensors, con un total de 763.205.315.794 parámetros según los metadatos del repositorio (510,3 GB). La arquitectura es un transformer MoE de 40 capas; el número de parámetros activos no se detalla en la información disponible.

Su relevancia es doble: por un lado sirve como referencia de despliegue de un modelo de escala frontera en FP8 nativo con contexto de un millón de tokens; por otro, ilustra las prácticas de la comunidad de abliteration, que aquí se aplica a nivel de pesos sin plantillas Jinja modificadas, sin system prompts inyectados, sin LoRA y sin reentrenamiento. La licencia es MIT, aunque el acceso está condicionado a un gate que exige confirmar mayoría de edad y aceptar responsabilidad sobre las salidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas (deepseek_v41), multimodal imagen + vídeo |
| Parámetros totales | 763.205.315.794 (763,2 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | FP8 nativo (e4m3) con escalas de bloque ue8m0; expertos MoE en FP4; existe una variante hermana EXL3 de 2,9 bpw |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | MIT (con gate de acceso: 18+, uso legal y responsabilidad sobre las salidas) |
| Formato de pesos | safetensors (48 shards), FP8 e4m3 + ue8m0, FP4 en expertos; compatible byte a byte con el motor `inference/` upstream |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 40 capas, en la línea `deepseek_v41` del modelo base DeepSeek-V4.1-Flash-1017. Los pesos se almacenan en FP8 nativo (e4m3fn) con escalas de bloque ue8m0 y expertos en FP4, el mismo formato que distribuye DeepSeek, lo que permite cargarlo con el motor de inferencia de referencia sin cambios de código más allá de los que ya requiere el modelo base. Incluye decodificación especulativa DSpark y soporte multimodal de imagen y vídeo.

No se ha realizado ningún entrenamiento nuevo: no hay SFT, RLHF, DPO ni ajuste de preferencias. La modificación es exclusivamente a nivel de pesos (abliteration) aplicada sobre el checkpoint FP8 nativo, sin cambios en el tokenizador ni en la plantilla de chat. La model card advierte que cuantizar directamente este checkpoint a bits bajos acumula el error de cuantización sobre la edición de abliteration y puede degradar el cumplimiento; para releases de baja precisión recomienda rehacer el pipeline de abliteration en la precisión objetivo, como se hizo en la variante EXL3 de 2,9 bpw.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Comprensión de imagen y vídeo (pipeline `image-text-to-text`).
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M de tokens para documentos extensos y conversaciones multi-turno.
- Multilingüe en inglés, chino, español, francés, ruso, italiano y tailandés.
- Decodificación especulativa DSpark para acelerar la generación.
- Comportamiento sin rechazo sobre las categorías de peticiones que el modelo base declinaba, conservando el resto de capacidades upstream.
- Muestreo recomendado por el autor: `temperature=1.0`, `top_p=1.0`, `max_tokens ≥ 256K` para razonamiento intensivo.

## Casos de uso

- Análisis de documentación técnica extensa: con 1M de tokens de contexto se puede cargar un repositorio completo o un conjunto de especificaciones y hacer preguntas cruzadas sin trocear el material.
- Atención al cliente multi-turno: el contexto largo permite mantener historiales de conversación prolongados y adjuntar capturas o vídeos del problema del usuario gracias al soporte multimodal.
- Automatización de agentes con herramientas: el tool calling y el razonamiento multi-paso permiten encadenar llamadas a APIs, consultas a bases de datos y acciones sobre sistemas externos en flujos de trabajo autónomos.
- Generación y revisión de código en pipelines: puede integrarse como paso de revisión o generación en CI/CD, con razonamiento en nivel `high` o `max` para tareas complejas y `low` para tareas rápidas.
- Procesamiento de vídeo para moderación o catalogación: el soporte nativo de vídeo permite describir, etiquetar o extraer información de clips sin pipelines externos de visión.
- Investigación sobre alineación y seguridad: al ser una versión abliterated con linaje documentado, sirve para estudiar el efecto de la edición de pesos sobre el comportamiento de rechazo comparándolo con el base.
- Asistencia multilingüe en soporte y localización: cubre siete idiomas, incluidos español, francés, italiano y tailandés, para traducción, resumen y generación en cada uno de ellos.
- Extracción de información de expedientes largos: contratos, informes o historiales que superan la ventana de modelos convencionales se pueden procesar en una sola pasada.

## Benchmarks y rendimiento

La model card incluye una evaluación interna de MMLU en modo logit (57 materias × 20 preguntas, 1140 en total), con prompt idéntico, modo chat sin razonamiento, greedy T=0 y argmax del primer token. La ejecución del bundle se hizo con el motor upstream `inference/` en 4×H200 (TP4); la del base, contra la API oficial de DeepSeek sirviendo los mismos pesos 1017. El texto disponible se interrumpe antes de completar la tabla, por lo que solo se puede reproducir el dato del base.

| Modelo | MMLU-20×57 | Δ vs base |
|---|---:|---:|
| DeepSeek-V4.1-Flash-1017 base (API oficial) | 87,63 % (999/1140) | — |
| DeepSeek-V4.1-Flash-1017 UNCENSORED FP8 (este repo) | no disponible (dato truncado en la información) | no disponible |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en disco; se necesita al menos ese espacio libre más margen para caché y tokenizador.
- Con 763,2 mil millones de parámetros en FP8, la inferencia requiere del orden de 763 GB solo para pesos, más KV cache; no cabe en ninguna GPU de consumo.
- Despliegue de referencia: 4×H200 con tensor parallelism 4 (TP4), según la evaluación interna del autor.
- Alternativas de mayor capacidad: nodos de 8×H100 80 GB o 8×H200; el ajuste exacto depende del motor y del paralelismo elegido.
- No es viable en RTX 4090 ni en GPUs de consumo; las variantes de baja precisión (EXL3 2,9 bpw) reducen el requisito pero siguen fuera del rango de una sola GPU consumer.
- Motor recomendado: el `inference/` de referencia de DeepSeek, que carga el formato byte a byte. Para otras opciones (vLLM, TGI, llama.cpp) no hay confirmación en la información disponible de soporte del formato FP8 + FP4 de este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 (este) | 763,2 mil M | 1M | Texto, imagen, vídeo | MIT con gate | Abliterated, FP8 nativo |
| DeepSeek-V4.1-Flash-1017 (base) | 763,2 mil M | 1M | Texto, imagen, vídeo | no disponible en la información | Modelo original de DeepSeek |
| DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED | no disponible | 1M | Texto, imagen, vídeo | no disponible en la información | Variante hermana en EXL3 2,9 bpw, abliteration rehecha en esa precisión |
| DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8 | 763,2 mil M | 1M | Texto, imagen, vídeo | MIT con gate | Alias exacto de este repositorio |

No se dispone de datos de benchmarks del base ni de las variantes hermanas más allá del MMLU parcial citado, por lo que la comparación de rendimiento queda limitada.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ilegal o sexualmente explícito; el gate exige ser mayor de edad y asumir la responsabilidad de las salidas.
- Riesgo de alucinación inherente a los modelos de gran escala; no hay evaluaciones publicadas de factualidad en la información disponible.
- La tabla de benchmarks está truncada: no se puede confirmar el impacto de la edición sobre MMLU ni sobre otras capacidades.
- Cuantizar este checkpoint a bits bajos de forma ingenua degrada la calidad y puede reintroducir rechazos; el autor recomienda rehacer el pipeline en la precisión objetivo.
- El acceso está condicionado a aprobación discrecional del propietario del repositorio, lo que puede afectar a la reproducibilidad y al uso en producción.
- La licencia MIT permite uso comercial, pero la model card pide atribución explícita si se redistribuye, cuantiza, ajusta o publica sobre el modelo.
- Solo se declaran siete idiomas; el rendimiento fuera de ellos no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.
- El despliegue requiere hardware de centro de datos (múltiples H100/H200); no hay soporte confirmado en motores de inferencia alternativos al de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kami-Rifer/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Alias del mismo repositorio: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8
- Variante EXL3 2,9 bpw: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED
- Twitter del autor de la edición: https://twitter.com/dealignai
- Twitter del proveedor de cómputo: https://twitter.com/jordanschenck
- Apoyo al desarrollo: https://ko-fi.com/dealignai
