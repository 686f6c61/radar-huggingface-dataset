# Animateus/gemma-4-E2B-vi-GGUF

## Resumen

`Animateus/gemma-4-E2B-vi-GGUF` es una cuantización GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y optimizada específicamente para el idioma vietnamita. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión a formato llama.cpp (Q6_K con matriz de importancia) en la que se ha recortado drásticamente el vocabulario: de los 262.144 tokens originales se conservan 26.062, seleccionados por frecuencia de aparición en corpus web vietnamitas (FineWeb y FineWeb-2). El resultado es un archivo de 1,80 GB frente a los 3,85 GB del GGUF completo del mismo autor.

El modelo conserva la arquitectura, las capas y los pesos del checkpoint Gemma 4 E2B original; solo se eliminan filas de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y las entradas y merges correspondientes del tokenizador, con renumeración de IDs y remapeo de tokens especiales. Los codificadores de audio y visión no están incluidos en esta conversión, por lo que se trata de un modelo exclusivamente de texto. Con 2.169.533.475 parámetros totales, está pensado para sugerencias de texto en dispositivo (on-device) dentro del producto TypeSeer.

Su relevancia radica en el recorte agresivo del vocabulario como técnica de compresión: mantiene el 90,9% de sugerencias idénticas en vietnamita con un 53% menos de tamaño de archivo, a costa de degradar notablemente el rendimiento en otros idiomas (solo el 47,9% de sugerencias idénticas en inglés). Es un ejemplo práctico de especialización lingüística mediante poda de embeddings en lugar de reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base no instruction-tuned; sin codificadores de audio ni visión |
| Parametros totales | 2.169.533.475 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (imatrix); único archivo publicado |
| Idiomas soportados | Vietnamita (optimizado); otros idiomas funcionan con degradación notable (inglés medido) |
| Licencia | Apache 2.0, con restricciones adicionales de uso de la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base `google/gemma-4-E2B`, no un modelo entrenado por el publicador. La arquitectura subyacente es la de Gemma 4 en su variante E2B, con 2.169.533.475 parámetros totales, de los cuales aproximadamente la mitad corresponden a tablas con una fila por token (embeddings de entrada y embeddings por capa). El proceso de conversión siguió estos pasos: conversión a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte del vocabulario y cuantización a Q6_K usando la misma matriz de importancia que el GGUF completo de Animateus.

El recorte del vocabulario conserva 26.062 de los 262.144 tokens originales. Se mantienen todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que los merges del tokenizador construyan esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges correspondientes del tokenizador; los IDs de token se renumeran y los IDs de tokens especiales se remapean. No se documenta en la información disponible si el checkpoint base original recibió RLHF, DPO u otras etapas de alineación.

## Capacidades

- Generación de texto y continuación de texto sin formato: el modelo es un checkpoint base, por lo que debe usarse con texto crudo para continuar, no con instrucciones formateadas como chat.
- Sugerencia de texto en dispositivo (on-device): caso de uso principal declarado, integrado en el producto TypeSeer.
- Predicción de siguiente token optimizada para vietnamita: mantiene el 90,9% de sugerencias idénticas respecto al GGUF completo en vietnamita.
- Soporte multilingüe degradado: el texto en otros idiomas funciona deletreando palabras con tokens más cortos o bytes, pero la predicción empeora de forma medible (inglés: 47,9% de sugerencias idénticas).
- Sin soporte de tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso documentado.
- Sin capacidades de visión ni audio (los codificadores correspondientes no están incluidos).
- Sin modo de razonamiento (thinking) documentado.

## Casos de uso

