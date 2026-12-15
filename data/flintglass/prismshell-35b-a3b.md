# flintglass/PrismShell-35B-A3B

## Resumen

PrismShell-35B-A3B es un ajuste fino (SFT con LoRA de rango 32 mediante Tinker) del modelo MoE Qwen/Qwen3.6-35B-A3B, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Su especialidad es la generacion de comandos y pipelines de shell (Bash, AWK, sed) para entornos CLI y DevOps, entrenado exclusivamente sobre el corpus sintetico PrismShell-Hard-Corpus, con ejecucion verificada en `LC_ALL=C` en 14 dominios distintos.

El modelo resuelve un problema concreto: los LLM generalistas fallan con frecuencia al producir comandos de shell que funcionan realmente en entornos POSIX estrictos. PrismShell eleva la tasa de exito de ejecucion "All-3 Pass@1" del 32,00% del modelo base al 58,80% en el conjunto de evaluacion hard_test (500 tareas, 1.500 ejecuciones en sandbox), manteniendo una tasa de comandos validos del 99,00% y reduciendo la longitud media de respuesta a 77 tokens.

Al estar construido sobre un modelo MoE de 35B parametros totales con aproximadamente 3B activos (segun la nomenclatura A3B del modelo base), ofrece un equilibrio entre calidad y coste de inferencia que lo hace desplegable en GPU de consumo con cuantizacion. El repositorio en BF16 ocupa 74,1 GB y existe una version GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen3.6-35B-A3B) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | ~3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repo secundario |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts de Qwen3.6-35B-A3B: un transformer con capas MoE donde solo una fraccion de los parametros se activa por token, lo que reduce el coste computacional frente a un modelo denso de tamano equivalente. Sobre esa base se aplico un ajuste fino supervisado (SFT) mediante LoRA de rango 32 usando la infraestructura Tinker.

El entrenamiento se realizo exclusivamente sobre el dataset flintglass/PrismShell-Hard-Corpus, un corpus 100% sintetico generado con un pipeline dual-model con oraculo de ejecucion Bash (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), que verifica cada pipeline en un entorno `LC_ALL=C`. El corpus cubre 14 dominios SRE/DevOps y divide los splits de forma estrictamente disjunta. El checkpoint seleccionado (Epoca 2) se eligio unicamente por su rendimiento en validation.jsonl (300 tareas, mejor All-3 Pass@1 de 58,67%). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de comandos Bash, pipelines de shell, expresiones AWK y scripts sed orientados a entornos POSIX (`LC_ALL=C`).
- Generacion de texto conversacional y respuesta a instrucciones generales (pipeline text-generation, uso conversacional).
- Produccion de comandos de longitud contenida (media de 77 tokens) con alta tasa de validez sintactica (99,00%).
- Razonamiento orientado a tareas CLI y DevOps: manipulacion de ficheros, filtrado de texto, procesamiento de streams y automatizacion de terminal.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Automatizacion de tareas DevOps: el modelo puede generar pipelines de shell para procesar logs, filtrar salidas de comandos y encadenar utilidades POSIX, con una tasa de comandos validos del 99% que reduce la necesidad de correccion manual antes de ejecutar en produccion.
- Asistentes de terminal integrados en IDE o CLI: al producir respuestas cortas (77 tokens de media) y comandos ejecutables, es adecuado para autocompletar o sugerir comandos en herramientas de terminal sin introducir latencia excesiva en la interfaz.
- Generacion de scripts de migracion y limpieza de datos: el entrenamiento en AWK y sed sobre 14 dominios SRE lo hace util para transformar ficheros de texto, normalizar formatos y procesar grandes volumenes en entornos donde no hay acceso a lenguajes de alto nivel.
- Agentes de automatizacion de infraestructura: puede integrarse como generador de comandos en pipelines de aprovisionamiento o mantenimiento donde se requiera compatibilidad estricta con shells POSIX y locales `LC_ALL=C`.
- Formacion y evaluacion de pipelines de shell: el corpus sintetico y los benchmarks publicados permiten usar el modelo como referencia para comparar herramientas de generacion de codigo shell en tareas de ejecucion verificada.
- Soporte a ingenieros SRE en guardias: como asistente para construir comandos de diagnostico (grep, awk, sed, find, xargs) rapidamente durante incidentes, donde la exactitud sintactica y la compatibilidad POSIX son criticas.
- Generacion de pruebas de shell en CI/CD: el modelo puede producir comandos de verificacion y scripts de smoke test para pipelines de integracion continua que se ejecutan en contenedores con shell estandar.

