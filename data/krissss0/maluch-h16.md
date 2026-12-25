# krissss0/Maluch-H16

## Resumen

Maluch H16 es un checkpoint experimental de investigación publicado por krissss0 bajo el identificador `krissss0/Maluch-H16`. Se trata de un modelo de lenguaje de pesos ternarios de 75,35 MiB, derivado del modelo base Qwen/Qwen3-0.6B-Base, que explora la viabilidad de ejecutar un modelo de lenguaje en hardware restringido (un Jetson de 8 GB) mediante una factorización estructurada propia de 16 × 16 y dos motores de inferencia nativos en CPU y NVIDIA CUDA. El proyecto incluye también un núcleo Lean 4 y un intérprete de CPython 3.12.3 embebidos como secciones adicionales dentro del archivo de pesos.

El modelo no está pensado para uso en producción: el propio autor lo describe como un checkpoint de investigación sin terminar, útil para estudiar compresión, proyecciones estructuradas y crecimiento selectivo de capacidad. Su relevancia actual es doble: por un lado, demuestra que es posible comprimir un modelo de Lenguaje a 75 MiB con pesos ternarios; por otro, introduce un mecanismo de "thinking" en el que el modelo escribe líneas de Lean o bloques de Python que se verifican o ejecutan de forma exacta, lo que mejora sustancialmente la tasa de respuestas correctas en tareas de cálculo y lógica a costa de retener respuestas cuando la comprobación falla. El repositorio de 0,4 GB incluye el checkpoint, el tokenizador, el código de entrenamiento y las 470 respuestas de la evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-0.6B-Base con proyecciones estructuradas H16 (factorización 16 × 16) y pesos ternarios |
| Parametros totales | no disponible en la informacion proporcionada (el checkpoint pesa 75,35 MiB; el modelo base es Qwen3-0.6B) |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos ternarios nativos (no requiere cuantizacion adicional) |
| Idiomas soportados | polaco (pl) e ingles (en) |
| Licencia | mitnc-1.0 (licencia "other" definida por el autor) |
| Formato de pesos | archivo de pesos propio `myslacy.h16w` con secciones adicionales embebidas (nucleo Lean 4 y CPython 3.12.3 wasm64) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen3-0.6B-Base y sustituye sus proyecciones por una factorizacion estructurada denominada H16, en la que las operaciones se realizan como matrices binarias de 16 × 16 aplicadas sobre vectores one-hot. El autor menciona 196 proyecciones en el modelo. Los pesos son ternarios y el checkpoint ocupa 75,35 MiB. El motor de inferencia solo mantiene el contador de programa y mueve datos; la aritmetica sobre los datos del programa se ejecuta con esas matrices 16 × 16. El proyecto incluye dos motores nativos, uno para CPU (extraible con `make`) y otro para NVIDIA CUDA (`make cuda`).

El entrenamiento de la parte de lenguaje original se realizo sobre 100.999.168 tokens segun el autor. Las capas de "thinking" se entrenaron a continuacion sobre 159.924.224 tokens adicionales. En la version v0.2.0 se anadieron dos cabezas de lectura entrenadas que reutilizan los embeddings y el primer bloque del modelo congelado para seleccionar una operacion o una secuencia de instrucciones; estas cabezas aportan 82.944 coeficientes aprendidos y se apoyan en seis circuitos empaquetados que cubren aritmetica, transferencias, relaciones transitivas y una memoria de trabajo de 16 filas. El mecanismo de pensamiento con verificacion combina la generacion del modelo con un kernel Lean 4 (nanoda) y un interprete CPython 3.12.3 compilado a wasm64 con biblioteca estandar, sqlite3 y zonas horarias; ambos se cargan como secciones extra del archivo de pesos. El kernel comprueba las lineas Lean y el interprete ejecuta los bloques Python; la respuesta final solo se emite si coincide con el resultado verificado.

## Capacidades

