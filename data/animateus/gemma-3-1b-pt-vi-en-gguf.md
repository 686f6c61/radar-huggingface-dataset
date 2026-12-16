# Animateus/gemma-3-1b-pt-vi-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-vi-en-GGUF` es una cuantización GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus y pensada para ejecutarse con llama.cpp. No es una versión oficial de Google: se trata de una adaptación orientada a un caso de uso muy concreto, la generación de sugerencias de texto en dispositivo (on-device) para el producto TypeSeer.

El cambio principal respecto al modelo original es una poda agresiva del vocabulario: de los 262.144 tokens del tokenizador de Gemma 3 se conservan 85.872, seleccionados por su frecuencia en vietnamita e inglés estadounidense. Como la tabla de embeddings representa aproximadamente un tercio de los parámetros de un modelo de 1.000 millones, esta poda reduce el tamaño del fichero de 1,01 GB a 0,79 GB en Q6_K y a 0,63 GB en Q5_K_M, manteniendo el resto de capas y pesos sin cambios.

El modelo se distribuye en dos cuantizaciones (Q6_K y Q5_K_M) con importance matrix, y está pensado para inferencia en CPU o en hardware muy limitado. Su relevancia radica en mostrar una técnica práctica de compresión de vocabulario para modelos pequeños en producción, con métricas medidas de pérdida de calidad por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), checkpoint base no instruction-tuned |
| Parametros totales | 796.820.608 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | Vietnamita e inglés (vocabulario podado para estos idiomas); otros idiomas funcionan con degradación notable |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-pt`, un transformer de aproximadamente 1.000 millones de parámetros en versión base (pre-entrenada, sin ajuste por instrucciones ni RLHF/DPO). Sobre ese checkpoint se aplicó una conversión a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), seguida de una poda del vocabulario y una cuantización posterior.

La poda del vocabulario conserva todo token que aparezca al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens auxiliares que el tokenizador necesita para construir esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas correspondientes del tokenizador (incluidos los merges cuando existen), renumerando los identificadores de token y remapeando los identificadores especiales. La cuantización final usa una importance matrix (imatrix) idéntica a la empleada en `Animateus/gemma-3-1b-pt-GGUF`.

## Capacidades

- Generación de texto autoregresiva en modo continuación de texto sin formato (el modelo es base, no está ajustado para chat ni instrucciones).
- Continuación de texto y sugerencias de escritura en vietnamita e inglés, que es el caso de uso para el que se podó el vocabulario.
- Tokenización de otros idiomas mediante subtokens más cortos o bytes, aunque con calidad predictiva notablemente inferior.
- No dispone de soporte documentado de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información proporcionada.
- No se documentan capacidades multilingües más allá del vietnamita y el inglés.

## Casos de uso

- Sugerencias de texto en dispositivo para teclados y editores: el modelo está optimizado para predecir la continuación de una línea en vietnamita e inglés con latencia baja en CPU, tal y como mide TypeSeer en su prueba de continuación de texto.
- Autocompletado en aplicaciones móviles o de escritorio sin conexión: los ficheros de 0,63 GB y 0,79 GB caben en memoria de dispositivos modestos, con un pico medido de 257 MB en la versión podada Q6_K para 120 pulsaciones.
- Prototipado de modelos de lenguaje pequeños en local: sirve como base para experimentar con llama.cpp y comparar el efecto de la poda de vocabulario frente al modelo completo.
- Evaluación de técnicas de compresión de vocabulario: el repositorio incluye mediciones comparativas (mismos tokens, misma sugerencia, caracteres ahorrados) que permiten reproducir el análisis en otros idiomas.
- Generación de texto en entornos con restricciones de memoria: la cuantización Q5_K_M reduce el tamaño un 20 % respecto a Q6_K con pérdida mínima en los idiomas objetivo según las mediciones del autor.
- Investigación sobre modelos base de 1.000 millones de parámetros: permite estudiar el comportamiento de Gemma 3 base en tareas de continuación sin necesidad de descargar el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones propias de la prueba de continuación de texto de TypeSeer comparando el modelo podado con el modelo completo `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Podado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| vi | sí | 100,0 % | 98,5 % | 1,87 → 1,86 | 59,1 % → 58,9 % |
| en | sí | 97,6 % | 76,2 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 12,5 % | 1,27 → 0,26 | 35,9 % → 8,9 % |

Mediciones de Q5_K_M frente al mismo modelo completo:

| Idioma | Podado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| vi | sí | 100,0 % | 75,1 % | 1,87 → 1,84 | 59,1 % → 59,0 % |
| en | sí | 97,6 % | 59,0 % | 2,26 → 2,26 | 55,3 % → 54,8 % |
| pl | no | 0,0 % | 12,6 % | 1,27 → 0,26 | 35,9 % → 8,9 % |

Rendimiento medido por el autor para 120 pulsaciones: modelo completo 2,1 s, 0,7 s de CPU y 335 MB de pico; modelo podado 1,6 s, 0,3 s de CPU y 257 MB de pico.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para inferencia en CPU con llama.cpp. El fichero Q6_K ocupa 0,79 GB y el Q5_K_M 0,63 GB en disco y en memoria.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1 GB de VRAM libre puede alojar los pesos, aunque el caso de uso declarado es CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, GTX 1060 o superior) y también en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier runtime compatible con GGUF como Ollama o los bindings de llama.cpp; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: el autor reporta 1,6 s para 120 pulsaciones en el modelo podado Q6_K (0,3 s de CPU, 257 MB de pico), sin especificar la CPU empleada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-vi-en-GGUF (Q6_K) | 796.820.608 | no disponible | Medido en continuación de texto: 98,5 % misma sugerencia en vi, 76,2 % en en | Gemma Terms of Use | Hugging Face, GGUF |
| Animateus/gemma-3-1b-pt-GGUF (modelo completo) | ~1.000 millones | no disponible | Referencia de las mediciones anteriores | Gemma Terms of Use | Hugging Face, GGUF |
| google/gemma-3-1b-pt | ~1.000 millones | no disponible | No disponible en la información proporcionada | Gemma Terms of Use | Hugging Face, safetensors |

La comparación se limita al ecosistema Gemma 3 1B porque no se proporcionan datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste por instrucciones: no debe usarse con formato de chat ni como asistente; hay que alimentarlo con texto sin formato para continuación.
- El vocabulario está podado a vietnamita e inglés: en otros idiomas la calidad cae drásticamente (en polaco, los caracteres ahorrados pasan de 1,27 a 0,26 y la primera palabra correcta de 35,9 % a 8,9 %).
- Riesgo de alucinación inherente a un modelo base de 1.000 millones de parámetros; no se han publicado evaluaciones de robustez ni de sesgos.
- No es una versión oficial de Google y no está afiliada, respaldada ni patrocinada por Google; "Gemma" es una marca de Google LLC.
- El uso está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, incluida la Sección 3.2 de restricciones de uso.
- La poda renumera los identificadores de token y remapea los especiales, por lo que el tokenizador del repositorio debe usarse tal cual; mezclarlo con el tokenizador original de Gemma 3 produciría resultados incorrectos.
- No se documentan la longitud de contexto efectiva ni el número de tokens de entrenamiento en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-vi-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión GGUF completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
