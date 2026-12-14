# flintglass/GPT-OSS-20B-PrismShell

## Resumen

GPT-OSS-20B-PrismShell es un ajuste fino (LoRA SFT, r=32) del modelo openai/gpt-oss-20b desarrollado por Flintglass Labs. Su objetivo concreto es la generacion de comandos y pipelines de shell (Bash, AWK, sed) verificados por ejecucion en entornos de linea de comandos, orientado a tareas de DevOps y administracion de sistemas. El entrenamiento se ha realizado exclusivamente sobre el corpus sintetico flintglass/PrismShell-Hard-Corpus, con ejecucion verificada en LC_ALL=C a lo largo de 14 dominios.

El modelo se distribuye en BF16 bajo licencia Apache-2.0 y esta pensado para su uso como agente de terminal: dada una tarea descrita en lenguaje natural, produce comandos ejecutables y concisos. Segun la model card, supera al modelo base en tareas de shell verificadas por ejecucion (52,60 % frente a 26,00 % de Pass@1 en la metrica All-3) y reduce de forma notable la longitud media de las respuestas (76,6 tokens frente a 257,7). Existe tambien una version cuantizada en GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openai/gpt-oss-20b; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento del repo no esta verificado y la model card no lo indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA SFT con rango r=32 sobre openai/gpt-oss-20b, realizado con la herramienta Tinker. El entrenamiento utiliza unicamente el dataset flintglass/PrismShell-Hard-Corpus, un corpus 100 % sintetico de pipelines Bash/AWK/sed verificados por ejecucion en LC_ALL=C, distribuido en 14 dominios de entrenamiento. El checkpoint publicado corresponde a la epoca 2, seleccionada estrictamente sobre validation.jsonl (300 tareas) por mejor All-3 Pass@1 de validacion (52,00 %).

La generacion del corpus se realizo mediante un pipeline oraculo de ejecucion Bash de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. Los splits de entrenamiento, validacion y test usan dominios SRE/DevOps estrictamente disjuntos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de comandos de shell: Bash, AWK y sed orientados a tareas de administracion de sistemas y DevOps.
- Produccion de pipelines de linea de comandos ejecutables y concisos (media de 76,6 tokens por respuesta en la evaluacion del autor).
- Generacion de texto conversacional y modo text-generation (pipeline_tag: text-generation).
- Capacidad multilingue limitada al ingles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling estructurado ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo traduce una descripcion en lenguaje natural a un comando Bash o pipeline AWK/sed ejecutable, adecuado para scripts de mantenimiento y operaciones repetitivas en servidores Linux.
- Agentes de terminal: integrado en un bucle de agente que ejecuta comandos y observa la salida, el modelo puede resolver tareas de varios pasos sobre el sistema de archivos o procesos, gracias a su entrenamiento especifico en ejecucion verificada.
- Asistencia en pipelines de CI/CD: generacion de fragmentos de shell para jobs de integracion y despliegue, con respuestas cortas que reducen el coste de tokens en pipelines automatizados.
- Herramientas de desarrollo para DevOps: autocompletado o sugerencia de comandos en editores y CLIs internos, aprovechando la tasa de comandos validos del 98,80 % reportada por el autor.
- Procesamiento de texto en linea de comandos: generacion de expresiones AWK y sed para transformar ficheros de logs, CSV o salidas de comandos, un caso frecuente en tareas de observabilidad.
- Educacion y documentacion tecnica: explicacion y generacion de ejemplos de comandos de shell para materiales de formacion, con la ventaja de que las salidas son breves y directamente ejecutables.
- Migracion y refactorizacion de scripts: reescritura de scripts de shell existentes hacia pipelines mas concisos o portables entre entornos POSIX.

## Benchmarks y rendimiento

Evaluacion del autor sobre PrismShell-Hard (hard_test, n = 500 tareas, 1.500 ejecuciones en sandbox, 4 dominios no vistos), con temperature=0.0 y max_tokens=384, ejecucion real de bash en LC_ALL=C contra ficheros de muestra visibles y 2 ficheros ocultos de casos limite.

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| GPT-OSS-20B-PrismShell (Ep 2) | 52,60 % | 59,60 % | 98,80 % | 76,6 |
| openai/gpt-oss-20b (base sin ajustar) | 26,00 % | 32,40 % | 76,40 % | 257,7 |
| Gemma-4-31B-IT | 41,20 % | 49,20 % | 85,40 % | 94,3 |
| DeepSeek-V3.2 | 40,40 % | 51,60 % | 93,60 % | 73,2 |
| GPT-OSS-120B | 39,80 % | 48,40 % | 66,20 % | 293,2 |
| Qwen3.8-27B | 36,20 % | 42,80 % | 74,60 % | 88,4 |
| Qwen3.6-35B-A3B | 33,00 % | 40,00 % | 81,40 % | 78,9 |

Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio principal ocupa 42,8 GB en BF16; el recuento de parametros no esta verificado y no debe inferirse el tamano a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; existe una version GGUF publicada por el autor que podria facilitar el despliegue en hardware mas modesto, pero no se detallan requisitos concretos.
- Opciones de despliegue: no se documentan en la informacion disponible; al tratarse de pesos safetensors de un modelo de la familia gpt-oss, las opciones habituales serian vLLM, TGI o llama.cpp con la version GGUF, pero el autor no las especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3 Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismShell | No disponible | No disponible | 52,60 % | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| openai/gpt-oss-20b | No disponible | No disponible | 26,00 % | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B (segun nombre) | No disponible | 41,20 % | No disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 40,40 % | No disponible en la informacion | No disponible en la informacion |
| GPT-OSS-120B | 120B (segun nombre) | No disponible | 39,80 % | No disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B (segun nombre) | No disponible | 36,20 % | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a la metrica de ejecucion del benchmark propio del autor; no hay datos de benchmarks generales para establecer una comparacion mas amplia.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se ha realizado exclusivamente sobre comandos de shell (Bash, AWK, sed) en dominios SRE/DevOps; el rendimiento en otras tareas generales de texto o codigo no esta documentado y puede degradarse respecto al modelo base.
- Idioma: solo se declara soporte de ingles; el comportamiento en castellano u otros idiomas no esta evaluado.
- Sesgos y alucinacion: al ser un modelo de generacion de comandos, existe riesgo de producir comandos sintacticamente validos pero semanticamente incorrectos o peligrosos; la evaluacion del autor indica una tasa de comandos validos del 98,80 %, pero no cubre todos los casos de uso.
- Datos sinteticos: el corpus de entrenamiento es 100 % sintetico y generado por un pipeline de doble modelo; puede no reflejar la distribucion real de tareas de produccion ni los casos limite presentes en entornos reales.
- Evaluacion limitada: los resultados publicados provienen de un unico benchmark propio (PrismShell-Hard) con 500 tareas y 4 dominios no vistos; no hay evaluaciones independientes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base openai/gpt-oss-20b, no detalladas en la informacion proporcionada.
- Uso en produccion: no se documentan requisitos de hardware, latencia ni opciones de despliegue, por lo que la planificacion de infraestructura requiere validacion propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el modelo es de publicacion muy reciente y carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismShell
- Version GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismShell-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Dataset relacionado (PrismJQ): https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Dataset relacionado (PrismRegex): https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
