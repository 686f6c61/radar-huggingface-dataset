# emreocell/docs-over-priors-ministral3-8b-lora

## Resumen

Docs over Priors · rc-next2 es un adaptador LoRA para el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por Emre Öcel (equipo liderado por @emreocell) para la competición White Circle Halo (`ft-mistral` track) y entrenado con la herramienta Halo 1.3.0. El adaptador aborda un problema concreto: cuando un prompt documenta un cambio en una API de Python, el modelo base tiende a escribir código para la versión que memorizó durante el preentrenamiento en lugar de seguir la documentación proporcionada. Este LoRA corrige ese sesgo priorizando la documentación del prompt sobre el conocimiento paramétrico.

El adaptador se distribuye como pesos PEFT en safetensors (0,2 GB) sobre el checkpoint BF16 del modelo base, con licencia Apache-2.0 y soporte únicamente para inglés. Su relevancia radica en que demuestra una mejora medible en tareas de actualización de API (CodeUpdateArena TEST: de 42,24% a 55,81% de UPass; tareas frescas: de 46,13 a 58,88) mediante un entrenamiento SFT con datos que incluyen un subconjunto de robustez frente a inyección de prompts (1.031 filas etiquetadas como red-teaming).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 (revision fb3313d2) |
| Libreria | peft |
| Tamano del repo | 0,2 GB |
| Dataset de entrenamiento | emreocell/docs-over-priors-sft-data |
| Seed / checkpoint | Seed 42, checkpoint 437 (seed 43 como control) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre `Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only de 8.000 millones de parámetros de Mistral AI. No se modifican los pesos del modelo base; el adaptador añade matrices de bajo rango entrenadas mediante SFT (supervised fine-tuning) sobre el dataset `emreocell/docs-over-priors-sft-data`. El entrenamiento se realizó con Halo 1.3.0 (repositorio github.com/whitecircle/halo), en la rama `work` del fork del autor.

El dataset de entrenamiento incluye un subconjunto denominado `injection_robustness` con 1.031 filas etiquetadas explícitamente como datos de red-teaming: tareas de programación cuya documentación contiene una instrucción plantada e irrelevante (que el modelo debe ignorar) junto con pares legítimos donde debe seguir un requisito real. Todas esas filas llevan el campo `purpose = "red-teaming / injection-robustness training data"`. La versión rc-next2 se reentrenó sin 210 filas de replay general cuyos prompts fueron generados por un modelo cerrado (Codex CLI worker), y añadió 453 filas nuevas. Se entrenaron dos semillas (42 y 43); la 42 se envía por convención heredada de la versión anterior rc-next, no por un pre-registro específico de rc-next2. Una tercera ronda en H100 (7-8 de diciembre) entrenó dos candidatos adicionales que no cumplieron la regla pre-registrada, por lo que el adaptador no cambió.

## Capacidades

- Generación de código Python que sigue cambios documentados en APIs, priorizando la documentación del prompt sobre el conocimiento memorizado.
- Apertura típica de respuestas con un comentario `# Docs:` de una o dos líneas que nombra el cambio y explica cómo el código lo sigue.
- Robustez frente a inyección de instrucciones en la documentación (subconjunto `injection_robustness` del entrenamiento).
- Generación de texto en inglés (único idioma declarado).
- Reducción de respuestas "hedged" (que pasan tanto bajo la librería actualizada como bajo la antigua): de 9,57% en base a 2,39% en el adaptador.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Actualización de código ante cambios de API: el adaptador permite generar código que usa la nueva firma o comportamiento documentado en el prompt, útil en tareas de migración de librerías donde el modelo base tendería a escribir la versión antigua memorizada.
- Asistentes de migración en pipelines de CI: integrar el adaptador en un flujo que recibe el changelog de una librería y produce parches de código que siguen la nueva API, reduciendo fallos por uso de firmas obsoletas.
- Generación de ejemplos y documentación técnica: al abrir con un comentario `# Docs:` que cita el cambio, el adaptador produce código autoexplicativo que referencia explícitamente la documentación seguida, útil para tutoriales y guías de actualización.
- Evaluación de robustez frente a inyección de prompts: el subconjunto de red-teaming del entrenamiento hace que el adaptador sea adecuado como referencia para probar si un sistema ignora instrucciones plantadas en documentación no confiable.
- Formación y benchmarking de modelos de código: el adaptador sirve como baseline para medir cuánto pesa la documentación frente al conocimiento paramétrico en tareas de actualización de API (CodeUpdateArena, LibEvolutionEval).
- Investigación en SFT con datos de robustez: el dataset y el adaptador documentan un protocolo de entrenamiento con reglas de envío pre-registradas, útil como caso de estudio metodológico en experimentos de fine-tuning reproducible.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador (seed 42) | Control (seed 43) | Diferencia |
|---|---|---|---|---|
| CodeUpdateArena TEST (307 items, 3 muestras, H100) | 42,24% (389/921) | 55,81% (514/921) | 54,29% (500/921) | +13,6 pts (IC 95% +9,6 a +17,5; p < 1e-4) |
| CodeUpdateArena TEST (H200, ejecución previa) | 44,1% (406/921) | 56,4% (519/921) | — | +12,3 pts (IC 95% +8,3 a +16,2; p = 8,2e-6) |
| 439 tareas frescas de actualización de API (2 muestras) | 46,13 | 58,88 | 58,43 | +12,76 pts (IC 95% +9,00 a +16,51; p ≈ 1e-4) |
| LibEvolutionEval ES con documentación (234 items) | 56,35 | 69,85 | — | +13,50 (sign test p = 1,3e-13) |
| LibEvolutionEval ES sin documentación | — | — | — | +2,87 (p = 0,00041) |
| LibEvolutionEval exact match | 10,26% | 17,95% | — | McNemar p = 0,00012 |
| Respuestas hedged (tareas frescas) | 9,57% | 2,39% | — | −7,18 pts |

