# jayyun98/Nemotron-Labs-Dory2.0-4B-SelfDraft

## Resumen

Nemotron-Labs-Dory2.0-4B-SelfDraft es un modelo borrador (*draft*) de decodificación especulativa publicado por el usuario jayyun98 sobre el modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF de NVIDIA. Su función no es generar respuestas finales, sino proponer bloques de tokens que el modelo original de 4.116.202.816 parámetros (en BF16, dos bucles recurrentes) verifica después. Se distribuye en formato GGUF cuantizado (Q4_0 de 2,43 GB y Q4_K_M de 2,69 GB) y está orientado a acelerar la inferencia del modelo original en llama.cpp, vLLM y SGLang.

La innovación central es la decodificación autoespeculativa con profundidad recurrente: el borrador ejecuta un solo bucle recurrentes con pesos cuantizados, precalcula 153 proyecciones en tiempo de carga y usa un clasificador entrenado de 45 parámetros (14 características derivadas de los 16 logits superiores) para estimar la probabilidad de que cada token propuesto coincida con el verificador. Si la estimación acumulada cae por debajo de 0,70, se detiene la propuesta y se lanza la verificación de dos bucles.

Es relevante ahora porque demuestra una mejora medible de rendimiento sobre un modelo híbrido recurrente sin cambiar los pesos del modelo verificado: 2,24× de throughput en decodificación agrupada (5 tareas, 5.120 tokens, M5 Pro con llama.cpp), con 5.120/5.120 identificadores de token coincidentes con la salida original en modo greedy y sin pensamiento. El modelo está marcado como experimental, se publicó el 28 de diciembre de 2026 y acumula 7.134 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (*recurrent-depth*): el borrador usa un solo bucle recurrente y el verificador original, dos bucles |
| Parametros totales | 4.116.202.816 (correspondientes al modelo base; el borrador GGUF cuantizado ocupa 2,43 GB en Q4_0 y 2,69 GB en Q4_K_M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q4_K_M (GGUF); el verificador se usa en BF16 |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (etiqueta Hub: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El sistema es una pareja borrador-verificador. El verificador es el modelo original NVIDIA Dory2.0 4B en BF16 con dos bucles de profundidad recurrente; el borrador es una versión de un solo bucle con pesos cuantizados que propone bloques de tokens. Como la configuración de bucle del borrador es constante, sus 153 proyecciones se precalculan en tiempo de carga, manteniendo la actualización del estado recurrente en cada paso. Un clasificador aprendido de 45 parámetros y 14 características tomadas de los 16 logits superiores estima la probabilidad de coincidencia de cada propuesta; el ejemplo de la model card muestra un umbral acumulado de 0,90 × 0,80 × 0,75 = 0,54, que cruza el umbral de parada de 0,70 del driver autónomo y dispara la verificación en dos bucles. Para generación directa de código, el borrador también se detiene antes de añadir un candidato con puntuación inferior a 0,50 una vez propuesto al menos un token.

El entrenamiento del calibrador y las condiciones exactas de entrenamiento no se detallan en la información disponible; la model card menciona una curva de entrenamiento (`results/training.json`) y el uso de los conjuntos openai/gsm8k, sahil2801/CodeAlpaca-20k y tatsu-lab/alpaca como datasets de referencia. No se indica el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Los adaptadores para vLLM y SGLang gestionan la especulación dentro del servidor.

## Capacidades

- Decodificación especulativa autoespeculativa: propone bloques de tokens y los somete a verificación del modelo original de dos bucles.
- Clasificador de aceptación aprendido (45 parámetros, 14 características de los 16 logits superiores) con umbral de parada configurable (0,70 por defecto en el driver autónomo, 0,50 para generación directa de código).
- Generación de código en modo directo, con parada anticipada de candidatos poco probables.
- Modo con pensamiento (*thinking*): compatible con la plantilla de chat por defecto; la model card reporta 2/2 salidas exactas con 2.048 tokens usando el borrador Q4_K_M.
- Soporte multilingüe: solo inglés (en).
- Integración con vLLM y SGLang en Linux/CUDA mediante adaptadores y con llama.cpp en macOS/Metal.
- No se documentan tool calling, function calling, razonamiento multi-paso, visión ni otras modalidades.

## Casos de uso

- Aceleración de inferencia de Dory2.0 4B en llama.cpp sobre Mac con Apple Silicon: sustituir el bucle de dos pasadas por el borrador Q4_0 más la verificación BF16 eleva el rendimiento de 11,55 a 25,90 tok/s en las cinco tareas medidas (2,24×), manteniendo la salida exacta en modo greedy. Es adecuado porque el borrador precalcula sus 153 proyecciones y no requiere cambios en los pesos del verificador.
- Serviços de generación de código en Linux con vLLM o SGLang: los adaptadores incluidos (`engines/serve.sh vllm` y `engines/serve.sh sglang`) gestionan la especulación dentro del servidor; los tres completados de 1.024 tokens por motor coincidieron con la salida original.
- Autocompletado interactivo de código en local: en el conjunto menos repetitivo (Python, JavaScript y C++) el throughput pasó de 13,65 a 27,76 tok/s (2,03×), con 4,77 tokens aceptados por ronda y 83,39 % de aceptación; útil para asistencia de bajo coste en equipos sin GPU dedicada.
- Generación con modo de pensamiento controlado: con la plantilla de chat por defecto y el borrador Q4_K_M se alcanzaron 2/2 salidas idénticas a las del original en 2.048 tokens; la ratio agrupada fue de 1,39× (10,43 → 14,47 tok/s), adecuada para tareas que incluyen planificación extensa.
- Evaluación y depuración de decodificación especulativa: el repositorio incluye los resultados JSON por tarea (`results/direct.json`, `additional.json`, `combined.json`), el método y límites (`METHOD.md`) y el driver autónomo, lo que permite reproducir el comportamiento del clasificador con distintos umbrales.
- Investigación sobre profundidad recurrente en modelos híbridos: el borrador de un solo bucle frente al verificador de dos bucles sirve para estudiar cómo se comporta la propuesta de tokens cuando se recorta la profundidad del modelo recurrente y se cuantiza el estado de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí proporciona medidas de throughput y aceptación del esquema de decodificación especulativa en llama.cpp sobre un M5 Pro, con decodificación greedy y pensamiento desactivadas:

| Prompt (modo sin pensamiento, Q4_0) | Original 2 bucles (tok/s) | SelfDraft (tok/s) | Ratio | Aceptados / ronda | Aceptación | 10-gramas distintos |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Parser en Python | 8,19 | 19,61 | 2,39× | 7,46 | 89,14 % | 85,7 % |
| Bus de eventos en Rust | 14,22 | 34,52 | 2,43× | 10,38 | 97,49 % | 9,7 % |
| Validación en TypeScript | 7,01 | 17,86 | 2,55× | 7,61 | 95,06 % | 26,0 % |
| Parser CSV en JavaScript | 20,26 | 36,90 | 1,82× | 4,12 | 83,15 % | 95,8 % |
| Buscador de c aminho en C++ | 20,65 | 33,37 | 1,62× | 3,85 | 78,02 % | 96,7 % |
| Agregado de las cinco | 11,55 | 25,90 | 2,24× | 5,91 | 88,36 % | — |
| Subconjunto menos repetitivo | 13,65 | 27,76 | 2,03× | 4,77 | 83,39 % | — |

En el conjunto de cinco tareas, el verificador aceptó 4.379 de 4.956 propuestas en 741 rondas, y los identificadores de token coincidieron 5.120/5.120 con la salida del original. Con pensamiento activado y el borrador Q4_K_M (2.048 tokens):

| Prompt (modo con pensamiento, Q4_K_M) | Original 2 bucles (tok/s) | SelfDraft (tok/s) | Ratio | Aceptados / ronda | Aceptación | Salidas exactas |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Python | 8,32 | 27,93 | 3,36× | 3,06 | 80,08 % | 1/1 |
| Rust | 13,97 | 9,76 | 0,70× | 2,74 | 80,91 % | 1/1 |
| Agregado | 10,43 | 14,47 | 1,39× | 2,89 | 80,49 % | 2/2 |

En este modo el verificador aceptó 1.522 de 1.891 propuestas en 526 rondas, y una decisión ajustada en Rust provocó una repetición de 398 tokens incluida en el tiempo. El propio autor advierte que el prompt de Rust se usó para diagnosticar un empate y que ninguno de los dos prompts estaba reservado para evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador GGUF ocupa 2,43 GB (Q4_0) o 2,69 GB (Q4_K_M) más el verificador original en BF16 de 4.116.202.816 parámetros (no se indica la VRAM total necesaria en la documentación disponible).
- GPUs recomendadas: no se especifican; las guías oficiales cubren Linux/CUDA (vLLM y SGLang) y macOS/Metal (llama.cpp). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no se indica de forma explícita; las pruebas publicadas usaron una Apple M5 Pro con llama.cpp, lo que sugiere viabilidad en memoria unificada de gama alta de Apple Silicon.
- Opciones de despliegue: llama.cpp (macOS/Metal, con pensamiento activado y desactivado), vLLM y SGLang (Linux/CUDA, mediante adaptadores incluidos).
- Latencia y throughput: en llama.cpp sobre M5 Pro, el throughput agrupado de decodificación fue de 25,90 tok/s frente a 11,55 tok/s del original (2,24×) sin pensamiento, y de 14,47 tok/s frente a 10,43 tok/s (1,39×) con pensamiento. No se publican medidas de latencia por petición ni de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| jayyun98/Nemotron-Labs-Dory2.0-4B-SelfDraft | 4.116.202.816 (borrador Q4_0 de 2,43 GB) | no disponible | Borrador de decodificación especulativa para Dory2.0 4B | openmdw-1.1 | GGUF en Hugging Face, 7.134 descargas, 2 likes |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4.116.202.816 | no disponible | Modelo verificador y generador de dos bucles en BF16 | no disponible | GGUF en Hugging Face (revisión a08b6fd…) |
| Borradores especulativos convencionales de llama.cpp | no disponible | no disponible | Propuesta de tokens independiente del modelo destino | no disponible | no disponible |

No se dispone de datos de contexto ni de benchmarks estándar del modelo base ni de borradores alternativos en la información proporcionada, por lo que la comparación se limita a parámetros, rol, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo marcado como experimental: la propia model card lo etiqueta `experimental` y el esquema está orientado a un modelo base concreto, no a uso general.
- Dependencia del verificador: el borrador no es autónomo; requiere el GGUF BF16 original de NVIDIA en una revisión específica, además de un adaptador (vLLM/SGLang) o del driver (llama.cpp).
- Solo inglés: los idiomas soportados se limitan a `en`.
- Longitud de contexto no documentada; no se puede garantizar comportamiento más allá de las ventanas cortas en las que se midió (1.024 y 2.048 tokens generados).
- Riesgo de regresión de rendimiento en modo con pensamiento: en Rust la ratio fue de 0,70× (13,97 → 9,76 tok/s) y una decisión ajustada causó una repetición de 398 tokens incluida en el tiempo.
- Riesgo de repetición del verificado: dos de las cinco tareas sin pensamiento (Rust y TypeScript) produjeron salidas con contenido repetido, con solo 9,7 % y 26,0 % de 10-gramas distintos; las ratios más altas se dieron precisamente en esas tareas.
- Los benchmarks publicados son internos, con cinco prompts escritos o elegidos por el autor, ninguno reservado como conjunto de evaluación; no hay datos de MMLU, HumanEval ni GSM8K.
- Licencia openmdw-1.1 (etiqueta Hub `other`): no se detallan en la información disponible las condiciones para uso comercial, por lo que debe revisarse el texto de la licencia antes de desplegarlo en producción.
- No se documentan sesgos conocidos ni tasas de alucinación medidas para el modelo base ni para el borrador.
- Sesgos y riesgo de alucinación: no disponible.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-SelfDraft
- Modelo base (NVIDIA, GGUF BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Borrador Q4_0 (2,43 GB): https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-SelfDraft/resolve/main/k1-q40.gguf
- Borrador Q4_K_M (2,69 GB): https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-SelfDraft/resolve/main/k1-q4km.gguf
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Guía de instalación y servicio (vLLM, SGLang): `ENGINES.md` en el repositorio del modelo
- Guía rápida de llama.cpp: `DIRECT.md` en el repositorio del modelo
- Método y límites: `METHOD.md` en el repositorio del modelo
- Calibrador: `calibrator.json` en el repositorio del modelo
- Proyecciones precalculadas: `precompute.inc` en el repositorio del modelo
- Resultados agrupados: `results/combined.json`
- Resultados de las tres primeras tareas: `results/direct.json`
- Resultados de tareas adicionales: `results/additional.json`
- Repetición en Python: `results/direct-repeat.json`
- Tiempos e identificadores de token (modo con pensamiento): `results/coding.jsonl` y `results/coding.json`
- Curva de entrenamiento: `results/training.json`
