# IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-GGUF es una cuantizacion GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El modelo resultante ocupa 9,91 GiB en disco (frente a los 16,1 GB del repositorio completo, que incluye varias variantes y ficheros auxiliares) y esta pensado para ejecutarse en llama.cpp y en el agente de escritorio V-Agent del mismo autor.

El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (acepta imagen y texto como entrada). Los metadatos del Hub registran 27.854.794.240 parametros totales, es decir, aproximadamente 27,9 mil millones, coherentes con la denominacion comercial de "30B". La cuantizacion emplea un mapa quirurgico por tensores con mezcla de precisiones Q8_0, Q6_K y Q4_K, y usa imatrix para calibrar la cuantizacion.

Su relevancia practica reside en que permite ejecutar un modelo multimodal de casi 28 mil millones de parametros en hardware de consumo con un peso de menos de 10 GiB, a costa de una perdida de precision no cuantificada por el autor. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de tipo transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,9 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensores: Q8_0, Q6_K y Q4_K; calibracion con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

Precisiones por tensor segun el mapa auditado publicado por el autor:

| Grupo | Tensor | Cantidad | Precision |
|---|---|---|---|
| Globales | `output.weight` | 1 | Q6_K |
| Globales | `token_embd.weight` | 1 | Q4_K |
| Atencion | `blk.{0..51}.attn_gate.weight` | 52 | Q4_K |
| Atencion | `blk.{0..51}.attn_k.weight` | 52 | Q8_0 |
| Atencion | `blk.{0..51}.attn_output.weight` | 52 | Q8_0 |
| Atencion | `blk.{0..51}.attn_q.weight` | 52 | Q4_K |

El mapa revela 52 bloques de transformer (capas 0 a 51) y la existencia de compuertas de atencion (`attn_gate`), un elemento poco habitual que sugiere algun mecanismo de atencion con gating o hibrido, aunque el autor no lo documenta.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base `meta-models/Muse-Glimmer-1.5-30B` mas alla de lo inferible del mapa de tensores: 52 bloques, proyecciones de atencion con compuerta (`attn_gate`), proyecciones Q, K, O y embeddings de tokens y salida. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras.