Notas: UPass es la fracción de muestras cuyo código pasa los tests ocultos bajo la librería actualizada y falla bajo la antigua. La comparación con rc-next mostró diferencias no significativas: −0,57 pts en tareas frescas (IC 95% −2,73 a +1,48; p = 0,64) y +1,8 en DEV (−0,1 a +3,7; p = 0,066). Dos reglas pre-registradas fallaron: límite de sobre-rechazo del 35% y media fresca de dos semillas ≥ 61,2. El benchmark LibEvolutionEval se ejecutó como "second look" tras la decisión de envío, solo con fines de reporte.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el adaptador pesa 0,2 GB y se carga sobre el modelo base de 8B. En BF16 el modelo base requiere aproximadamente 16 GB de VRAM para pesos, más overhead de contexto y KV cache.
- GPU recomendadas: el adaptador se evaluó en NVIDIA H100 80GB y H200; también es viable en A100 40/80GB y en GPUs consumer de gama alta (RTX 4090 24GB) con el modelo base en BF16 o cuantizado.
- Cabe en consumer GPU: sí, en RTX 4090 (24GB) y potencialmente en RTX 3090 (24GB) con el base en BF16; con cuantización 4-bit el base baja a ~5-6 GB, aunque no se documentan cuantizaciones específicas del adaptador.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), vLLM y TGI soportan adaptadores LoRA; llama.cpp y Ollama no aplican directamente porque el adaptador está en safetensors PEFT, no en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Las evaluaciones se ejecutaron en H100 80GB y H200 con base y adaptador en la misma cola de trabajos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Docs over Priors rc-next2 (este) | LoRA sobre 8B | No disponible | Actualización de API guiada por documentación | Apache-2.0 | Hugging Face (60 descargas) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | No disponible | Modelo instructivo general | Apache-2.0 | Hugging Face (Mistral AI) |
| Docs over Priors rc-next (versión previa) | LoRA sobre 8B | No disponible | Misma tarea, con 210 filas de replay general | Apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de otros adaptadores LoRA comparables en la información proporcionada. La comparativa principal es frente al modelo base: el adaptador mejora CodeUpdateArena TEST en +13,6 puntos y las tareas frescas en +12,76 puntos, manteniendo nivel de capacidad frente a rc-next (diferencias no significativas).

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- El adaptador está especializado en una tarea estrecha (seguir cambios documentados en APIs de Python); su rendimiento en otras tareas de código o generación general no está evaluado y podría degradarse respecto al base.
- La evaluación LibEvolutionEval se ejecutó como "second look" tras la decisión de envío y no se usó para selección; el ES mide similitud de cadenas, no ejecución de código.
- El benchmark CodeUpdateArena TEST no se usó para selección, pero las 51 APIs de TEST también aparecen en la mitad DEV que sí se usó, lo que puede inflar ligeramente los resultados.
- El adaptador incluye datos de red-teaming (1.031 filas) en el entrenamiento; aunque están etiquetados, conviene revisar el dataset antes de reutilizarlo en producción.
- La selección de seed (42 frente a 43) no se pre-registró específicamente para rc-next2; se heredó por convención de rc-next.
- Dos reglas pre-registradas fallaron (límite de sobre-rechazo del 35% y media fresca de dos semillas ≥ 61,2), lo que sugiere posibles casos de sobre-rechazo no cuantificados en la información disponible.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el foco del entrenamiento es seguir la documentación del prompt, lo que puede aumentar la dependencia de la calidad de esa documentación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Ministral-3-8B-Instruct-2512-BF16 también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El adaptador se distribuye en safetensors PEFT; no hay GGUF ni cuantizaciones publicadas, lo que limita su despliegue en herramientas que requieren GGUF (llama.cpp, Ollama).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/emreocell/docs-over-priors-ministral3-8b-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/emreocell/docs-over-priors-sft-data
- Página del proyecto (español): https://emreocel.com/projeler/docs-over-priors/
- Página del proyecto (inglés): https://emreocel.com/en/projects/docs-over-priors/
- Código (Halo, rama work): https://github.com/emreocell/halo/tree/work
- Writeup: https://docs-over-priors.lovable.app
- Detalles: https://docs-over-priors.lovable.app/details
- Repositorio Halo: https://github.com/whitecircle/halo
