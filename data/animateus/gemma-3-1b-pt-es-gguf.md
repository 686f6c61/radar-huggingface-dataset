# Animateus/gemma-3-1b-pt-es-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-es-GGUF` es una cuantización GGUF en Q6_K y Q5_K_M del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No es una versión oficial de Google: se trata de una derivación comunitaria pensada para el motor de sugerencias de texto en dispositivo TypeSeer. El cambio principal respecto al original es una poda agresiva del vocabulario: de 262.144 tokens se conservan 54.144, lo que reduce el tamaño del fichero de 1,01 GB a 0,75 GB en Q6_K.

El modelo tiene 760.269.952 parámetros (aproximadamente 760 millones) y es un checkpoint base, no ajustado por instrucciones, por lo que debe usarse con continuación de texto en bruto y no con plantillas de chat. La poda del vocabulario se hizo conservando los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Los identificadores de token se renumeran y los identificadores de tokens especiales se reasignan.

La relevancia de esta ficha es doble: por un lado, muestra una técnica poco habitual de compresión de modelos pequeños mediante reducción del vocabulario; por otro, documenta con mediciones propias el coste en calidad que esa poda introduce en idiomas distintos del español, dato útil para cualquiera que considere aplicar la misma técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), checkpoint base |
| Parametros totales | 760.269.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | no disponibles en metadatos; el vocabulario esta podado para espanol, el resto de idiomas funciona con peor calidad |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) |

Detalles adicionales de los ficheros:

| Fichero | Cuantizacion | Tamano | SHA-256 |
|---|---|---|---|
| `gemma-3-1b-pt-es.Q6_K.gguf` | Q6_K, importance-weighted | 0,75 GB | `45481e588951c74a60e4ec310ff4cc09dd6675fbd701769da8eec6c149a2aea8` |
| `gemma-3-1b-pt-es.Q5_K_M.gguf` | Q5_K_M, importance-weighted | 0,59 GB | `9d27379865f992fd1330ae1b96a2995df6afb57fa61772228a5a74b467e22e62` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 en su variante más pequeña (1B) y en versión preentrenada (pt), sin ajuste por instrucciones. No se ha realizado ningún reentrenamiento ni fine-tuning: las capas y los pesos son idénticos a los del checkpoint original. El proceso fue convertir a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), podar el vocabulario, y cuantizar a Q6_K usando la misma matriz de importancia (imatrix) que `Animateus/gemma-3-1b-pt-GGUF`. El fichero Q5_K_M se cuantizó desde el mismo modelo bf16 podado y con la misma imatrix.

La innovación técnica es la poda del vocabulario. El vocabulario original de `gemma-3-1b-pt` tiene 262.144 tokens y aproximadamente un tercio de los parámetros del modelo corresponde a la tabla de embeddings, con una fila por token. Al conservar solo 54.144 tokens se eliminan las filas correspondientes de `token_embd` y las entradas equivalentes del tokenizador (incluidos los merges cuando existen), con renumeración de identificadores. La selección de tokens conservados se hizo con scripts propios de TypeSeer. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto por continuación (modelo base, sin formato de chat).
- Sugerencia y autocompletado de texto en español, que es el caso de uso declarado por el autor.
- Funcionamiento en dispositivo con presupuesto de memoria reducido (242 MB de pico con Q6_K en la prueba de 120 pulsaciones de tecla).
- Multilingüe degradado: el texto en otros idiomas sigue funcionando porque las palabras ausentes del vocabulario se deletrean con tokens más cortos o bytes, pero el modelo las predice notablemente peor.
- No hay información disponible sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento, visión ni audio en la información proporcionada.

## Casos de uso

