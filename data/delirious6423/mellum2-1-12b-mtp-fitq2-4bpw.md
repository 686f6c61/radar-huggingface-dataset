# delirious6423/Mellum2.1-12B-MTP-FITQ2-4bpw

## Resumen

Mellum2.1-12B-MTP-FITQ2-4bpw es un checkpoint cuantizado en formato FITQ 2.0 del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, publicado por el usuario delirious6423 en Hugging Face. El modelo base es un transformer de tipo Mixture of Experts (MoE) de 12B de parametros totales con 2.5B activos, orientado a generacion de texto con modo de razonamiento y un drafter MTP (multi-token prediction) integrado para decodificacion especulativa. La cuantizacion reduce el peso en GPU a 6.241 GiB (6.701 GB) con una tasa efectiva de 4.05 bits por peso (bpw), lo que permite ejecutar el modelo completo, incluido el drafter y una cache KV Q8 de 128K tokens, dentro de un bucket de 8-9.5 GB de RAM.

La relevancia de este checkpoint radica en que ofrece una ventana de contexto nativa de 128K tokens en un espacio de memoria inferior a 8 GiB, algo poco habitual en modelos de 12B con capacidad de razonamiento. El proceso de cuantizacion incluye una fase de "healing" (fitq heal) que reduce la divergencia KL de validacion en un 2.85%, y la verificacion de integridad (fitq verify) pasa sobre 5,924 tensores. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con drafter MTP integrado |
| Parametros totales | 12B (modelo base); pesos en el checkpoint cuantizado: 1.872.703.200 |
| Parametros activos | 2.5B (A2.5B) |
| Longitud de contexto | 128K tokens (maximo nativo) |
| Tipos de cuantizacion | FITQ 2.0, 4.05 bpw efectivo; codigos fq2p5 a fq6 y plain8; activaciones A8 dinamicas block-128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FITQ 2.0, 1 shard, rot_in_max = 128) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 12B de parametros totales y 2.5B activos, disenado por JetBrains para tareas de generacion de texto, razonamiento y codigo. Incorpora un drafter MTP (multi-token prediction) que permite decodificacion especulativa, es decir, predecir varios tokens por paso para acelerar la inferencia. El checkpoint cuantizado mantiene ese drafter en formato fq6 (6.00 bpw) y cuantiza el cuerpo principal con una mezcla de codigos que va desde fq2p5 (2.50 bpw, 0.1% del peso) hasta fq6 (6.00 bpw, 8.8% del peso), con la mayor parte del peso en fq4 (39.2%) y fq3p5 (28.3%).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion FITQ 2.0 aplica una fase de healing (step 40, alpha 0.5) que reduce la KLD de validacion de 0.02755 a 0.02676 (-2.85%). Las activaciones se cuantizan dinamicamente en bloques de 128 con formato A8. La verificacion de integridad cubre 5,924 tensores y 7 archivos fuente, con hashes SHA-256 publicados en la model card.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de 128K tokens.
- Modo de razonamiento (thinking) mediante etiquetas think, segun el nombre del modelo base (Thinking-MTP).
- Razonamiento agentico y multi-step reasoning, con un dominio de evaluacion especifico (`agentic`) que muestra una KLD de 0.01574.
- Generacion de codigo, con un dominio `code` que alcanza un 98.14% de coincidencia top-1 tras la cuantizacion.
- Capacidades STEM y matematicas, con KLD de 0.00763 en el dominio `stem`.
- Soporte multilingue: el dominio `multilingual` se evaluo con 19,456 tokens y una KLD de 0.03009, aunque la lista concreta de idiomas no esta disponible.
- Decodificacion especulativa mediante el drafter MTP integrado, que acelera la generacion.
- Procesamiento de contexto largo (`long_context`, KLD 0.02591 sobre 12,093 tokens).
- No se menciona soporte explicito de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, lo que permite mantener historiales largos de cliente sin truncar. La cache KV Q8 cabe en 0.95 GiB, por lo que el despliegue es viable en hardware modesto.
- Generacion de codigo en produccion: el dominio `code` mantiene un 98.14% de coincidencia top-1 tras la cuantizacion, lo que lo hace adecuado para asistentes de autocompletado y revision de codigo en pipelines de CI/CD.
- Razonamiento agentico: el dominio `agentic` presenta la KLD mas baja del conjunto (0.01574), lo que sugiere que el modelo conserva bien el comportamiento de planificacion multi-paso tras la cuantizacion; es util para agentes que ejecutan tareas encadenadas.
- Analisis de documentos largos: con 128K de contexto nativo y una KLD de 0.02591 en `long_context`, el modelo puede resumir, extraer informacion y responder preguntas sobre contratos, informes o expedientes extensos.
- Procesamiento de datos estructurados: el dominio `structured` alcanza un 98.06% de coincidencia top-1, por lo que es adecuado para tareas de extraccion de campos, conversion de formatos y validacion de JSON o tablas.
- Asistencia STEM y matematica: el dominio `stem` tiene la KLD mas baja (0.00763) y un 97.79% de coincidencia top-1, lo que lo hace util para resolucion de problemas tecnicos y explicaciones cientificas.
- Despliegue en entornos con RAM limitada: el checkpoint completo, con drafter y cache KV de 128K, cabe en 7.99 GiB, lo que permite ejecutarlo en estaciones de trabajo o servidores con 8-9.5 GB de memoria.

