# anik-jha/Nemotron-3.5-Bolt-74B-A9B-16GB-GGUF

## Resumen

Nemotron 3.5 Bolt 74B-A9B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado originalmente por NVIDIA, con 74.000 millones de parametros totales y 9.000 millones de parametros activos por token. Esta ficha describe la variante publicada por anik-jha, una compilacion GGUF en la que se han podado los expertos enrutados mediante la tecnica REAP para reducir el requisito de VRAM de 24 GB a 16 GB (o incluso 12 GB en la version mas agresiva), manteniendo los pesos cuantizados de 2 bits de NVIDIA sin recuantizar.

El objetivo de esta build es hacer viable la inferencia del modelo completo en GPUs de consumo de 16 GB, preservando una ventana de contexto larga (hasta 128K tokens) y las capacidades de generacion de codigo y tool calling. La seleccion de expertos se realizo sobre un corpus de calibracion de 3,1 millones de tokens compuesto en un 70% por codigo, trazas de agentes de codificacion y llamadas a funciones.

Es relevante porque demuestra que el prunning estructurado de expertos en arquitecturas MoE permite reducir drasticamente el coste de hardware sin reentrenar, con perdidas medidas de rendimiento acotadas (la build de 16 GB conserva entre el 93% y el 94% de las puntuaciones de codigo del modelo original). La build de 12 GB, en cambio, sacrifica aproximadamente un tercio de la puntuacion HumanEval+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con enrutado top-k por capa |
| Parametros totales | 74B (metadatos del Hub: 24.392.112.592 parametros de pesos en el archivo GGUF) |
| Parametros activos | 9B (A9B) |
| Longitud de contexto | Hasta 128K tokens (32K en configuracion medida por defecto) |
| Tipos de cuantizacion | IQ2_XXS (2 bits, cuantizacion-aware de NVIDIA, sin recuantizar) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE en el que cada token se enruta a 9 expertos de entre 240 y 496 por capa, segun el nivel. Los pesos originales de NVIDIA fueron entrenados con cuantizacion-aware a 2 bits, lo que permite que la build GGUF mantenga los tensores de los expertos conservados byte a byte sin recuantizacion adicional.

La poda se realizo con REAP (Router-weighted Expert Activation Pruning): se midio la contribucion de cada experto sobre 3,1 millones de tokens de calibracion (2.047 conversaciones con codigo, trayectorias de agentes, function calling y chat general), puntuando cada experto como el peso del router multiplicado por el tamano de salida del experto, promediado sobre los tokens enrutados a el. Se conservo la mitad superior (build de 16 GB) o el cuarto superior (build de 12 GB) de los expertos de cada capa, escalando los conteos por capa en lugar de aplanarlos. Los rankings de expertos mostraron estabilidad alta entre las dos mitades del conjunto de calibracion (correlacion mediana de 0,99, minima de 0,95). REAP se eligio frente a la masa de enrutado simple por rendimiento superior en ambas builds. El modelo base incluye capacidades multimodales (image-text-to-text) mediante un proyector de vision que se distribuye sin modificar.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis declarado en codigo y trazas de agentes de codificacion.
- Tool calling y function calling, evaluado con BFCL en modos simple y multiple.
- Razonamiento multi-paso y flujos de agente de codificacion.
- Modo de razonamiento configurable (se puede desactivar con `--reasoning off`; la calidad con razonamiento activo no fue evaluada).
- Entrada de imagenes mediante proyector de vision (`--mmproj`), con coste adicional de unos 1,7 GB de VRAM.
- Conversacion multi-turno con contexto largo (hasta 128K tokens).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con la build de 16 GB cabe en una GPU de 16 GB y permite autocompletado, refactorizacion y explicacion de codigo sin depender de la nube, manteniendo el 93-94% de la puntuacion HumanEval+ del modelo original.
- Agente de codificacion autonomo: el soporte de tool calling (99,5% de llamadas validas en BFCL simple) y el contexto de 128K permiten encadenar lecturas de repositorio, ediciones y ejecucion de pruebas en un solo bucle.
- Integracion en pipelines de CI/CD: el modelo puede invocarse via llama-server con API compatible con endpoints para revisar diffs, sugerir parches o generar pruebas, con la ventaja de que los datos no salen del entorno.
- Atencion al cliente con contexto largo: la ventana de 128K tokens permite mantener historiales extensos de conversacion; la build de 16 GB reserva 13,5 GB de VRAM a esa longitud, dejando margen en tarjetas de 16 GB.
- Procesamiento de documentos con imagenes: con el proyector `mmproj`, el modelo acepta entradas image-text-to-text; para contextos largos con imagenes conviene usar `--no-mmproj-offload` y asumir unos 40 s de codificacion por imagen en CPU.
- Prototipado e investigacion en hardware de consumo: la build de 12 GB (8,4 GB de archivo, 9,6 GB de pico en peticiones de 124K) permite experimentar con un MoE de 74B en GPUs de 12 GB, asumiendo la perdida de aproximadamente un tercio de HumanEval+.
- Despliegue en DGX Spark u otros equipos compactos: el autor reporta 41,4 tok/s de decodificacion y 1.398 tok/s de prefill con la build de 16 GB en DGX Spark.

