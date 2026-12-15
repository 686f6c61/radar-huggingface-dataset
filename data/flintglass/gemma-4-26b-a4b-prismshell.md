# flintglass/Gemma-4-26B-A4B-PrismShell

## Resumen
`flintglass/Gemma-4-26B-A4B-PrismShell` es un ajuste fino (LoRA SFT con rango 64) del modelo base `google/gemma-4-26b-a4b-it`, desarrollado por Flintglass Labs. Su especialidad es la generacion y correccion de pipelines de linea de comandos en Bash, AWK y sed, orientado a tareas de SRE, DevOps y automatizacion de terminal. El modelo se entrena exclusivamente sobre el corpus sintetico `flintglass/PrismShell-Hard-Corpus`, con verificacion de ejecucion real en entorno `LC_ALL=C`.

La relevancia principal del modelo es su enfoque en ejecucion verificada: el autor reporta que, evaluado con ejecucion real de comandos contra fixtures de prueba, alcanza un 58,40% de All-3 Exec Pass@1 frente al 37,80% del modelo base sin ajustar, con una tasa de comandos validos del 98,20% y una reduccion del 54,7% en tokens generados. El repositorio ocupa 51,6 GB y se distribuye en formato safetensors bajo licencia Apache-2.0.

El modelo esta pensado para su uso como agente de terminal o asistente de CLI, no como modelo de proposito general. Su ventana de contexto, numero exacto de parametros activos y detalles de cuantizacion no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `google/gemma-4-26b-a4b-it`, presumiblemente transformer con mezcla de expertos segun el sufijo A4B) |
| Parametros totales | no disponible (el identificador del modelo sugiere 26B, dato no confirmado en la model card) |
| Parametros activos | no disponible (el sufijo A4B sugiere 4B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; existe repo GGUF separado (`flintglass/Gemma-4-26B-A4B-PrismShell-GGUF`) con cuantizaciones no detalladas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repo secundario |

## Arquitectura y entrenamiento
El modelo es un LoRA SFT con rango 64 aplicado sobre `google/gemma-4-26b-a4b-it`. El entrenamiento se realiza exclusivamente sobre `flintglass/PrismShell-Hard-Corpus`, un corpus 100% sintetico generado mediante un pipeline dual-model con oraculo de ejecucion Bash (usando `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`), con verificacion de ejecucion real en modo `LC_ALL=C`. El corpus cubre 14 dominios de entrenamiento SRE/DevOps, con splits estrictamente disjuntos entre entrenamiento, validacion y test.

El checkpoint seleccionado corresponde a la epoca 1, elegido estrictamente por el mejor All-3 Pass@1 en `validation.jsonl` (300 tareas, 56,33%). No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO. La innovacion principal es el uso de un oraculo de ejecucion para filtrar y verificar los datos sinteticos, lo que se traduce en una alta tasa de comandos validos en inferencia.

## Capacidades
- Generacion de pipelines de Bash, AWK y sed con verificacion de ejecucion en entorno `LC_ALL=C`.
- Generacion de comandos CLI para tareas de administracion de sistemas, SRE y DevOps.
- Razonamiento multi-paso orientado a construccion de pipelines encadenados.
- Capacidad conversacional y de generacion de texto heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: orientado a agentes de terminal segun el posicionamiento del autor, sin detalles tecnicos adicionales.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso
- Generacion de pipelines de Bash para automatizacion de tareas SRE: el modelo produce comandos encadenados con `awk` y `sed` verificados por ejecucion, adecuado para scripts de monitorizacion, parseo de logs y transformacion de ficheros de texto en produccion.
- Asistente de terminal para agentes CLI: integrable como backend de un agente que traduce instrucciones en lenguaje natural a comandos de shell, con una tasa de comandos validos del 98,20% segun la evaluacion del autor.
- Migracion y refactorizacion de scripts legacy: el modelo puede reescribir pipelines antiguos a sintaxis `LC_ALL=C` portable, util en entornos con locales heterogeneos.
- Automatizacion de tareas de DevOps en CI/CD: generacion de comandos de inspeccion, limpieza y validacion de artefactos en pipelines de integracion continua, aprovechando la reduccion de tokens generados (76,7 frente a 169,3 del base).
- Parseo y transformacion de ficheros de configuracion: uso de `awk` y `sed` para extraer, filtrar y modificar campos en ficheros de configuracion de servidores, con verificacion previa a la ejecucion.
- Formacion y evaluacion de agentes de terminal: el corpus sintetico y el modelo ajustado sirven como referencia para construir y evaluar agentes de CLI en entornos controlados.
- Generacion de comandos de diagnostico en incidentes: produccion rapida de comandos de inspeccion de sistema (procesos, red, disco) con formato portable, adecuado para runbooks automatizados.

## Benchmarks y rendimiento
Evaluacion sobre `PrismShell-Hard` (`hard_test`, n = 500 tareas, 1.500 ejecuciones en sandbox, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=384` y ejecucion real de `bash` en modo `LC_ALL=C` contra ficheros de muestra visibles y 2 fixtures ocultos de casos limite.

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismShell` (Ep 1) | 58,40% | 65,60% | 98,20% | 76,7 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 37,80% | 45,60% | 68,40% | 169,3 |
| `google/gemma-4-31b-it` | 41,20% | 49,20% | 85,40% | 94,3 |
| `deepseek/deepseek-v3.2` | 40,40% | 51,60% | 93,60% | 73,2 |
| `openai/gpt-oss-120b` | 39,80% | 48,40% | 66,20% | 293,2 |
| `qwen/qwen3.8-27b` | 36,20% | 42,80% | 74,60% | 88,4 |
| `qwen/qwen3.6-35b-a3b` | 33,00% | 40,00% | 81,40% | 78,9 |

Nota del autor: los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus. El checkpoint se selecciono por All-3 Pass@1 de validacion (56,33% sobre 300 tareas).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo principal ocupa 51,6 GB en BF16, lo que sugiere requisitos de GPU de gama alta para inferencia en precision completa, pero el dato no esta confirmado.
- GPU recomendadas: no disponible. Por el tamano del repo (51,6 GB) y el identificador del modelo (26B), se requeririan GPUs con al menos 60-80 GB de VRAM para BF16, aunque este calculo no esta verificado en la informacion proporcionada.
- Cabe en consumer GPU: no disponible. Existe repo GGUF separado que podria permitir cuantizacion para GPUs de consumo, pero no se detallan las cuantizaciones disponibles.
- Opciones de despliegue: no disponible en la informacion proporcionada; el autor publica un repo GGUF que sugiere compatibilidad con llama.cpp u Ollama, sin confirmacion explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3 Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismShell` | no disponible (26B segun ID) | no disponible | 58,40% | Apache-2.0 | Hugging Face (repo principal + GGUF) |
| `google/gemma-4-26b-a4b-it` | no disponible (26B segun ID) | no disponible | 37,80% | no disponible en la informacion | Hugging Face |
| `google/gemma-4-31b-it` | no disponible (31B segun ID) | no disponible | 41,20% | no disponible en la informacion | Hugging Face |
| `deepseek/deepseek-v3.2` | no disponible | no disponible | 40,40% | no disponible en la informacion | Hugging Face / OpenRouter |
| `openai/gpt-oss-120b` | no disponible (120B segun ID) | no disponible | 39,80% | no disponible en la informacion | Hugging Face |
| `qwen/qwen3.8-27b` | no disponible (27B segun ID) | no disponible | 36,20% | no disponible en la informacion | Hugging Face |
| `qwen/qwen3.6-35b-a3b` | no disponible (35B segun ID) | no disponible | 33,00% | no disponible en la informacion | Hugging Face |

La comparativa se limita a la tarea especifica de ejecucion de pipelines Bash/AWK/sed evaluada por el autor; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para ninguno de los modelos.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible. El entrenamiento es 100% sintetico, lo que puede introducir sesgos de distribucion del generador (pipeline dual-model con Gemma y GPT-OSS).
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada. La evaluacion por ejecucion real reduce el riesgo de comandos invalidos, pero no elimina la posibilidad de comandos validos sintacticamente que produzcan resultados incorrectos.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun la model card; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-26b-a4b-it` puede tener condiciones adicionales no detalladas en la informacion proporcionada; conviene verificar la licencia del modelo base antes de uso comercial.
- Caveats para produccion: el modelo esta especializado en Bash/AWK/sed y no es un modelo de proposito general; su uso fuera de tareas de terminal puede degradar respecto al modelo base. El corpus es sintetico y cubre 14 dominios SRE/DevOps, por lo que el rendimiento en dominios fuera de esa distribucion no esta garantizado. La evaluacion se realizo en sandbox con ficheros de muestra y fixtures ocultos, no en entornos de produccion reales.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir del identificador del modelo.

## Enlaces
- Repositorio principal: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismShell
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismShell-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Dataset relacionado (triada CLI): https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Dataset relacionado (triada CLI): https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
