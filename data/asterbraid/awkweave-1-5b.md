# asterbraid/awkweave-1.5b

## Resumen

Awkweave 1.5B es un modelo de generación de código especializado en traducir peticiones en inglés de procesamiento de texto, junto con una muestra representativa de entrada, a un programa `awk` ejecutable. Lo desarrolla el usuario independiente asterbraid y consiste en un fine-tune con LoRA sobre Qwen2.5-Coder-1.5B-Instruct, con los pesos LoRA fusionados en pesos estándar de Transformers para permitir inferencia local y sin conexión. Su relevancia radica en que ataca una tarea muy concreta con un contrato de salida estricto: un único programa `awk` sin ejecutable, nombre de fichero, Markdown ni explicación.

El modelo tiene 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) y una ventana de contexto heredada de la familia Qwen2.5, aunque la model card no la explicita. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y builds GGUF (Q4_K_M y Q8_0) para llama.cpp y Ollama. La model card reporta una tasa de validez del 100 % en el conjunto de test de 3000 filas y una corrección exacta del 100 % en ese mismo conjunto, si bien se trata de datos generados por gramática y, por tanto, en distribución.

La propuesta del autor es deliberadamente acotada: no compite como modelo generalista, sino como componente determinista para pipelines de transformación de texto donde se prefiere generar un programa `awk` verificable antes que invocar un LLM genérico que devuelva Markdown o comandos de shell. Existe además una versión de 7B del mismo autor, presentada como de mayor precisión, mientras que esta de 1.5B se posiciona como la opción de menor consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado sobre Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 incluidas; safetensors en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar; el autor no introduce cambios estructurales, sino que aplica un fine-tune con LoRA y fusiona los adaptadores en los pesos base para obtener un checkpoint convencional de Transformers. El modelo se entrena para una única tarea: dado un mensaje de sistema y de usuario que combina una petición en inglés y una muestra de entrada, emitir exclusivamente un programa `awk` desnudo, sin bloque de código ni texto explicativo.

Los datos de entrenamiento provienen de dos conjuntos publicados por el mismo autor: `asterbraid/awkweave-data` y su expansión `asterbraid/awkweave-realistic-data`. La model card describe el conjunto de test como 3000 filas generadas por gramática a partir de 39 familias originales, con textos de entrada disjuntos pero posibles repeticiones de pares petición/programa. No se especifican el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; la información disponible solo indica verificación por ejecución como criterio de calidad.

La innovación técnica destacable no está en la arquitectura sino en el contrato de salida y en el post-procesado: la API `generate_program`, la CLI y la demo aplican `awkweave.delimiters.repair_missing_fs`, que antepende `BEGIN{FS=...}` cuando la petición identifica entrada delimitada por pipe, CSV, dos puntos o tabuladores y la predicción omite `FS`/`OFS`. La CLI incorpora además un guardián de seguridad que permite solo procesamiento por stdin/stdout y rechaza operaciones de fichero, entorno, subproceso, pipe y redirección.

## Capacidades

- Generación de programas `awk` a partir de una petición en inglés y una muestra de entrada representativa, con contrato de salida de programa único y desnudo.
- Procesamiento de texto por columnas: sumas acumuladas, selección de campos, agregaciones y formateo, tal como muestra el ejemplo verificado de la model card.
- Generación verificable por ejecución: el modelo está entrenado para producir programas que `awk` ejecuta directamente sobre la entrada primaria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado para una única generación greedy.
- Capacidades multilingües: limitadas al inglés, según el campo `language: en` de la model card.
- Capacidad especial: contrato de salida estricto sin Markdown ni explicaciones, y post-procesado de delimitadores en la API y la CLI.

## Casos de uso

- Transformación de logs en pipelines de datos: el modelo recibe una petición como "imprime la suma acumulada de la columna 2" junto con una muestra del log y devuelve un programa `awk` que se ejecuta sobre el fichero completo, evitando enviar los datos a un servicio externo.
- Preprocesado en scripts de shell: integrado mediante la CLI `awkweave`, permite generar el programa a partir de una descripción y ejecutarlo con `--run` bajo el guardián de seguridad, lo que encaja en tareas de limpieza y formateo dentro de scripts existentes.
- Extracción de campos en ficheros tabulares y CSV: gracias al post-procesado `repair_missing_fs`, el modelo puede emitir programas con `BEGIN{FS=...}` correcto cuando la petición especifica el delimitador, útil para ficheros separados por comas, tabuladores o pipes.
- Procesamiento de flujos de red, inventario y syslog: la model card incluye tareas congeladas de estos dominios, lo que sugiere su uso para agregaciones y filtrados sobre registros de red, inventario y logs de sistema.
- Formateo y reordenación de columnas en informes: tareas de formato sobre sensores y grupos aparecen en el conjunto congelado, lo que respalda su empleo para generar informes tabulares a partir de datos crudos.
- Inferencia local y sin conexión en entornos restringidos: al distribuirse en GGUF Q4_K_M y Q8_0, puede ejecutarse con llama.cpp u Ollama en máquinas sin GPU dedicada, manteniendo los datos dentro del perímetro.
- Docencia y prototipado de `awk`: la demo interactiva y la CLI permiten a desarrolladores noveles obtener programas `awk` funcionales a partir de descripciones en lenguaje natural y comparar la salida ejecutada.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de validez y corrección por ejecución, no benchmarks académicos estándar. La evaluación es greedy, una generación por fila; "válido" significa que `awk` ejecuta la predicción sobre la entrada primaria y "correcto" exige igualdad exacta de salida en la entrada primaria y en una segunda entrada.

