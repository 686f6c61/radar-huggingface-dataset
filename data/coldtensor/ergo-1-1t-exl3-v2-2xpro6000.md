# ColdTensor/Ergo-1.1T-EXL3-v2-2xPRO6000

## Resumen

Ergo-1.1T-EXL3-v2-2xPRO6000 es una cuantizacion EXL3 de segunda generacion del modelo Amazon Ergo (1,1 billones de parametros, arquitectura MoE) publicada por el usuario ColdTensor. Su objetivo es hacer viable la inferencia local de un modelo de escala frontera en un par de GPUs RTX PRO 6000 Blackwell de 96 GB cada una, manteniendo la totalidad de los 16.128 expertos enrutados del modelo original. El checkpoint reduce los pesos ligados a GPU desde 2.063,5 GiB en BF16 hasta 169,76 GiB, con la tabla de embeddings F32 (8 GiB) residente en memoria del sistema.

La relevancia de esta publicacion radica en que demuestra un flujo de compresion agresivo (zero-prune, tensorfold) que preserva la calidad del modelo base mejor que una version podada anterior: en el conjunto de 364 tareas del autor, EXL3 v2 obtiene 334 aciertos frente a 328 del BF16 original, con una mejora notable en conocimiento (80/100 frente a 76/100) y una ligera perdida en matematicas (92/100 frente a 95/100 en GSM8K). El modelo base es Amazon-FMR/Ergo-bf16 y la licencia es amazon-ergo-open-weights.

El paquete incluye un kit de servicio (Dockerfile.tensorfold, serve_ergo.sh) que requiere el motor TensorFold parcheado, un drafter especulativo separado (Amazon-FMR/Ergo-dspark) y un entorno Linux con CUDA 13.2. No es un modelo plug-and-play en ecosistemas estandar como vLLM o llama.cpp: la libreria declarada es exl3 y la ejecucion depende del kit incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 64 capas, 16.128 expertos enrutados |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (limite del servidor); cache GPU de 322.048 tokens + pool en host |
| Tipos de cuantizacion | EXL3 v2 (pesos); drafter en NVFP4; cache KV en FP8 |
| Idiomas soportados | en (ingles) |
| Licencia | amazon-ergo-open-weights (other) |
| Formato de pesos | safetensors (66 shards, 130.818 tensores indexados) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 64 capas y 16.128 expertos enrutados, segun se describe en la model card. La cuantizacion EXL3 v2 aplica una tecnica denominada "zero-prune" y "tensorfold": en lugar de eliminar expertos (como hacia la version podada anterior, que retenia solo una parte), se conservan todos los expertos y se comprime la representacion de los pesos. El checkpoint final ocupa 177,81 GiB en disco (190.920.672.385 bytes en 75 archivos), de los cuales 169,76 GiB corresponden a pesos ligados a GPU y 8 GiB a embeddings F32 en memoria de sistema.

El entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detalla en la informacion disponible. La innovacion tecnica destacable de esta publicacion es el motor TensorFold parcheado, que gestiona la residencia de pesos y la cache KV: 84,26 GiB de pesos por GPU, 5,22 GiB de cache KV FP8, un anillo de transferencia de 144 MiB y 757 MiB de scratch. Ademas se emplea decodificacion especulativa mediante un drafter separado (Ergo-dspark, 6,03 GiB en disco, pesos NVFP4 de 0,91 GiB y cache de 0,63 GiB). El pool de cache KV combina 322.048 tokens en GPU con 20 GiB de memoria de sistema fijada por GPU (1.233.408 slots adicionales entre ambas).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Generacion de codigo: obtuvo 162/164 en HumanEval pass@1 en la evaluacion del autor.
- Razonamiento matematico: 92/100 en GSM8K (seed 42).
- Conocimiento general: 80/100 en un conjunto de 100 preguntas de 14 materias.
- Sesiones largas de herramientas (tool use): completo las 13 turnos de una prueba con busqueda de archivos, escritura de HTML y edicion de codigo, con 106.496 tokens ya en cache y primera respuesta en 0,87 s.
- Contexto largo: recuperacion verificada hasta 107.674 tokens; ventana configurable hasta 1.048.576 tokens.
- Servicio concurrente: cuatro peticiones simultaneas generaron 130,5 tokens/s combinados.
- Capacidad de vision opcional mediante una pasarela de CPU ("CPU vision gateway") mencionada en el runbook, aunque no se detalla su funcionamiento.
- No se documenta soporte explicito de function calling estructurado ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo resuelve tareas de sintesis de codigo con alta tasa de acierto (162/164 en HumanEval) y puede integrarse en pipelines que consuman una API compatible con OpenAI en `http://127.0.0.1:8030/v1`, seleccionando el modelo `Ergo`.
- Sesiones agenticas de larga duracion: con una ventana de hasta 1.048.576 tokens y recuperacion verificada a 107.674 tokens, es adecuado para agentes que encadenan busquedas de archivos, edicion de codigo y escritura de documentos en una sola sesion, como demuestra la prueba de 13 turnos.
- Analisis de repositorios completos: la ventana extendida permite cargar arboles de codigo extensos y hacer preguntas sobre ellos sin truncar, apoyandose en el pool de cache KV en host para sostener el contexto.
- Servicio compartido para equipos pequenos: con cuatro peticiones concurrentes a 130,5 tokens/s combinados, puede desplegarse como endpoint interno para un equipo de desarrollo que necesite asistencia de codigo y conocimiento.
- Investigacion sobre cuantizacion extrema: el checkpoint y el kit de servicio sirven como referencia reproducible para estudiar el impacto de EXL3 v2 frente a BF16 en tareas de codigo, matematicas y conocimiento, con intervalos de confianza y pruebas de McNemar documentados.
- Evaluacion de modelos de escala frontera en hardware de gama profesional: permite a laboratorios con dos RTX PRO 6000 Blackwell validar comportamientos de un modelo de 1,1T sin acceso a clusters de A100/H100.
- Generacion de documentacion tecnica y HTML: la prueba de sesion larga incluye escritura de HTML, lo que sugiere uso para generar documentacion o paginas a partir de contexto de codigo.

