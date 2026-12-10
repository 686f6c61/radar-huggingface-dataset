# Majipa/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo Nanbeige4.3-3B, publicado por el usuario Majipa. El modelo base lo desarrolla Nanbeige, y este repositorio ofrece los pesos convertidos a 31 variantes de cuantizacion (desde 1 bit hasta 8 bits) para su ejecucion local con llama.cpp. Su relevancia radica en que permite desplegar un modelo de aproximadamente 4.170 millones de parametros en hardware de consumo, incluida una GPU GTX 1650 con 4 GiB de VRAM mediante offload parcial a CPU.

El repositorio incluye una bateria de benchmarks propia medida sobre un equipo modesto (Intel i5-9300H, 7,6 GiB de RAM, GTX 1650), lo que aporta datos concretos de latencia y throughput para cada cuantizacion. La cuantizacion recomendada para empezar es Q4_K_M, con un peso en disco de 2,40 GiB. Las cuantizaciones de baja precision emplean matrices de importancia (imatrix) derivadas de WikiText-2, mientras que las variantes K-quant y Q se generan de forma plana.

El modelo base esta orientado a generacion de texto conversacional, con capacidades declaradas de codigo, uso de herramientas y razonamiento. La licencia del repositorio y del modelo base es Apache 2.0, lo que facilita su uso comercial. No se dispone de informacion sobre la longitud de contexto nativa ni sobre los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la informacion) |
| Parametros totales | 4.169.800.704 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks usan 2048 tokens) |
| Tipos de cuantizacion | 31 variantes: IQ1_M, IQ1_S, Q1_0, TQ1_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, Q2_0, Q2_K, Q2_K_S, TQ2_0, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Nanbeige4.3-3B en los datos proporcionados. El repositorio es exclusivamente de cuantizacion: parte del GGUF oficial en BF16 (revision `fe50591c889c2beeb957f0bc39a9bec23783846f`) y genera las variantes con llama.cpp (commit `dee6fc6a418d9083927f0d525787213f535c8971`). Las cuantizaciones IQ de baja precision usan una importance matrix calculada sobre WikiText-2 train (20 fragmentos de 512 tokens, SHA-256 `6707892fa3788b5ab9ed78ab5ff37d9fe825f6011a2ad4fcd6a6d467f0e7da57`).

No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset) ni si el modelo base aplico RLHF, DPO u otras tecnicas de alineacion. Tampoco se confirman innovaciones como decodificacion especulativa o atencion lineal. La model card menciona que existen artefactos oficiales QAD/QAT de menor precision separados de estas cuantizaciones independientes.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Razonamiento: la model card del editor incluye una comparativa de benchmarks de razonamiento, aunque los valores no se transcriben en la informacion disponible.
- Generacion de codigo: se cita una comparativa del editor sobre coding.
- Uso de herramientas (tool use): la comparativa del editor incluye resultados de tool use.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia estandar.
- Ejecucion local en CPU y GPU via llama.cpp, con offload automatico de capas a Vulkan.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos sin GPU dedicada: con la cuantizacion Q4_K_M (2,40 GiB) el modelo cabe en RAM de un portatil modesto y ofrece unas 24 tok/s de generacion en el hardware de referencia, suficiente para chat interactivo.
- Prototipado rapido en portatiles con GPU de gama baja: en una GTX 1650 de 4 GiB, llama.cpp reparte capas entre VRAM y CPU, permitiendo probar el modelo sin infraestructura cloud.
- Evaluacion de calidad frente a tamano: las 31 variantes permiten medir el degradado de calidad desde Q8_0 (4,13 GiB) hasta Q1_0 (0,87 GiB) para decidir el punto de equilibrio en un despliegue concreto.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, el modelo puede integrarse en flujos de autocompletado o revision de codigo sin enviar datos a terceros.
- Tareas de razonamiento y uso de herramientas en agentes ligeros: el modelo base declara capacidades de tool use, y la cuantizacion Q4_K_M ofrece latencia de decodificacion adecuada para bucles de agente con contexto moderado (2048 tokens en los benchmarks).
- Despliegue en entornos embebidos o contenedores con poca memoria: las variantes IQ2 e IQ3 (1,3-2,0 GiB) permiten ejecutar el modelo en espacios de memoria reducidos, a costa de mayor perdida de calidad.
- Pruebas de regresion en CI para pipelines de IA: la disponibilidad de checksums (SHA256SUMS) y de un CSV de benchmarks permite reproducir mediciones de rendimiento de forma automatizada.

