# BlivionIaG/Inkling-2-Mini-HI2-v7-3.75bpw

## Resumen

Inkling-2-Mini-HI2-v7-3.75bpw es una cuantizacion nativa en formato HI2 v7.0 (esquema `HI2BLOB7` sobre safetensors) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario BlivionIaG. El checkpoint reduce el modelo base a 13,9204 GiB repartidos en 27 shards safetensors, con una tasa media de 3,75 bits por peso (bpw) en los expertos enrutados del bloque MoE, manteniendo en BF16/F32 las proyecciones densas criticas, las normas, los routers y los pesos de vision y MTP.

La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion especifica (calibracion hessiana con 48 visitas en bucle, asignacion tipo knapsack de tasa-distorsion y QAD con `row_scale` congelado) aplicada a un modelo MoE multimodal con vision y MTP. El autor publica metricas de fidelidad frente al profesor (PPL, KLD, JSD, tasa de acuerdo top-1/top-5 y aceptacion esperada) sobre 36.735 posiciones de token en seis dominios, lo que permite evaluar el impacto real de la cuantizacion sin depender de benchmarks genericos.

No obstante, el repositorio no incluye informacion sobre el modelo base (parametros totales, contexto, idiomas, datos de entrenamiento) ni resultados de benchmarks estandar. Toda la informacion disponible se refiere al proceso de cuantizacion y a su fidelidad respecto al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y MTP (segun tags y estructura de pesos del checkpoint; detalles del modelo base no disponibles) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HI2 v7.0 nativo: expertos enrutados en 3,25 / 3,50 / 3,75 / 4,00 / 4,25 bpw y `plain8` (8 bpw); proyecciones densas y `lm_head` en `hi2v7 plain8`; embeddings, normas, routers, `attn_res`, controladores de bucle, convs cortas, `attn_sink_proj` y `rel_logits_proj` en BF16/F32; vision y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (27 shards, 29.012 tensores indexados; sin ficheros `.hix2pack`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, que segun los tags y la estructura de pesos es un transformer MoE multimodal con torre de vision (`vision.safetensors`, 422 tensores BF16) y cabezas MTP/DSpark (`mtp.safetensors`). El bloque MoE consta de 24 capas con 128 expertos enrutados cada una (3.072 expertos en total), y el modelo base presenta un patron de ejecucion en bucle: capas 0-5 visitadas una vez, capas 6-17 visitadas tres veces con `attn_res` y mensajes cruzados entre pasadas (`msg_queries`/`msg_gate`), y capas 18-23 visitadas una vez, sumando 48 visitas programadas.

La cuantizacion se realizo con el pipeline HI2 v7.0 del autor: calibracion hessiana agrupando activaciones y Hessianos a lo largo de las 48 visitas del bucle, asignacion de codecs por experto mediante knapsack de tasa-distorsion sobre la escalera `LADDER_375` (3,25 a 4,25 bpw mas `plain8`, sin suelo en 3,00), y QAD con 200 pasos, batch 4, `seq_len` 2048, `l2_reg` 0,01, evaluacion cada 25 pasos y `rfs_a` 0,060. El corpus de calibracion `hi2-v7-curated-real-v1` contiene 524.288 tokens de entrenamiento y 16.384 de evaluacion en 15 categorias, solo texto real y sin tokens sinteticos. La mezcla final de codecs en expertos es: 35,58% a 3,25 bpw, 16,83% a 3,50 bpw, 15,36% a 3,75 bpw, 12,60% a 4,00 bpw, 17,22% a 4,25 bpw y 2,41% en `plain8`.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Razonamiento y dialogo multi-turno, segun los dominios evaluados (`chat_reasoning`).
- Codigo agentico (`agentic_coding`) y uso de herramientas (`tool_use`), evidenciado por los dominios de evaluacion del autor.
- Investigacion profunda (`deep_research`) y manejo de cola larga (`long_tail`).
- Soporte de vision mediante torre visual BF16 preservada byte a byte respecto al modelo base.
- Soporte de MTP (multi-token prediction) mediante pesos `mtp.safetensors` preservados.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imagenes y texto en el mismo pipeline (`image-text-to-text`), por lo que puede usarse en interfaces de atencion al cliente donde el usuario adjunta capturas o fotos y espera respuesta textual; la torre de vision se mantiene en BF16 sin perdida respecto al original.
- Generacion de codigo en pipelines agenticos: el dominio `agentic_coding` muestra una ratio de PPL de 1,00338 frente al profesor y un 96,613% de acuerdo top-1, lo que indica que la cuantizacion apenas degrada la distribucion en tareas de codigo con herramientas.
- Automatizacion con tool calling: el dominio `tool_use` presenta ratio de PPL 1,00117 y 97,102% de aceptacion esperada, adecuado para integrar el modelo en orquestadores que emiten llamadas a funciones.
- Investigacion y sintesis documental: el dominio `deep_research` mantiene 94,822% de acuerdo top-1 y 95,271% de aceptacion esperada, suficiente para tareas de resumen y extraccion sobre documentos largos si el contexto del modelo base lo permite.
- Despliegue en infraestructura con VRAM limitada: al reducir el checkpoint a 13,9204 GiB (frente a un modelo base con expertos en NVFP4/MXFP8 y densos en BF16), el modelo puede servirse en una unica GPU de 24 GB o en dos de 16 GB, algo inviable con el checkpoint original en precision completa.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `hi2v7_report.json`, `qad.json` y `tensor_sha256_manifest.json`, utiles para reproducir y auditar el proceso de cuantizacion en entornos de investigacion.
- Fine-tuning ligero sobre el checkpoint cuantizado: los pesos densos criticos y las normas permanecen en BF16/F32, lo que facilita adaptadores o ajustes de bajo rango sobre esas capas sin tocar los expertos cuantizados.

## Benchmarks y rendimiento

El autor publica una evaluacion teacher-forced sobre 18 ventanas naturales de 6 dominios (36.735 posiciones de token, `min_len` 1950, `max_len` 2048, sin padding) frente al checkpoint oficial thinkingmachines/Inkling-2-Mini como profesor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Resultados agrupados:

| Modo | PPL profesor | PPL candidato | Ratio PPL | KLD medio | KLD mediano | JSD | Acuerdo top-1 | Flips top-1 | Acuerdo top-5 | Aceptacion esperada |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| W-only | 3,8744 | 3,8943 | 1,00513 | 0,009968 | 0,003577 | 0,002436 | 96,110% | 1.429 | 99,992% | 96,590% |
| W+A8 | 3,8744 | 3,8948 | 1,00525 | 0,010391 | 0,003668 | 0,002552 | 95,977% | 1.478 | 99,992% | 96,515% |

Desglose por dominio (modo W+A8):

| Dominio | Tokens | PPL profesor | PPL candidato | Ratio PPL | KLD medio | KLD mediano | JSD | Acuerdo top-1 | Acuerdo top-5 | Aceptacion esperada |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| wikitext2 | 6.141 | 7,1801 | 7,2425 | 1,00869 | 0,011891 | 0,005406 | 0,002927 | 95,147% | 100,000% | 95,882% |
| chat_reasoning | 6.030 | 3,9606 | 3,9579 | 0,99932 | 0,006128 | 0,003270 | 0,001530 | 96,534% | 100,000% | 97,060% |
| agentic_coding | 6.141 | 2,9268 | 2,9367 | 1,00338 | 0,008866 | 0,001567 | 0,002177 | 96,613% | 100,000% | 97,139% |
| tool_use | 6.141 | 2,8190 | 2,8222 | 1,00117 | 0,008089 | 0,001786 | 0,001989 | 96,352% | 99,967% | 97,102% |
| deep_research | 6.141 | 3,9836 | 4,0439 | 1,01516 | 0,019578 | 0,006377 | 0,004740 | 94,822% | 99,984% | 95,271% |
| long_tail | 6.141 | 3,6204 | 3,6340 | 1,00377 | 0,007719 | 0,003978 | 0,001929 | 96,401% | 100,000% | 96,647% |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 13,9204 GiB en disco; en carga completa en GPU se requiere al menos 14 GB de VRAM para los pesos, mas overhead de KV cache y activaciones. El tamaño del contexto no esta disponible, por lo que no puede estimarse el KV cache.
- GPU recomendadas: por encima de 16 GB de VRAM (RTX 4090 24 GB, L40S 48 GB, A100 40/80 GB, H100 80 GB) para cargar el checkpoint completo en una sola GPU. Con 16 GB (RTX 4080, A4000 16 GB) el ajuste es muy justo y puede requerir descarga parcial de capas.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con margen amplio; en RTX 4080/A4000 16 GB con margen minimo.
- Opciones de despliegue: el formato es safetensors con esquema HI2 v7.0 (`HI2BLOB7`), que no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa. El autor indica que el checkpoint se consume a traves de la libreria `BlivionIaG/hix2` (decodificacion via `hi2_v7.zig` C-ABI). No se ha documentado soporte en otros motores de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos del modelo base (parametros, contexto, benchmarks) ni de especificaciones de alternativas comparables en la informacion proporcionada. La unica comparacion posible es frente al checkpoint oficial thinkingmachines/Inkling-2-Mini, del que este repositorio es una cuantizacion:

| Aspecto | Inkling-2-Mini oficial | Inkling-2-Mini-HI2-v7-3.75bpw |
|---|---|---|
| Expertos enrutados | NVFP4 (capas 0-19) y MXFP8 (capas 20-23) | HI2 v7.0 a 3,25-4,25 bpw y `plain8` |
| Densos | BF16/F32 | `hi2v7 plain8` en 121 proyecciones; resto BF16/F32 |
| Vision y MTP | BF16 | BF16 (byte-exacto) |
| Tamano del checkpoint | no disponible | 13,9204 GiB en 27 shards |
| Licencia | no disponible en esta ficha | Apache 2.0 |
| Fidelidad | referencia (profesor) | Ratio PPL 1,00525, acuerdo top-1 95,977% |

Alternativas de terceros: no disponible.

## Limitaciones y advertencias

- El checkpoint requiere un runtime especifico (`BlivionIaG/hix2` con el esquema `HI2BLOB7`); no es cargable con las herramientas habituales (transformers estandar, vLLM, llama.cpp) sin soporte adicional, lo que limita su portabilidad.
- El repositorio omite `hf_quant_config.json`, por lo que las herramientas que dependen de esa configuracion estandar no reconoceran la cuantizacion.
- El autor advierte de que el recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- La evaluacion de fidelidad es teacher-forced sobre texto; no cubre generacion libre, ni tareas de vision, ni uso de MTP, por lo que el rendimiento real en produccion puede diferir.
- El dominio `deep_research` muestra la mayor degradacion (ratio PPL 1,01516, KLD medio 0,019578, acuerdo top-1 94,822%), por lo que tareas de investigacion larga son las mas sensibles a la cuantizacion.
- El modo `W+A8` (activaciones INT8 sobre entradas rotadas FWHT-128) degrada ligeramente mas que `W-only` (ratio PPL 1,00525 frente a 1,00513); en produccion conviene elegir el modo segun tolerancia a latencia y precision.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no puede garantizarse cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base thinkingmachines/Inkling-2-Mini debe verificarse por separado, ya que su licencia no se indica en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BlivionIaG/Inkling-2-Mini-HI2-v7-3.75bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio `hix2` del autor (referenciado en la model card): https://github.com/BlivionIaG/hix2 (referencia `BlivionIaG/hix2@3e2ebdc7`, PR #430)
- Referencia `hi2` del autor (referenciada en la model card): `BlivionIaG/hi2@7c3ff78`, PR #185
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
