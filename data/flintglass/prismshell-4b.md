# flintglass/PrismShell-4B

## Resumen

PrismShell-4B (Wave 53) es un adaptador LoRA de PEFT desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en la generación de scripts de Bash para entornos Linux, DevOps y SRE. El adaptador se ha entrenado exclusivamente sobre el corpus sintético flintglass/PrismShell-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test holdout), con verificación automática de cada script mediante shellcheck v0.10.0, bash -n y ejecución en sandbox con bash -euo pipefail.

Su relevancia radica en que, con solo 4B de parámetros base y una licencia Apache-2.0 completa, supera en la tarea evaluada a modelos mucho mayores como Qwen3.6-35B-A3B, Gemma-4-31B-IT, GPT-OSS-120B o DeepSeek-V3.2, tanto en tasa de aprobación (44,00% frente a 9,20% del base) como en concisión de la salida (644,2 tokens de media frente a 1.393,4 del base). Esto lo convierte en un candidato eficiente para asistencia de shell scripting en producción.

El repositorio principal contiene únicamente el adaptador LoRA en formato safetensors; para inferencia local autónoma se ofrece el GGUF Q4_K_M independiente (2,55 GB) en flintglass/PrismShell-4B-GGUF, compatible con llama.cpp y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parámetros totales | No disponible (el recuento está sin verificar; no se deben inferir pesos ni VRAM a partir de él) |
| Parámetros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M disponible en repositorio separado; el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA); GGUF Q4_K_M (2,55 GB) en flintglass/PrismShell-4B-GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | flintglass/PrismShell-Hard-Corpus |
| Tamaño del repositorio | 8,6 GB |
| Librería | PEFT |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. No se ha modificado la arquitectura del modelo base: el adaptador se carga mediante PeftModel y se aplica sobre los pesos congelados de Qwen3.5-4B.

El entrenamiento se realizó íntegramente sobre flintglass/PrismShell-Hard-Corpus, un corpus sintético generado con profesores bajo licencia Apache-2.0. Cada script del corpus fue validado en vivo con shellcheck v0.10.0 (-S warning -s bash), bash -n y ejecución en sandbox con bash -euo pipefail, cubriendo casos adversariales como espacios en nombres, comillas, globs, ficheros con guion inicial, ausencia de salto de línea final, códigos de salida y limpieza con trap. La selección del checkpoint (best_epoch=2) se realizó estrictamente sobre el conjunto de validación. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de scripts de Bash y comandos de shell de Linux con verificación estática orientada a shellcheck.
- Scripting orientado a tareas DevOps y SRE: automatización, gestión de ficheros, manejo de errores con trap y códigos de salida.
- Robustez ante casos límite de shell: espacios y comillas en rutas, globs, nombres de fichero con guion inicial, ausencia de salto de línea final.
- Salidas más concisas que el modelo base (644,2 frente a 1.393,4 tokens de media en hard_test).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Multilingüismo: solo inglés según la etiqueta de idioma del repositorio; el dominio de generación es Bash/Linux, independiente del idioma.

## Casos de uso

- Generación de scripts de automatización en pipelines de CI/CD: el adaptador produce scripts de Bash validados contra shellcheck y con manejo de errores mediante set -euo pipefail y trap, adecuados para integrarse en jobs de despliegue y tareas de mantenimiento.
- Revisión y corrección de scripts existentes en repositorios de infraestructura: el modelo puede recibir un script y proponer una versión libre de avisos de shellcheck, aprovechando la tasa del 83,6% de salida con cero avisos.
- Asistencia a ingenieros SRE en tareas de diagnóstico de Linux: generación de comandos y scripts para recolección de métricas, limpieza de discos, rotación de logs o revisión de procesos, con tratamiento seguro de rutas con espacios y comillas.
- Limpieza y refactorización de scripts heredados: la reducción del 53,8% en tokens de salida permite obtener scripts más directos y legibles que los generados por el modelo base para la misma tarea.
- Integración en agentes locales con Ollama o llama.cpp: el GGUF Q4_K_M de 2,55 GB se ejecuta en portátiles y estaciones de trabajo modestas, habilitando un asistente de shell offline para entornos con restricciones de red.
- Evaluación de herramientas de generación de código shell: el corpus PrismShell-Hard-Corpus y los criterios de verificación (shellcheck, bash -n, tests ocultos adversariales) sirven como marco reproducible para evaluar otros modelos en la misma tarea.
- Despliegue en entornos de desarrollo con GPU de consumo: el adaptador se carga sobre Qwen3.5-4B en GPU de gama media, permitiendo asistencia de scripting sin depender de servicios externos.

## Benchmarks y rendimiento

Resultados verificados en el conjunto hard_test (n=500), con evaluación idéntica entre la variante base y la entrenada. Pass@1 considera el cumplimiento conjunto de shellcheck sin avisos, tests visibles y tests ocultos.

