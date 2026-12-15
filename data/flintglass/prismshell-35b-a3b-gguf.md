# flintglass/PrismShell-35B-A3B-GGUF

## Resumen

PrismShell-35B-A3B-GGUF es la distribucion en formato GGUF del modelo PrismShell-35B-A3B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.505.251.456 parametros totales, disenado especificamente para la generacion de pipelines de linea de comandos en Bash, AWK y sed, asi como para su uso en agentes de terminal y herramientas de codificacion local.

El modelo parte de una arquitectura base de tipo Qwen3.6-35B-A3B (segun la comparativa de la model card) sobre la que se ha aplicado un ajuste fino supervisado con el corpus propietario flintglass/PrismShell-Hard-Corpus. Su relevancia radica en que ofrece cuantizaciones listas para ejecutar en llama.cpp, Ollama y otros motores compatibles con GGUF, permitiendo desplegar un modelo de 35B en hardware de consumo mediante cuantizacion Q4_K_M (20,22 GB) o Q6_K (27,20 GB).

La licencia Apache-2.0 facilita su adopcion comercial, aunque el soporte linguistico declarado se limita al ingles y el modelo esta especializado en tareas de shell, no en proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), basada en Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (20,22 GB), Q6_K (27,20 GB); evaluacion en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts derivada de Qwen3.6-35B-A3B, con 35,5 mil millones de parametros totales. El ajuste se realizo sobre el corpus flintglass/PrismShell-Hard-Corpus, orientado a tareas de generacion de comandos de shell, AWK y sed en entornos de linea de comandos. La model card menciona explicitamente un modelo fusionado en BF16 y una variante LoRA, lo que indica que el entrenamiento se llevo a cabo mediante ajuste fino con LoRA seguido de fusion de pesos.

La evaluacion se realizo sobre el conjunto PrismShell-Hard con 500 tareas y 1.500 ejecuciones en sandbox, midiendo metricas de ejecucion real (Pass@1 en las tres ejecuciones, coincidencia exacta de muestra y tasa de comandos validos). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de comandos y pipelines de Bash, AWK y sed para entornos CLI.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte para agentes de terminal y flujos de codificacion en linea de comandos.
- Ejecucion en motores locales compatibles con GGUF: llama.cpp, Ollama y llama-cli.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio, tool calling estructurado ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de pipelines de shell en produccion: el modelo puede producir comandos de Bash, AWK y sed encadenados con una tasa de comandos validos del 99,00% segun la evaluacion del autor, lo que reduce errores de sintaxis antes de la ejecucion.
- Agentes de terminal autonomos: integrado en herramientas de codificacion local que necesitan traducir instrucciones en lenguaje natural a comandos ejecutables, con una longitud media de salida de 77,0 tokens que mantiene baja la latencia.
- Automatizacion de tareas de administracion de sistemas: generacion de scripts de procesamiento de texto con AWK y sed para transformar ficheros de logs o configuraciones en servidores.
- Asistentes de CLI integrados en editores: el modelo puede sugerir comandos de shell contextuales dentro de entornos de desarrollo, aprovechando su ejecucion local via Ollama o llama.cpp sin dependencia de la nube.
- Formacion y documentacion tecnica: generacion de ejemplos de comandos comentados para manuales internos o tutoriales de shell, con la ventaja de que los comandos son ejecutables y verificables.
- Evaluacion de pipelines en CI/CD: el modelo puede generar y validar comandos de shell en tareas de integracion continua, usando la metrica de validez de comandos como filtro previo a la ejecucion real.
- Prototipado rapido de scripts en equipos sin GPU dedicada: la cuantizacion Q4_K_M (20,22 GB) permite ejecutar el modelo en estaciones de trabajo con 24 GB de VRAM o incluso menos con offloading parcial en llama.cpp.

## Benchmarks y rendimiento

Evaluacion sobre PrismShell-Hard (n = 500 tareas, 1.500 ejecuciones en sandbox, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismShell-35B-A3B (BF16) | 58,80% (+26,80 pts) | 66,40% | 99,00% | 77,0 (-4,0%) |
| Qwen/Qwen3.6-35B-A3B (base sin ajuste) | 32,00% | 41,20% | 83,40% | 80,2 |

Las metricas se midieron sobre el modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con llama-cli segun la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,22 GB con Q4_K_M y 27,20 GB con Q6_K; en BF16 el modelo completo requiere en torno a 71 GB (35,5B parametros a 16 bits), aunque al ser MoE solo se activa una fraccion de los parametros por token.
- GPU recomendadas: A100 40/80 GB o H100 para BF16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M con margen ajustado; Q6_K requiere 32 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M (20,22 GB); en GPUs de 16 GB solo mediante offloading parcial a RAM o cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el modelo base en BF16 puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponible; la model card no publica datos de velocidad. El promedio de 77,0 tokens por respuesta sugiere salidas cortas compatibles con uso interactivo en CLI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismShell-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismShell-35B-A3B-GGUF | 35,5B (MoE) | no disponible | 58,80% All-3 Exec Pass@1 | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B (MoE) | no disponible | 32,00% All-3 Exec Pass@1 | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en shell | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible en la informacion proporcionada es frente al modelo base Qwen3.6-35B-A3B sin ajustar, sobre el que PrismShell mejora 26,80 puntos en Pass@1 de ejecucion y eleva la tasa de comandos validos del 83,40% al 99,00%. No se dispone de datos de otros modelos comparables en la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo generativo de comandos, puede producir comandos sintacticamente validos pero semanticamente incorrectos o peligrosos; la tasa de comandos validos del 99,00% no garantiza que el comando sea seguro de ejecutar. Se recomienda sandbox antes de ejecutar en produccion.
- Limitaciones de idioma: el modelo solo declara soporte de ingles; las instrucciones en castellano u otros idiomas pueden degradar la calidad de la generacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: las metricas de benchmarks se midieron en BF16 y las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), por lo que el rendimiento real de las versiones cuantizadas puede diferir. No se documenta la longitud de contexto soportada, lo que impide planificar tareas con ventanas largas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Especializacion estrecha: el modelo esta orientado a Bash, AWK y sed; su rendimiento en tareas generales de codigo o razonamiento fuera de ese dominio no esta evaluado en la informacion disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismShell-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismShell-35B-A3B
- Dataset de entrenamiento: flintglass/PrismShell-Hard-Corpus (referenciado en la model card, sin URL directa en la informacion proporcionada)
