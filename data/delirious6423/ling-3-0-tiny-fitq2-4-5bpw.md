# delirious6423/Ling-3.0-tiny-FITQ2-4.5bpw

## Resumen

Ling-3.0-tiny-FITQ2-4.5bpw es un checkpoint cuantizado del modelo inclusionAI/Ling-3.0-tiny, publicado por el usuario delirious6423 el 30 de diciembre de 2026. No es un modelo nuevo, sino una version comprimida con el esquema FITQ 2.0 a una tasa efectiva de 4.58 bits por peso (bpw), que reduce el peso en GPU a 4.522 GiB (4.856 GB) frente al modelo base sin cuantizar.

El modelo base emplea la arquitectura bailing_hybrid de inclusionAI (1.512.977.228 parametros segun los metadatos del Hub) y esta orientado a generacion de texto y conversacion. La relevancia de esta variante radica en que permite ejecutar el modelo en GPUs de menor VRAM con una degradacion medida muy baja: la evaluacion reportada por el autor da un KLD directo medio de 0.00814 y un 96.84% de coincidencia top-1 de tokens frente al original.

El checkpoint se publica bajo licencia MIT, con codigo personalizado (custom_code) y en formato safetensors. Es un punto de operacion "bonus" que reutiliza la calibracion, sensibilidad y H_out de una ejecucion previa de 6 bpw (5.70 GiB); el autor indica que no se aplico el paso de curacion (healing) porque la recurrencia KDA de `fitq heal` agotaba la memoria en 96 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (arquitectura del modelo base inclusionAI/Ling-3.0-tiny; detalles internos no disponibles) |
| Parametros totales | 1.512.977.228 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (`v2`, 1 shard, `rot_in_max = 128`), tasa efectiva 4.58 bpw; cuantizacion de activaciones block-128 dinamica A8; codigos de peso fq2p5, fq3, fq3p5, fq4, fq4p5, fq5, fq5p5, fq6 y plain8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato FITQ 2.0, custom_code) |

Datos adicionales de la cuantizacion: peso en GPU 4.522 GiB (4.856 GB), tamano total en disco 4.861 GB, repo de 4.9 GB. Compatibilidad de tensor parallelism nativa: TP=1, TP=2 y TP=4. Se conoce el SHA-256 del manifiesto (`c63f21df...7965`) y de los pesos (`8c58bb05...3ca4`).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura bailing_hybrid del modelo base inclusionAI/Ling-3.0-tiny. La model card del checkpoint cuantizado no describe la arquitectura interna (numero de capas, tipo de atencion, dimensiones) ni los datos de entrenamiento del modelo original: numero de tokens, composicion del dataset, uso de RLHF o DPO, o cualquier innovacion tecnica del base. Tampoco hay informacion sobre el proceso de entrenamiento subyacente.

Lo que si documenta la ficha es el proceso de cuantizacion: el checkpoint se genero con la herramienta FITQ (commit `96a9c26270c7af8ac18615ee94e4cc1f45f9fd1f`, repositorio github.com/Morrowmake/fitq). La distribucion de bits por peso es heterogenea: el 39.6% del peso usa fq4p5 (4.50 bpw), el 25.0% fq4 (4.00 bpw), el 20.7% fq5 (5.00 bpw), el 7.7% fq5p5, el 3.1% fq6, el 2.5% fq3p5, el 1.0% plain8 y fracciones menores fq3 (0.3%) y fq2p5 (0.0%). La verificacion `fitq verify` paso sobre 9.392 tensores y 9 ficheros fuente, y la verificacion con `reader2` tambien paso. No se aplico curacion (unhealed) por un OOM en 96 GB de VRAM durante la recurrencia KDA de `fitq heal`.

## Capacidades