Respecto a la cuantizacion, el autor indica que fue calculada de forma independiente en clusters de computacion en la nube financiados de su bolsillo, y que emplea una estrategia de asignacion de precision por tensor ("surgical tensor quantization") con imatrix. La idea es mantener en Q8_0 las proyecciones de atencion mas sensibles (K, O) mientras se comprime a Q4_K las proyecciones Q y las compuertas de atencion, y se reserva Q6_K para la capa de salida. No se publican metricas de perplejidad ni comparaciones de calidad frente al modelo base en precision completa.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` esta presente en los metadatos).
- Entrada multimodal de imagen y texto (`pipeline: image-text-to-text`); no se detalla si el soporte de vision se conserva integro tras la cuantizacion.
- Ejecucion local mediante llama.cpp (CUDA, Vulkan y CPU segun el autor).
- Integracion con el agente V-Agent, que anade servidores MCP para ficheros, comandos, busqueda web, navegador autonomo, herramientas de escritorio, descargas HTTP y Hugging Face.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling nativo, modo de razonamiento explicito ni soporte multilingue verificado.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo acepta imagen y texto, por lo que puede usarse para describir capturas, extraer texto de imagenes o responder preguntas sobre documentos escaneados sin salir del equipo, gracias a que el peso cuantizado cabe en menos de 10 GiB.
- Agente autonomo con herramientas en Windows: a traves de V-Agent y sus siete servidores MCP, el modelo puede encadenar busquedas web, lectura de paginas, ejecucion de comandos y gestion de ficheros con aprobaciones por accion.
- Prototipado de pipelines de vision-lenguaje: sirve para validar flujos image-text-to-text en local antes de escalar a un modelo mayor o a una API, con un coste de hardware minimo.
- Analisis de documentos con imagenes en entornos sin conexion: al no requerir cuenta ni telemetria en inferencia local, encaja en escenarios con requisitos de privacidad, como revision de facturas o formularios.
- Evaluacion comparativa de cuantizaciones: el mapa por tensores permite estudiar el impacto de Q4_K frente a Q8_0 en capas concretas, util para investigadores que ajustan esquemas de cuantizacion.
- Chat conversacional de proposito general en GPU de gama media: con 9,91 GiB de peso, un modelo de ~27,9 mil millones de parametros puede servirse en tarjetas de 12 a 16 GB con cuantizacion adicional o en CPU con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye perplejidad, MMLU, HumanEval ni comparaciones de calidad frente al modelo base en precision completa.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero MicroPlus ocupa 9,91 GiB; con overhead de contexto y cache KV, se recomienda un minimo de 12 GB de VRAM para uso comodo, y 16 GB para contextos largos o imagenes de alta resolucion.
- Variantes de la misma familia con menor huella: NanoPlus (11,39 GiB), MiniPlus (13,66 GiB) y PicoPlus (9,17 GiB), segun la tabla del autor.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti Super (16 GB) para ejecucion completa en GPU; A100 o H100 para despliegue en servidor con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con la variante MicroPlus o PicoPlus; en tarjetas de 8 GB seria necesario descargar capas a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (motor nativo con llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya opcional), e importacion desde LM Studio o Unsloth Studio segun el autor. No se menciona soporte de vLLM ni TGI para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que la comparativa se limita a caracteristicas estructurales frente a otras variantes de la misma familia.

| Modelo | Parametros | Huella | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B VAL-APEX MicroPlus V3 (este) | ~27,9 mil millones | 9,91 GiB | No disponible | Apache 2.0 | GGUF |
| Muse-Glimmer-1.5-30B VAL-APEX NanoPlus V3 | ~27,9 mil millones | 11,39 GiB | No disponible | Apache 2.0 | GGUF |
| Muse-Glimmer-1.5-30B VAL-APEX MiniPlus V3 | ~27,9 mil millones | 13,66 GiB | No disponible | Apache 2.0 | GGUF |
| Muse-Glimmer-1.5-30B VAL-APEX PicoPlus V3 | ~27,9 mil millones | 9,17 GiB | No disponible | Apache 2.0 | GGUF |

Existen ademas variantes "Abliterated" de cada nivel, que eliminan mecanismos de rechazo del modelo base; el autor no documenta el metodo empleado ni sus efectos sobre la calidad. No se han identificado en la informacion disponible modelos de otros autores comparables en tamano y modalidad.

## Limitaciones y advertencias

- No hay evaluacion de calidad: el autor no publica perplejidad ni benchmarks que cuantifiquen la degradacion introducida por la cuantizacion Q4_K en las proyecciones Q y en las compuertas de atencion.
- El soporte multimodal tras cuantizar no esta verificado; las capas del proyector de vision no aparecen en el mapa de tensores publicado, lo que genera dudas sobre si la entrada de imagen funciona correctamente.
- El modelo base es de terceros (`meta-models/Muse-Glimmer-1.5-30B`) y no se dispone de su model card en la informacion proporcionada, por lo que se desconocen sesgos, datos de entrenamiento y limitaciones idiomaticas.
- La licencia Apache 2.0 se declara en el repositorio de la cuantizacion; conviene verificar que el modelo base permite efectivamente esa licencia antes de uso comercial.
- El autor recomienda su propio software (V-Agent) y enlaza a una pagina de donaciones; la cuantizacion se financio con recursos propios y no hay auditoria externa del proceso.
- Las variantes "Abliterated" eliminan salvaguardas del modelo; su uso en produccion conlleva riesgos adicionales de generacion de contenido inapropiado.
- No se documentan la longitud de contexto soportada ni los idiomas cubiertos, datos criticos para planificar despliegues.
- El repositorio tiene 657 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante MiniPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF
- Variante MicroPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Mapa de tensores completo: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-GGUF/blob/main/tensor-map.tsv
- V-Agent (agente de escritorio del autor): https://github.com/IsValorum/V-Agent
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Ultima release de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Apoyo al autor: https://ko-fi.com/isvalorum
