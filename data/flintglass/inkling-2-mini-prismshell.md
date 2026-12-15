# flintglass/Inkling-2-Mini-PrismShell

## Resumen

Inkling-2-Mini-PrismShell es un ajuste fino (SFT con LoRA, rango 32) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. El entrenamiento se ha realizado exclusivamente sobre el corpus sintético flintglass/PrismShell-Hard-Corpus, compuesto por pipelines de línea de comandos Bash, AWK y sed verificados por ejecución real con LC_ALL=C en 14 dominios de entrenamiento. El modelo está especializado en generación de comandos de shell y tareas de automatización CLI/DevOps.

El modelo se distribuye en precisión BF16 con pesos en formato safetensors, con una cuantización GGUF publicada en un repositorio separado (flintglass/Inkling-2-Mini-PrismShell-GGUF). El repositorio ocupa 54,9 GB, aunque el tamaño exacto de parámetros no está verificado ni disponible en la información proporcionada. Su relevancia radica en que un modelo pequeño ajustado específicamente supera en la tarea PrismShell-Hard a modelos frontera mucho más grandes evaluados zero-shot, con una tasa de comandos válidos del 98,80% y una reducción del 75,8% en tokens generados respecto al modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base thinkingmachines/Inkling-2-Mini; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repositorio principal); GGUF (repositorio flintglass/Inkling-2-Mini-PrismShell-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y se ajusta mediante Tinker LoRA SFT con rango r=32, entrenado exclusivamente sobre flintglass/PrismShell-Hard-Corpus. Este corpus es 100% sintético y contiene pipelines de línea de comandos Bash, AWK y sed verificados por ejecución real con LC_ALL=C en 14 dominios de entrenamiento. La generación del corpus emplea un pipeline oráculo de ejecución Bash de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b, ambos Apache-2.0), con splits estrictamente disjuntos por dominio SRE/DevOps.

El checkpoint seleccionado corresponde a la época 2, elegido estrictamente sobre validation.jsonl (300 tareas, mejor val All-3 Pass@1 de 54,00%). No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO. La innovación principal es el dominio de especialización: el ajuste convierte a un modelo base que obtiene 0,00% en ejecución correcta en un modelo que alcanza 56,80% en All-3 Exec Pass@1, con una media de 93,1 tokens por respuesta frente a los 384,0 del modelo base sin ajustar.

## Capacidades

- Generación de comandos de shell: pipelines de Bash, AWK y sed orientados a tareas de administración de sistemas y DevOps.
- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Ejecución verificada de comandos: el modelo produce comandos válidos con una tasa del 98,80% según la evaluación del autor.
- Razonamiento multi-paso implícito en la construcción de pipelines CLI compuestos.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No se dispone de información sobre soporte de tool calling, function calling, modo thinking, visión o audio.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo genera pipelines Bash/AWK/sed para procesar ficheros y logs en entornos SRE/DevOps, un dominio para el que ha sido entrenado específicamente con ejecución verificada.
- Asistente de terminal integrado en CLI: puede sugerir comandos válidos (98,80% de tasa de validez) para tareas cotidianas de shell, reduciendo la necesidad de documentación manual.
- Generación de scripts de procesamiento de texto: AWK y sed son el núcleo del corpus de entrenamiento, lo que lo hace adecuado para transformaciones de ficheros en pipelines de datos.
- Integración en herramientas de DevOps: el modelo puede alimentar asistentes de autocompletado o corrección de comandos en plataformas de infraestructura, gracias a su baja longitud media de respuesta (93,1 tokens).
- Evaluación y benchmarking de modelos CLI: sirve como referencia de ajuste fino especializado frente a modelos frontera zero-shot en tareas de shell.
- Generación de comandos en entornos con restricciones de licencia: al ser Apache-2.0, puede desplegarse en productos comerciales sin restricciones de copyleft.
- Asistente de depuración de pipelines: puede proponer variantes corregidas de comandos fallidos en contextos de procesamiento de texto y ficheros.