- Generacion de texto en polaco e ingles.
- Razonamiento con "thinking" escrito en Lean 4 o en Python, verificado de forma exacta por el kernel o el interprete embebidos.
- Ejecucion de circuitos empaquetados para aritmetica, transferencias de valores y relaciones transitivas, seleccionados por dos cabezas de lectura entrenadas.
- Memoria de trabajo de 16 filas con pesos y controles separados de la memoria activa durante la pregunta.
- Comprobacion de certificados Lean 4 cuando este instalado (`--lean`).
- Uso de herramientas (tool use) mediante la integracion del kernel Lean y del interprete de Python.
- Modos de ejecucion: `--auto` (solo las cabezas de lectura y los circuitos), `--lm-only`, `--raw` y `--cuda`.
- Inferencia nativa en CPU (Linux little-endian de 64 bits, Bash, Make, GCC) y en NVIDIA CUDA.
- Capacidad de "crecimiento selectivo" (selective growth) como linea de investigacion: el modelo base se mantiene congelado y se anaden cabezas de lectura cuando se necesita mas capacidad.
- No incluye vision, audio ni capacidades multimodales.

## Casos de uso

- Estudio de compresion de modelos: el checkpoint de 75,35 MiB permite analizar el impacto de pesos ternarios y proyecciones H16 sobre la calidad, comparando contra el modelo base Qwen3-0.6B-Base en las 470 respuestas de la evaluacion publicada.
- Investigacion de aritmetica verificada: el pipeline con Lean y CPython embebidos convierte el modelo en un banco de pruebas para medir cuanto mejora la generacion cuando la respuesta se somete a comprobacion formal y se retiene si no coincide.
- Prototipado en hardware de borde: el autor apunta a un Jetson de 8 GB, donde un modelo de 75 MiB deja margen para el sistema operativo, el interprete y otros procesos, lo que permite experimentar con inferencia local en dispositivos con ARM NEON.
- Ensenanza de verificacion formal: los ejemplos `A < B. B > C. Czy A < C?` con `--auto --lean` muestran como un modelo puede emitir una conjetura y delegar su certificacion en un comprobador externo, util en talleres sobre Lean 4.
- Evaluacion de gestion de memoria de trabajo: los circuitos con 16 registros permiten medir como se asignan saldos y se actualizan transferencias paso a paso en problemas de conteo, como el ejemplo de las monedas de Ola y Jan.
- Comparacion de motores de inferencia: el repositorio permite ejecutar el mismo checkpoint en el motor CPU y en el motor CUDA y comparar tiempos con `tools/measure.py`.
- Pruebas de degradacion y robustez: dado que el autor advierte de invenciones de hechos y repeticiones, el modelo es adecuado como caso negativo para desarrollar guardas en pipelines de generacion.

## Benchmarks y rendimiento

El autor publica resultados sobre 600 preguntas de prueba held-out, comparando tres modos: generacion plana, pensamiento sin verificacion y pensamiento con kernel Lean e interprete.

| Prueba held-out | Generacion plana | Pensamiento sin verificacion | Pensamiento con kernel e interprete |
|---|---:|---:|---:|
| 300 preguntas computacionales | 34 correctas, 266 incorrectas | 53 correctas, 247 incorrectas | 214 correctas, 63 incorrectas, 23 retenidas |
| 300 preguntas de logica e historias | 90 correctas, 210 incorrectas | 76 correctas, 224 incorrectas | 99 correctas, 88 incorrectas, 113 retenidas |

