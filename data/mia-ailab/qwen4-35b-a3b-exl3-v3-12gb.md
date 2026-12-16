# Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-12GB

## Resumen

Qwen4-35B-A3B-EXL3-v3-12GB es una cuantizacion EXL3 (formato de ExLlamaV3) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Mia-AiLab. El objetivo es ofrecer una build de 12 GB de VRAM (2,0 bits por peso) que mantenga el comportamiento del modelo base BF16 con una perdida de fidelidad medida y acotada. Los pesos de texto en GPU ocupan 10,15 GiB; el repositorio completo pesa 21,68 GiB (2,13 bpw de media), incluyendo Vision, MTP y una tabla Engram cuantizada en RAM de host (~9,8 GiB frente a ~40 GiB en BF16).

El modelo base es un MoE multimodal (image-text-to-text) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun el nombre del repositorio. La cuantizacion esta pensada para ExLlamaV3 v1.7.1+ y TabbyAPI, y conserva Vision, decodificacion especulativa MTP y Engram sin necesidad de shards externos del modelo base.

Es relevante porque permite ejecutar un MoE multimodal de 35B en GPUs de 12 GB de VRAM con soporte de tool calling, codigo y agentes, a cambio de una degradacion medible: KL global de 0,06111 nats frente a BF16 y 92,73% de acuerdo Top-1 sobre 123 conversaciones held-out de 4K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) del base Qwen4-35B-A3B; cuantizacion EXL3 (ExLlamaV3) |
| Parametros totales | 35B (segun nombre del repo); metadatos Hub de pesos completos: 6.313.101.808 |
| Parametros activos | 3B (segun nombre del repo, A3B) |
| Longitud de contexto | No disponible de forma explicita; evaluado hasta 4.096 tokens con QSA dispersa mas alla de 2.051 |
| Tipos de cuantizacion | EXL3 2,0 bpw (build de 12 GB); la serie v3 incluye 2,5 / 3,0 / 3,5 / 4,0 bpw |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal derivada de Qwen/Qwen4-35B-A3B (commit c93e56b8). El repositorio no documenta detalles del preentrenamiento del base (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde a la model card del modelo original, no incluida aqui. La cuantizacion EXL3 v3 se evaluo con teacher forcing sobre vocabulario completo (248.320 tokens) frente al BF16 original, en 123 conversaciones held-out de 4K tokens (255.894 tokens totales, 128.946 tokens de asistente puntuados, 11 dominios y 43.409 tokens dispersos mas alla de la posicion 2051, stride 4, sin solapamiento con calibracion).

La innovacion tecnica principal es el propio esquema de cuantizacion: EXL3 a 2,0 bpw con kernels por defecto y una variante FP16, manteniendo Vision, decodificacion especulativa MTP y la tabla Engram cuantizada en RAM de host (de ~40 GiB BF16 a ~9,8 GiB). El texto en GPU ocupa 10,15 GiB y el total del repo 21,68 GiB (2,13 bpw promedio). Frente a la build EXL3 v2 de 12 GB, v3 reduce el KL global un 14,7% (0,07161 a 0,06111) y mejora el Top-1 en +0,98 puntos (91,75% a 92,73%).

## Capacidades

- Generacion de texto multimodal image-text-to-text (Vision habilitada).
- Razonamiento, matematicas y generacion/edicion de codigo.
- Tool calling: llamadas simples y paralelas, con abstencion de herramienta.
- Agentes y razonamiento multi-paso (multi-step tools, agentic coding).
- Conversacion multi-turno y contexto largo (evaluado hasta 4.096 tokens, con QSA dispersa mas alla de 2.051).
- Decodificacion especulativa MTP para acelerar inferencia.
- Idiomas: ingles y chino.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 4K tokens; el acuerdo Top-1 en multi-turn chat es 88,27%, suficiente para respuestas informativas pero con supervision recomendada.
- Generacion de codigo en produccion: 92,58% de Top-1 en generacion de codigo y 95,53% en edicion; integrable en pipelines de CI/CD con tool calling para invocar linters o ejecutar tests.
- Agentes de codigo: el dominio agentic coding alcanza 95,43% de Top-1, adecuado para tareas de edicion guiada por herramientas en entornos de desarrollo.
- Automatizacion con function calling: 97,15% de Top-1 en llamadas paralelas y 97,32% en llamadas simples; util para orquestar APIs en flujos de trabajo.
- Analisis de documentos e imagenes: al ser image-text-to-text, permite extraer informacion de capturas o diagramas combinados con texto, con Vision activa.
- Despliegue en hardware de consumo: con 10,15 GiB de pesos de texto en GPU, cabe en GPUs de 12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) usando ExLlamaV3 o TabbyAPI, para prototipado local y asistentes personales.
- Asistencia matematica: 94,42% de Top-1 en el dominio de matematicas; util como tutor o verificador en entornos educativos con revision humana.
- Razonamiento multi-paso con herramientas: 90,92% de Top-1 en multi-step tools, para flujos que requieren encadenar varias llamadas.

