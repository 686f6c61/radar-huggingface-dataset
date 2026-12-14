# flintglass/Gemma-4-E4B-PrismShell

## Resumen

`flintglass/Gemma-4-E4B-PrismShell` es un ajuste fino mediante LoRA SFT (r=64) del modelo `google/gemma-4-e4b-it`, publicado por Flintglass Labs bajo licencia Apache-2.0. Su proposito es especializar un modelo pequeno de proposito general en la generacion de pipelines de linea de comandos Bash, AWK y sed verificables por ejecucion, un nicho concreto dentro de DevOps y automatizacion de terminal.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismShell-Hard-Corpus`, un corpus 100 % sintetico generado por un pipeline dual con oraculo de ejecucion Bash y distribuido en 14 dominios, con verificacion de ejecucion bajo `LC_ALL=C`. El resultado es un modelo de 4B de parametros que, segun la evaluacion del autor, pasa del 10,60 % al 45,00 % en la metrica All-3 Exec Pass@1 sobre el conjunto `hard_test` de 500 tareas, superando en esa prueba concreta a modelos mucho mayores como Gemma-4-31B-IT, DeepSeek-V3.2 o GPT-OSS-120B.

Es relevante ahora porque demuestra que un ajuste fino dirigido sobre un modelo pequeno y con licencia permisiva puede competir con modelos frontera en una tarea estrecha y verificable, reduciendo coste de inferencia y facilitando el despliegue local en entornos de desarrollo y CI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es `google/gemma-4-e4b-it`; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | No disponible (el identificador sugiere ~4B, pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en `flintglass/Gemma-4-E4B-PrismShell-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en el repositorio GGUF asociado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA con rango 64 sobre `google/gemma-4-e4b-it`. No se documenta en la informacion proporcionada la arquitectura interna del modelo base (numero de capas, atencion, tipo de normalizacion, etc.), por lo que no puede detallarse mas alla de que se trata de un transformer de la familia Gemma 4.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismShell-Hard-Corpus`, un corpus 100 % sintetico con pipelines CLI de Bash, AWK y sed verificados por ejecucion bajo `LC_ALL=C` y repartidos en 14 dominios de SRE/DevOps. El corpus fue sintetizado por un pipeline dual con oraculo de ejecucion Bash empleando `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`. El checkpoint seleccionado es la epoca 3, elegido estrictamente sobre `validation.jsonl` (300 tareas) con mejor All-3 Pass@1 de validacion del 49,67 %. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de comandos y pipelines de Bash, AWK y sed orientados a entornos POSIX con `LC_ALL=C`.
- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Resolucion de tareas CLI de tipo SRE/DevOps en 14 dominios, con enfasis en comandos que deben ejecutarse correctamente contra ficheros de ejemplo.
- Produccion de comandos validos en el 98,60 % de los casos evaluados, segun el autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo traduce descripciones en lenguaje natural a pipelines de Bash/AWK/sed que se ejecutan en local, aprovechando su especializacion en comandos verificables y su tasa de comandos validos del 98,60 % en la evaluacion del autor.
- Automatizacion de tareas de SRE: generacion de scripts de procesamiento de logs, filtrado con AWK y transformaciones con sed para pipelines de observabilidad, cubriendo los 14 dominios del corpus de entrenamiento.
- Integracion en pipelines de CI/CD: el modelo puede generar y validar comandos de shell para jobs de construccion y despliegue, con la ventaja de que su salida es corta (80,4 tokens de media) y por tanto barata de ejecutar y auditar.
- Herramientas de desarrollo tipo "explica y corrige este comando": dado un comando erroneo y el error de ejecucion, el modelo propone una version corregida, aprovechando que fue entrenado con verificacion de ejecucion real.
- Generacion de scripts de migracion y limpieza de datos: pipelines de `awk`/`sed` para normalizar ficheros CSV, logs o configuraciones, un caso frecuente en tareas de administracion de sistemas.
- Educacion y onboarding en CLI: explicacion y generacion de comandos para usuarios que aprenden Bash, con la ventaja de que el modelo produce comandos ejecutables y no solo descripciones.
- Despliegue en entornos air-gapped: al ser un modelo pequeno (familia 4B) con licencia Apache-2.0 y pesos GGUF, puede ejecutarse en estaciones de trabajo sin GPU dedicada para asistencia de terminal en entornos restringidos.

## Benchmarks y rendimiento

Evaluacion del autor sobre `PrismShell-Hard` (`hard_test`, n = 500 tareas, 1.500 ejecuciones en sandbox, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=384`:

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismShell` (Ep 3) | 45,00 % | 51,60 % | 98,60 % | 80,4 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 10,60 % | 13,80 % | 70,20 % | 94,1 |
| `google/gemma-4-31b-it` | 41,20 % | 49,20 % | 85,40 % | 94,3 |
| `deepseek/deepseek-v3.2` | 40,40 % | 51,60 % | 93,60 % | 73,2 |
| `openai/gpt-oss-120b` | 39,80 % | 48,40 % | 66,20 % | 293,2 |
| `qwen/qwen3.8-27b` | 36,20 % | 42,80 % | 74,60 % | 88,4 |
| `qwen/qwen3.6-35b-a3b` | 33,00 % | 40,00 % | 81,40 % | 78,9 |

Nota del autor: los baselines frontera se evaluaron zero-shot sin ajuste fino sobre este corpus. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El identificador sugiere un modelo de ~4B parametros; en BF16 los pesos ocuparian del orden de 8 GB, aunque el recuento de parametros no esta verificado y no debe inferirse de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: probable en GPUs de gama alta con cuantizacion GGUF, pero no confirmado por el autor en la informacion disponible.
- Opciones de despliegue: pesos safetensors BF16 en el repositorio principal y cuantizaciones GGUF en `flintglass/Gemma-4-E4B-PrismShell-GGUF`; no se detallan motores concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | All-3 Exec Pass@1 (PrismShell-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismShell` | No disponible (~4B segun nombre) | No disponible | 45,00 % | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| `google/gemma-4-e4b-it` | No disponible | No disponible | 10,60 % | No disponible en la informacion | Hugging Face |
| `google/gemma-4-31b-it` | No disponible | No disponible | 41,20 % | No disponible en la informacion | Hugging Face |
| `deepseek/deepseek-v3.2` | No disponible | No disponible | 40,40 % | No disponible en la informacion | Hugging Face |
| `openai/gpt-oss-120b` | No disponible | No disponible | 39,80 % | No disponible en la informacion | Hugging Face |

