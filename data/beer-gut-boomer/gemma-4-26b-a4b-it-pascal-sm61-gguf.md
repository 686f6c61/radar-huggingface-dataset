# Beer-Gut-Boomer/Gemma-4-26B-A4B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-26B-A4B-it-Pascal-sm61-GGUF es una cuantizacion GGUF del modelo base google/gemma-4-26B-A4B-it, publicada por el usuario Beer-Gut-Boomer bajo el sello "Pascal Factory". El identificador del modelo indica una arquitectura de mezcla de expertos (MoE) con 26B de parametros totales y aproximadamente 4B activos, en su variante instruct ("-it"), aunque el autor no desglosa esos datos en la model card. El objetivo declarado es ofrecer pesos de alta fidelidad ejecutables en GPUs NVIDIA Pascal (sm_61: GTX 1050 Ti, 1060, 1070, 1080, 1080 Ti, Tesla P40, Quadro P6000) y en hosts x86 heredados con AVX1/F16C.

La relevancia de esta ficha radica en su enfoque de cuantizacion: en lugar de aplicar una conversion directa, el autor describe un pipeline de cuatro etapas (upcast a BF16 en FP64, adaptacion QAT-LoRA con STE sobre Q4_K, calibracion imatrix en BF16 y cuantizacion lineal final con proteccion selectiva de tensores sensibles en F32/Q8_0). El resultado son dos ficheros GGUF v3 estandar, Q4_K y Q6_K, de unos 24 GiB cada uno, pensados para ejecutarse en configuraciones de doble GPU de 48 GB o en dual GTX 1080 Ti mediante tensor-split.

