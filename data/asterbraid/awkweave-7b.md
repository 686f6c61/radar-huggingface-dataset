# asterbraid/awkweave-7b

## Resumen

Awkweave 7B es un modelo de generación de código especializado en traducir peticiones de procesamiento de texto en inglés, junto con una muestra representativa de entrada, a un programa `awk` ejecutable. Lo desarrolla el usuario asterbraid como un fine-tune LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, fusionado en pesos estándar de Transformers para inferencia local y sin conexión. Su relevancia radica en que resuelve una tarea muy concreta con una tasa de acierto muy alta: el modelo base original rara vez produce programas `awk` válidos bajo un contrato estricto, mientras que Awkweave alcanza el 100 % de validez en el conjunto de test.

El modelo tiene 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y cuantizaciones GGUF (Q4_K_M y Q8_0) para llama.cpp. Está pensado para uso local y offline, sin necesidad de clave de API, y su contrato de salida es estricto: un único programa `awk`, sin el ejecutable `awk`, sin nombre de fichero, sin Markdown y sin explicación.

La especialización es deliberadamente estrecha: solo inglés como idioma de entrada y solo la tarea de generación de programas `awk` a partir de una descripción y una muestra de datos. No es un modelo generalista de código ni un asistente conversacional, sino una herramienta de traducción texto-a-`awk` con verificación de ejecución en su pipeline de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado sobre Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-Coder-7B-Instruct; la model card no la declara) |
| Tipos de cuantizacion | safetensors (pesos completos), GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Tamano del repo | 28,0 GB |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Awkweave 7B es un fine-tune LoRA de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2. El adaptador LoRA se ha fusionado en los pesos ordinarios de Transformers, de modo que el resultado es un modelo estándar cargable con `AutoModelForCausalLM` sin necesidad de cargar adaptadores por separado. No se documenta en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; lo que sí se indica es el uso de dos datasets compañeros: `asterbraid/awkweave-data` (datos generados por gramática, 39 familias) y `asterbraid/awkweave-realistic-data` (expansión realista con tareas autorales).

La innovación técnica destacable no está en la arquitectura sino en el pipeline de datos y evaluación: el modelo se entrena y evalúa con verificación de ejecución. La métrica "valid" exige que `awk` ejecute la predicción sobre la entrada primaria, y "correct" exige igualdad exacta de salida tanto en la entrada primaria como en una segunda entrada. El test contiene 3000 filas generadas por gramática de las 39 familias originales (in-distribution), el dev contiene 33 tareas autorales usadas para guiar la expansión realista, y el conjunto frozen contiene 37 tareas autorales independientes (flujos de red, inventario, syslog, grupos, sensores y formateo) excluidas de todo entrenamiento y ajuste. Además, el modelo incorpora un post-procesado de delimitadores (`repair_missing_fs`) que, cuando la petición identifica explícitamente entrada delimitada por pipe, CSV, coma, dos puntos o tabulador y la predicción omite `FS`/`OFS`, antepone la declaración `BEGIN{FS=...}` correspondiente; no modifica el resto de predicciones.

## Capacidades

- Generación de programas `awk` a partir de una descripción en inglés y una muestra representativa de la entrada.
- Cumplimiento estricto del contrato de salida: un único programa `awk` sin ejecutable, sin nombre de fichero, sin Markdown y sin explicación.
- Procesamiento de texto por líneas y campos: sumas acumuladas, selección de columnas, filtrado, formateo y transformaciones típicas de `awk`.
- Manejo de delimitadores de entrada (pipe, CSV/coma, dos puntos, tabulador) mediante post-procesado de `FS`/`OFS`.
- Ejecución opcional con guarda de seguridad en la CLI: solo permite procesamiento por stdin/stdout y rechaza operaciones de fichero, entorno, subproceso, pipe y redirección.
- Inferencia local y offline sin clave de API.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Extracción de campos en pipelines de logs: dado un syslog o un log de aplicación y una petición como "imprime el campo 3 y el total acumulado del campo 5", el modelo genera el programa `awk` que se ejecuta sobre el flujo de entrada; encaja porque su conjunto frozen incluye precisamente tareas de syslog y flujos de red.
- Transformación de inventarios y ficheros tabulares: para ficheros con columnas separadas por tabulador o coma, el modelo produce el `awk` adecuado y el post-procesado añade `BEGIN{FS=...}` cuando la petición identifica el delimitador; útil en scripts de ETL ligeros sin dependencias externas.
- Automatización de tareas de administración de sistemas: generar programas `awk` para resumir grupos de usuarios, sensores o métricas de red a partir de una muestra de datos, reduciendo el tiempo de escritura manual de one-liners.
- Asistente integrado en CLI para operaciones de texto: la CLI `awkweave` permite pipear datos representativos y obtener el programa, con `--run` para ejecutarlo bajo la guarda de seguridad; adecuado para terminales y entornos sin acceso a API.
- Generación de código en documentación y tutoriales: producir ejemplos de `awk` verificables y ejecutables para manuales técnicos, con la ventaja de que el modelo ha sido evaluado con verificación de ejecución.
- Despliegue en local con llama.cpp: los GGUF Q4_K_M y Q8_0 permiten servir el modelo con `llama-server` en máquinas sin GPU dedicada o con GPU de consumo, manteniendo la precisión del modelo completo según las métricas publicadas.
- Filtrado y formateo de datos en scripts de CI/CD: generar programas `awk` reproducibles para normalizar salidas de herramientas antes de compararlas o publicarlas, con la ventaja de que el contrato de salida evita Markdown y explicaciones que romperían el pipeline.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las puntuaciones son greedy, una generación por fila. "Valid" significa que `awk` ejecuta la predicción sobre la entrada primaria; "correct" exige igualdad exacta de salida en la entrada primaria y en una segunda entrada.