## Benchmarks y rendimiento

Los datos disponibles son de evaluacion de la cuantizacion frente al modelo base sin cuantizar (84 documentos, 101,863 tokens evaluados, corpus disjunto de 8 dominios). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica | Valor |
|---|---|
| Forward KLD (media agrupada) | 0.02073 |
| Forward KLD (media macro) | 0.02114 |
| KLD geometrica por dominio | 0.01663 |
| KLD de razonamiento (agentic/code/stem) | 0.01043 |
| Forward KLD (p95 / p99) | 0.0937 / 0.2458 |
| Reverse KLD (media agrupada) | 0.02153 |
| Coincidencia top-1 / top-5 | 95.40% / 99.95% |
| Flips de alta confianza (p >= 0.90) | 0.0351% (22 / 62,606) |
| Perplejidad (original -> cuantizado) | 3.481 -> 3.471 (-0.277%) |

| Dominio | Documentos | Tokens | KLD fwd (media) | KLD fwd (p95) | KLD rev (media) | Top-1 | Flips HC |
|---|---:|---:|---:|---:|---:|---:|---:|
| agentic | 11 | 10,791 | 0.01574 | 0.0743 | 0.01688 | 95.93% | 0.015% |
| chat | 11 | 8,145 | 0.02721 | 0.1031 | 0.02742 | 92.45% | 0.000% |
| code | 10 | 8,428 | 0.00995 | 0.0520 | 0.01024 | 98.14% | 0.028% |
| long_context | 12 | 12,093 | 0.02591 | 0.1115 | 0.02707 | 94.79% | 0.059% |
| multilingual | 10 | 19,456 | 0.03009 | 0.1398 | 0.03114 | 94.27% | 0.033% |
| raw_anchor | 10 | 18,133 | 0.03024 | 0.1197 | 0.03177 | 93.39% | 0.109% |
| stem | 10 | 19,029 | 0.00763 | 0.0391 | 0.00771 | 97.79% | 0.007% |
| structured | 10 | 5,788 | 0.00763 | 0.0390 | 0.00780 | 98.06% | 0.022% |

## Requisitos de hardware

- VRAM estimada para inferencia: 6.241 GiB de pesos en GPU, mas 0.80 GiB de overhead de runtime y 0.95 GiB de cache KV Q8 para 128K de contexto, lo que da un total de 7.99 GiB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el punto de operacion de 8-9.5 GB de RAM permite GPUs de gama media con 8 GB o mas, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o RTX 4070.
- Cabe en GPU consumer: si, en GPUs con al menos 8 GB de VRAM, siempre que se respete la politica de cache KV Q8 y el bucket de 8-9.5 GB.
- Opciones de despliegue: el formato FITQ 2.0 no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible; el runtime de referencia es la herramienta FITQ (repositorio github.com/Morrowmake/fitq). La compatibilidad nativa de tensor parallelism es TP=1.
- Latencia y throughput estimados: no disponibles. El drafter MTP integrado esta pensado para decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1-12B-MTP-FITQ2-4bpw | 12B | 2.5B | 128K | Apache 2.0 | Hugging Face (cuantizado FITQ 2.0) |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP | 12B | 2.5B | 128K | no disponible | Hugging Face (modelo base sin cuantizar) |
| Alternativas de 12B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base sin cuantizar, del que este checkpoint deriva. No se dispone de datos de rendimiento de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo derivado de un base de JetBrains, hereda los sesgos del modelo original.
- Riesgo de alucinacion: no se cuantifica en la model card; la evaluacion se centra en la fidelidad de la cuantizacion frente al base, no en la veracidad de las respuestas.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el dominio multilingue presenta la KLD mas alta del conjunto (0.03009), lo que indica mayor degradacion tras la cuantizacion en ese ambito.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el formato FITQ 2.0 requiere el runtime FITQ y no es compatible con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) segun la informacion disponible; la politica de cache KV debe ser Q8 para respetar el bucket de memoria de 8-9.5 GB; el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- El modelo base incorpora etiquetas think para el modo de razonamiento; los consumidores deben gestionar esas etiquetas en sus pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/delirious6423/Mellum2.1-12B-MTP-FITQ2-4bpw
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Repositorio FITQ: https://github.com/Morrowmake/fitq
