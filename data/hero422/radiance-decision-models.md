# Hero422/radiance-decision-models

## Resumen

Radiance decision models es una colección de 13 modelos de decisión por readout (modelos que puntúan y eligen entre opciones en lugar de generar texto libre) convertidos al formato de contenedor `.rad` del runtime radiance, en cuantización IQ8R. La colección la publica el usuario Hero422 y agrupa cuatro familias de modelos de decisión: GLiDE (Fastino, 0.8B a 27B), PKU-KCL-Meteor-v1.5 (0.8B a 9B), Adjudex (newsbang, 4B a 27B) y pplx-decider (Perplexity AI, v1.3 y flash-v1.3).

El repositorio ocupa 137,1 GB en total y contiene, por cada modelo, una carpeta `family/Model/` con el contenedor `-iq8r.rad` y los ficheros de licencia copiados del repositorio de origen. Los modelos se sirven en los endpoints `/v1/systemone` y `/v1/decisions` de radiance, lo que convierte a esta colección en una infraestructura de puntuación de opciones —no de chat generativo— pensada para selectores, adjudicadores y verificadores.

Es relevante ahora porque agrupa en un único formato y una única receta de cuantización modelos de decisión de cuatro proveedores distintos, que de otro modo exigirían cuatro stacks de inferencia diferentes. La contrapartida es que exige una versión de radiance con el PR de decision-readout (en desarrollo en el momento de publicar) y que las licencias de origen son heterogéneas, con dos familias bajo CC-BY-NC-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de decisión por readout sobre base tipo Qwen 3.5 (tag `qwen3.5`); el tronco genera representaciones y un readout puntúa opciones. Detalles de capas y configuraciones no disponibles |
| Parametros totales | 13 modelos: 0.8B, 2B, 4B, 9B y 27B (según familia; ver tabla de modelos) |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ8R (int8 round-to-nearest en dominio de Hadamard de 128, sin datos de calibración) con tronco rotado, readout, embeddings y norms en bf16; también existen contenedores bf16 en los repos de origen |
| Idiomas soportados | no disponible |
| Licencia | per-model: Fastino Community License (GLiDE), CC-BY-NC-4.0 no comercial (PKU-KCL-Meteor-v1.5), Apache-2.0 (Adjudex y pplx-decider) |
| Formato de pesos | `.rad` (contenedor radiance); conversión desde safetensors/bf16 mediante `rad-convert` |

Tabla de modelos incluidos:

| Familia | Modelo | Tamano (GiB) | Template | Licencia |
|---|---|---|---|---|
| GLiDE | GLiDE-0.8B | 0.95 | `glide` | Fastino Community License |
| GLiDE | GLiDE-2B | 2.24 | `glide` | Fastino Community License |
| GLiDE | GLiDE-9B | 8.38 | `glide` | Fastino Community License |
| GLiDE | GLiDE-27B | 26.04 | `glide` | Fastino Community License |
| PKU-KCL-Meteor-v1.5 | Meteor-v1.5-0.8B | 1.14 | `meteor` | CC-BY-NC-4.0 (no comercial) |
| PKU-KCL-Meteor-v1.5 | Meteor-v1.5-2B | 2.86 | `meteor` | CC-BY-NC-4.0 (no comercial) |
| PKU-KCL-Meteor-v1.5 | Meteor-v1.5-4B | 5.16 | `meteor` | CC-BY-NC-4.0 (no comercial) |
| PKU-KCL-Meteor-v1.5 | Meteor-v1.5-9B | 9.24 | `meteor` | CC-BY-NC-4.0 (no comercial) |
| Adjudex | adjudex-4b-v7 | 5.16 | `adjudex` | Apache-2.0 |
| Adjudex | adjudex-9b-v5 | 9.23 | `adjudex` | Apache-2.0 |
| Adjudex | adjudex-27b-v5 | 26.04 | `adjudex` | Apache-2.0 |
| pplx-decider | pplx-decider-flash-v1.3 | 5.16 | `pplx` | Apache-2.0 |
| pplx-decider | pplx-decider-v1.3 | 26.04 | `pplx` | Apache-2.0 |

## Arquitectura y entrenamiento

Los modelos de origen no se describe en detalle en la ficha; los tags indican base `qwen3.5` y el README menciona tres plantillas de decisión (`meteor`, `adjudex`, `pplx`) más la plantilla `glide`, que viene declarada en el `decision_config.json` del propio modelo. El patrón común es un tronco transformer que genera estados y un módulo de readout que produce probabilidades por opción, de modo que el resultado es una distribución sobre un conjunto cerrado de alternativas. El script de conversión exige `--arch readout` y `--set decision.type=readout`.