## Benchmarks y rendimiento

Evaluacion teacher-forced frente a Qwen/Qwen4-35B-A3B BF16 sobre 123 conversaciones held-out de 4K tokens (255.894 tokens totales, 128.946 tokens de asistente):

| Metrica | EXL3 v3 (12GB, default) | EXL3 v3 (FP16 kernels) | EXL3 v2 (12GB) |
|---|---:|---:|---:|
| KL global vs BF16 (nats) | 0,06111 | 0,06016 | 0,07161 |
| Acuerdo Top-1 global | 92,73% | 92,81% | 91,75% |
| PPL cuantizada (BF16: 1,9880) | 1,9968 (+0,44%) | 1,9943 (+0,32%) | no disponible |
| KL contexto disperso (>2.051) | 0,04193 | 0,04079 | no disponible |
| Top-1 contexto disperso (>2.051) | 93,89% | 93,90% | no disponible |
| Pesos de texto en GPU / tamano total | 10,15 GiB / 21,68 GiB | 10,15 GiB / 21,68 GiB | no disponible |

Resultados por dominio (build 12GB, default):

| Dominio | Tokens puntuados | KL default | Top-1 default | PPL cuantizada (drift) |
|---|---:|---:|---:|---:|
| Parallel tool calls | 6.109 | 0,02742 | 97,15% | 1,3572 (-0,52%) |
| Single tool calls | 5.719 | 0,03960 | 97,32% | 1,2977 (-0,22%) |
| Matematicas | 26.820 | 0,04097 | 94,42% | 1,5765 (+0,71%) |
| Edicion de codigo | 13.420 | 0,04206 | 95,53% | 1,6376 (-0,07%) |
| Generacion de codigo | 23.425 | 0,04323 | 92,58% | 2,1861 (+1,14%) |
| Multi-step tools | 9.423 | 0,05464 | 90,92% | 2,0491 (-1,26%) |
| Chat general | 13.472 | 0,07686 | 90,09% | 2,7535 (+0,40%) |
| Agentic coding | 5.035 | 0,08054 | 95,43% | 1,6875 (-2,02%) |
| Chat corto | 6.803 | 0,10712 | 90,67% | 2,5446 (+2,33%) |
| Abstencion de herramienta | 8.586 | 0,10910 | 88,75% | 2,6153 (+0,88%) |
| Chat multi-turno | 10.134 | 0,11735 | 88,27% | 2,9659 (+1,03%) |

Fidelidad por posicion de contexto (build 12GB, default):

| Rango de posicion | Tokens puntuados | KL default | Top-1 default | Drift PPL |
|---|---:|---:|---:|---:|
| 1 - 512 | 18.708 | 0,10075 | 90,62% | +0,66% |
| 513 - 2.048 | 66.750 | 0,06254 | 92,56% | +0,32% |
| 2.049 - 4.096 | 43.488 | 0,04196 | 93,90% | +0,53% |
| >2.051 (QSA dispersa) | 43.409 | 0,04193 | 93,89% | +0,53% |