## Benchmarks y rendimiento

Evaluacion sobre PrismShell-Hard (hard_test, n = 500 tareas, 1.500 ejecuciones en sandbox, 4 dominios no vistos), con temperatura 0,0 y max_tokens 384, ejecucion real de bash `LC_ALL=C` contra ficheros de muestra visibles y 2 ficheros ocultos de casos limite:

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismShell-35B-A3B (Ep 2) | 58,80% | 66,40% | 99,00% | 77,0 |
| Qwen3.6-35B-A3B (base sin ajustar) | 32,00% | 41,20% | 83,40% | 80,2 |
| Gemma-4-31B-IT | 41,20% | 49,20% | 85,40% | 94,3 |
| DeepSeek-V3.2 | 40,40% | 51,60% | 93,60% | 73,2 |
| GPT-OSS-120B | 39,80% | 48,40% | 66,20% | 293,2 |
| Qwen3.8-27B | 36,20% | 42,80% | 74,60% | 88,4 |
| Qwen3.6-35B-A3B | 33,00% | 40,00% | 81,40% | 78,9 |

El ajuste fino supone una mejora de +26,80 puntos en All-3 Exec Pass@1 respecto al modelo base y supera a los modelos frontera evaluados zero-shot en este benchmark especifico. Los resultados corresponden a un benchmark propio del autor; no se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB para pesos (repo de 74,1 GB), mas overhead de contexto y KV cache; requiere GPU de 80 GB (A100, H100) o configuracion multi-GPU.
- VRAM estimada con cuantizacion GGUF: no disponible en la informacion proporcionada; depende del nivel de cuantizacion elegido en el repo PrismShell-35B-A3B-GGUF.
- GPU recomendadas: A100 80GB, H100 80GB o similares para BF16; con cuantizacion (Q4/Q5) es plausible su ejecucion en GPU de consumo de 24 GB (RTX 4090) o 32 GB, aunque no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF para la version cuantizada; vLLM o TGI para la version BF16 en hardware de datacenter (no confirmado explicitamente por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3 Exec Pass@1 (PrismShell-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismShell-35B-A3B | 35B (MoE, ~3B activos) | no disponible | 58,80% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen3.6-35B-A3B | 35B (MoE, ~3B activos) | no disponible | 32,00% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 41,20% | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 40,40% | no disponible | API/OpenRouter |
| GPT-OSS-120B | 120B | no disponible | 39,80% | no disponible | OpenRouter |

La comparativa se limita al benchmark propio del autor. Frente al modelo base, PrismShell gana 26,8 puntos en ejecucion correcta y 15,6 puntos en tasa de comandos validos. Frente a modelos de mayor tamano como GPT-OSS-120B o DeepSeek-V3.2, el ajuste especializado compensa la diferencia de escala en esta tarea concreta, aunque la comparacion no es representativa de capacidades generales.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: el rendimiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- Especializacion estrecha: el ajuste se centra en Bash, AWK y sed; el rendimiento en tareas generales de razonamiento o codigo en otros lenguajes puede degradarse respecto al modelo base.
- Distribucion de entrenamiento 100% sintetica: los datos fueron generados por dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b), lo que introduce sesgos y posibles artefactos propios de esos generadores.
- Riesgo de alucinacion en comandos: aunque la tasa de comandos validos es del 99%, el 41,2% de las tareas no supera la ejecucion All-3; los comandos pueden ser sintacticamente correctos pero semanticamente erroneos.
- Benchmark propio del autor: los resultados de PrismShell-Hard no son comparables con benchmarks estandar y los modelos frontera se evaluaron zero-shot sin ajuste, lo que favorece al modelo especializado.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Requisitos de hardware elevados en BF16 (74,1 GB): el despliegue en produccion exige cuantizacion o hardware de datacenter; no hay datos de rendimiento de la version GGUF.
- Licencia Apache-2.0: permite uso comercial sin restricciones significativas, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.6-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismShell-35B-A3B
- Version GGUF: https://huggingface.co/flintglass/PrismShell-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Dataset relacionado (PrismJQ): https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Dataset relacionado (PrismRegex): https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
