# Animateus/gemma-4-E2B-en-GB-GGUF

## Resumen

`Animateus/gemma-4-E2B-en-GB-GGUF` es una cuantización GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y orientada específicamente al inglés británico (en-GB). No es una versión oficial de Google: se trata de una redistribución comunitaria de los pesos bajo licencia Apache 2.0, con un vocabulario drásticamente recortado para reducir el tamaño en disco y el consumo de memoria en inferencia local. El modelo cuenta con 2.641.958.435 parámetros totales y un repositorio de 2,2 GB.

La modificación principal consiste en conservar únicamente 71.072 de los 262.144 tokens del vocabulario original, eliminando las filas correspondientes de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y renumerando los identificadores de token. El resultado es un fichero Q6_K de 2,19 GB frente a los 3,85 GB de la versión completa, pensado para las sugerencias de texto en dispositivo de la aplicación TypeSeer. Los codificadores de audio y visión han sido eliminados, por lo que el modelo es exclusivamente de texto.

Es relevante ahora porque ejemplifica una tendencia práctica en el ecosistema open source: adaptar modelos base de gran vocabulario a dominios lingüísticos concretos para reducir el coste de despliegue en hardware de consumo. El compromiso es claro: el rendimiento en inglés británico se mantiene prácticamente intacto, mientras que en otros idiomas se degrada de forma severa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), pesos convertidos a GGUF |
| Parámetros totales | 2.641.958.435 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importance matrix (imatrix) |
| Idiomas soportados | en-GB (optimizado); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con restricciones de uso adicionales de la familia Gemma |
| Formato de pesos | GGUF (fichero `gemma-4-E2B-en-GB.Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base `google/gemma-4-E2B`, una arquitectura transformer de la familia Gemma 4 con aproximadamente 2,64 mil millones de parámetros. No se ha realizado ningún ajuste fino ni entrenamiento adicional: los pesos de las capas son idénticos a los del modelo original. El proceso consistió en convertir a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recortar el vocabulario y cuantizar a Q6_K usando la misma importance matrix que la versión completa de Animateus.

La innovación técnica reside en el recorte de vocabulario. Se conservaron todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizer que construyen esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de las tablas de embeddings y las entradas y fusiones correspondientes del tokenizer, renumerando los identificadores y remapeando los tokens especiales. El modelo base tiene 262.144 tokens y aproximadamente la mitad de sus parámetros corresponden a tablas con una fila por token, de ahí que el recorte reduzca el tamaño de 3,85 GB a 2,19 GB.

## Capacidades

- Generación de texto y continuación de texto sin formato (modelo base, no ajustado a instrucciones).
- Sugerencia de texto y autocompletado en dispositivo, su caso de uso principal declarado.
- Razonamiento y conocimiento general heredados del checkpoint Gemma 4 original.
- Capacidad multilingüe residual: el texto en otros idiomas sigue funcionando mediante tokens más cortos o bytes, pero con predicción notablemente peor.
- Sin soporte de visión ni audio: los codificadores correspondientes no están incluidos.
- Sin soporte de tool calling ni function calling documentado.
- Sin modo de razonamiento explícito (thinking mode) documentado.
- No es un modelo de chat: no debe usarse con formato de instrucciones conversacional.

## Casos de uso

- Autocompletado y sugerencia de texto en aplicaciones de escritorio: el modelo está diseñado para continuar texto sin formato, con un consumo de memoria de 241 MB en pico durante una prueba de 120 pulsaciones, lo que lo hace viable en portátiles sin GPU dedicada.
- Integración en editores de texto y correctores para inglés británico: el vocabulario recortado está optimizado para en-GB, con un 72,6% de sugerencias idénticas a las de la versión completa y 2,37 caracteres ahorrados por posición.
- Predicción de siguiente palabra en teclados y barras de sugerencias: la latencia de 2,0 s para 120 pulsaciones (0,5 s de CPU) permite respuestas interactivas en hardware modesto.
- Prototipado de asistentes de escritura locales sin conexión: al ser un GGUF de 2,19 GB, puede ejecutarse con llama.cpp en máquinas sin acceso a la nube.
- Investigación sobre compresión de vocabularios: sirve como caso de estudio reproducible del impacto del recorte de vocabulario en el rendimiento por idioma, con métricas publicadas de tokens idénticos y caracteres ahorrados.
- Generación de texto en inglés británico en entornos con restricciones de almacenamiento: el ahorro de 1,66 GB frente a la versión completa facilita el despliegue en dispositivos con espacio limitado.
- Filtrado y clasificación de texto ligera: al ser un modelo base, puede usarse para puntuar continuaciones o completar plantillas en pipelines de procesamiento de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye mediciones propias de la prueba de continuación de texto de TypeSeer:

| Idioma | Recortado para | Tokens idénticos | Sugerencia idéntica | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| en-GB | sí | 100,0% | 72,6% | 2,36 → 2,37 | 56,0% → 55,9% |
| pl | no | 0,0% | 12,0% | 1,75 → 0,29 | 40,4% → 12,2% |

Mediciones de rendimiento en 120 pulsaciones: versión completa 2,6 s, 1,0 s de CPU, 374 MB de pico; versión recortada 2,0 s, 0,5 s de CPU, 241 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 2,19 GB; con overhead de contexto y runtime, se recomienda al menos 3-4 GB de memoria disponible.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, GTX 1660 o superiores; también en Apple Silicon y en CPU.
- Opciones de despliegue: llama.cpp (probado con build b11115), `llama-cli` con descarga directa desde Hugging Face; compatible con endpoints.
- Latencia y throughput: 2,0 s para 120 pulsaciones con 0,5 s de CPU y 241 MB de pico en la prueba del autor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-en-GB-GGUF | 2,64 mil millones | no disponible | 71.072 tokens (recortado) | Apache 2.0 + restricciones Gemma | Hugging Face, 2,19 GB |
| Animateus/gemma-4-E2B-GGUF | 2,64 mil millones | no disponible | 262.144 tokens (completo) | Apache 2.0 + restricciones Gemma | Hugging Face, 3,85 GB |
| google/gemma-4-E2B | 2,64 mil millones | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Hugging Face (checkpoint original) |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye datos de benchmarks frente a modelos de otros autores.

## Limitaciones y advertencias

- Modelo base sin ajuste a instrucciones: no responde a formato de chat; debe usarse con texto sin formato para continuar.
- Degradación severa en idiomas distintos del inglés británico: en polaco, solo el 12,0% de las sugerencias coinciden con la versión completa y los caracteres ahorrados caen de 1,75 a 0,29.
- Sin capacidades de visión ni audio: los codificadores fueron eliminados en la conversión.
- Riesgo de alucinación inherente a un modelo base de 2,64 mil millones de parámetros; no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero el recorte de vocabulario puede introducir sesgos de cobertura léxica hacia el inglés británico.
- Restricciones de licencia: aunque el repositorio se distribuye con Apache 2.0, Google aplica los Términos de uso de Gemma, la Política de usos prohibidos y la Declaración de usos previstos, que no quedan anulados por la etiqueta Apache y siguen aplicándose a estos pesos.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- Longitud de contexto no documentada en la información disponible.
- Sin datos publicados de benchmarks estándar, lo que dificulta la comparación con otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-en-GB-GGUF
- Versión completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de usos previstos de Gemma: https://ai.google.dev/gemma/intended_use_statement