- Generacion de texto y conversacion en un solo turno o multi-turno (pipeline text-generation).
- Razonamiento y tareas agenticas: la evaluacion del autor incluye dominios `agentic`, `code` y `stem`, con un KLD de razonamiento de 0.00457.
- Generacion de codigo: dominio `code` evaluado con 98.50% de coincidencia top-1 frente al modelo original.
- Contexto largo: dominio `long_context` evaluado con 97.04% de coincidencia top-1 (la longitud de contexto concreta no esta disponible).
- Capacidad multilingue evaluada en el dominio `multilingual` (96.44% de coincidencia top-1), aunque la lista de idiomas soportados no esta disponible.
- Salidas estructuradas: dominio `structured` evaluado con 98.50% de coincidencia top-1.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Despliegue en GPU consumer de un modelo de 1.500 M de parametros: el checkpoint ocupa 4.522 GiB en GPU, por lo que cabe en tarjetas de 8 GB o superiores con margen para la cache KV; adecuado para prototipos locales de generacion de texto.
- Asistente conversacional autoalojado: el pipeline es text-generation y conversacional, con evaluacion en el dominio `chat` (KLD 0.00937), lo que permite montar un asistente de chat en servidor propio sin depender de APIs externas.
- Generacion de codigo asistida en entornos de desarrollo: el dominio `code` muestra 98.50% de coincidencia top-1 con el modelo original, de modo que la cuantizacion no degrada apreciablemente la generacion de codigo frente al base.
- Procesamiento de documentos largos: el dominio `long_context` mantiene 97.04% de coincidencia top-1, lo que lo hace util para resumen o extraccion sobre entradas extensas (siempre que se confirme la ventana real del modelo base, no disponible aqui).
- Servicio multilingue de bajo coste: el dominio `multilingual` (17.283 tokens evaluados) presenta 96.44% de coincidencia top-1, adecuado para tareas de traduccion o generacion en varios idiomas en entornos con presupuesto de VRAM limitado.
- Generacion de salidas estructuradas (JSON, tablas, registros): el dominio `structured` alcanza 98.50% de coincidencia top-1, util para pipelines de extraccion de datos.
- Despliegue con tensor parallelism en nodos pequenos: el checkpoint declara compatibilidad nativa con TP=1, TP=2 y TP=4, lo que permite repartir el modelo entre varias GPU si se necesita mayor throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion proporcionada es la comparacion de fidelidad del checkpoint cuantizado frente al modelo sin cuantizar `inclusionAI/Ling-3.0-tiny`, mediante `fitq eval` con cuantizacion de activaciones block-128 A8 y un corpus disjunto de 8 dominios (84 documentos, 96.314 tokens evaluados, `in_sample_warning: false`).

| Metrica | Valor |
|---|---:|
| KLD directo (media agrupada) | 0.00814 |
| KLD directo (media macro) | 0.00790 |
| KLD geometrico por dominio | 0.00642 |
| KLD de razonamiento (`agentic`/`code`/`stem`) | 0.00457 |
| KLD directo p95 / p99 | 0.0319 / 0.1000 |
| KLD inverso (media agrupada) | 0.00821 |
| KLD inverso p95 / p99 | 0.0322 / 0.1008 |
| Coincidencia top-1 / top-5 | 96.84% / 99.99% |
| Flips de alta confianza (p >= 0.90) | 0.0018% (1 / 54.167) |
| Perplejidad (original -> cuantizado) | 3.519 -> 3.527 (+0.225%) |

Desglose por dominio:

| Dominio | Docs | Tokens | KLD fwd (media) | KLD fwd (p95) | KLD rev (media) | Top-1 | HC flips |
|---|---:|---:|---:|---:|---:|---:|---:|
| `agentic` | 11 | 10.663 | 0.00711 | 0.0311 | 0.00715 | 97.20% | 0.000% |
| `chat` | 11 | 8.093 | 0.00937 | 0.0338 | 0.00942 | 95.65% | 0.000% |
| `code` | 10 | 8.404 | 0.00462 | 0.0238 | 0.00453 | 98.50% | 0.000% |
| `long_context` | 12 | 11.674 | 0.00549 | 0.0223 | 0.00547 | 97.04% | 0.000% |
| `multilingual` | 10 | 17.283 | 0.00926 | 0.0409 | 0.00935 | 96.44% | 0.000% |
| `raw_anchor` | 10 | 15.876 | 0.01846 | 0.0692 | 0.01879 | 94.21% | 0.018% |
| `stem` | 10 | 18.662 | 0.00308 | 0.0152 | 0.00309 | 98.38% | 0.000% |
| `structured` | 10 | 5.659 | 0.00323 | 0.0178 | 0.00325 | 98.50% | 0.000% |

El informe completo por documento esta en `eval_report.json` dentro del repositorio.

## Requisitos de hardware

- VRAM para inferencia: 4.522 GiB (4.856 GB) solo para los pesos en GPU; hay que anadir la memoria de activaciones y cache KV, que no se cuantifica en los datos disponibles.
- GPU recomendadas: no hay recomendaciones explicitas; por tamano, cabe en tarjetas consumer de 8 GB o mas (por ejemplo RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090) y en GPUs de datacenter tipo A100 o H100. El autor menciona que `fitq heal` agotaba la memoria en una GPU de 96 GB de VRAM, dato que afecta al proceso de cuantizacion, no a la inferencia.
- Cabe en consumer GPU: si, previsiblemente en tarjetas de 8 GB o superiores, dado el peso de 4.522 GiB.
- Opciones de despliegue: no se listan motores compatibles especificamente. Todos los datos indican despliegue via transformers o librerias que soporten custom_code; vLLM, llama.cpp, Ollama o TGI no se mencionan. El tensor parallelism nativo es TP=1, 2 y 4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Fuente |
|---|---|---|---|---|---|
| Ling-3.0-tiny-FITQ2-4.5bpw (esta ficha) | 1.512.977.228 | FITQ 2.0, 4.58 bpw, 4.522 GiB en GPU | no disponible | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny | 1.512.977.228 | Sin cuantizar | no disponible | no disponible en la informacion | Hugging Face |
| Ling-3.0-tiny FITQ 6 bpw (mencionado en la model card) | 1.512.977.228 | FITQ 6 bpw, 5.70 GiB | no disponible | MIT (presumible, misma familia) | Hugging Face (referencia en la model card) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint sin curar (unhealed): el proceso `fitq heal` OOM en 96 GB de VRAM, por lo que el modelo no paso la fase de curacion y puede presentar mayor degradacion que una version curada.
- La evaluacion de fidelidad la ha realizado el propio autor con su herramienta (`fitq eval`) y no se ha reproducido de forma independiente.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se puede comparar la calidad absoluta del modelo frente a alternativas.
- Los dominios `chat`, `multilingual` y `raw_anchor` muestran mayor KLD (0.00937, 0.00926 y 0.01846 respectivamente), los peores del conjunto; en `raw_anchor` se registra el unico flip de alta confianza (0.018%).
- La lista de idiomas soportados y la longitud de contexto del modelo original no estan documentadas en esta ficha, lo que limita planificar despliegues multilingues o con entradas largas.
- El modelo requiere codigo personalizado (`custom_code`), lo que anade dependencias de carga en el despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Dato llamativo: el repo tiene 0 descargas y 0 likes, y se creo el mismo dia de su publicacion (30 de diciembre de 2026), por lo que no existe evidencia de uso en comunidad.
- Licencia MIT: permite uso comercial, pero al ser un peso derivado de un modelo base, conviene verificar los terminos del modelo original inclusionAI/Ling-3.0-tiny (no disponibles aqui).

## Enlaces

- Hugging Face: https://huggingface.co/delirious6423/Ling-3.0-tiny-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio FITQ: https://github.com/Morrowmake/fitq
