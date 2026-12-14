# Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-VQ-GGUF es una cuantizacion experimental en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Baekpica. Se trata de una conversion de baja precision (aproximadamente 1,6 bits por peso en los expertos enrutados) disenada para ejecutarse en un unico DGX Spark con CUDA, manteniendo el layout, el tamano y el runtime de las releases VQ anteriores del mismo autor.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de DeepSeek con 40 capas, ventana de contexto de 1.048.576 tokens, soporte de vision (pipeline image-text-to-text), torres de borrador MTP para decodificacion especulativa y tablas Engram. La cuantizacion emplea una receta en tres fases (VQ base, iVQ y hVQ) con codebooks E4M3 por capa, asignacion ponderada por calibracion y realimentacion de error estilo GPTQ sobre la correlacion de entrada de cada experto.

Su relevancia radica en que permite ejecutar un modelo de contexto de 1M tokens y arquitectura MoE en hardware de escritorio de gama alta (DGX Spark), algo inviable con los pesos originales en FP4/FP8. No obstante, la publicacion se encuentra en estado de conversion en curso y no incluye mediciones de fidelidad ni de rendimiento de la propia cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, MTP y Engram (segun la model card del base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF; esqueleto q4_K, expertos enrutados a ~1,6 bits/peso con VQ de 13 bits (K=8192) en capas 0-13 y 12 bits (K=4096) en capas 14-39; codebooks E4M3 y ganancias F16 por fila |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (40 partes, ~113,5 GB segun la release 1017) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados, vision integrada (image-text-to-text), torres MTP (multi-token prediction) para decodificacion especulativa y tablas Engram. El contexto declarado es de 1.048.576 tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion de Baekpica sigue la receta hVQ en tres etapas sobre los pesos 1214: primero un VQ base con esqueleto q4_K y codebooks E4M3 por capa (compartidos por los 384 expertos y las proyecciones gate/up/down), con una ganancia F16 por fila de salida; despues iVQ, que pondera el entrenamiento de codebooks y la asignacion por la energia de entrada por canal de cada experto sobre un conjunto de calibracion; y por ultimo hVQ, que refita indices y ganancias con realimentacion de error estilo GPTQ/GPTVQ a traves de la correlacion de entrada del experto, con `t = 1`, damping 0 y shrink de expertos raros a 4.096 tokens. La calibracion cubre web, matematicas, codigo, chat multilingue, razonamiento, llamadas a herramientas DSML, SWE, programacion competitiva y finanzas de contexto largo.

## Capacidades

- Generacion de texto y razonamiento en contexto de hasta 1.048.576 tokens.
- Capacidades de vision: el pipeline es image-text-to-text y el repo incluye un sidecar de vision.
- Soporte de llamadas a herramientas en paralelo (parallel tool calling), segun la model card de DeepSeek.
- Razonamiento de multiples pasos y uso en entornos agente (los benchmarks de DeepSeek incluyen Terminal-Bench, SWE-sweep y OSWorld).
- Codigo y tareas de ingenieria de software.
- Matematicas e investigacion (THU-ResearchMath en los datos de DeepSeek).
- Multilinguee en ingles, chino y coreano.
- Decodificacion especulativa mediante torres MTP.
- No se menciona soporte de audio ni de modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: el modelo puede usarse en un DGX Spark con ds4-dfm-rs para autocompletado, refactorizacion y generacion de codigo, aprovechando el soporte de tool calling y los benchmarks de SWE de DeepSeek.
- Analisis de repositorios completos: con 1M tokens de contexto, es viable cargar arboles de codigo extensos y documentos tecnicos en una sola ventana para tareas de revision y auditoria.
- Agentes autonomos con herramientas: las llamadas a herramientas en paralelo reducen las rondas de interaccion, lo que resulta util en flujos de automatizacion tipo SWE-sweep u OSWorld.
- Razonamiento matematico y cientifico: los resultados de THU-ResearchMath de DeepSeek (65,7 en 1214) sugieren utilidad en resolucion de problemas de investigacion, siempre que la cuantizacion conserve la fidelidad.
- Atencion al cliente multilinguee en ingles, chino y coreano: el contexto largo permite conversaciones multi-turno con historial extenso.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o paginas escaneadas.
- Despliegue en hardware de un solo nodo: el tamano (~113,5 GB en 40 partes segun la release 1017) encaja en un DGX Spark, lo que habilita prototipos de modelos MoE grandes sin infraestructura de centro de datos.

## Benchmarks y rendimiento

La model card recoge los numeros publicados por DeepSeek para los pesos originales (no para esta cuantizacion):

| Benchmark (numeros de DeepSeek, pesos originales) | 1214 | 1017 |
|---|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 |
| SWE-sweep | 13,1 | 4,9 |
| OSWorld V2.1 (subconjunto offline) | 83,3 | 74,9 |
| THU-ResearchMath | 65,7 | 42,7 |

No se han publicado mediciones de fidelidad ni de rendimiento de esta conversion VQ/hVQ concreta; la model card indica que se anadiran cuando la conversion este verificada.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 203,1 GB en total; el GGUF base son 40 partes de unos 113,5 GB segun la release 1017, mas el sidecar de vision y las tablas Engram.
- GPU recomendadas: DGX Spark (GB10) con CUDA, segun la model card; no se mencionan otras GPU.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamano del modelo.
- Opciones de despliegue: ds4-dfm-rs (runtime del autor, CUDA) y ds4-server de YoungAi, que lee el mismo layout.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | 1.048.576 | MIT (segun este repo) | Pesos FP4/FP8; requiere mas memoria |
| DeepSeek-V4.1-Flash-1017-hVQ-GGUF | no disponible | 1.048.576 | MIT | Release anterior del mismo autor, misma receta y layout |
| DeepSeek-V4.1-Flash-1017 VQ / iVQ | no disponible | 1.048.576 | MIT | Etapas publicadas por separado de la receta 1017 |

No se dispone de datos de parametros ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Release experimental de baja precision: los expertos enrutados estan a ~1,6 bits por peso, con riesgo de degradacion de calidad frente al modelo original.
- Estado de conversion en curso en el momento de la publicacion: faltan las partes GGUF, el sidecar de vision, las tablas Engram 1214 y SHA256SUMS.
- No hay mediciones publicadas de fidelidad ni de benchmarks de esta conversion.
- Idiomas limitados a ingles, chino y coreano; no se declara soporte de castellano.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Licencia MIT declarada en el repo, pero conviene verificar las condiciones del modelo base de DeepSeek antes de uso comercial.
- Requiere runtime especifico (ds4-dfm-rs o ds4-server) y hardware DGX Spark; no hay soporte documentado para llama.cpp, vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release 1017 hVQ: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1017-hVQ-GGUF
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- Discusiones: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF/discussions