## Benchmarks y rendimiento

Resultados del autor sobre 364 tareas con decodificacion greedy y razonamiento activado. La referencia BF16 proviene de resultados en cache del endpoint `amazon/ergo-1.0` de OpenRouter.

| Test | BF16 | Tomd7 Compact | Pruned EXL3 | EXL3 v2 |
|---|---:|---:|---:|---:|
| HumanEval, pass@1 | 157/164 | 142/164 | 151/164 | 162/164 |
| GSM8K, seed 42 | 95/100 | 87/100 | 89/100 | 92/100 |
| Knowledge, 14 subjects | 76/100 | 67/100 | 58/100 | 80/100 |
| All tasks | 328/364 | 296/364 | 298/364 | 334/364 |
| Accuracy | 90,1% | 81,3% | 81,9% | 91,8% |

Intervalos de Wilson al 95% para la precision global: 88,5%-94,2% (EXL3 v2) y 86,6%-92,8% (BF16). Comparaciones pareadas de EXL3 v2 frente a BF16 (p-valores exactos de McNemar a dos colas): HumanEval +3,0 (0,180); GSM8K -3,0 (0,453); Knowledge +4,0 (0,455); todas las tareas +1,6 (0,377). El autor senala que la diferencia global no es concluyente en esta muestra y que la prueba no establece equivalencia.

Rendimiento de inferencia medido por el autor: 120,1 tokens/s en una peticion de Python muestreada; 130,5 tokens/s combinados con cuatro peticiones concurrentes; primera respuesta en 0,87 s con 106.496 tokens en cache.

## Requisitos de hardware

- Dos GPUs RTX PRO 6000 Blackwell (96 GB cada una), Linux, Docker, NVIDIA Container Toolkit y driver compatible con CUDA 13.2.
- 64 GiB de RAM de sistema libre para la cache por defecto; al menos 16 GiB si se usa `ERGO_KV_HOST_GIB=0 ERGO_CTX=262144`.
- 185 GiB de disco para el checkpoint y el drafter, mas espacio para la build de Docker.
- Residencia en GPU al arranque: 92,95 GiB por GPU (84,26 GiB de pesos, 5,22 GiB de cache KV FP8, 144 MiB de anillo de transferencia, 757 MiB de scratch, 0,91 GiB de drafter NVFP4 y 0,63 GiB de cache del drafter). Durante la sesion larga la memoria libre cayo a 621 MiB en GPU 0 y 838 MiB en GPU 1.
- Mapa de colocacion probado: 400 W + 300 W (segun el runbook).
- Despliegue: exclusivamente mediante el kit TensorFold incluido (Dockerfile.tensorfold y serve_ergo.sh), con endpoint compatible con OpenAI en el puerto 8030. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) por el volumen de pesos y la necesidad de un motor parcheado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Precision global (364 tareas) |
|---|---|---|---|---|---|
| Ergo-1.1T-EXL3-v2-2xPRO6000 | 1,1T (MoE) | hasta 1.048.576 | amazon-ergo-open-weights | safetensors EXL3 | 91,8% |
| Amazon-FMR/Ergo-bf16 (base) | 1,1T (MoE) | no disponible | amazon-ergo-open-weights | safetensors BF16 | 90,1% |
| Tomd7 Compact GGUF | no disponible | no disponible | no disponible | GGUF | 81,3% |
| Pruned EXL3 (version anterior) | 1,1T (MoE, podado) | no disponible | amazon-ergo-open-weights | safetensors EXL3 | 81,9% |

Las tres alternativas son variantes del mismo modelo base; no se dispone de datos de modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`language: en`); no se documenta capacidad multilingue.
- La licencia amazon-ergo-open-weights es de tipo "other"; deben revisarse los terminos de LICENSE.md antes de cualquier uso comercial.
- La comparacion con BF16 no establece equivalencia estadistica: la diferencia global de +1,6 puntos tiene p=0,377 y el autor lo reconoce explicitamente.
- Perdida de rendimiento en matematicas frente al BF16 original (92/100 frente a 95/100 en GSM8K).
- Requiere hardware muy especifico (dos RTX PRO 6000 Blackwell) y un motor TensorFold parcheado; no es portable a stacks estandar de inferencia.
- La memoria libre durante sesiones largas cae a menos de 1 GiB por GPU, lo que deja poco margen para picos o configuraciones de contexto mayores.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no se publican evaluaciones de sesgos.
- La version podada anterior mostraba una degradacion severa en conocimiento (58/100), lo que sugiere que variantes de cuantizacion mas agresivas pueden perder fiabilidad factual.
- El recuento de parametros (1,1T) no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColdTensor/Ergo-1.1T-EXL3-v2-2xPRO6000
- Arbol de archivos y kit de servicio: https://huggingface.co/ColdTensor/Ergo-1.1T-EXL3-v2-2xPRO6000/tree/main
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Alternativa comparada (Tomd7 Compact GGUF): https://huggingface.co/To
