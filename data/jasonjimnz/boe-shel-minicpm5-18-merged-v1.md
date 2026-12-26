# jasonjimnz/BOE-SHEL-minicpm5-18-merged-v1

## Resumen

BOE-SHEL-minicpm5-18-merged-v1 es un modelo de generacion de texto en castellano especializado en ambito legal, publicado por el usuario jasonjimnz el 26 de diciembre de 2026. Se trata de un ajuste fino (fine-tune) por LoRA sobre el modelo base jasonjimnz/MiniCPM5-2B, posteriormente fusionado con la base mediante `merge_and_unload` para obtener pesos completos en formato safetensors.

El modelo pertenece a la linea BOE-SHEL, una cadena de iteraciones de entrenamiento donde cada nueva version parte del modelo fusionado de la iteracion anterior. Esta es la iteracion 3 de la tematica 18, con 2.516.756.480 parametros totales (aproximadamente 2,5 mil millones) y un tamano de repositorio de 5,0 GB. Su relevancia radica en ser un ejemplo de ajuste fino low-cost en GPUs dedicadas, orientado a tareas legales en espanol, aunque de momento no cuenta con evaluaciones publicadas ni datos de entrenamiento abiertos.

El uso previsto es la generacion de texto conversacional e instructiva en el dominio legal espanol, aprovechando el ecosistema transformers con soporte para text-generation-inference y endpoints compatibles. Al estar bajo licencia MIT, tiene pocas restricciones para uso comercial, si bien la ausencia de benchmarks y de informacion sobre el dataset limita seriamente su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, segun tags del Hub); detalles concretos de la arquitectura base MiniCPM5 no disponibles |
| Parametros totales | 2.516.756.480 (~2,5 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (solo se distribuyen pesos safetensors en precision completa; no hay versiones GGUF publicadas) |
| Idiomas soportados | No disponibles en los metadatos del Hub; la model card indica tematica legal y tag `es`, pero no declara lista oficial de idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo decoder-only, etiquetado en el Hub con el tag `llama` y derivado del modelo base jasonjimnz/MiniCPM5-2B. No se dispone de informacion detallada sobre la configuracion interna de capas, dimensiones, mecanismos de atencion ni innovaciones tecnicas especificas.

El proceso de entrenamiento consistio en un ajuste fino con LoRA sobre el modelo base, utilizando un JSONL con formato `messages` (conversacional). Posteriormente, los adaptadores se fusionaron con la base mediante `merge_and_unload` de PEFT ejecutado en CPU, para generar pesos completos. El checkpoint de entrenamiento se denomino `ckpt-minicpm5-18-it1`. Los datos de entrenamiento son privados (un sub-dataset generado del tema, almacenado en RustFS) y no se publican; tampoco se indican el numero de tokens, la composicion del dataset, ni si haya habido fases de RLHF o DPO. No hay evaluaciones registradas.

## Capacidades

- Generacion de texto conversacional e instructiva en dominio legal (tag `legal`).
- Especializacion declarada en la tematica `boe-shel` y en espanol (tag `es`).
- Soporte de generacion de texto dentro del pipeline `text-generation` de transformers.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento (etiquetas think): no disponibles en la informacion proporcionada.
- Capacidades multilingues: no declaradas mas alla del tag `es`.

## Casos de uso

- Consulta de normativa y textos legales en castellano: el modelo, entrenado sobre un sub-dataset legal, puede generar respuestas sobre terminologia y procedimientos juridicos, si bien sin garantia de exactitud por la ausencia de evaluaciones.
- Generacion de borradores de documentos legales: redaccion de clausulas o resumenes de textos normativos, revisable siempre por un profesional.
- Asistente conversacional de informacion juridica: gestion de turnos multi-conversacion para orientacion basica, con las advertencias pertinentes de no sustituir asesoramiento legal.
- Clasificacion y etiquetado de textos legales: apoyo en tareas de preprocesado en pipelines internos que requieran un modelo ligero (2,5B) desplegable en GPU de consumo.
- Fine-tuning adicional como base: al publicarse como pesos completos Fusionados, puede usarse como punto de partida de nuevas iteraciones de la cadena BOE-SHEL.
- Prototipado rapido de asistentes legales en entornos de desarrollo: su tamano moderado y licencia MIT permiten integrarlo en pruebas de concepto y entornos de investigacion sin trabas de licencia.
- Integracion en endpoints compatibles con TGI: despliegue en infraestructura con inferencia en servidor para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 5-6 GB solo para los pesos, mas memoria para KV cache y overhead; se recomienda al menos 8-12 GB para contexto moderado.
- GPU recomendadas: A100, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) para inferencia comoda; RTX 3090/4090 como opciones consumer habituales.
- Cabe en GPUs de consumo de 8 GB o superiores con cuantizacion a 8 bits o 4 bits, aunque no se distribuyen pesos cuantizados oficiales; seria necesario generarlos con herramientas como llama.cpp o bitsandbytes.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference, vLLM, y conversion a GGUF para llama.cpp/Ollama no oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-18-merged-v1 | 2,5B | No disponible | MIT | Hugging Face (0 descargas) | Fine-tune legal en espanol, sin evals |
| jasonjimnz/MiniCPM5-2B (base) | ~2B | No disponible | No disponible | Hugging Face | Modelo base de la cadena |
| Modelos legales Llama/Mistral en espanol (ej. LEIA, Legal-ES) | No disponible | No disponible | Variable | Hugging Face | Alternativas del ecosistema legal espanol; comparacion no verificable con los datos disponibles |

La comparativa detallada con alternativas concretas no es posible con los datos proporcionados; se recomienda evaluar el modelo con benchmarks propios antes de considerarlo frente a alternativas.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones legales que permitan estimar su calidad.
- Dataset de entrenamiento privado: no se conoce la composicion, el volumen ni la calidad de los datos.
- No se declara la longitud de contexto, lo que impide planificar usos con documentacion legal extensa.
- Riesgo de alucinacion elevado en un dominio como el legal, donde la exactitud de citas y normativa es critica; el uso en produccion sin revision humana es desaconsejado.
- No hay versiones cuantizadas oficiales ni GGUF, lo que limita el despliegue en hardware modesto.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso comunitario ni validacion externa.
- Idiomas soportados no declarados oficialmente; el tag `es` sugiere foco en espanol, pero el comportamiento en otros idiomas es desconocido.
- Licencia MIT: permite uso comercial con atribucion, pero no exime de la responsabilidad legal sobre las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-18-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