| Modelo | All-Shell Pass@1 | ShellCheck Zero-Warn | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismShell-4B (4B) | 44,00% | 83,6% | 53,4% | 44,0% | 644,2 |
| Qwen3.6-35B-A3B | 35,20% | 68,0% | 42,2% | 35,2% | 1.405,5 |
| Gemma-4-31B-IT | 34,40% | 84,2% | 42,4% | 34,4% | 945,6 |
| GPT-OSS-120B | 33,00% | 80,0% | 39,0% | 33,0% | 2.115,3 |
| Qwen3.8-27B (Qwen3.5-27B) | 29,60% | 65,4% | 34,6% | 29,6% | 1.404,5 |
| DeepSeek-V3.2 | 21,40% | 64,6% | 27,4% | 21,4% | 1.362,9 |
| Qwen/Qwen3.5-4B (base idéntico) | 9,20% | 30,4% | 10,6% | 9,2% | 1.393,4 |

La mejora del adaptador sobre su base es de +34,80 puntos en All-Shell Pass@1, +53,2 puntos en la tasa de cero avisos de shellcheck y una reducción del 53,8% en tokens medios de salida. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente en la información proporcionada. Para el GGUF Q4_K_M el repositorio indica un tamaño de fichero de 2,55 GB.
- El adaptador LoRA en PEFT se carga sobre Qwen/Qwen3.5-4B en fp16/bf16 (divulgado como 4B de parámetros en el nombre del base); el dimensionado exacto de VRAM no está publicado.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: el GGUF Q4_K_M de 2,55 GB es compatible con llama.cpp y Ollama, lo que permite su ejecución en equipos sin GPU dedicada o con GPU de consumo con memoria suficiente para el fichero más el contexto; el requisito exacto no está publicado.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre el base), llama.cpp y Ollama mediante el GGUF Q4_K_M de flintglass/PrismShell-4B-GGUF. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. Sí se publica el token medio generado (644,2 en hard_test), indicador de coste de salida pero no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Pass@1 (All-Shell) | ShellCheck Zero-Warn | Tokens medios | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| flintglass/PrismShell-4B | 4B (base) | 44,00% | 83,6% | 644,2 | Apache-2.0 | Adaptador PEFT + GGUF Q4_K_M |
| Qwen3.6-35B-A3B | 35B (MoE) | 35,20% | 68,0% | 1.405,5 | No disponible en la información | No disponible en la información |
| Gemma-4-31B-IT | 31B | 34,40% | 84,2% | 945,6 | No disponible en la información | No disponible en la información |
| GPT-OSS-120B | 120B | 33,00% | 80,0% | 2.115,3 | No disponible en la información | No disponible en la información |
| Qwen/Qwen3.5-4B (base) | 4B | 9,20% | 30,4% | 1.393,4 | Apache-2.0 | Disponible en Hugging Face |

La comparativa se limita a la tarea de scripting Bash evaluada en el corpus del autor; no se dispone de datos equivalentes en otros benchmarks ni de las licencias de los modelos de referencia en esta ficha.

## Limitaciones y advertencias

- Distribución sintética: el corpus de entrenamiento es íntegramente sintético (generado por profesores Apache-2.0 y verificado con shellcheck y bash 5.x); los benchmarks son tareas autocontenidas de Bash puro y coreutils.
- Fuera de distribución: la orquestación SSH multi-host y las herramientas interactivas de TTY quedan explícitamente fuera de la distribución evaluada; el rendimiento en esos escenarios no está medido.
- Sesgo de dominio: el adaptador está especializado en Bash/Linux; su comportamiento fuera de ese dominio no se ha caracterizado y puede degradarse respecto al base.
- Idioma: el repositorio declara únicamente inglés; no hay evidencia de calidad en otros idiomas para la generación de código o explicaciones.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación fuera de la tarea de shell scripting; los scripts generados deben revisarse y ejecutarse en sandbox antes de llevarlos a producción.
- Longitud de contexto: no publicada; no se debe asumir una ventana concreta sin consultar la ficha del modelo base Qwen/Qwen3.5-4B.
- Recuento de parámetros sin verificar: la propia ficha advierte de que el conteo no está verificado y de que no se deben inferir pesos ni VRAM a partir de él.
- Estado del adaptador: es un adaptador LoRA que requiere cargar Qwen/Qwen3.5-4B para inferencia en PyTorch; para despliegues autónomos debe usarse el GGUF separado.
- Licencia: Apache-2.0 en el adaptador y en el corpus; el uso comercial está permitido sujeto a las condiciones de Apache-2.0, incluidas las obligaciones de atribución y aviso de cambios.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismShell-4B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismShell-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
