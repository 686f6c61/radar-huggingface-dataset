# Animateus/gemma-4-E2B-it-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-it-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y pensada para su uso con llama.cpp. No es una versión oficial de Google: se trata de una redistribución de terceros que mantiene la licencia Apache 2.0 del modelo original. El checkpoint original cuenta con 2.816.538.403 parámetros (aproximadamente 2,8 mil millones) y un vocabulario de 262.144 tokens.

La particularidad de esta ficha es que el vocabulario ha sido recortado de forma agresiva: se conservan 87.705 tokens de los 262.144 originales, seleccionados porque aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) para italiano e inglés americano. El objetivo declarado es el uso en sugerencias de texto en dispositivo dentro de la aplicación TypeSeer, reduciendo el tamaño del archivo de 3,85 GB a 2,33 GB en cuantización Q6_K.

Es relevante ahora porque ilustra una técnica poco habitual: el recorte de vocabulario con reindexación de token ids y remapeo de tokens especiales, aplicado sobre un modelo multimodal de la familia Gemma 4. El resultado es un modelo más ligero y rápido en CPU, pero con una degradación severa en idiomas para los que no fue recortado, lo que lo hace adecuado únicamente para los casos de uso previstos por su autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base); detalles de capas y atención no disponibles |
| Parámetros totales | 2.816.538.403 (checkpoint base `google/gemma-4-E2B`) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K (importance-weighted, con importance matrix); único archivo publicado |
| Idiomas soportados | Italiano e inglés americano (vocabulario recortado para ellos); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (`gemma-4-E2B-it-en.Q6_K.gguf`, 2,33 GB, SHA-256 `80b06fbf63e6a9a2d97ea083ae37c6cde17a39824535e2d234c8bf012a03ee71`) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un checkpoint base de la familia Gemma 4 de Google con 2,8 mil millones de parámetros. La model card no detalla la arquitectura interna (número de capas, tipo de atención, composición del dataset de entrenamiento ni si hubo RLHF o DPO); solo se indica que el checkpoint es base, no ajustado a instrucciones.

La intervención de Animateus consiste en una conversión a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), seguida de un recorte de vocabulario y una cuantización a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. El recorte conserva todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma, todos los tokens necesarios para las merges del tokenizador y todos los tokens de control, byte y ASCII imprimibles. Se eliminan las filas correspondientes de `token_embd` y `per_layer_token_embd`, así como las entradas y merges del tokenizador, reindexando los token ids y remapeando los ids de tokens especiales. Las capas y el resto de pesos no se modifican. Los codificadores de audio y visión no están incluidos en este archivo.

## Capacidades

- Generación de texto por continuación de texto sin formato: al ser un checkpoint base, no está pensado para instrucciones con formato de chat.
- Sugerencia de texto en dispositivo (text continuation) para italiano e inglés americano, que es el caso de uso declarado.
- Razonamiento y código: no se documentan capacidades específicas ni evaluaciones; al ser un modelo base de 2,8 mil millones de parámetros, su rendimiento en estas tareas no está caracterizado en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas de facto al italiano y al inglés americano; el resto de idiomas se tokeniza con tokens más cortos o bytes y el modelo los predice notablemente peor.
- Capacidades especiales (modo thinking, visión, audio): los codificadores de visión y audio del modelo original no están incluidos en este GGUF.

## Casos de uso

- Sugerencias de texto en dispositivo para italiano: el modelo fue recortado específicamente para este idioma y, según las mediciones del autor, mantiene el 95,2 % de sugerencias idénticas y el 100 % de tokenizaciones idénticas respecto al GGUF completo, con un ahorro de 2,22 caracteres por posición.
- Sugerencias de texto en dispositivo para inglés americano: mantiene el 72,2 % de sugerencias idénticas y el 97,6 % de tokenizaciones idénticas, con 2,37 caracteres ahorrados por posición.
- Autocompletado en aplicaciones de escritorio o móviles con CPU: el autor reporta 1,8 s y 257 MB de pico de memoria para 120 pulsaciones, frente a 2,3 s y 372 MB del modelo completo, lo que lo hace viable en equipos sin GPU dedicada.
- Integración en editores de texto o teclados predictivos: al ejecutarse con llama.cpp y caber en 2,33 GB, puede embeberse en aplicaciones de escritorio con requisitos modestos de memoria.
- Prototipado de pipelines de generación de texto en llama.cpp: sirve como modelo de pruebas para validar integraciones con la API de llama.cpp antes de pasar a checkpoints mayores.
- Filtrado o generación de texto en inglés e italiano en entornos con recursos limitados: su tamaño reducido permite desplegarlo en contenedores pequeños o en dispositivos edge, aceptando la pérdida de calidad fuera de esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor solo publica mediciones internas de su test de continuación de texto de TypeSeer (longitud media, temperatura 0), comparando el GGUF completo con el recortado:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Italiano (it) | Sí | 100,0 % | 95,2 % | 2,21 → 2,22 | 49,3 % → 50,1 % |
| Inglés (en) | Sí | 97,6 % | 72,2 % | 2,36 → 2,37 | 56,0 % → 55,8 % |
| Polaco (pl) | No | 0,0 % | 13,4 % | 1,75 → 0,41 | 40,4 % → 15,1 % |

Métricas de ejecución reportadas por el autor para 120 pulsaciones: modelo completo 2,3 s, 0,9 s de CPU y 372 MB de pico; modelo recortado 1,8 s, 0,5 s de CPU y 257 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica; el archivo Q6_K ocupa 2,33 GB en disco y el autor reporta un pico de 257 MB de memoria en su prueba de continuación de texto, aunque esa cifra corresponde a un escenario concreto y no al uso general del modelo.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? El tamaño del archivo (2,33 GB) permite alojarlo en GPUs de consumo con al menos 4 GB de VRAM, aunque no se han publicado pruebas específicas.
- Opciones de despliegue: llama.cpp (probado con `llama-cli -hf Animateus/gemma-4-E2B-it-en-GGUF:Q6_K`); compatible con endpoints según los tags del repositorio. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: solo se conoce la medición del autor para 120 pulsaciones (1,8 s, 0,5 s de CPU, 257 MB de pico en el modelo recortado); no hay datos de throughput general.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E2B-it-en-GGUF` (este) | 2,82 mil millones | no disponible | it, en (recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 2,33 GB |
| `Animateus/gemma-4-E2B-GGUF` (completo) | 2,82 mil millones | no disponible | multilingüe (262.144 tokens) | Apache 2.0 + restricciones Gemma | GGUF, 3,85 GB |
| `google/gemma-4-E2B` (base original) | 2,82 mil millones | no disponible | multilingüe | Apache 2.0 + restricciones Gemma | safetensors, pesos originales |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada; la única comparación cuantitativa es la tabla de mediciones internas del autor incluida en la sección de benchmarks.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente idiomas distintos del italiano y el inglés americano: en polaco, el 0 % de las líneas se tokenizan igual y los caracteres ahorrados caen de 1,75 a 0,41.
- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni para seguir instrucciones complejas sin un ajuste posterior.
- No incluye los codificadores de visión ni de audio del modelo original, por lo que no puede procesar imágenes ni audio.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base de 2,8 mil millones de parámetros, es esperable una fiabilidad limitada en generación abierta.
- Sesgos conocidos: no documentados; el recorte del vocabulario se basa en texto web (FineWeb y FineWeb-2), lo que puede introducir sesgos de dominio.
- Restricciones de licencia: aunque el repositorio se distribuye como Apache 2.0, Google aplica las Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement, que siguen vigentes independientemente de quién redistribuya los pesos.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-it-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
