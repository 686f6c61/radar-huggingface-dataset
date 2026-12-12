# Animateus/gemma-4-E4B-hu-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-hu-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B`, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución cuantizada y modificada del modelo de Google, con el vocabulario recortado a los tokens que realmente se usan en húngaro e inglés estadounidense. El objetivo declarado es servir como motor de sugerencias de texto en dispositivo para la aplicación TypeSeer.

El cambio principal respecto al modelo original es la reducción del vocabulario: de 262.144 tokens se conservan 84.623, eliminando filas de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y las entradas correspondientes del tokenizador. Esto reduce el tamaño del archivo de 6,22 GB a 4,27 GB en cuantización Q6_K, a costa de degradar notablemente el rendimiento en idiomas para los que no se recortó el vocabulario.

Es relevante porque demuestra una técnica práctica de poda de vocabulario orientada a despliegues en dispositivo con recursos limitados, y porque cuantifica explícitamente el coste en calidad para idiomas no cubiertos. El modelo tiene 5.154.909.738 parámetros totales según los safetensors del modelo base, y se distribuye bajo licencia Apache 2.0, aunque con las restricciones de uso adicionales de la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base); no se detalla la variante exacta en la información disponible |
| Parametros totales | 5.154.909.738 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia ponderada, imatrix); único archivo publicado |
| Idiomas soportados | Húngaro e inglés estadounidense (vocabulario recortado para estos dos); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con restricciones adicionales de los términos de uso de Gemma |
| Formato de pesos | GGUF (llama.cpp, build b11115 para la conversión) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E4B`, un checkpoint base de la familia Gemma 4 de Google. La información disponible no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención ni si incorpora componentes híbridos). El sufijo "E4B" sugiere una variante de eficiencia de la familia, pero no se confirma en la documentación proporcionada. Los pesos se convirtieron a bf16 con `convert_hf_to_gguf.py` (build b11115) y posteriormente se cuantizaron a Q6_K usando la misma matriz de importancia que el repositorio `Animateus/gemma-4-E4B-GGUF`.

La modificación principal es la poda del vocabulario. Se conservaron los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimibles. Se eliminaron el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges del tokenizador, y se renumeraron los IDs de token, remapeando los IDs especiales. Las capas y los pesos restantes no se modificaron. No se incluyen los codificadores de audio ni de visión. No hay información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generación de texto por continuación de texto sin formato: es un checkpoint base, no ajustado por instrucciones, por lo que debe usarse con prompts de texto crudo, no con formato de chat.
- Sugerencia de texto en dispositivo: el caso de uso declarado es la continuación de texto para TypeSeer, con medición de caracteres ahorrados por posición.
- Capacidades multilingües limitadas: funciona bien en húngaro e inglés; en otros idiomas el vocabulario recortado obliga a deletrear palabras con tokens más cortos o bytes, con peor predicción.
- Soporte de tool calling / function calling: no disponible (no es un modelo ajustado por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no incluidas; los codificadores de visión y audio no forman parte de este archivo.

## Casos de uso

- Sugerencias de texto en dispositivo para teclados o apps de escritura: el modelo está optimizado para continuar texto en húngaro e inglés con bajo consumo de CPU y memoria (3,0 s y 417 MB de pico para 120 pulsaciones), lo que lo hace adecuado para ejecutarse localmente en dispositivos con recursos limitados.
- Autocompletado en editores de texto para usuarios húngaros o angloparlantes: la poda del vocabulario reduce el tamaño del archivo a 4,27 GB y mantiene el 100 % de tokens idénticos en húngaro y el 97,6 % en inglés, con una tasa de sugerencia idéntica del 89,9 % y 71,9 % respectivamente.
- Prototipado rápido con llama.cpp: al ser un único archivo GGUF Q6_K, se puede desplegar con `llama-cli` o integrar en aplicaciones mediante la API de llama.cpp sin infraestructura de GPU.
- Investigación sobre poda de vocabulario: sirve como caso de estudio reproducible para medir el impacto de recortar el vocabulario en la calidad de generación por idioma, con métricas explícitas de tokens idénticos y caracteres ahorrados.
- Generación de texto en entornos con restricciones de memoria: el archivo de 4,27 GB y el pico de 417 MB en CPU permiten ejecutarlo en máquinas sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: al compartir matriz de importancia con el repositorio no recortado, permite comparar directamente el efecto del recorte de vocabulario frente al modelo completo en las mismas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye mediciones propias del autor sobre la tarea de continuación de texto de TypeSeer:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| hu | sí | 100,0 % | 89,9 % | 1,44 → 1,46 | 35,9 % → 36,4 % |
| en | sí | 97,6 % | 71,9 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 15,2 % | 1,84 → 0,47 | 42,8 % → 18,5 % |

Medición de rendimiento en 120 pulsaciones: modelo completo 3,4 s, 1,0 s de CPU, 535 MB de pico; modelo recortado 3,0 s, 0,7 s de CPU, 417 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q6_K ocupa 4,27 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) más overhead del runtime.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs consumer con 6-8 GB de VRAM o más, aunque no se confirma.
- ¿Cabe en GPU consumer? Probablemente sí en modelos con 8 GB o más de VRAM, pero no se indica oficialmente.
- Opciones de despliegue: llama.cpp (probado con build b11115 y `llama-cli`); compatible con endpoints según los tags del repositorio.
- Latencia y throughput: en CPU, 3,0 s para 120 pulsaciones con 0,7 s de CPU y 417 MB de pico en la prueba del autor; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-hu-en-GGUF | 5.154.909.738 | no disponible | Apache 2.0 + restricciones Gemma | GGUF Q6_K | Vocabulario recortado a hu/en, 4,27 GB |
| Animateus/gemma-4-E4B-GGUF | no disponible | no disponible | Apache 2.0 + restricciones Gemma | GGUF | Modelo completo sin recorte, 6,22 GB, misma imatrix |
| google/gemma-4-E4B | 5.154.909.738 | no disponible | Apache 2.0 + restricciones Gemma | safetensors (presumiblemente) | Checkpoint base original de Google |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni como asistente conversacional sin ajuste previo.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas no cubiertos: en polaco, la tasa de sugerencia idéntica cae al 15,2 % y los caracteres ahorrados bajan de 1,84 a 0,47.
- No incluye codificadores de visión ni de audio, por lo que no puede procesar imágenes ni audio.
- Riesgo de alucinación inherente a los modelos de lenguaje base; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 no exime de las restricciones adicionales de la familia Gemma: se aplican los Términos de uso de Gemma, la Política de uso prohibido y la Declaración de uso previsto, independientemente de quién redistribuya los pesos.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni respaldado por Google.
- La información sobre arquitectura interna, contexto y datos de entrenamiento no está disponible, lo que limita la evaluación técnica completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-hu-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio GGUF sin recorte: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
