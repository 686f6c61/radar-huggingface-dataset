# abuelos84/Spark-X2.6-4B-DSpark-Q8_0

## Resumen

Spark-X2.6-4B-DSpark-Q8_0 es una cuantización Q8_0 del modelo borrador (draft model) DSpark, diseñado específicamente para decodificación especulativa junto al modelo objetivo Spark-X2.6-4B. Lo publica el usuario abuelos84 en Hugging Face a partir del repositorio original de XHToken, y su función no es generar respuestas de forma autónoma, sino proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el número de pasos secuenciales de decodificación.

El modelo borrador tiene 624 millones de parámetros (624.416.001 según los pesos reales), 5 capas con atención de ventana deslizante de 512 tokens y un tamaño oculto de 2560. En cada pasada de drafting propone hasta 7 tokens, que el modelo objetivo valida en paralelo. La decodificación especulativa es relevante ahora porque permite acelerar la inferencia de modelos de 4B en hardware de consumo sin alterar la distribución de salida del modelo objetivo, algo crítico para despliegues de agentes en dispositivo.

Esta ficha describe una pieza de infraestructura de inferencia, no un modelo conversacional completo: para generar texto hay que emparejarlo con Spark-X2.6-4B (en BF16 o cuantizado). La licencia es Apache 2.0, el idioma declarado es inglés y el formato es GGUF, pensado para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificación especulativa, 5 capas SWA (sliding-window attention) |
| Parametros totales | 624.416.001 (624M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 512 tokens en el borrador; contexto de servicio de 8192 tokens en la configuración de ejemplo |
| Tipos de cuantizacion | Q8_0 (esta ficha); el modelo base se distribuye en BF16 |
| Idiomas soportados | en (inglés declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 0,7 GB |
| Tamano oculto | 2560 |
| Tokens propuestos por pasada | hasta 7 |
| Capas ocultas del objetivo usadas | [2, 10, 18, 25, 33] |
| Modelo objetivo | Spark-X2.6-4B (BF16 o cuantizado) |

## Arquitectura y entrenamiento

DSpark es un modelo borrador de arquitectura transformer con 5 capas de atención de ventana deslizante (SWA) de 512 tokens y dimensión oculta de 2560. No genera texto de forma independiente: consume las capas ocultas del modelo objetivo en los índices [2, 10, 18, 25, 33] y propone hasta 7 tokens por pasada de drafting. El modelo objetivo verifica esas propuestas en paralelo, de modo que la salida final mantiene la distribución del modelo objetivo y la aceleración proviene de reducir pasos secuenciales, no de aproximar la generación.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO para el borrador. Sí documenta el mecanismo de aceptación: se evalúa con longitud de draft de 7 y salida máxima de 4096 tokens, con modos de muestreo probabilístico y greedy, y con los modos de pensamiento del objetivo (High, Low, No thinking). La integración en llama.cpp se realiza mediante un fork (XHToken/llama.cpp) con el tipo de especulación `draft-dspark`, y la incorporación al repositorio upstream está en curso.

## Capacidades

- Aceleración de decodificación especulativa: propone hasta 7 tokens por pasada que el modelo objetivo verifica en paralelo.
- Compatibilidad con objetivos en BF16 y cuantizados (Q4_K_M en RTX 4090, INT4 en Apple M5 Pro según la model card).
- Funcionamiento con distintos modos de pensamiento del objetivo (High, Low, No thinking) y con muestreo probabilístico o greedy.
- Integración con llama.cpp mediante el fork de XHToken y API compatible con OpenAI (`/v1/chat/completions`).
- No es un modelo conversacional autónomo: no genera respuestas por sí mismo ni soporta tool calling, agentes o visión de forma nativa.
- Capacidades multilingües: no disponibles más allá del inglés declarado; el ejemplo de la model card usa una petición en chino, pero el idioma soportado declarado es `en`.

## Casos de uso

- Aceleración de agentes en dispositivo: emparejado con Spark-X2.6-4B en una RTX 4090, la model card reporta un promedio de 2,14× de throughput en BF16 (95 a 203 tok/s) y 1,98× con objetivo Q4_K_M (226 a 447 tok/s), lo que hace viable ejecutar agentes multi-paso en local.
- Inferencia en portátiles Apple Silicon: con objetivo INT4 en un M5 Pro se reporta 2,50× en BF16 (31 a 77 tok/s) y 1,62× con INT4 (71 a 115 tok/s), útil para asistentes locales en Mac.
- Servicio de chat con API compatible OpenAI: el binario `llama-server` del fork expone `/v1/chat/completions`, de modo que se puede sustituir un endpoint remoto por uno local sin cambiar el cliente.
- Reducción de coste en pipelines de generación de código: en HumanEval y MBPP se reportan aceleraciones de 1,72× a 2,06× con objetivo cuantizado, aplicable a tareas de autocompletado y generación de tests en CI.
- Evaluación de rendimiento de decodificación especulativa: sirve como banco de pruebas para medir longitud media de aceptación (entre 3,05 y 5,18 tokens según dataset y modo) antes de adoptar la técnica en producción.
- Despliegue de razonamiento matemático local: en MATH500 y GSM8K se observan las mayores aceleraciones (hasta 2,94× en M5 Pro BF16), adecuado para tutores o validadores de ejercicios que corren en hardware de consumo.

## Benchmarks y rendimiento

Longitud media de aceptación (draft de 7 tokens, salida máxima de 4096; incluye un token adicional del objetivo, máximo 8):

| Dataset | T=1, High, Prob. | T=1, Low, Prob. | T=1, No thinking, Prob. | T=0, High, Greedy |
|---|---:|---:|---:|---:|
| AIME25 | 4,1833 | 4,0749 | 4,8251 | 4,6493 |
| GSM8K | 4,4056 | 4,3266 | 4,9514 | 4,4845 |
| MATH500 | 4,5942 | 4,6721 | 5,1758 | 5,0335 |
| HumanEval | 3,8743 | 4,1370 | 4,5859 | 4,4330 |
| MBPP | 3,8671 | 4,0179 | 4,3935 | 4,5525 |
| Arena-Hard-v2 | 3,2172 | 3,1772 | 3,0499 | 4,1601 |
| Media | 4,0236 | 4,0676 | 4,4969 | 4,5522 |

Throughput con y sin DSpark (llama.cpp en RTX 4090 y MLX en Apple M5 Pro):

| Dataset | BF16 · RTX 4090 | BF16 · M5 Pro | Q4_K_M · RTX 4090 | INT4 · M5 Pro |
|---|:---:|:---:|:---:|:---:|
| AIME25 | 2,22× (95 → 210 tok/s) | 2,62× (31 → 80 tok/s) | 2,00× (226 → 451 tok/s) | 1,69× (71 → 119 tok/s) |
| GSM8K | 2,49× (95 → 236 tok/s) | 2,57× (31 → 79 tok/s) | 2,35× (226 → 532 tok/s) | 1,66× (71 → 118 tok/s) |
| MATH500 | 2,51× (95 → 239 tok/s) | 2,94× (31 → 90 tok/s) | 2,33× (226 → 527 tok/s) | 1,89× (71 → 135 tok/s) |
| HumanEval | 2,06× (95 → 196 tok/s) | 2,41× (31 → 74 tok/s) | 1,72× (226 → 389 tok/s) | 1,56× (71 → 110 tok/s) |
| MBPP | 1,88× (95 → 178 tok/s) | 2,49× (31 → 77 tok/s) | 1,85× (227 → 420 tok/s) | 1,61× (71 → 115 tok/s) |
| Arena-Hard-v2 | 1,70× (94 → 160 tok/s) | 2,00× (31 → 61 tok/s) | 1,62× (225 → 365 tok/s) | 1,30× (71 → 92 tok/s) |
| Media | 2,14× (95 → 203 tok/s) | 2,50× (31 → 77 tok/s) | 1,98× (226 → 447 tok/s) | 1,62× (71 → 115 tok/s) |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval como métrica de acierto, etc.) para el modelo objetivo; las tablas anteriores miden aceptación y velocidad, no calidad de respuesta.

## Requisitos de hardware

- VRAM estimada para el borrador Q8_0: en torno a 0,7 GB (tamaño del repo), más el peso del modelo objetivo Spark-X2.6-4B (aproximadamente 8 GB en BF16, 2,5-3 GB en Q4_K_M).
- GPU recomendadas según la model card: NVIDIA RTX 4090 (mediciones con llama.cpp) y Apple M5 Pro (mediciones con MLX). No se documentan cifras para A100 o H100.
- Cabe en GPU de consumo: sí, el borrador Q8_0 es pequeño; el conjunto borrador más objetivo cuantizado Q4_K_M ocupa del orden de 3-4 GB y encaja en GPUs de 8 GB o más.
- Opciones de despliegue: fork XHToken/llama.cpp (rama `master`, commit `22c0ae1871b60123c5afc008a78fe9c6fffa2858`) con `--spec-type draft-dspark`; la integración en llama.cpp upstream está en progreso. Para Apple Silicon, MLX según las mediciones de la model card. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: según la tabla anterior, entre 61 y 532 tok/s según hardware, cuantización y dataset, con aceleraciones medias de 1,62× a 2,50×.
- Configuración de referencia del servidor: `-c 8192 -np 1 -b 2048 -ub 512`, cachés KV en f16, flash attention activada, `--spec-draft-n-max 7`, `--spec-draft-p-min 0`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre otros modelos borrador de decodificación especulativa comparables (por ejemplo, borradores EAGLE, Medusa o variantes nativas de llama.cpp). Se indica "no disponible" para parámetros, contexto y rendimiento de alternativas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-DSpark-Q8_0 (este) | 624M | SWA 512 en borrador | Apache 2.0 | GGUF Q8_0 | Hugging Face, fork de llama.cpp |
| Alternativas de drafting | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo Spark-X2.6-4B no genera respuestas; usarlo solo no tiene sentido práctico.
- Requiere un fork específico de llama.cpp (`--spec-type draft-dspark`); la integración upstream está en progreso, lo que implica riesgo de incompatibilidad con versiones estándar.
- El idioma declarado es únicamente inglés; el rendimiento en otros idiomas (incluido el castellano) no está documentado.
- La ventana deslizante del borrador es de 512 tokens y la configuración de ejemplo limita el contexto a 8192 tokens; no se documenta soporte para contextos mayores.
- La aceleración depende del dataset y del modo de pensamiento: en Arena-Hard-v2 baja a 1,30×-2,00×, y la longitud media de aceptación cae a 3,05-4,16 tokens, por lo que las ganancias no son uniformes.
- No hay datos publicados sobre sesgos, tasa de alucinación ni evaluaciones de seguridad del borrador; al heredar la distribución del objetivo, los sesgos del objetivo se mantienen.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y los términos del modelo objetivo y del fork de llama.cpp por separado.
- El repositorio tiene pocas descargas (213) y un solo like en el momento de la consulta; es una publicación de la comunidad, no oficial del equipo SparkLLM.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/abuelos84/Spark-X2.6-4B-DSpark-Q8_0
- Modelo base en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Modelo objetivo: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Fork de llama.cpp: https://github.com/XHToken/llama.cpp
- Licencia: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF/blob/main/LICENSE
