# delirious6423/Nanbeige4.3-3B-FITQ2-5bpw

## Resumen

Nanbeige4.3-3B-FITQ2-5bpw es una cuantizacion FITQ 2.0 del modelo Nanbeige4.3-3B, publicada por el usuario delirious6423. El checkpoint efectivo opera a 4,96 bpw y se distribuye junto con dos borradores de decodificacion especulativa DFlash2 (fq6 y plain8) en subdirectorios. El problema que resuelve es reducir el peso y la huella de memoria de un modelo de 3B para que quepa en tarjetas graficas de consumo y en presupuestos de 8 GiB o 16 GiB de RAM con contextos de hasta 32K o 131K.

El modelo base es text-generation y conversational, admite cuantizacion con activaciones dinamicas por bloque (Block-128 A8) y ofrece compatibilidad con tensor parallelism TP=1, TP=2 y TP=4. Su relevancia inmediata radica en que combina un peso reducido (unos 2,77 GiB en GPU) con la verificacion integridad de FITQ (PASS en 290 tensores) y un informe de evaluacion que mide KLD y coincidencia de tokens frente al modelo original.

El repositorio completo ocupa 4,7 GB; el modelo principal pesa 2,979 GB en disco y los borradores 0,762 GB y 0,959 GB. Los parametros totales que reportan los metadatos del Hub (1.510.345.088) no coinciden con el nombre comercial "3B", por lo que se debe tratar como un dato de metadatos y no como especificacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 1.510.345.088 segun metadatos del Hub (nomenclatura del modelo: 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131K con KV Q8 segun tabla de memoria; 32K en presupuesto de 8 GiB |
| Tipos de cuantizacion | FITQ 2.0 (4,96 bpw efectivo; bloques fq4p5, fq6 y plain8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (custom_code) + manifiesto FITQ |
| Tension | Datos no disponibles |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Nanbeige4.3-3B ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO). La informacion disponible se centra en el procedimiento de cuantizacion: FITQ 2.0 en un unico shard con rot_in_max = 128, combinacion de codigos fq4p5 (4,50 bpw, 59,6% del peso), fq6 (6,00 bpw, 26,5%) y plain8 (8,00 bpw, 13,9%). El checkpoint pasa por un proceso de "healing" de 60 pasos que reduce la KLD de validacion de 0,1441 a 0,1190 (-17,45%).

La innovacion tecnica destacable es la inclusion de dos borradores DFlash2 para decodificacion especulativa (fq6, recomendado, y plain8), ambos en FPQ 2.0 sin pinning. El modelo admite TP=1, TP=2 y TP=4 y cuantiza activaciones de forma dinamica en bloques de 128 (Block-128 A8).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation y conversacional).
- Razonamiento de multiples pasos y flujos agente (categoria "agentic" evaluada con KLD 0,1083 y coincidencia top-1 de 90,70%).
- Generacion y analisis de codigo (dominio "code", 8.645 tokens evaluados).
- Matematica y STEM (dominio "stem", coincidencia top-1 de 95,19%).
- Soporte multilingue segun evaluacion (dominio "multilingual", coincidencia top-1 de 94,30%), aunque la lista exacta de idiomas no esta disponible.
- Manejo de contextos largos (dominio "long_context" de hasta 12.066 tokens evaluados).
- Decodificacion especulativa mediante los borradores DFlash2 (aceleracion de generacion).
- Se desconoce si soporta tool calling, function calling o modo thinking: no disponible en la informacion.

## Casos de uso

- Asistentes conversacionales en produccion: el modelo gestiona conversaciones multi-turno con ventana de 32K a 131K tokens segun presupuesto de memoria, lo que permite mantener el historial completo de una sesion en GPUs de consumo.
- Generacion de codigo en pipelines de CI/CD: el dominio "code" muestra una coincidencia top-1 de 93,66%, adecuado para sugerencias y revisiones con contexto de fichero y dependencias.
- Agentes automatizados: la evaluacion "agentic" valida el modelo en tareas multi-paso (KLD bajo, 0,1083), aplicable a orquestacion de herramientas y razonamiento secuencial.
- Atencion al cliente en pequenos despliegues: cabe en 8 GiB de RAM con 32K de contexto, lo que permite ofrecer un servicio local sin infraestructura de centro de datos.
- Procesamiento de documentacion estructurada: dominio "structured" con 97,24% de coincidencia top-1, util para extraccion de campos y transformacion de formatos en lotes.
- Analisis de textos largos: dominio "long_context" con 93,21% de coincidencia top-1, apto para resumen y preguntas sobre documentos extensos.
- Aplicaciones multilingues: evaluacion "multilingual" con 94,30% de coincidencia top-1 para traduccion y respuesta en varios idiomas.