## Benchmarks y rendimiento

Benchmarks de cuantizacion medidos por el autor del repositorio (Intel i5-9300H, 4 hilos de CPU, GTX 1650 4 GiB, contexto 2048, 32 tokens de prompt y 16 generados):

| Formato | Tamano (GiB) | Prompt (tok/s) | Generacion (tok/s) | Generacion vs Q8_0 |
|---|---:|---:|---:|---:|
| Q1_0 | 0,87 | 182,11 | 34,27 | 9,81x |
| IQ1_S | 1,13 | 155,51 | 35,26 | 10,09x |
| IQ1_M | 1,18 | 138,56 | 28,83 | 8,25x |
| Q2_0 | 1,49 | 160,99 | 43,39 | 12,41x |
| Q2_K_S | 1,56 | 144,49 | 35,10 | 10,04x |
| Q2_K | 1,64 | 135,86 | 26,24 | 7,51x |
| IQ3_M | 1,94 | 104,62 | 17,60 | 5,03x |
| Q3_K_M | 2,02 | 120,59 | 19,72 | 5,64x |
| Q4_K_M | 2,40 | 126,74 | 24,33 | 6,96x |
| Q4_K_S | 2,33 | 134,05 | 24,89 | 7,12x |
| Q5_K_M | 2,78 | 100,02 | 20,98 | 6,00x |
| Q6_K | 3,19 | 75,54 | 15,43 | 4,42x |
| Q8_0 (referencia) | 4,13 | 32,43 | 3,50 | 1,00x |

El editor del modelo base (Nanbeige) publica una comparativa de benchmarks de coding, tool use y razonamiento, pero los valores numericos no estan disponibles en la informacion proporcionada. Esos resultados corresponden al modelo original, no a estas cuantizaciones.

## Requisitos de hardware

- VRAM/RAM: desde 0,87 GiB (Q1_0) hasta 4,13 GiB (Q8_0) para los pesos; hay que sumar el espacio del contexto KV. Con 2048 tokens de contexto y 512 MiB de margen de GPU, el autor ejecuta todas las variantes en una GTX 1650 de 4 GiB con offload parcial a CPU.
- GPU recomendadas: cualquier GPU con Vulkan o CUDA. Para Q8_0 conviene al menos 6-8 GiB de VRAM; para Q4_K_M basta con 4 GiB. En A100 o H100 el modelo es sobredimensionado para su tamano y quedaria limitado por CPU/memoria, no por computo.
- GPU de consumo: si, cabe en GTX 1650 (4 GiB), RTX 3060, RTX 4060 y superiores. En GPU integrada o solo CPU es viable con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo OpenAI API.
- Latencia y throughput: en el hardware de referencia, Q4_K_M alcanza 126,74 tok/s de prompt y 24,33 tok/s de generacion; Q8_0 cae a 32,43 tok/s de prompt y 3,50 tok/s de generacion. Las variantes Q2_0 y IQ1_S son las mas rapidas en generacion (43,39 y 35,26 tok/s respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (este, cuantizado) | 4,17 B | no disponible | Apache 2.0 | GGUF (31 variantes) | Repositorio de cuantizacion con benchmarks propios |
| Modelos comparables de ~3-4 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de la misma categoria en los datos proporcionados, por lo que no es posible establecer una comparativa rigurosa con parametros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (Q1_0, IQ1_S, IQ1_M, IQ2_XXS, etc.) degradan la calidad de forma significativa; el autor recomienda empezar por Q4_K_M.
- Los benchmarks de rendimiento corresponden a un unico equipo (i5-9300H + GTX 1650) y no son extrapolables a otro hardware.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Se desconoce la longitud de contexto nativa; los benchmarks usan 2048 tokens, y contextos mayores pueden aumentar el uso de memoria sin garantia de calidad.
- No se confirman los idiomas soportados; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los artefactos QAD/QAT oficiales, que son distintos de estas cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre la fidelidad de las cuantizaciones.
- Los archivos han sido modificados por cuantizacion; conviene verificar los checksums en SHA256SUMS antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Majipa/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Seccion de rendimiento del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B#Model-Performance
- CSV de benchmarks del repositorio: https://huggingface.co/Majipa/Nanbeige4.3-3B-GGUF/blob/main/benchmarks.csv
- Checksums: https://huggingface.co/Majipa/Nanbeige4.3-3B-GGUF/blob/main/SHA256SUMS
