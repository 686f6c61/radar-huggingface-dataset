# halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF

## Resumen

halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF es una compilacion GGUF del modelo Qwen4-35B-A3B (arquitectura MoE de 35 mil millones de parametros totales y 3 mil millones activos) en la que se ha fusionado la LoRA omp-v3 de wolfiesch sobre la cuantizacion IQ3_XXS de ISTA-DASLab. El resultado es un modelo orientado a agentes de programacion que genera entre un 17 % y un 36 % menos de tokens por respuesta, lo que se traduce en respuestas entre un 13 % y un 41 % mas rapidas, manteniendo tasas de acierto dentro del ruido estadistico en HumanEval+ y MBPP+.

La relevancia de esta ficha radica en que el LoRA esta integrado en los pesos, de modo que el modelo se carga como cualquier GGUF upstream, incluso en aplicaciones que no pueden aplicar LoRA en tiempo de ejecucion. El precio a pagar es una menor cobertura de casos limite en especificaciones estrictas: en tareas con tests ocultos rigurosos pasa 69 de 96 ejecuciones frente a 80 de 96 del modelo base.

El modelo se distribuye en dos ficheros (los pesos y una tabla de n-gramas compartida por todas las compilaciones GSQ-RCO) y requiere una version de llama.cpp con soporte para Qwen4. La licencia es Apache 2.0 y el repositorio ocupa 27,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP integrada |
| Parametros totales | 35 mil millones (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 3 mil millones (aproximado, segun nomenclatura del modelo) |
| Longitud de contexto | 65 536 tokens en la configuracion de llama-server; 128K en Splash |
| Tipos de cuantizacion | IQ3_XXS para los pesos (16,09 GB); tabla de n-gramas en Q8_0 (predeterminada) o IQ4_NL (11,52 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: pesos + tabla de n-gramas) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, lo que permite un throughput alto con un coste computacional reducido. La compilacion GSQ-RCO de ISTA-DASLab incorpora una tabla de n-gramas externa que actua como mecanismo de decodificacion especulativa basada en n-gramas, y el autor anade una capa MTP (multi-token prediction) integrada que borradoriza tokens por delante durante la generacion.

Sobre esa base, halfbit fusiona la LoRA omp-v3 de wolfiesch, entrenada para comportamiento de agente de programacion, directamente en los pesos cuantizados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada. La innovacion tecnica destacable es la combinacion de decodificacion especulativa por n-gramas (tabla Q8_0 o IQ4_NL) con la capa MTP, que acelera la generacion sin cambiar los tokens por segundo, sino reduciendo el numero de tokens generados por respuesta.

## Capacidades

- Generacion de texto y codigo con orientacion a tareas de agente de programacion.
- Razonamiento multi-paso para resolucion de problemas de codigo (HumanEval+, MBPP+).
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI que expone llama-server en `/v1`.
- Integracion en agentes y clientes OpenAI-compatibles (Splash, LM Studio, llama.cpp).
- Decodificacion especulativa con tabla de n-gramas y capa MTP para reducir latencia.
- Respuestas mas concisas: entre un 17 % y un 36 % menos de tokens por respuesta que el modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de programacion autonomos: el modelo esta entrenado y fusionado especificamente para tareas de coding-agent, con respuestas mas cortas y rapidas (3,4 s frente a 5,8 s por respuesta en HumanEval+), lo que reduce el coste y la latencia en bucles de agente.
- Generacion de codigo en pipelines de CI/CD: al exponer una API compatible con OpenAI, se puede integrar en herramientas de revision automatica de codigo o generacion de tests, con la ventaja de que el LoRA ya esta en los pesos y no requiere infraestructura adicional.
- Asistentes de codigo en IDE o terminal: la carga como GGUF estandar permite usarlo en LM Studio o llama.cpp sin aplicar LoRA en tiempo de ejecucion, lo que simplifica el despliegue en estaciones de trabajo.
- Prototipado rapido de agentes con contexto largo: la ventana de 65 536 tokens (128K en Splash) permite mantener conversaciones multi-turno con historial de codigo extenso.
- Evaluacion comparativa de variantes de cuantizacion: el repositorio documenta diferencias medibles entre la build base IQ3_XXS, la variante omp y la abliterated, lo que facilita elegir la variante adecuada segun el equilibrio entre velocidad y conformidad estricta.
- Tareas de generacion de codigo donde la velocidad prima sobre la conformidad exacta: en HumanEval+ obtiene 91,5 % de acierto con un 41 % menos de tiempo por respuesta, adecuado para entornos interactivos.
- Despliegue en hardware con VRAM limitada: los 16,09 GB de pesos IQ3_XXS mas la tabla de n-gramas IQ4_NL de 11,52 GB suman 28 GB, lo que permite ejecutarlo en GPUs de consumo alto o en configuraciones con offloading parcial.

## Benchmarks y rendimiento

| Benchmark | Base IQ3_XXS | omp (este repo) | Abliterated + omp |
|---|---|---|---|
| HumanEval+ | 86,6 % | 91,5 % | 88,4 % |
| MBPP+ | 72,0 % | 69,3 % | 70,1 % |
| Tareas estrictas (tests ocultos) | 83,3 % (80/96) | 71,9 % (69/96) | 76,0 % |
| Segundos por respuesta (HumanEval+ / MBPP+) | 5,8 / 6,4 | 3,4 / 5,6 | 4,1 / 5,2 |

La diferencia en HumanEval+ es de +4,9 ± 2,6 puntos y en MBPP+ de −2,6 ± 1,8 puntos; ninguna supera el ruido estadistico. La reduccion de tiempo por respuesta es del 41 % en HumanEval+, del 13 % en MBPP+ y del 31 % en las tareas estrictas. En las tareas estrictas la caida es de −11,5 ± 5,5 puntos, concentrada en coincidencia de globs, rutas JSON, la calculadora y el parseo de duraciones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,09 GB para los pesos IQ3_XXS mas la tabla de n-gramas (Q8_0 de 41 GB o IQ4_NL de 11,52 GB). Con la tabla IQ4_NL el total ronda los 28 GB.
- GPU recomendadas: A100 o H100 para despliegue sin offloading con contexto completo; RTX 4090 (24 GB) puede alojar los pesos pero requerira offloading parcial o la tabla IQ4_NL para el contexto extendido.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas usando la tabla IQ4_NL y contexto moderado; en 16 GB no cabe el conjunto completo.
- Opciones de despliegue: llama.cpp (llama-server con `--spec-type draft-mtp`), Splash (`splash serve`), LM Studio y cualquier cliente compatible con la API OpenAI en `/v1`.
- Latencia y throughput: los tokens por segundo no cambian respecto al base; la mejora viene de generar menos tokens. Tiempos medidos: 3,4 s por respuesta en HumanEval+ y 5,6 s en MBPP+.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Base IQ3_XXS (ISTA-DASLab) | 35B totales / 3B activos | no disponible | 86,6 % | 72,0 % | Apache 2.0 | GGUF, 15,54 GB |
| omp (este repo) | 35B totales / 3B activos | 65 536 (llama-server) | 91,5 % | 69,3 % | Apache 2.0 | GGUF, 16,09 GB |
| Abliterated + omp (halfbit) | 35B totales / 3B activos | no disponible | 88,4 % | 70,1 % | Apache 2.0 | GGUF, 16,09 GB |

## Limitaciones y advertencias

- Menor conformidad en especificaciones estrictas: pasa 69 de 96 ejecuciones frente a 80 de 96 del base en tareas con tests ocultos rigurosos; los fallos se concentran en glob matching, rutas JSON, calculadora y parseo de duraciones.
- Requiere una version de llama.cpp con soporte para Qwen4 (PR #33626); versiones anteriores no cargaran el modelo.
- El modelo se distribuye en dos ficheros y necesita un enlace simbolico o copia de la tabla de n-gramas con el nombre exacto del segundo fragmento; algunas aplicaciones no siguen enlaces simbolicos.
- La tabla de n-gramas Q8_0 ocupa 41 GB; el autor no ha benchmarkeado esa variante y recomienda la IQ4_NL de 11,52 GB para reducir disco.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la model card no documenta cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el LoRA subyacentes deben verificarse por separado si se redistribuye.
- El contexto maximo practico depende de la VRAM disponible; con la tabla IQ4_NL y contexto completo se superan los 28 GB de disco y VRAM combinados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA omp-v3 (wolfiesch): https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Variante abliterated + omp: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- Tabla de n-gramas IQ4_NL: https://huggingface.co/halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