## Benchmarks y rendimiento

Se presentan las metricas de calidad de cuantizacion publicadas por el autor (evaluacion `fitq eval`, Block-128 A8, corpus disjunto de 8 dominios, 84 documentos y 97.536 tokens) frente al modelo base sin cuantizar. No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---:|
| Forward KLD (media agrupada) | 0,0809 |
| Forward KLD (media macro) | 0,0829 |
| Forward KLD (p95 / p99) | 0,1918 / 1,6663 |
| Reverse KLD (media agrupada) | 0,0950 |
| Reverse KLD (p95 / p99) | 0,2175 / 1,9750 |
| Top-1 / Top-5 token match | 92,74% / 99,24% |
| High-confidence flips (p >= 0,90) | 0,54% (272 / 50.158) |
| Perplejidad (orig -> quant) | 5,603 -> 5,337 (-4,75%) |

| Dominio | Documentos | Tokens | Fwd KLD (media) | Rev KLD (media) | Top-1 match | HC flips |
|---|---:|---:|---:|---:|---:|---:|
| agentic | 11 | 8.420 | 0,1083 | 0,1166 | 90,70% | 0,82% |
| chat | 11 | 8.018 | 0,0359 | 0,0381 | 92,37% | 0,17% |
| code | 10 | 8.645 | 0,0960 | 0,1220 | 93,66% | 0,76% |
| long_context | 12 | 12.066 | 0,0554 | 0,0646 | 93,21% | 0,21% |
| multilingual | 10 | 19.357 | 0,0422 | 0,0496 | 94,30% | 0,28% |
| raw_anchor | 10 | 15.960 | 0,1599 | 0,1842 | 86,64% | 1,29% |
| stem | 10 | 19.233 | 0,0824 | 0,0987 | 95,19% | 0,66% |
| structured | 10 | 5.837 | 0,0405 | 0,0593 | 97,24% | 0,29% |

## Requisitos de hardware

- Presupuesto de 8 GiB: modelo (2,77 GiB) + KV Q8 a 32K (2,92 GiB) + borrador fq6 (0,71 GiB) + overhead (0,80 GiB) = 7,20 GiB totales.
- Presupuesto de 16 GiB: modelo (2,77 GiB) + KV Q8 a 131K (11,69 GiB) + borrador fq6 (0,71 GiB) + overhead (0,80 GiB) = 15,97 GiB totales.
- Pesos en GPU: 2,774 GiB para el modelo principal; borradores de 0,709 GiB (fq6) y 0,893 GiB (plain8).
- Cabe en GPU de consumo con al menos 8 GiB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) cuando se usa 32K de contexto; con 16 GiB (RTX 4080, RTX 4090) admite 131K.
- GPU profesionales (A100, H100, L40S) sobredimensionadas para el modelo, pero validas para despliegues con concurrencia.
- Opciones de despliegue: compatible con TP=1, TP=2 y TP=4; el repositorio indica custom_code y decodificacion especulativa DFlash2. No se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-FITQ2-5bpw (este) | 1.510.345.088 (metadatos Hub) | 32K-131K segun KV | 4,96 bpw (FITQ 2.0) + 2 borradores DFlash2 | Apache 2.0 | Hub de Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base sin cuantizar) | No disponible en la informacion | No disponible | No (pesos originales) | Apache 2.0 (presumible, no confirmado) | Hub de Hugging Face |
| Alternativas de 3B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se ha identificado el modelo base como referencia directa; no se dispone en la informacion de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La lista exacta de idiomas soportados y su calidad no esta documentada; la evaluacion solo cubre un dominio "multilingual" agregado.
- La evaluacion se realizo sobre un corpus disjunto de 8 dominios, pero no se publican benchmarks estandar de capacidades (razonamiento, codigo, matematica) frente a otros modelos.
- El checkpoint cuantizado introduce deriva respecto al original: 0,54% de high-confidence flips y 7,26% de coincidencia top-1 distinta como maximo; la diferencia es mayor en el dominio raw_anchor (86,64% de coincidencia).
- La propiedad custom_code sugiere que la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar.
- La discrepancia entre el nombre comercial "3B" y los parametros declarados en los metadatos del Hub (1.510.345.088) debe verificarse con el modelo base antes de dimensionar infraestructura.
- No se especifica compatibilidad con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que puede complicar la integracion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los borradores deben cumplir sus propias condiciones.
- El modelo fue publicado el 29 de diciembre de 2026 y aun tiene 0 descargas y 0 likes en el Hub; no cuenta con validacion de la comunidad.
- El riesgo de alucinacion es el propio del modelo base y no se ha medido en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/delirious6423/Nanbeige4.3-3B-FITQ2-5bpw
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Herramienta FITQ: https://github.com/Morrowmake/fitq
