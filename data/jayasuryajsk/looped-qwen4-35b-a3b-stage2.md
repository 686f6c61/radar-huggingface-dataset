# jayasuryajsk/Looped-Qwen4-35B-A3B-Stage2

## Resumen

Looped-Qwen4-35B-A3B-Stage2 es una conversion de parametros completos de Qwen/Qwen4-35B-A3B a una arquitectura de transformer con bucles (looped transformer), publicada por el usuario jayasuryajsk en Hugging Face. El modelo parte del checkpoint base de Qwen4 (35.041.875.072 parametros totales, arquitectura MoE de tipo qwen4_moe_text) y anade un puente de bucles denominado Qwen4LoopBridge que permite reutilizar las capas intermedias 12 a 27 varias veces durante la inferencia, con el objetivo de aumentar la profundidad efectiva de computo sin incrementar el numero de parametros.

El entrenamiento se estructura en dos fases. La primera es una autodestilizacion pura de dos perillas que convierte cadenas de pensamiento verbales en bucles silenciosos con T=1, 2 y 3 sobre las capas medias, mediante un puente de cuatro ramas con inicializacion a cero. La segunda fase aplica RLVR iterativo on-policy con GRPO (con clip-higher de DAPO y ventajas sin sesgo de Dr. GRPO) estrictamente en T=2 y T=3, sobre tests unitarios ejecutables de Python, matematicas, razonamiento procedural y tool calling.

La relevancia del modelo es experimental: explora si el computo recurrente sobre capas compartidas puede mejorar el razonamiento sin escalar el numero de parametros. Es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin resultados de evaluacion publicados en la model card, por lo que debe tratarse con cautela en cualquier evaluacion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped-transformer), tipo qwen4_moe_text, con Qwen4LoopBridge sobre capas 12-27 |
| Parametros totales | 35.041.875.072 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (la model card menciona anclaje de replay en ingles Top-16) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 70,1 GB; la tabla N-gram congelada de 38,15 GiB se omite y se referencia via looped_manifest.json) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo qwen4_moe_text convertido a transformer con bucles. La innovacion central es el Qwen4LoopBridge, un modulo de cuatro ramas con inicializacion a cero que inyecta el estado oculto de vuelta en las capas 12 a 27 para repetir ese bloque de capas un numero variable de veces (T). En la fase 1, el modelo aprende por autodestilizacion a sustituir cadenas de pensamiento verbales por estos bucles silenciosos con T=1, 2 y 3. En la fase 2 se aplica RLVR iterativo on-policy con GRPO, usando clip-higher de DAPO y ventajas sin sesgo de Dr. GRPO, unicamente en T=2 y T=3.

Los datos de entrenamiento de la fase 2 combinan tests unitarios ejecutables de Python (BigCodeBench y TACO verificados), OpenR1-Math, tareas de razonamiento procedural sobre estados, grafos y logica, y tool calling de Nemotron, con un anclaje de replay en ingles Top-16 para mitigar el olvido catastrofico. Los metadatos de entrenamiento indican 6 rondas, 138 pasos de GRPO, 1440 trayectorias generadas, 95 grupos conservados y 6893,4 segundos de entrenamiento. El checkpoint omite la tabla N-gram congelada de 38,15 GiB (layers[1].ple.ple_embedding) para reducir el almacenamiento a unos 65,3 GiB, y la referencia al modelo base se resuelve mediante looped_manifest.json.

## Capacidades

- Generacion de texto y razonamiento con computo recurrente: el modelo puede ejecutar el bloque de capas 12-27 un numero configurable de veces (T=1, 2, 3), lo que permite ajustar el esfuerzo de computo en inferencia.
- Razonamiento matematico: entrenado con OpenR1-Math en la fase de RLVR.
- Generacion y ejecucion de codigo Python: el RLVR se aplica sobre tests unitarios ejecutables de BigCodeBench y TACO verificados.
- Tool calling y function calling: incluye datos de Nemotron tool-calling en el entrenamiento de la fase 2.
- Razonamiento procedural: tareas de estado, grafos y logica disenadas de forma procedimental.
- Modo de bucles silenciosos: sustituye cadenas de pensamiento verbales por iteraciones internas sobre capas medias.
- Capacidades multilingues: no documentadas; el unico idioma mencionado es el ingles (anclaje de replay Top-16).

