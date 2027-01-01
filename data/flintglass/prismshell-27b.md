# flintglass/PrismShell-27B

## Resumen

PrismShell-27B (Wave 53) es un adaptador LoRA de PEFT publicado por flintglass que especializa a Qwen/Qwen3.8-27B como asistente experto en Bash para entornos Linux, DevOps y SRE. El adaptador se ha entrenado sobre el corpus sintético PrismShell-Hard-Corpus (3.200 muestras de entrenamiento, 300 de validación y 500 en el conjunto reservado hard_test), con verificación en vivo de cada script mediante shellcheck v0.10.0 (-S warning -s bash), comprobación sintáctica con bash -n y ejecución aislada bajo bash -euo pipefail.

El modelo base es Qwen/Qwen3.8-27B, una arquitectura transformer densa de 27.000 millones de parámetros. El adaptador ocupa 0,7 GB en el repositorio y se distribuye en safetensors con configuración PEFT compatible con la librería peft de Hugging Face, lo que permite cargarlo junto al modelo base sin replicar los pesos completos.

Es relevante ahora porque eleva de forma medible el rendimiento en generación de scripts de shell verificables: según los datos del autor, el Pass@1 combinado (shellcheck sin avisos, pruebas visibles y ocultas) pasa del 24,40% del base al 61,80% del modelo entrenado, mientras que el promedio de tokens de salida se reduce un 55,4% (de 1.239,9 a 553,1). Todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B); adaptador PEFT tipo LoRA |
| Parametros totales | 27B (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el adaptador se centra en scripts Bash y comentarios/outputs en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,7 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.8-27B, por lo que hereda la arquitectura transformer densa y el tokenizador del base. Según la model card, el entrenamiento se ha realizado exclusivamente sobre el dataset flintglass/PrismShell-Hard-Corpus, sintetizado con profesores Apache-2.0 y verificado en vivo con shellcheck v0.10.0 y bash 5.x. Las particiones son 3.200 muestras de train, 300 de validación y 500 de held-out hard_test.

El pipeline de verificación es más estricto de lo habitual en fine-tunes de código: cada script pasa por shellcheck v0.10.0 con severidad warning, bash -n, y ejecución sandbox bajo bash -euo pipefail, con pruebas unitarias visibles y ocultas que cubren espacios, comillas, globs, nombres de fichero que comienzan por guion, ausencia de salto de línea final, códigos de salida y limpieza con trap. La selección de checkpoint se ha hecho solo con validación (best_epoch=1). La model card no menciona uso de RLHF ni DPO, y el proceso se apoya en supervisión sobre scripts verificados.

## Capacidades

- Generación de scripts Bash idiomáticos conformes a shellcheck v0.10.0 sin warnings.
- Escritura de código más conciso: el autor reporta una reducción del 55,4% en tokens de salida respecto al base (553,1 frente a 1.239,9) en hard_test.
- Razonamiento sobre errores comunes de shell: expansión de comillas, globbing, ficheros con guiones iniciales, ausencia de newline final, traps de limpieza y código de salida.
- Gestión de errores con set -euo pipefail, trap, comprobaciones previas y uso correcto de exit codes.
- Manejo de entradas adversariales o "raras" (espacios, comillas dentro de nombres, patrones glob, rutas relativas) al haberse entrenado sobre pruebas de este tipo.
- Tareas típicas de Linux/DevOps: parseo de ficheros de configuración, automatización de backups, gestión de ficheros y directorios, uso de coreutils y utilidades estándar.
- No se declara explícitamente soporte de tool calling, function calling, modo agente ni capacidades multimodales. Al ser un LoRA de Qwen/Qwen3.8-27B, cierta capacidad de instrucciones y tool calling podría provenir del base, pero el adaptador no la refuerza ni la documenta.

## Casos de uso

- Generación de scripts de automatización en repositorios internos: el modelo produce scripts Bash que pasan shellcheck sin avisos en un 93,8% de los casos (frente al 65,2% del base), por lo que se puede integrar en pipelines de revisión como generador principal y usar shellcheck como gate.
- SRE y automatización operativa: redacción de scripts de monitorización, rotación de logs, limpieza de temporales o comprobación de estados con manejo correcto de errores (set -euo pipefail y trap), reduciendo el riesgo de fallos silenciosos en producción.
- Migración o refactor de scripts heredados: reescritura de scripts antiguos para que cumplan shellcheck con severidad warning, añadiendo comillas a expansiones variables, corrigiendo traps y normalizando códigos de salida.
- Onboarding y formación técnica interna: generación de ejemplos documentados sobre manejo seguro de comillas, globs y ficheros con nombres problemáticos, útil como material de referencia para equipos junior.
- Integración en CI/CD: uso como modelo de generación de scripts en un paso previo a la ejecución, con shellcheck y bash -n como verificadores deterministas, aprovechando el menor número de tokens de salida para acortar tiempos y costs de API.
- Procesamiento por lotes de ficheros con nombres arbitrarios: tareas de renombrado o archivado con espacios, comillas y guiones iniciales, escenario cubierto explícitamente en el conjunto de pruebas ocultas del entrenamiento.
- Despliegue en entornos regulados con requisito Apache-2.0: tanto el adaptador como el dataset se declaran 100% Apache-2.0, lo que simplifica la aprobación legal frente a modelos con licencias restrictivas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre hard_test (n=500, misma evaluación para base y entrenado):

| Modelo | All-Shell Pass@1 | ShellCheck Zero-Warn | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismShell-27B (27B denso) | 61,80% | 93,8% | 74,6% | 61,8% | 553,1 |
| Qwen3.6-35B-A3B | 35,20% | 68,0% | 42,2% | 35,2% | 1.405,5 |
| Gemma-4-31B-IT | 34,40% | 84,2% | 42,4% | 34,4% | 945,6 |
| GPT-OSS-120B | 33,00% | 80,0% | 39,0% | 33,0% | 2.115,3 |
| Qwen3.8-27B (base) | 29,60% | 65,4% | 34,6% | 29,6% | 1.404,5 |
| Identical Base (Qwen/Qwen3.8-27B) | 24,40% | 65,2% | 28,4% | 24,4% | 1.239,9 |
| DeepSeek-V3.2 | 21,40% | 64,6% | 27,4% | 21,4% | 1.362,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son internas y evalúan específicamente tareas de shell en el conjunto hard_test. Según la model card, la mejora sobre el base es de +37,40 puntos en All-Shell Pass@1 y de +28,6 puntos en ShellCheck Zero-Warn.

## Requisitos de hardware

- VRAM estimada para inferencia con el base en bf16: alrededor de 54-60 GB para 27B parámetros más overhead de KV cache. No hay cuantizaciones publicadas en la información disponible.
- VRAM con cuantización teórica (no verificada en la información disponible): ~27-30 GB en 8 bits, ~14-16 GB en 4 bits, más KV cache según contexto.
- Para cuantizaciones de 4 bits, cabe potencialmente en GPU consumer de 24 GB (RTX 3090/4090) siempre que la KV cache no exceda el margen; en 8 bits requiere hardware profesional de 32 GB o superior (A100 40GB, H100, RTX 6000 Ada).
- GPU recomendadas en bf16: A100 80GB, H100 80GB, L40S 48GB (justa) o múltiples GPUs. Para producción con contexto amplio, las tarjetas de 80GB son las más cómodas.
- El adaptador LoRA (0,7 GB) se aplica sobre los pesos del base; no reduce por sí solo el requisito de memoria.
- Despliegue: al ser safetensors y peft, la ruta natural es transformers + peft. No se mencionan GGUF, llama.cpp, vLLM u Ollama en la información disponible; la conversión a GGUF o la carga con vLLM dependerían de las herramientas externas, no documentadas aquí.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo/tamaño | Pass@1 shell (hard_test) | ShellCheck zero-warn | Tokens medios | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| flintglass/PrismShell-27B | LoRA sobre 27B denso | 61,80% | 93,8% | 553,1 | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | MoE 35B | 35,20% | 68,0% | 1.405,5 | Apache-2.0 (base) | Hugging Face |
| Gemma-4-31B-IT | 31B denso | 34,40% | 84,2% | 945,6 | Gemma Terms | Hugging Face |
| GPT-OSS-120B | 120B | 33,00% | 80,0% | 2.115,3 | No disponible aqui | Hugging Face |
| Identical Base (Qwen/Qwen3.8-27B) | 27B denso | 24,40% | 65,2% | 1.239,9 | Apache-2.0 | Hugging Face |

Nota: las cifras proceden de la propia model card del autor. En benchmarkos internos de shell, PrismShell-27B supera al base por 37,4 puntos y a modelos de mayor tamaño como GPT-OSS-120B, aunque a costa de ser un adaptador especializado que pierde capacidades generalistas fuera del dominio Bash.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado solo para tareas de Bash puro y coreutils en un solo host. La model card excluye explícitamente la orquestación SSH multi-host y las herramientas TTY interactivas del conjunto evaluado.
- Datos completamente sintéticos: no hay mezcla de datos reales, lo que puede introducir patrones propios del generador y menos variedad de estilo o idiosincrasias de scripts reales.
- Riesgo de alucinación en utilidades poco frecuentes o flags obsoletos; conviene mantener shellcheck y bash -n en CI como verificación determinista.
- Aunque la model card no recoge sesgos, los benchmarks se han construido con tareas de shell y no permiten evaluar sesgos fuera del dominio.
- No hay datos sobre comportamiento multilingüe; no se debe asumir paridad con el base fuera del inglés.
- Restricciones de licencia: Apache-2.0 en el adaptador y en el dataset. El modelo base Qwen/Qwen3.8-27B debe verificarse aparte; la model card no documenta la licencia completa del base en el extracto disponible.
- En producción se requiere cargar el base (27B) más el adaptador; sin ese par completo los 0,7 GB del repo no son ejecutables.
- No se documentan cuantizaciones de referencia ni prompt format esperado para el adaptador.

## Enlaces

- Modelo: https://huggingface.co/flintglass/PrismShell-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Librería peft: https://huggingface.co/docs/peft/index
- Otros enlaces: no disponibles en la información proporcionada.
