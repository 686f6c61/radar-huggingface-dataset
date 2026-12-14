# flintglass/PrismShell-9B

## Resumen

PrismShell-9B es un ajuste fino mediante LoRA SFT (r=64) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por Flintglass Labs. Su especialidad es la generacion de comandos y pipelines de linea de comandos (Bash, AWK, sed) verificados por ejecucion real en entornos `LC_ALL=C`, orientado a tareas de SRE, DevOps y automatizacion de terminal. El modelo se entrena exclusivamente con el corpus sintetico PrismShell-Hard-Corpus, que cubre 14 dominios de entrenamiento y 4 dominios no vistos en evaluacion.

Con 8.953.803.264 parametros (aproximadamente 9B) y pesos en BF16, el modelo se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial. Su relevancia radica en que, segun la evaluacion del autor, supera al modelo base sin ajustar en 30,20 puntos porcentuales en tasa de exito de ejecucion (All-3 Exec Pass@1) y mejora la tasa de comandos validos hasta el 98,80%, con una reduccion del 7,6% en tokens generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B), ajuste LoRA SFT r=64 |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF disponible en flintglass/PrismShell-9B-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante LoRA SFT con rango 64 sobre el corpus sintetico flintglass/PrismShell-Hard-Corpus. El corpus es 100% sintetico y fue generado por un pipeline dual-modelo con oraculo de ejecucion Bash (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b), con verificacion de ejecucion en `LC_ALL=C` sobre pipelines de Bash, AWK y sed repartidos en 14 dominios de entrenamiento.

La evaluacion se realiza sobre el conjunto hard_test con 500 tareas y 1.500 ejecuciones en sandbox, incluyendo 4 dominios no vistos y 2 fixtures ocultos de casos limite. El checkpoint seleccionado (Epoch 3) se eligio estrictamente por validacion en validation.jsonl (300 tareas, mejor val All-3 Pass@1 de 49,67%). No se especifican en la informacion disponible detalles sobre datos de RLHF, DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de comandos Bash, pipelines de shell y scripts de automatizacion verificados por ejecucion.
- Generacion y manipulacion de expresiones AWK y sed para procesamiento de texto en linea de comandos.
- Orientacion a tareas de SRE, DevOps y administracion de sistemas en terminal.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad de razonamiento multi-paso implicita en la resolucion de tareas de CLI.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (language: en).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo genera comandos Bash verificados por ejecucion, adecuado para asistentes que proponen scripts de mantenimiento, monitorizacion o gestion de ficheros en entornos Linux con locale C.
- Generacion de pipelines de procesamiento de texto con AWK y sed: util para transformar logs, CSV u otros ficheros de texto en flujos de trabajo de DevOps, con alta tasa de comandos validos (98,80%).
- Integracion en agentes de terminal para SRE: el modelo puede formar parte de un agente que ejecuta y valida comandos en sandbox, aprovechando su entrenamiento con oraculo de ejecucion y su cobertura de 14 dominios.
- Asistencia en CI/CD para scripts de shell: generacion de comandos reproducibles en pipelines de integracion continua donde se requiere sintaxis valida y comportamiento determinista (`LC_ALL=C`).
- Educacion y formacion en linea de comandos: el modelo puede explicar y proponer comandos correctos para tareas concretas de shell, con menor tasa de errores sintacticos que el modelo base.
- Desarrollo de herramientas internas de automatizacion: dado que los pesos son Apache-2.0 y BF16, puede desplegarse en infraestructura propia para generar scripts de operaciones sin depender de APIs externas.
- Evaluacion comparativa de modelos de CLI: su conjunto de evaluacion publico (hard_test, 500 tareas) permite reproducir y comparar resultados frente a modelos mas grandes como Gemma-4-31B-IT o DeepSeek-V3.2.

## Benchmarks y rendimiento

Evaluacion en PrismShell-Hard (hard_test, n = 500 tareas / 1.500 ejecuciones en sandbox, 4 dominios no vistos), temperature=0.0, max_tokens=384:

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/PrismShell-9B (Trained, Ep 3) | 50,00% | 55,80% | 98,80% | 77,4 |
| Qwen/Qwen3.5-9B (Untuned Base) | 19,80% | 25,80% | 79,20% | 83,8 |
| Gemma-4-31B-IT | 41,20% | 49,20% | 85,40% | 94,3 |
| DeepSeek-V3.2 | 40,40% | 51,60% | 93,60% | 73,2 |
| GPT-OSS-120B | 39,80% | 48,40% | 66,20% | 293,2 |
| Qwen3.8-27B | 36,20% | 42,80% | 74,60% | 88,4 |
| Qwen3.6-35B-A3B | 33,00% | 40,00% | 81,40% | 78,9 |

Nota del autor: los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus. El modelo entrenado mejora al base en +30,20 puntos en All-3 Exec Pass@1 y reduce el numero medio de tokens generados en un 7,6%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en BF16 para los 8,95B de parametros; en cuantizacion GGUF (disponible en el repo PrismShell-9B-GGUF) puede reducirse a rangos de 5-10 GB segun el nivel de cuantizacion.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para BF16; GPUs consumer de 8-12 GB para cuantizaciones GGUF bajas.
- Cabe en consumer GPU: si, en RTX 3090/4090 (24 GB) en BF16 o en GPUs de 8-12 GB con cuantizacion GGUF.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI para safetensors BF16 (no se especifica en la informacion disponible si el autor ha validado estos dos ultimos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3 Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismShell-9B | ~9B | no disponible | 50,00% | apache-2.0 | Hugging Face (flintglass) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 19,80% | no disponible | Hugging Face (Qwen) |
| Gemma-4-31B-IT | ~31B | no disponible | 41,20% | no disponible | Hugging Face (google) |
| DeepSeek-V3.2 | no disponible | no disponible | 40,40% | no disponible | OpenRouter / proveedor |
| GPT-OSS-120B | ~120B (MoE, activos no disponibles) | no disponible | 39,80% | no disponible | OpenRouter / proveedor |

La comparativa se limita a los datos de benchmark publicados por el autor; el contexto y otros parametros de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento es 100% sintetico y generado por un pipeline dual-modelo, por lo que el modelo puede no generalizar igual de bien a dominios reales fuera de los 14 dominios cubiertos.
- El idioma soportado es unicamente ingles (language: en); el rendimiento en castellano u otros idiomas no esta validado.
- La longitud de contexto no se especifica en la informacion disponible; no se puede garantizar el manejo de conversaciones o ficheros largos.
- Riesgo de alucinacion en comandos fuera de los dominios de entrenamiento: la tasa de comandos validos es del 98,80% en evaluacion, pero no hay garantia en dominios no vistos.
- La evaluacion usa read-only bash en sandbox con fixtures concretos; el comportamiento en entornos de produccion con permisos de escritura o efectos secundarios no esta validado.
- No se indica soporte de tool calling ni de agentes multi-paso en la model card; su uso como agente requiere verificacion adicional por parte del integrador.
- Aunque la licencia es Apache-2.0 (permite uso comercial), el modelo base Qwen/Qwen3.5-9B debe verificarse por separado en cuanto a sus propios terminos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismShell-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismShell-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Dataset complementario PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Dataset complementario PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
