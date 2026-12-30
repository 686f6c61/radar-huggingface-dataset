# delirious6423/Ling-3.0-tiny-FITQ2-6bpw

## Resumen

Ling-3.0-tiny-FITQ2-6bpw es un checkpoint cuantizado de `inclusionAI/Ling-3.0-tiny`, un modelo de generacion de texto conversacional de arquitectura `bailing_hybrid` (tag de arquitectura del Hub). Lo ha generado el usuario `delirious6423` aplicando la tecnica de cuantizacion FITQ 2.0 con un bitrate efectivo de 5,89 bpw, reduciendo el peso en GPU a 5,702 GiB (6,123 GB) frente a los 2.222.340.684 parametros del modelo original.

El interes practico esta en el trade-off de compresion: con una perdida de perplejidad del +0,076% (3,519 a 3,522) y una KLD forward media de 0,00425 frente al modelo sin cuantizar, el checkpoint mantiene un 97,64% de coincidencia top-1 en tokens sobre un corpus de evaluacion de 8 dominios con 96.314 tokens puntuados. Esto permite desplegar el modelo en GPU con menos VRAM manteniendo la fidelidad de salida.

El checkpoint es "unhealed": el paso `fitq heal` sobre la recurrencia KDA agoto memoria en GPU de 96 GB y no se aplico. Se publica con licencia MIT, un unico shard safetensors de 6,1 GB en el repositorio y compatibilidad de tensor parallelism TP=1, TP=2 y TP=4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (tag del Hub; no se detalla en la model card la composicion exacta de capas) |
| Parametros totales | 2.222.340.684 (2,22 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 5,89 bpw efectivos; mezcla de codigos fq4 (0,1% del peso), fq4p5 (0,5%), fq5 (5,3%), fq5p5 (28,7%), fq6 (57,5%) y plain8 (8,0%); cuantizacion de activaciones A8 dinamica en bloques de 128 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (un shard; 5,702 GiB en GPU, 6,128 GB en disco) |

Datos adicionales del recibo de cuantizacion: `rot_in_max = 128`, commit de FITQ `96a9c26270c7af8ac18615ee94e4cc1f45f9fd1f`, verificacion `fitq verify` PASS sobre 9.392 tensores y 9 ficheros fuente, y PASS en `reader2`.

## Arquitectura y entrenamiento

El modelo base es `inclusionAI/Ling-3.0-tiny`, de 2,22 B de parametros, etiquetado en el Hub con la arquitectura `bailing_hybrid`. La model card del checkpoint cuantizado no describe la composicion interna de capas ni los datos de entrenamiento; el unico detalle tecnico concreto sobre la arquitectura es la referencia a una recurrencia KDA (el paso `fitq heal` sobre esa recurrencia provoco OOM en 96 GB de VRAM), lo que sugiere un componente recurrente/lineal ademas de la atencion estandar.

El proceso de derivacion es una cuantizacion post-entrenamiento con FITQ 2.0: asignacion por tensor de codigos entre 4 y 8 bits segun sensibilidad, activaciones cuantizadas a A8 en bloques de 128 y rotacion de entrada con `rot_in_max = 128`. El checkpoint es el original "unhealed", sin refinamiento posterior, pese a lo cual declara 0,0043 de KLD media y 0,0018% de flips en tokens de alta confianza (1 de 54.167 con p >= 0,90). No se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento en dominios agenticos: el dominio `agentic` de la evaluacion obtiene KLD 0,00443 y 97,71% de top-1 match, lo que indica preservacion del comportamiento tras la cuantizacion.
- Generacion de codigo: dominio `code` con KLD 0,00263 y 98,87% de top-1 match.
- Dominio cientifico-tecnico (STEM): KLD 0,00180 y 98,82% de top-1 match.
- Contexto largo: dominio `long_context` de 11.674 tokens puntuados con KLD 0,00300 y 97,70% de top-1 match (la longitud maxima soportada no se declara).
- Capacidad multilingue: existe un dominio `multilingual` en la evaluacion (17.283 tokens, KLD 0,00544, 97,05% de top-1 match), pero no se listan idiomas concretos.
- Salida estructurada: dominio `structured` con KLD 0,00182 y 98,92% de top-1 match.
- Soporte de tool calling, function calling, modos de razonamiento explicito, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en produccion: el modelo cubre tareas de chat multi-turno (dominio `chat`, 8.093 tokens evaluados, 96,81% de top-1 match) con una huella de 5,702 GiB, lo que permite levantar una instancia dedicada por GPU en lugar de compartir capacidad.
- Despliegue en hardware con VRAM limitada: al ocupar 6,123 GB de pesos, cabe en GPU de consumo de 16-24 GB y permite tensor parallelism TP=2 o TP=4 para repartir el modelo en varias GPU pequenas.
- Pipelines de generacion de codigo: con 98,87% de coincidencia top-1 en el dominio `code`, es adecuado para autocompletado y generacion de funciones en herramientas de desarrollo, siempre que se valide la salida en tests.
- Tareas de razonamiento agentico: el dominio `agentic` (10.663 tokens, KLD 0,00443) respalda el uso en flujos de varios pasos con llamadas a herramientas, aunque el soporte explicito de function calling no este documentado.
- Procesamiento de documentos largos: el dominio `long_context` muestra degradacion baja (KLD 0,00300), util para resumen y extraccion sobre entradas extensas dentro del limite de contexto que el modelo base soporte.
- Servicio multilingue de bajo coste: el checkpoint evalua un dominio multilingue con 97,05% de top-1 match; es una opcion para traduccion o atencion al cliente en varios idiomas cuando el presupuesto de VRAM es restrictivo.
- Extraccion de datos estructurados: el dominio `structured` obtiene el mejor resultado de coincidencia (98,92%), adecuado para conversion de texto libre a JSON, tablas o registros.
- Inferencia en entornos con requisitos de integridad: el recibo incluye SHA-256 del manifiesto y de los pesos, y `fitq verify` con PASS, lo que permite auditar el artefacto en pipelines regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica evaluacion aportada es la comparacion de fidelidad frente al modelo sin cuantizar `inclusionAI/Ling-3.0-tiny`, con 84 documentos y 96.314 tokens puntuados, `in_sample_warning: false`.

| Metrica de fidelidad | Valor |
|---|---:|
| KLD forward (media agrupada) | 0,00425 |
| KLD forward (media macro) | 0,00424 |
| KLD geometrica por dominio | 0,00353 |
| KLD en razonamiento (`agentic`/`code`/`stem`) | 0,00273 |
| KLD forward p95 / p99 | 0,0175 / 0,0536 |
| KLD reverse (media agrupada) | 0,00429 |
| Coincidencia top-1 / top-5 | 97,64% / 99,99% |
| Flips de alta confianza (p >= 0,90) | 0,0018% (1 de 54.167) |
| Perplejidad (original a cuantizado) | 3,519 a 3,522 (+0,076%) |

| Dominio | Docs | Tokens | KLD fwd media | KLD fwd p95 | KLD rev media | Top-1 | Flips alta confianza |
|---|---:|---:|---:|---:|---:|---:|---:|
| `agentic` | 11 | 10.663 | 0,00443 | 0,0186 | 0,00458 | 97,71% | 0,016% |
| `chat` | 11 | 8.093 | 0,00477 | 0,0178 | 0,00478 | 96,81% | 0,000% |
| `code` | 10 | 8.404 | 0,00263 | 0,0126 | 0,00263 | 98,87% | 0,000% |
| `long_context` | 12 | 11.674 | 0,00300 | 0,0117 | 0,00302 | 97,70% | 0,000% |
| `multilingual` | 10 | 17.283 | 0,00544 | 0,0231 | 0,00546 | 97,05% | 0,000% |
| `raw_anchor` | 10 | 15.876 | 0,00811 | 0,0314 | 0,00816 | 96,13% | 0,000% |
| `stem` | 10 | 18.662 | 0,00180 | 0,0087 | 0,00181 | 98,82% | 0,000% |
| `structured` | 10 | 5.659 | 0,00182 | 0,0094 | 0,00183 | 98,92% | 0,000% |

## Requisitos de hardware

- VRAM minima para pesos: 5,702 GiB (6,123 GB) segun el recibo de cuantizacion; a eso hay que sumar KV cache y activaciones, cuyo tamano no se publica.
- Cabe en GPU de consumo: si, en cualquier GPU con 16 GB o mas (por ejemplo RTX 4090 de 24 GB), con margen para contexto segun la longitud de secuencia que soporte el modelo base.
- GPU de centro de datos: el propio proceso de `fitq heal` agoto 96 GB, lo que indica que la evaluacion se ejecuto en hardware tipo A100/H100 de 80-96 GB; la inferencia del checkpoint cuantizado requiere mucha menos memoria.
- Tensor parallelism: compatibilidad nativa declarada con TP=1, TP=2 y TP=4, util para repartir el modelo en varias GPU.
- Opciones de despliegue: el formato es safetensors con `custom_code` (tag del Hub), por lo que los runners habituales tipo vLLM/llama.cpp/Ollama no estan confirmados en la informacion disponible; FITQ dispone de herramientas propias (`fitq verify`, `fitq eval`, lector `reader2`). Cuantizacion GGUF: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Ling-3.0-tiny-FITQ2-6bpw | 2,22 B | no disponible | KLD 0,00425 frente al base; 97,64% top-1 | MIT | Hugging Face, 1 shard safetensors |
| inclusionAI/Ling-3.0-tiny | 2,22 B | no disponible | Referencia sin cuantizar (perplejidad 3,519) | no disponible en la informacion proporcionada | Hugging Face |
| Otras cuantizaciones de Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos verificados de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint no "healed": el autor declara que el paso `fitq heal` sobre la recurrencia KDA agoto la memoria de una GPU de 96 GB, de modo que la calidad es la del proceso base sin refinamiento.
- Degradacion desigual por dominio: la KLD es casi 5 veces mayor en `raw_anchor` (0,00811) que en `stem` (0,00180); el texto no estructurado y genericamente "crudo" es el caso mas debil.
- El dominio `chat` presenta la peor coincidencia top-1 (96,81%), justo el uso conversacional principal del modelo.
- Riesgo de alucinacion tipico de modelos de lenguaje de 2,22 B; la cuantizacion anade 1 flip de alta confianza (p >= 0,90) en 54.167 tokens, lo que demuestra que ambos riesgos coexisten.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de pruebas independientes.
- La model card no declara idiomas soportados, longitud de contexto, tipos de cuantizacion de activaciones alternativos ni sesgos conocidos; la evaluacion multilingue (KLD 0,00544) es la segunda peor tras `raw_anchor`.
- Requiere `custom_code` para cargar el checkpoint, lo que implica revisar el codigo remoto y depende de la libreria FITQ (repositorio en GitHub) en lugar de convertidores estandar.
- Licencia MIT con restricciones minimas, pero el modelo base `inclusionAI/Ling-3.0-tiny` tiene una licencia no indicada en esta informacion: conviene verificar su terminos antes de uso comercial.
- Los numeros de evaluacion proceden del propio autor de la cuantizacion y de su herramienta `fitq eval`, no de una evaluacion de terceros.

## Enlaces

- Modelo cuantizado: https://huggingface.co/delirious6423/Ling-3.0-tiny-FITQ2-6bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio FITQ: https://github.com/Morrowmake/fitq