La comparativa se limita a la metrica publicada por el autor; no hay datos de contexto, parametros exactos ni licencias de los modelos alternativos en la informacion proporcionada. En la metrica All-3 Exec Pass@1 el modelo ajustado supera a los baselines evaluados, con la salvedad de que estos se midieron zero-shot sobre el corpus de especializacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; al tratarse de un ajuste fino sobre un corpus sintetico, la generalizacion fuera de los dominios del corpus no esta garantizada.
- Limitaciones de idioma: el modelo solo declara soporte de ingles (`en`), por lo que las peticiones en castellano pueden degradar el rendimiento.
- Restricciones de licencia: Apache-2.0, permisiva y compatible con uso comercial; el autor indica que el modelo se publica bajo Apache-2.0 y que el corpus tambien es Apache-2.0.
- Caveat de evaluacion: los resultados de benchmarks proceden del autor y se midieron sobre un corpus sintetico propio con distribucion de dominios disjunta; no equivalen a una evaluacion independiente ni garantizan rendimiento en entornos reales.
- Caveat de entrenamiento: el corpus de entrenamiento es 100 % sintetico y generado por dos modelos como oraculo, lo que puede introducir sesgos sistematicos en el estilo de los comandos generados.
- Caveat de parametros: el recuento de parametros no esta verificado y no debe usarse para estimar VRAM ni tamano de pesos.
- Riesgo de ejecucion: el modelo genera comandos de shell; cualquier despliegue en produccion deberia ejecutarlos en sandbox o con revision humana, como hace la propia evaluacion del autor con ejecucion de solo lectura.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismShell
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismShell-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Corpus hermano (JQ): https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Corpus hermano (Regex): https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