| Modelo | Test valid | Test correct | Dev valid | Dev correct | Frozen valid | Frozen correct |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder base | 2,6 % (77/3000) | 2,5 % (76/3000) | 9,1 % (3/33) | 3,0 % (1/33) | 13,5 % (5/37) | 8,1 % (3/37) |
| Awkweave stage 1 | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 90,9 % (30/33) | 30,3 % (10/33) | 94,6 % (35/37) | 32,4 % (12/37) |
| **Awkweave 7B** | **100,0 % (3000/3000)** | **100,0 % (3000/3000)** | **100,0 % (33/33)** | **97,0 % (32/33)** | **94,6 % (35/37)** | **37,8 % (14/37)** |

Precisión con cuantización (llama.cpp, decodificación determinista, caché de prompt desactivada):

| Formato | Dev valid | Dev correct | Frozen valid | Frozen correct |
|---|---:|---:|---:|---:|
| Transformers | 100,0 % (33/33) | 97,0 % (32/33) | 94,6 % (35/37) | 37,8 % (14/37) |
| Q8_0 GGUF | 100,0 % (33/33) | 90,9 % (30/33) | 91,9 % (34/37) | 37,8 % (14/37) |
| Q4_K_M GGUF | 100,0 % (33/33) | 97,0 % (32/33) | 97,3 % (36/37) | 43,2 % (16/37) |

El conjunto de test es in-distribution (3000 filas generadas por gramática de las 39 familias originales); el dev es dato de desarrollo, no un test intacto; el frozen es el conjunto independiente y más representativo del rendimiento fuera de distribución, donde la corrección exacta baja al 37,8 % en pesos completos y sube al 43,2 % con Q4_K_M. El modelo base falla sobre todo porque rodea cada predicción de Markdown y suele emitir un comando de shell, lo que lo invalida bajo el contrato de programa desnudo.

## Requisitos de hardware

- VRAM estimada para inferencia en pesos completos (safetensors, ~7,6 B parámetros): aproximadamente 15-16 GB en fp16; el repo completo ocupa 28,0 GB.
- GGUF Q8_0: en torno a 8-9 GB de VRAM/RAM; GGUF Q4_K_M: en torno a 4,5-5 GB.
- GPU recomendadas para pesos completos: A100 40 GB, H100, L40S o RTX 4090 (24 GB) con holgura; para cuantizaciones, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, tanto Q8_0 como Q4_K_M en GPUs de 8 GB o más; Q4_K_M es la opción por defecto recomendada por el autor para la demo.
- Opciones de despliegue: Transformers (API `generate_program` o API de bajo nivel), CLI incluida en el repo (requiere Python 3.10+ y un ejecutable `awk`), llama.cpp con `llama-server` y `llama-completion` para los GGUF, y text-generation-inference según los tags del repo.
- Latencia y throughput: no disponible en la información proporcionada; la model card solo indica que Q4_K_M pasó una comprobación real de generación en `llama-completion`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Awkweave 7B | 7,6 B | no disponible | texto a `awk` | Apache 2.0 | Hugging Face, GGUF, demo |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | no disponible en esta ficha | código general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct | 14 B | no disponible en esta ficha | código general | Apache 2.0 | Hugging Face |

La comparación relevante es con su propio modelo base: Qwen2.5-Coder-7B-Instruct obtiene un 2,5 % de corrección exacta en el test de `awk` frente al 100 % de Awkweave 7B, y un 8,1 % en el conjunto frozen frente al 37,8 %. No se dispone de datos de otros modelos especializados en generación de `awk` en la información proporcionada.

## Limitaciones y advertencias

- Especialización muy estrecha: solo genera programas `awk`; no es un modelo generalista de código ni un asistente conversacional.
- Solo inglés: las peticiones deben formularse en inglés; no se documenta soporte de otros idiomas.
- El rendimiento fuera de distribución es limitado: en el conjunto frozen independiente, la corrección exacta es del 37,8 % en pesos completos y del 43,2 % con Q4_K_M, aunque la validez de ejecución se mantiene alta (94,6 % y 97,3 % respectivamente).
- El conjunto de test es in-distribution, por lo que el 100 % no debe interpretarse como rendimiento general; el dev es dato de desarrollo y no un test intacto.
- Riesgo de alucinación en la semántica del programa: un programa puede ser válido sintácticamente y ejecutarse, pero producir una salida incorrecta; por eso la métrica "correct" exige igualdad exacta en dos entradas.
- La guarda de seguridad de la CLI solo permite stdin/stdout y rechaza operaciones de fichero, entorno, subproceso, pipe y redirección; la ejecución fuera de esa guarda queda bajo responsabilidad del usuario.
- El post-procesado de delimitadores solo actúa cuando la petición identifica explícitamente el delimitador y la predicción omite `FS`/`OFS`; no corrige otros errores.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base Qwen2.5-Coder-7B-Instruct.
- No se documentan sesgos conocidos, longitud de contexto exacta ni composición detallada del dataset de entrenamiento.
- El modelo tiene pocas descargas (3910) y un solo "like" en el momento de la consulta, lo que sugiere una adopción todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/awkweave-7b
- Dataset principal: https://huggingface.co/datasets/asterbraid/awkweave-data
- Dataset de expansión realista: https://huggingface.co/datasets/asterbraid/awkweave-realistic-data
- Demo interactiva: https://huggingface.co/spaces/asterbraid/awkweave-7b-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