| Modelo | Test valido | Test correcto | Dev valido | Dev correcto | Frozen valido | Frozen correcto |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder base | 0,0 % (0/3000) | 0,0 % (0/3000) | 0,0 % (0/33) | 0,0 % (0/33) | 0,0 % (0/37) | 0,0 % (0/37) |
| Awkweave stage 1 | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 78,8 % (26/33) | 15,2 % (5/33) | 83,8 % (31/37) | 18,9 % (7/37) |
| Awkweave final | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 97,0 % (32/33) | 78,8 % (26/33) | 94,6 % (35/37) | 29,7 % (11/37) |

El autor advierte que el test contiene 3000 filas generadas por gramática de las 39 familias originales y mide solo comportamiento en distribución; el conjunto dev son 33 tareas escritas por el autor y usadas para guiar la expansión realista, por lo que no es un test intacto; el conjunto frozen son 37 tareas de red, inventario, syslog, grupos, sensores y formato, excluidas de todo entrenamiento y ajuste.

Resultados con post-procesado de delimitadores:

| Evaluación | Valido bruto | Correcto bruto | Valido reparado | Correcto reparado | Regresiones de correccion |
|---|---:|---:|---:|---:|---:|
| Development, exploratorio | 32/33 | 26/33 | 32/33 | 26/33 | 0 |
| Frozen, exploratorio | 35/37 | 11/37 | 35/37 | 15/37 | 0 |
| Tareas de confirmacion fijas | 15/20 | 4/20 | 15/20 | 7/20 | 0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors: alrededor de 3-3,5 GB en fp16 para 1,54 mil millones de parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en GGUF: aproximadamente 1,1-1,3 GB para Q4_K_M y 1,8-2,0 GB para Q8_0, según el tamaño típico de estas cuantizaciones para 1,5B.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para fp16, como RTX 3050, RTX 3060, RTX 4060 o superiores; en cuantización Q4_K_M cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: sí, en todas las RTX y en muchas iGPU con Q4_K_M.
- Opciones de despliegue: Transformers (con el paquete `awkweave`), llama.cpp mediante `llama-server` con los GGUF, Ollama mediante `Modelfile`, y text-generation-inference según los tags del repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modelo usa `max_new_tokens=192` en el ejemplo de la model card, lo que sugiere generaciones cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Awkweave 1.5B | 1,54 B | no disponible | Generacion de `awk` verificada por ejecucion | Apache 2.0 | Hugging Face, GGUF, demo |
| Awkweave 7B | no disponible | no disponible | Misma tarea, mayor precision segun el autor | no disponible | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | no disponible | Generacion de codigo generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder base (referencia en la model card) | 1,54 B | no disponible | Generacion de codigo generalista | Apache 2.0 | Hugging Face |

La comparativa relevante es frente al modelo base: este produce predicciones envueltas en Markdown y habitualmente comandos de shell, lo que resulta inválido bajo el contrato de programa desnudo (0 % de validez en los tres conjuntos). Awkweave 1.5B corrige ese comportamiento a costa de especializarse exclusivamente en `awk`. Frente a Awkweave 7B, la model card indica que la versión de 7B es más precisa y que la de 1.5B se mantiene como opción de menor memoria.

## Limitaciones y advertencias

- Especialización extrema: solo genera `awk`; no es un modelo generalista de código ni de conversación, y el contrato de salida desnuda rompe cualquier uso fuera de esa tarea.
- Sesgo de evaluación: el 100 % de corrección en test corresponde a datos generados por gramática de 39 familias, por lo que mide comportamiento en distribución y no generalización real; en el conjunto frozen la corrección cae al 29,7 % (11/37) sin post-procesado y al 40,5 % (15/37) con reparación.
- Conjunto dev contaminado: las 33 tareas de desarrollo se usaron para guiar la expansión realista y no constituyen un test intacto.
- Riesgo de alucinación: el modelo puede emitir programas sintácticamente válidos pero semánticamente incorrectos; la verificación por ejecución sobre una segunda entrada es el mecanismo previsto para detectarlo.
- Limitación de idioma: solo inglés según la model card, lo que excluye peticiones en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el guardián de seguridad de la CLI solo cubre stdin/stdout y no debe asumirse que el modelo genera programas seguros en todos los casos; el propio autor limita las operaciones permitidas.
- Dependencia de post-procesado: la reparación de delimitadores solo se aplica en la API `generate_program`, la CLI y la demo; la inferencia directa con GGUF o con Transformers de bajo nivel no la aplica, lo que puede degradar la corrección en entradas CSV o delimitadas.
- Fecha de creación inusual (2026-11-28) en los metadatos del repo, que conviene verificar antes de citar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/awkweave-1.5b
- Dataset principal: https://huggingface.co/datasets/asterbraid/awkweave-data
- Dataset de expansión realista: https://huggingface.co/datasets/asterbraid/awkweave-realistic-data
- Versión 7B: https://huggingface.co/asterbraid/awkweave-7b
- Demo interactiva: https://huggingface.co/spaces/asterbraid/awkweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