- Autocompletado y sugerencias de texto en teclados móviles para vietnamita: el modelo está diseñado para continuar texto con latencia baja en CPU (0,4 s de CPU para 120 pulsaciones, 213 MB de pico de memoria), lo que lo hace adecuado para ejecución en dispositivo.
- Predicción de siguiente palabra en editores de texto vietnamitas: el recorte de vocabulario reduce el tamaño a 1,80 GB y mantiene el 59,1% de acierto en la primera palabra, frente al 59,3% del modelo completo.
- Aplicaciones de escritura asistida en vietnamita con requisitos estrictos de memoria: el pico de 213 MB permite integrarlo en entornos con recursos limitados donde el GGUF completo (373 MB de pico) no cabría.
- Prototipado de modelos de lenguaje en llama.cpp para idiomas de bajos recursos: sirve como ejemplo de especialización por poda de vocabulario antes de invertir en reentrenamiento.
- Generación de texto libre en vietnamita en entornos de investigación: al ser un checkpoint base, permite experimentar con continuación de texto sin sesgos de instrucción.
- Evaluación comparativa de técnicas de compresión de vocabulario: las métricas publicadas (tokens idénticos, sugerencias idénticas, caracteres ahorrados) permiten reproducir y comparar el enfoque frente a otras estrategias de cuantización.

## Benchmarks y rendimiento

Los datos publicados por el autor no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino mediciones internas de TypeSeer sobre continuación de texto (longitud media, temperatura 0), comparando el GGUF completo de Animateus con este GGUF recortado.

| Idioma | Recortado para él | Tokens idénticos | Sugerencia idéntica | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| vi | sí | 100,0% | 90,9% | 1,78 → 1,79 | 59,3% → 59,1% |
| en | no | 19,3% | 47,9% | 2,36 → 2,25 | 56,0% → 52,5% |

Mediciones de rendimiento para 120 pulsaciones: modelo completo 2,2 s de pared y 0,9 s de CPU con 373 MB de pico; modelo recortado 2,4 s de pared y 0,4 s de CPU con 213 MB de pico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 1,80 GB; con overhead de contexto y KV cache, se estima un uso de memoria en el rango de 2 a 3 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; el modelo está orientado a ejecución en CPU.
- Cabe en GPU de consumo: sí, por tamaño (1,80 GB de pesos), en cualquier GPU con al menos 3-4 GB de VRAM, aunque no se documentan pruebas específicas.
- Opciones de despliegue: llama.cpp (probado con build b11115); compatible con endpoints según los tags del repositorio; no se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: para 120 pulsaciones, 2,4 s de pared y 0,4 s de CPU con 213 MB de pico de memoria en el modelo recortado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-vi-GGUF (este) | 2.169.533.475 | no disponible | Vietnamita optimizado | Apache 2.0 + restricciones Gemma | GGUF Q6_K | 1,80 GB |
| Animateus/gemma-4-E2B-GGUF | no disponible (mismo checkpoint base) | no disponible | Multilingüe completo | Apache 2.0 + restricciones Gemma | GGUF | 3,85 GB |
| google/gemma-4-E2B | 2.169.533.475 | no disponible | Multilingüe | Apache 2.0 + restricciones Gemma | safetensors (presumiblemente) | no disponible |

La comparación principal es con el GGUF completo del mismo autor: mismo checkpoint, mismo esquema de cuantización Q6_K y misma matriz de importancia, pero con vocabulario completo (262.144 tokens) y 3,85 GB de tamaño. El modelo recortado pierde rendimiento en inglés (47,9% de sugerencias idénticas) pero mantiene el rendimiento en vietnamita (90,9%) con menos de la mitad de tamaño. No se dispone de datos de benchmarks estándar para comparar con otros modelos de tamaño similar.

## Limitaciones y advertencias

- El vocabulario recortado degrada gravemente el rendimiento en idiomas distintos del vietnamita: en inglés solo el 47,9% de las sugerencias son idénticas al modelo completo y la primera palabra correcta cae del 56,0% al 52,5%.
- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni instrucciones; hay que alimentarlo con texto crudo para continuación.
- No incluye codificadores de audio ni visión, por lo que no puede procesar imágenes ni audio.
- No es un lanzamiento oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- La licencia Apache 2.0 no exime de las restricciones adicionales de la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicándose a estos pesos independientemente de quién los redistribuya.
- Riesgo de alucinación: no se documenta ninguna evaluación de fidelidad factual; al ser un modelo base de 2.169 millones de parámetros, la coherencia en generaciones largas es limitada.
- Longitud de contexto no documentada: no se especifica la ventana máxima soportada en esta conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- Los IDs de token están renumerados y los tokens especiales remapeados: cualquier herramienta que dependa de los IDs originales de Gemma 4 fallará.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-vi-GGUF
- GGUF completo del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Checkpoint base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