La cuantización IQ8R aplica int8 round-to-nearest en el dominio de Hadamard de 128 sin necesidad de datos de calibración; el tronco pasa a int8 mientras que readout, embeddings y norms permanecen en bf16. Según la nota del autor, frente a las probabilidades por pregunta del código de inferencia en torch de cada release, el error medio del máximo |Δp| por pregunta está entre 0,003 y 0,010 para IQ8R (frente a 0,002-0,005 en bf16), con un peor caso de 2-3 puntos porcentuales en modelos de 2B en adelante y de 5-6 puntos en los dos modelos de 0.8B. La respuesta top coincide con bf16 en prácticamente todas las preguntas. No hay datos públicos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO. Como verificación previa a la subida, cada contenedor se cargó en la ruta CPU de radiance y respondió a la petición más corta de los conjuntos de test de w249 con tres o más preguntas (4 preguntas, estado de 317 caracteres, una petición por modelo).

## Capacidades

- Puntuación y selección entre opciones cerradas (readout decision models) mediante probabilidades por alternativa.
- Adjudicación de respuestas, útil para elegir entre candidatos generados por otros modelos.
- Verificación de coherencia entre un estado y un conjunto de opciones.
- Servicio por API en los endpoints `/v1/systemone` y `/v1/decisions` de radiance.
- Ejecución en ruta CPU dentro de radiance (verificación hecha en CPU), además de GPU.
- Conversión desde los repositorios originales con `rad-convert` y receta `qwen35-readout-iq8r.recipe` (`w8a8`, `fwht128`).
- Generación de texto libre, tool calling, agentes multietapa, visión, audio, modo thinking y capacidades multilingües explícitas: no disponible en la documentación.

## Casos de uso

- Enrutado y clasificación de intención: dado un estado y una lista cerrada de etiquetas, el readout devuelve probabilidades por etiqueta; encaja en routers de peticiones que necesitan una distribución calibrada y no texto generado.
- Adjudicación de respuestas en pipelines RAG: con varias respuestas candidatas y la pregunta original como estado, un modelo Adjudex (Apache-2.0) puntúa cada candidata y permite descartar la más incoherente antes de responder al usuario.
- Selección de candidatos en decodificación y mejor-de-N: el modelo puntúa las N muestras de un generador y elige la de mayor probabilidad, evitando un segundo modelo generativo en el bucle.
- Verificación de afirmaciones en revisión editorial: GLiDE-9B o GLiDE-27B, con la plantilla `glide`, puntúan si un texto respalda una afirmación; el tamaño de 9B y 27B permite mayor precisión en contextos largos, aunque el contexto no está documentado.
- Evaluación comparativa de modelos de decisión: al estar cuatro familias en el mismo formato `.rad`, se pueden puntuar los mismos conjuntos de preguntas con todos ellos y medir el máximo |Δp| y la coincidencia de respuesta top en una única infraestructura.
- Prototipado en portátil o servidor sin GPU: los contenedores de 0.8B (0.95-1.14 GiB) y 2B (2.24-2.86 GiB) se ejecutan en la ruta CPU de radiance, suficiente para lotes reducidos de clasificación.
- Filtrado previo en pipelines de anotación humana: el modelo de decisión puntúa automáticamente las opciones y solo los casos de baja confianza (Δp pequeño) se envían a revisores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos datos de rendimiento son la comparación de fidelidad de la cuantización frente a bf16 publicada por el autor:

| Metric | IQ8R (media por pregunta del max abs Δp) | bf16 (media por pregunta del max abs Δp) | Peor caso IQ8R |
|---|---|---|---|
| Modelos 0.8B | no disponible desglosado | no disponible desglosado | 5-6 puntos porcentuales |
| Modelos 2B y mayores | 0,003-0,010 en el conjunto de modelos | 0,002-0,005 | 2-3 puntos porcentuales |
| Coincidencia de respuesta top con bf16 | prácticamente todas las preguntas | referencia | no disponible |

El conjunto de evaluación de la conversión va de 40 a 55 preguntas por modelo.

## Requisitos de hardware