Serie completa EXL3 v3 (referencia de la model card):

| Tier | VRAM de texto en GPU | Tamano total | KL default | Top-1 | KL disperso >2K |
|---|---:|---:|---:|---:|---:|
| 24GB (4,0 bpw) | 17,65 GiB | 29,18 GiB | 0,01375 | 96,65% | 0,00954 |
| 3,5 bpw | 15,78 GiB | 27,31 GiB | 0,01751 | 96,09% | 0,01317 |
| 3,0 bpw | 13,90 GiB | 25,43 GiB | 0,02274 | 95,48% | 0,01601 |
| 16GB (2,5 bpw) | 12,03 GiB | 23,56 GiB | 0,03576 | 94,49% | 0,02428 |
| 12GB (2,0 bpw) | 10,15 GiB | 21,68 GiB | 0,06111 | 92,73% | 0,04193 |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de fidelidad de cuantizacion frente al BF16, no de capacidad absoluta.

## Requisitos de hardware

- VRAM para inferencia: 10,15 GiB de pesos de texto en GPU; el total del repo es 21,68 GiB, incluyendo Vision, MTP y Engram (~9,8 GiB en RAM de host).
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4070 Ti) para la build de 12 GB; A100/H100 no son necesarias para esta cuantizacion, aunque permiten usar tiers superiores (16GB, 24GB, 3,5bpw, 3,0bpw) con menor KL.
- Cabe en GPU de consumo: si, en modelos de 12 GB o mas, siempre que se reserve RAM de host para Engram.
- Opciones de despliegue: ExLlamaV3 v1.7.1+ y TabbyAPI. No se indica compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona decodificacion especulativa MTP pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / VRAM | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v3-12GB (este) | 35B totales / 3B activos | EXL3 2,0 bpw, 10,15 GiB GPU | evaluado hasta 4K | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-v3-16GB | 35B / 3B | EXL3 2,5 bpw, 12,03 GiB GPU | evaluado hasta 4K | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-v3-24GB | 35B / 3B | EXL3 4,0 bpw, 17,65 GiB GPU | evaluado hasta 4K | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | BF16 | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a tiers de la misma serie y al base BF16, que son los unicos modelos con datos en la informacion disponible. No se dispone de datos de modelos de otros fabricantes para comparar.

## Limitaciones y advertencias

- La cuantizacion a 2,0 bpw introduce una degradacion medible: KL global de 0,06111 nats y Top-1 de 92,73% frente a BF16. Los dominios mas afectados son chat multi-turno (88,27% Top-1), abstencion de herramienta (88,75%) y chat corto (90,67%).
- La fidelidad empeora en las primeras posiciones de contexto: KL de 0,10075 y Top-1 de 90,62% en el rango 1-512, frente a 0,04196 y 93,90% en 2.049-4.096.
- La evaluacion se realizo sobre conversaciones de 4K tokens; el comportamiento mas alla de esa longitud no esta documentado.
- Riesgo de alucinacion inherente al modelo base; no se han publicado tasas de alucinacion especificas para esta cuantizacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; el modelo base es de Qwen y la cuantizacion de Mia-AiLab.
- Dependencia de software: requiere ExLlamaV3 v1.7.1+ o TabbyAPI; no es compatible con motores GGUF (llama.cpp, Ollama) ni con TGI segun la informacion disponible.
- Requiere RAM de host adicional para la tabla Engram (~9,8 GiB), lo que condiciona el despliegue en equipos con poca memoria del sistema.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de las cifras de evaluacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-12GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Perfil de Qwen en Hugging Face: https://huggingface.co/Qwen
- Perfil de turboderp: https://github.com/turboderp-org
- Tiers de la serie EXL3 v3: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB, https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.5bpw, https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.0bpw, https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-16GB