## Casos de uso

- Investigacion sobre computo recurrente: el modelo sirve como banco de pruebas para estudiar si repetir capas mejora el razonamiento frente a escalar parametros, comparando T=1, T=2 y T=3 sobre el mismo checkpoint.
- Generacion de codigo verificable: dado que el RLVR se entreno sobre tests unitarios ejecutables, puede emplearse en pipelines que generan funciones Python y las validan contra una suite de tests, aunque requiere evaluacion propia previa.
- Razonamiento matematico asistido: util para experimentos de resolucion de problemas de OpenR1-Math con distintos niveles de computo recurrente.
- Agentes con tool calling: el entrenamiento con datos de Nemotron permite prototipar agentes que invocan funciones, siempre que se valide el comportamiento real del checkpoint.
- Reproduccion de experimentos de RLVR: los metadatos de entrenamiento (rondas, pasos GRPO, trayectorias) permiten replicar el pipeline con GRPO, DAPO y Dr. GRPO.
- Estudio de destilacion de CoT: la fase 1 convierte cadenas verbales en bucles silenciosos, lo que resulta util para investigar representaciones internas del razonamiento.
- Analisis de eficiencia computacional: comparar latencia y calidad entre T=1 y T=3 permite medir el coste real del computo recurrente en produccion.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con las columnas MATH-500, BigCodeBench, Procedural (OOD) y Tool-Calling, pero las celdas de resultados estan vacias en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35.041.875.072 parametros en safetensors, los pesos en BF16 ocupan aproximadamente 70 GB; en FP8 unos 35 GB; en cuantizaciones de 4 bits unos 18-20 GB, aunque no se documentan conversiones oficiales.
- GPU recomendadas: para BF16 se necesitan al menos dos A100 80 GB o una H100 80 GB con margen limitado; para FP8 una H100 80 GB o dos A100 40 GB.
- GPU de consumo: en 4 bits podria caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), pero sin confirmacion del autor y con el riesgo de que la tabla N-gram omitida deba resolverse contra el modelo base.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la arquitectura con bucles y el manifiesto looped_manifest.json probablemente requieren codigo personalizado.
- Latencia y throughput: no disponibles; el coste depende linealmente de T (1, 2 o 3 pasadas por el bloque de capas 12-27).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Stage2 | 35,04 B | no disponible | MoE con bucles + RLVR | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | MoE estandar | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Ausencia total de resultados de evaluacion: la tabla de benchmarks de la model card esta vacia, por lo que no hay evidencia publicada de mejora frente al modelo base.
- Modelo experimental sin traccion: cero descargas y cero likes en el momento de la consulta; no ha sido validado por la comunidad.
- Checkpoint incompleto por diseno: omite la tabla N-gram congelada de 38,15 GiB (layers[1].ple.ple_embedding), que debe recuperarse del modelo base Qwen/Qwen4-35B-A3B mediante looped_manifest.json; un uso incorrecto del manifiesto produce un modelo no funcional.
- Requiere codigo de inferencia personalizado: la arquitectura con bucles y el puente Qwen4LoopBridge no son compatibles con los runners estandar sin adaptacion.
- Idiomas: solo se documenta anclaje en ingles; el comportamiento en castellano no esta verificado y el riesgo de degradacion es alto.
- Riesgo de alucinacion: no cuantificado; el entrenamiento con RLVR sobre tests ejecutables no garantiza correccion fuera de distribucion.
- Sesgos: no documentados por el autor.
- Licencia apache-2.0: permite uso comercial, pero al derivar del modelo base Qwen4 conviene verificar las condiciones de dicho modelo base.
- Contexto maximo no documentado: no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Coste computacional variable: T=3 triplica las pasadas por el bloque de capas 12-27, con el impacto correspondiente en latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayasuryajsk/Looped-Qwen4-35B-A3B-Stage2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifiesto del checkpoint: looped_manifest.json (incluido en el repositorio del modelo)
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