- VRAM estimada (solo pesos, IQ8R): 0.8B ≈ 1,14 GiB; 2B ≈ 2,86 GiB; 4B ≈ 5,16 GiB; 9B ≈ 9,24 GiB; 27B ≈ 26,04 GiB. Hay que añadir el overhead del runtime, el estado de la petición y la memoria de activaciones.
- Cabe en GPU de consumo: los modelos de 0.8B, 2B, 4B y 9B son compatibles con GPUs de 8-16 GB (por ejemplo RTX 4060 Ti 16 GB o RTX 4070 Ti) si se añade margen al tamaño del contenedor; los de 27B (26,04 GiB) requieren una GPU de 32 GB o más (RTX 5090, A6000) o reparto entre varias tarjetas.
- GPUs de datacenter recomendadas: A100 40/80 GB, H100 y L40S para los modelos de 27B; los de 4B-9B funcionan sin problema en una sola A100 o L40S.
- Ruta CPU verificada por el autor para todos los contenedores (prueba de 4 preguntas, 317 caracteres de estado); válida para pruebas de humo, no para producción de baja latencia.
- Opciones de despliegue: el servidor de radiance con el PR de decision-readout (commit `bd138c0a`, rama `pr/decision-readout`), endpoints `/v1/systemone` y `/v1/decisions`. Otros runtimes como vLLM, llama.cpp, Ollama o TGI no están contemplados en la documentación para este formato.
- Latencia y throughput: no disponible. Solo se indica que los contenedores responden a una petición en la ruta CPU, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| GLiDE (Fastino) | 0.8B-27B | no disponible | `.rad` y originales del repo de origen | Fastino Community License | no disponible |
| PKU-KCL-Meteor-v1.5 | 0.8B-9B | no disponible | `.rad` y originales | CC-BY-NC-4.0 | no disponible |
| Adjudex (newsbang) | 4B-27B | no disponible | `.rad` y originales | Apache-2.0 | no disponible |
| pplx-decider (Perplexity AI) | flash-v1.3 y v1.3 (26,04 GiB) | no disponible | `.rad` y originales | Apache-2.0 | no disponible |

Las cuatro familias son alternativas entre sí dentro de la misma tarea de readout decision. No se han publicado resultados de benchmarks en la información disponible que permitan compararlas por rendimiento; la única comparación documentada es la fidelidad de la cuantización IQ8R frente a bf16. Tampoco hay modelos comparables externos descritos en la documentación proporcionada.

## Limitaciones y advertencias

- Licencias heterogéneas: los cuatro modelos PKU-KCL-Meteor-v1.5 son CC-BY-NC-4.0, es decir, uso no comercial; GLiDE usa Fastino Community License, con condiciones propias; Adjudex y pplx-decider son Apache-2.0. La licencia del propio repositorio agregado es `other` / `per-model`: hay que revisar el `LICENSE` de cada carpeta antes de usarlo en producción.
- El repositorio exige radiance con el PR de decision-readout (https://codeberg.org/StillDeadcode/radiance/pulls/789, commit `bd138c0a`). Es trabajo en curso y el autor advierte de que los ficheros pueden reemplazarse tras rebasar el PR a radiance 2.5.0.
- La cuantización IQ8R introduce desviaciones de 2-3 puntos porcentuales en el peor caso en modelos de 2B en adelante y de 5-6 puntos en los 0.8B. Si la precisión de las probabilidades es crítica, hay que reconvertir a bf16 con `rad-convert`.
- La única validación publicada es la respuesta a una petición corta (4 preguntas, 317 caracteres) en la ruta CPU; no hay pruebas de carga, ni de latencia, ni de semántica de las plantillas de decisión en contextos largos.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento en contextos largos; la longitud de contexto no está documentada.
- No hay información sobre entrenamiento (tokens, dataset, alineamiento), por lo que no se puede evaluar la procedencia de los sesgos de los modelos de origen.
- El tamaño del repositorio (137,1 GB) implica un coste de descarga alto; conviene bajar solo la carpeta del modelo que se vaya a usar.
- El modelo puntúa opciones cerradas: no es un generador de texto y no sustituye a un modelo generativo en tareas abiertas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hero422/radiance-decision-models
- Licencias del repositorio: https://huggingface.co/Hero422/radiance-decision-models#licences
- Runtime radiance: https://codeberg.org/StillDeadcode/radiance
- PR de decision-readout: https://codeberg.org/StillDeadcode/radiance/pulls/789
- Modelos fuente GLiDE: https://huggingface.co/fastino/GLiDE-0.8B, https://huggingface.co/fastino/GLiDE-2B, https://huggingface.co/fastino/GLiDE-9B, https://huggingface.co/fastino/GLiDE-27B
- Modelos fuente PKU-KCL-Meteor-v1.5: https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-0.8B, https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-2B, https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-4B, https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-9B
- Modelos fuente Adjudex: https://huggingface.co/newsbang/adjudex-4b-v7, https://huggingface.co/newsbang/adjudex-9b-v5, https://huggingface.co/newsbang/adjudex-27b-v5
- Modelos fuente pplx-decider: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3, https://huggingface.co/perplexity-ai/pplx-decider-v1.3