## Benchmarks y rendimiento

| Benchmark | NVIDIA Bolt 24GB | Build 16 GB (REAP50) | Build 12 GB (REAP25) |
|---|---|---|---|
| HumanEval+ (pass@1) | 0,890 | 0,835 (94% conservado) | 0,579 (65% conservado) |
| MBPP+ (pass@1) | 0,743 | 0,688 (93% conservado) | 0,571 (77% conservado) |
| BFCL simple (validas / correctas) | 100% / 94,3% | 99,5% / 90,8% | 99,3% / 89,0% |
| BFCL multiple (validas / correctas) | 99,0% / 92,0% | 99,0% / 93,0% | 97,5% / 89,0% |
| Decodificacion / prefill (tok/s, DGX Spark) | 40,1 / 1.145 | 41,4 / 1.398 | 42,3 / 1.567 |

Memoria de GPU asignada al arrancar el servidor: 12,7 GB a 32K y 13,5 GB a 128K en la build de 16 GB; 8,6 GB y 9,5 GB respectivamente en la de 12 GB. Pico medido durante una peticion de 124K tokens: 13,6 GB (16 GB) y 9,6 GB (12 GB). La calidad en contexto largo no fue evaluada. No se publican resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,7 GB a 32K y 13,5 GB a 128K para la build de 16 GB; 8,6 GB y 9,5 GB para la de 12 GB. El proyector de vision anade unos 1,7 GB.
- GPU recomendadas: RTX 4090, RTX 4080, A100, H100 y DGX Spark (medido por el autor). Cabe en GPUs de consumo de 16 GB y, con la build de 12 GB, en tarjetas de 12 GB.
- Con vision a contexto largo en 16 GB, el margen es inferior a 1 GB, insuficiente si la GPU tambien alimenta un monitor; se recomienda `--no-mmproj-offload`.
- Despliegue: llama.cpp (commit `547208d` evaluado), con `llama-server` y flags `-ngl 99`, `--jinja`, `--reasoning off`, `--reasoning-format deepseek`. LM Studio y Ollama no han sido probados.
- Rendimiento medido en DGX Spark: 41,4 tok/s de decodificacion y 1.398 tok/s de prefill (build de 16 GB); 42,3 / 1.567 tok/s (build de 12 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt 74B-A9B (NVIDIA, 24 GB) | 74B totales / 9B activos | 128K | 0,890 | OpenMDW-1.1 | GGUF oficial |
| Esta build 16 GB (REAP50) | 74B totales / 9B activos (expertos podados) | 128K | 0,835 | OpenMDW-1.1 | GGUF en HF |
| Esta build 12 GB (REAP25) | 74B totales / 9B activos (expertos podados) | 128K | 0,579 | OpenMDW-1.1 | GGUF en HF |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada, por lo que no se incluyen alternativas de terceros.

## Limitaciones y advertencias

- La poda de expertos reduce la calidad: la build de 16 GB pierde entre el 6% y el 7% en HumanEval+ y MBPP+, y la de 12 GB pierde aproximadamente un tercio de HumanEval+.
- La calidad en contexto largo no fue evaluada; solo se midio el consumo de memoria a 124K tokens.
- La seleccion de expertos se optimizo para codigo, agentes de codificacion y tool calling (70% del corpus de calibracion); el rendimiento en otros dominios puede degradarse mas.
- El modo de razonamiento activo no fue evaluado; los benchmarks se ejecutaron con `--reasoning off`.
- El soporte multilingue no esta documentado en la informacion disponible.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; el campo `license` de la model card figura como `other`.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- LM Studio y Ollama no han sido probados; el despliegue validado es llama.cpp con un parche local menor.
- Con vision y contexto largo en una GPU de 16 GB el margen de VRAM es muy ajustado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Nemotron-3.5-Bolt-74B-A9B-16GB-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF
- Paper del metodo REAP: https://arxiv.org/abs/2607.16721
- Workshop COLM 2026 on Efficient Reasoning: https://wdlctc.github.io/effic
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