El repositorio tiene 52,8 GB, 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026. La licencia declarada es Apache 2.0 para los pesos base, mientras que el tooling propio del autor se distribuye bajo AGPL-3.0-or-later.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun el identificador A4B del modelo base; detalles de capas no disponibles) |
| Parametros totales | 26B (segun identificador del modelo base; no verificado) |
| Parametros activos | Aproximadamente 4B (segun identificador A4B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K (tambien Q8_0 y Q4_1 como fallback automatico en el pipeline del autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos base); tooling del autor: AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it corresponde a la familia Gemma 4 de Google, en su variante instruct. El sufijo "A4B" del identificador sugiere una arquitectura de mezcla de expertos con aproximadamente 4B de parametros activos por token sobre un total de 26B, aunque la model card no proporciona detalles de numero de capas, dimensiones ocultas, numero de expertos ni datos de entrenamiento del modelo original. Tampoco se indica la longitud de contexto nativa ni la composicion del dataset de preentrenamiento.

El proceso de cuantizacion descrito por el autor consta de cuatro etapas: primero, un upcast sin perdida a BF16 usando escalas en FP64 (con dequantizacion previa de posibles entradas NVFP4, MXFP4 o FP8); segundo, una adaptacion QAT-LoRA con Straight-Through Estimator sobre Q4_K (grupo de 32) durante 40-64 pasos de SFT sobre datos de codigo y razonamiento, fusionada en FP64 en el maestro BF16; tercero, calibracion con llama-imatrix en BF16 sobre un corpus de tres dominios (codigo, Python y general); y cuarto, cuantizacion lineal final en sm_61 con proteccion selectiva de routers, normas, estados SSM/Mamba-2, controladores de bucle y matrices ffn_down sensibles en F32 o Q8_0. El autor afirma que esto permite alcanzar 60-130+ tokens/s en GPUs Pascal economicas mediante instrucciones dp4a (IDP4A).

## Capacidades

- Generacion de texto conversacional en modo instruct (etiqueta "conversational" en los tags).
- Razonamiento y asistencia en codigo, segun los usos recomendados por el autor.
- Soporte de tool calling y function calling (mencionado en "Suggested Uses").
- Conversaciones de contexto largo (mencionado como "local long-context chat", sin especificar la ventana).
- Capacidades multilingues: no detalladas en la informacion disponible.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local: el modelo puede integrarse en flujos de autocompletado o generacion de codigo ejecutados en GPUs Pascal de bajo coste (GTX 1080 Ti, Tesla P40), aprovechando su soporte de tool calling y su tamano Q4_K de 24,33 GiB.
- Atencion al cliente multi-turno: el modelo esta orientado a instrucciones conversacionales y contexto largo, lo que permite desplegar chatbots con historial extenso en infraestructura on-premise con dos GPUs de 24 GB.
- Agentes autonomos con llamadas a herramientas: la combinacion de modo instruct y soporte de function calling permite construir agentes que consulten APIs o bases de datos en entornos con requisitos de privacidad.
- Despliegue en estaciones de trabajo heredadas: el pipeline esta optimizado para sm_61 y x86 con AVX1/F16C, lo que habilita inferencia en equipos con GTX 1050 Ti, 1060, 1070 o 1080 sin necesidad de GPUs Ampere o Ada.
- Prototipado de pipelines de codigo en CI/CD: al ser GGUF v3 estandar compatible con llama.cpp y Ollama, puede invocarse desde scripts de revision de codigo o generacion de tests en servidores con GPU Pascal.
- Investigacion sobre cuantizacion QAT-LoRA: el repositorio documenta un pipeline reproducible de cuantizacion con STE e imatrix, util como referencia metodologica para estudiar fidelidad de cuantizaciones en arquitecturas MoE.
- Servicio de chat local con Ollama: el comando `ollama run hf.co/Beer-Gut-Boomer/Gemma-4-26B-A4B-it-Pascal-sm61-GGUF` permite levantar el modelo con una sola linea en entornos domesticos o de oficina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona cifras de rendimiento estimadas (60-130+ tokens/s en GTX 1080 Ti, Tesla P40 y Quadro P6000) y una comparacion de divergencia KL entre IQ4_NL y Q8_0 en un modelo distinto (Inkling-2-Mini), pero no se aportan resultados propios de MMLU, HumanEval, GSM8K ni de evaluaciones estandar sobre este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24,3 GiB para el fichero Q4_K y 24,8 GiB para Q6_K, segun los tamanos publicados, mas el margen de KV cache.
- GPU recomendadas por el autor: dual Tesla P40 o dual Quadro P6000 (48 GB) para los ficheros Q4_K y Q6_K; dual GTX 1080 Ti (2 x 11 GB = 22 GB) mediante tensor-split con `-sm row -ts 1,1`; el autor indica un limite de 44,5 GiB para tensor-split en sm_61.
- Cabe en consumer GPU: si, en configuraciones de doble GTX 1080 Ti o superiores; no cabe en una unica GPU de 24 GB si se requiere margen de contexto amplio.
- Opciones de despliegue: llama.cpp (`llama-cli -ngl 99`), Ollama, LM Studio y el motor propio del autor (`pf-engine`).
- Latencia y throughput estimados: 60-130+ tokens/s en GTX 1080 Ti, Tesla P40 y Quadro P6000, segun el autor; no se especifica el contexto ni el batch utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-Pascal-sm61-GGUF (este) | 26B totales / ~4B activos (segun identificador) | No disponible | No disponible | Apache 2.0 (pesos) / AGPL-3.0-or-later (tooling) | Hugging Face, GGUF v3 |
| google/gemma-4-26B-A4B-it (base original) | 26B totales / ~4B activos (segun identificador) | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF estandar de Gemma 4 26B A4B (comunidad) | 26B totales / ~4B activos | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras cuantizaciones para Pascal sm_61 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base o cuantizaciones comunitarias equivalentes; no hay datos de benchmarks que permitan comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; heredarian los del modelo base google/gemma-4-26B-A4B-it, no detallados.
- Riesgo de alucinacion: no se proporcionan evaluaciones de fiabilidad ni tasas de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: los pesos se declaran bajo Apache 2.0, pero el tooling del autor (pf-engine / pascal-factory) se distribuye bajo AGPL-3.0-or-later, lo que puede afectar a despliegues que enlacen con dicho tooling.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, con fecha de creacion muy reciente, lo que implica ausencia de validacion externa; las cifras de rendimiento y fidelidad son afirmaciones del autor sin verificacion independiente; el modelo base es de una familia Gemma 4 no ampliamente documentada en la informacion disponible; el tamano de 24 GiB por fichero exige configuraciones multi-GPU para contexto largo en Pascal; no se garantiza compatibilidad con cuantizaciones IQ o de menor bitwidth (el autor excluye explicitamente IQ*, Q3_K y Q5_K).
- El alcance del recuento de parametros no esta verificado por la plataforma; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-26B-A4B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