El autor indica que el interprete de Python coincide con CPython en el Jetson en 110 programas y 29.000 expresiones aleatorias, y que es unas 100 veces mas lento que la ejecucion nativa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 75,35 MiB y el repositorio completo 0,4 GB; el espacio de trabajo adicional del kernel y del interprete no se detalla en la informacion disponible.
- GPU recomendadas: el autor proporciona un motor CUDA nativo, pero no enumera GPU concretas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Encaje en hardware de consumo: el autor cita como objetivo un Jetson de 8 GB con ARM NEON; no confirma el encaje en otras GPU de consumo en la informacion proporcionada.
- Opciones de despliegue: motores nativos del proyecto (CPU y CUDA) mediante `make` y `make cuda`; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque el formato de pesos es propio (`myslacy.h16w`).
- Requisitos de entorno: Linux little-endian de 64 bits con Bash, Make y GCC; verificacion con Python 3.10 o superior; el lanzador CPU con Python 3.9 o superior prueba primero las dos cabezas de lectura.
- Latencia y throughput: no se publican datos de latencia ni de throughput del modelo de lenguaje; solo se indica que el interprete de Python embebido es unas 100 veces mas lento que la ejecucion nativa en el Jetson.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maluch H16 | no disponible (checkpoint de 75,35 MiB) | no disponible | 214/300 en preguntas computacionales con kernel e interprete (held-out propio) | mitnc-1.0 | Hugging Face y GitHub del autor |
| Qwen/Qwen3-0.6B-Base | 0,6 B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria (pesos ternarios de borde) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa comparable identificable en la informacion es el propio modelo base Qwen/Qwen3-0.6B-Base, del que deriva Maluch H16; no se proporcionan datos de otros modelos ternarios de borde ni sus resultados de evaluacion, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El autor describe explicitamente el modelo como un "checkpoint de investigacion sin terminar".
- Riesgo alto de invencion de hechos, repeticiones de texto y respuestas inconsistentes; el autor lo considera inadecuado para consejos fiables, decisiones de alto impacto o despliegue sin supervisión.
- Las comprobaciones Lean y Python son exactas, pero el modelo no: las respuestas incorrectas son calculos exactos del teorema o del programa equivocado. El kernel prueba el teorema escrito, no que corresponda a la pregunta.
- Algunas respuestas correctas provienen de teoremas mal formalizados.
- La retencion de respuestas cuando falla la verificacion provoca que 23 de 300 preguntas computacionales y 113 de 300 preguntas de logica e historia queden sin respuesta.
- La comprension del significado pretendido por el usuario puede fallar, segun los propios ejemplos del autor.
- La licencia es mitnc-1.0, una licencia "other" definida por el autor; no se detallan en la informacion disponible las restricciones de uso comercial, por lo que hay que revisar el archivo LICENSE antes de reutilizar el modelo.
- El soporte se limita a polaco e ingles; no hay datos sobre otros idiomas.
- El formato de pesos es propio (`myslacy.h16w`), incompatible con los runners habituales (vLLM, llama.cpp, Ollama), por lo que la inferencia exige compilar los motores del repositorio.
- El proyecto está orientado a Linux little-endian de 64 bits con Bash, Make y GCC; no se menciona soporte para Windows.
- Los resultados publicados provienen de evaluaciones held-out propias del autor (600 preguntas), no de benchmarks estandar.
- El interprete de Python embebido es aproximadamente 100 veces mas lento que la ejecucion nativa en el Jetson.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krissss0/Maluch-H16
- Repositorio GitHub: https://github.com/krisss0mecom/Maluch-H16
- Binarios para Jetson (v0.2.0): https://github.com/krisss0mecom/Maluch-H16/releases/tag/v0.2.0
- Arquitectura: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/architecture.md
- Evaluacion: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/evaluation.md
- Entrenamiento: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/training.md
- Modo de pensamiento: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/thinking.md
- Construccion de CPython en los pesos: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/python-in-weights.md
- Selector: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/selector.md
- Pesos y controles: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/programs.md
- Memoria de trabajo y retroalimentacion verificada: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/working-memory.md
- Licencia: https://huggingface.co/krissss0/Maluch-H16/blob/main/LICENSE
- Biblioteca nanoda de Lean 4: https://github.com/ammkrn/nanoda_lib