- Autocompletado y sugerencias de texto en escritorio o móvil: es el uso para el que se creó el modelo, integrado en TypeSeer. Con Q6_K el pico de memoria medido es de 242 MB y el tiempo de 120 pulsaciones es de 2,1 s (0,3 s de CPU), lo que permite ejecutarlo en dispositivos sin GPU dedicada.
- Predicción de siguiente palabra en editores de texto en español: el autor mide un 44,9% de acierto en la primera palabra con la versión podada frente al 45,5% del modelo completo, con una ganancia de 1,79 caracteres ahorrados por posición frente a 1,75 del completo.
- Aplicaciones de teclado predictivo con restricciones de tamaño de paquete: Q5_K_M ocupa 0,59 GB, un 20% menos que Q6_K, y según las mediciones de TypeSeer no pierde caracteres ahorrados en sus idiomas (1,77 frente a 1,75 del modelo completo en español).
- Prototipado de modelos de lenguaje en local con llama.cpp: sirve para experimentar con generación de texto en CPU usando `llama-cli -hf Animateus/gemma-3-1b-pt-es-GGUF:Q5_K_M`.
- Investigación sobre compresión de vocabularios: el repositorio incluye mediciones comparativas entre el modelo completo y el podado, útiles para estudiar el compromiso entre tamaño del vocabulario y calidad por idioma.
- Evaluación de la degradación multilingüe: permite cuantificar cuánto pierde un modelo podado para un idioma concreto cuando se le consulta en otro (en inglés, solo el 9,6% de las líneas se tokenizan igual y el acierto de sugerencia baja al 43,4% con Q6_K).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones propias del test de continuación de texto de TypeSeer (longitud media, temperatura 0), comparando con el modelo completo `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Podado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → podado | Primera palabra correcta, completo → podado |
|---|---|---|---|---|---|
| es | sí | 100,0% | 92,3% | 1,75 → 1,79 | 45,5% → 44,9% |
| en | no | 9,6% | 43,4% | 2,26 → 2,08 | 55,3% → 51,8% |

Con Q5_K_M, comparado con el mismo modelo completo:

| Idioma | Podado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → podado | Primera palabra correcta, completo → podado |
|---|---|---|---|---|---|
| es | sí | 100,0% | 66,1% | 1,75 → 1,77 | 45,5% → 44,7% |
| en | no | 9,6% | 34,8% | 2,26 → 2,01 | 55,3% → 50,8% |

Coste medido en 120 pulsaciones de tecla: modelo completo 1,9 s, 0,6 s de CPU y 334 MB de pico; versión podada 2,1 s, 0,3 s de CPU y 242 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,75 GB para Q6_K y 0,59 GB para Q5_K_M en disco; el pico de memoria medido en la prueba de TypeSeer es de 242 MB con Q6_K, lo que incluye el contexto de trabajo de la aplicación.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en cualquier GPU consumer con más de 1 GB de VRAM libre, y está diseñado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 1 GB de VRAM (por ejemplo, GTX 1050, RTX 3050, RTX 4060 o superiores), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con `llama-cli -hf Animateus/gemma-3-1b-pt-es-GGUF:Q5_K_M`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detalla en la información disponible. No hay datos sobre vLLM, Ollama o TGI.
- Latencia y throughput estimados: 2,1 s para 120 pulsaciones de tecla con Q6_K (0,3 s de CPU) en el test del autor; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-es-GGUF` (este) | 760.269.952, vocabulario de 54.144 tokens | no disponible | 44,9% primera palabra correcta en es (test TypeSeer) | gemma | GGUF Q6_K y Q5_K_M, 0,75 GB y 0,59 GB |
| `Animateus/gemma-3-1b-pt-GGUF` | 760.269.952, vocabulario completo de 262.144 tokens | no disponible | 45,5% primera palabra correcta en es; 55,3% en en | gemma | GGUF, 1,01 GB en Q6_K |
| `google/gemma-3-1b-pt` (original) | 760.269.952 | no disponible | no disponible en la información proporcionada | gemma | Pesos originales en Hugging Face |

La comparativa relevante es con el modelo completo del mismo autor: la versión podada reduce el tamaño un 26% en Q6_K (0,75 GB frente a 1,01 GB) a cambio de una pérdida mínima en español (0,6 puntos porcentuales en primera palabra correcta) y una pérdida considerable en inglés (3,5 puntos porcentuales y solo un 9,6% de líneas tokenizadas igual). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no responde bien a instrucciones en formato de chat, hay que alimentarlo con texto en bruto para continuar.
- La poda del vocabulario degrada notablemente el rendimiento en idiomas distintos del español. En inglés, solo el 9,6% de las líneas de test se tokenizan igual que con el modelo completo y el acierto de sugerencia cae al 43,4% con Q6_K y al 34,8% con Q5_K_M.
- Riesgo de alucinación propio de un modelo de 760 millones de parámetros sin ajuste por instrucciones; no hay mediciones de este aspecto en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: el uso de los pesos está sujeto a los Gemma Terms of Use, incluida la Sección 3.2 y la Gemma Prohibited Use Policy. Es obligatorio cumplir esas restricciones para uso comercial.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado, respaldado ni patrocinado por Google.
- El repositorio tiene 117 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No hay información disponible sobre la longitud de contexto soportada, los idiomas oficialmente declarados ni el rendimiento en tareas de razonamiento, código o matemáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-es-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Repositorio GGUF de referencia del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