## Benchmarks y rendimiento

Evaluación sobre PrismShell-Hard (hard_test, n = 500 tareas / 1.500 ejecuciones en sandbox, 4 dominios no vistos), con temperature=0.0, max_tokens=384 y ejecución real de bash (LC_ALL=C) contra ficheros de muestra visibles y 2 fixtures ocultos de casos límite.

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismShell (Ep 2) | 56,80% | 63,40% | 98,80% | 93,1 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00% | 0,00% | 0,00% | 384,0 |
| Gemma-4-31B-IT | 41,20% | 49,20% | 85,40% | 94,3 |
| DeepSeek-V3.2 | 40,40% | 51,60% | 93,60% | 73,2 |
| GPT-OSS-120B | 39,80% | 48,40% | 66,20% | 293,2 |
| Qwen3.8-27B | 36,20% | 42,80% | 74,60% | 88,4 |
| Qwen3.6-35B-A3B | 33,00% | 40,00% | 81,40% | 78,9 |

Nota del autor: los baselines frontera se evaluaron zero-shot sin ajuste fino sobre este corpus. Todos los splits emplean dominios SRE/DevOps estrictamente disjuntos sintetizados por el mismo pipeline oráculo de doble modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de parámetros no está verificado; el repositorio ocupa 54,9 GB en BF16, dato que no debe usarse para inferir el tamaño del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: cuantizaciones GGUF disponibles en flintglass/Inkling-2-Mini-PrismShell-GGUF, lo que permite despliegue con llama.cpp u Ollama; no se especifican otras opciones (vLLM, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | All-3 Exec Pass@1 | Valid Cmd Rate | Avg Tokens | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismShell | 56,80% | 98,80% | 93,1 | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Gemma-4-31B-IT | 41,20% | 85,40% | 94,3 | no disponible | Hugging Face (google/gemma-4-31b-it) |
| DeepSeek-V3.2 | 40,40% | 93,60% | 73,2 | no disponible | Hugging Face (deepseek/deepseek-v3.2) |
| GPT-OSS-120B | 39,80% | 66,20% | 293,2 | no disponible | Hugging Face (openai/gpt-oss-120b) |
| Qwen3.8-27B | 36,20% | 74,60% | 88,4 | no disponible | Hugging Face (qwen/qwen3.8-27b) |
| Qwen3.6-35B-A3B | 33,00% | 81,40% | 78,9 | no disponible | Hugging Face (qwen/qwen3.6-35b-a3b) |

La comparativa se limita a la tarea PrismShell-Hard; no se dispone de datos de parámetros, contexto ni rendimiento general de estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se ha realizado exclusivamente sobre pipelines Bash, AWK y sed; el rendimiento fuera de ese dominio no está evaluado.
- Sesgo de distribución sintética: todo el corpus de entrenamiento es sintético y generado por un pipeline oráculo de doble modelo, con dominios SRE/DevOps disjuntos; puede no reflejar la diversidad de entornos reales.
- Idioma: solo inglés declarado; no hay soporte multilingüe verificado.
- Riesgo de alucinación: no se han publicado métricas de alucinación fuera de la tarea de ejecución; los comandos pueden ser sintácticamente válidos pero semánticamente incorrectos en entornos no vistos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datasets del pipeline oráculo tienen sus propias condiciones que deben verificarse.
- Datos incompletos: no se dispone de tamaño de parámetros, longitud de contexto ni requisitos de hardware verificados; el tamaño del repositorio (54,9 GB) no debe usarse para inferir el tamaño del modelo.
- Evaluación del autor: los benchmarks proceden de la model card del propio autor y no han sido replicados de forma independiente.
- Sin descargas ni likes registrados en el momento de la consulta, lo que indica una validación comunitaria inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismShell
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismShell-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Dataset relacionado: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Dataset relacionado: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
