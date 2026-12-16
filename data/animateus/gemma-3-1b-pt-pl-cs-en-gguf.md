# Animateus/gemma-3-1b-pt-pl-cs-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pl-cs-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No es una version oficial de Google: se trata de un derivado comunitario pensado para el motor de sugerencias de texto en dispositivo de TypeSeer. El cambio principal respecto al modelo original es un recorte del vocabulario: de los 262.144 tokens del tokenizer original se conservan 105.514, seleccionados para cubrir polaco, checo e ingles (britanico y americano), lo que reduce el peso del archivo al eliminar filas de la matriz de embeddings `token_embd`.

El modelo base tiene 819.448.192 parametros y arquitectura Gemma 3 de tipo transformer denso. Al ser un checkpoint base (no instruction-tuned), no esta disenado para seguir instrucciones en formato chat, sino para continuar texto a partir de un prefijo. Su relevancia practica radica en el ahorro de memoria y de tiempo de CPU en inferencia local: segun las mediciones del autor, el archivo Q6_K pesa 0,82 GB frente a 1,01 GB del GGUF sin recortar, y el Q5_K_M pesa 0,66 GB.

Se distribuyen dos cuantizaciones (Q6_K y Q5_K_M) generadas con matriz de importancia (imatrix) y orientadas a llama.cpp. La licencia es la Gemma Terms of Use, con las restricciones de uso de la seccion 3.2 y la Gemma Prohibited Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3, checkpoint base) |
| Parametros totales | 819.448.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (imatrix), Q5_K_M (imatrix) |
| Idiomas soportados | Polaco, checo e ingles (britanico y americano) en el vocabulario recortado; otros idiomas funcionan con peor rendimiento |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-1b-pt`, un transformer denso de 819 millones de parametros. Aproximadamente un tercio de los parametros corresponde a la tabla de embeddings, con una fila por token del vocabulario original (262.144 tokens). El proceso de adaptacion consistio en convertir el checkpoint a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recortar el vocabulario y cuantizar con la misma matriz de importancia empleada en `Animateus/gemma-3-1b-pt-GGUF`.

El recorte conserva 105.514 tokens: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens con el tokenizer, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y las entradas correspondientes del tokenizer (incluidos los merges cuando existen); los ids de token se renumeran y los ids de tokens especiales se reasignan. El resto de capas y pesos permanece sin cambios. No se dispone de datos sobre el entrenamiento original del checkpoint base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto por continuacion de prefijo (modelo base, no instruction-tuned).
- Sugerencia de texto en dispositivo para polaco, checo e ingles, con vocabulario optimizado para esos idiomas.
- Inferencia en CPU y GPU mediante llama.cpp, con bajo consumo de memoria.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No dispone de soporte documentado de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Autocompletado y sugerencias de texto en escritorio o movil: el modelo esta disenado para el motor TypeSeer, que sugiere continuaciones de texto en polaco, checo e ingles; su tamano (0,66-0,82 GB) y su consumo de CPU (0,4-0,7 s para 120 pulsaciones) lo hacen viable en dispositivo.
- Teclados predictivos y editores de texto: la ventana de vocabulario reducida acelera la tokenizacion y reduce la memoria, lo que encaja en entornos con recursos limitados.
- Prototipado rapido de generacion de texto en llama.cpp: permite probar un modelo Gemma 3 de 1B en portatiles sin GPU dedicada usando `llama-cli`.
- Filtrado y continuacion de texto en pipelines de datos en polaco o checo: al ser un modelo base, puede usarse para completar frases o generar variantes en procesos por lotes.
- Evaluacion comparativa de tecnicas de recorte de vocabulario: el repositorio incluye mediciones de acierto de tokenizacion y caracteres ahorrados que sirven como referencia para experimentos similares.
- Inferencia en entornos embebidos o edge con presupuesto de memoria estricto: el archivo Q5_K_M de 0,66 GB y un pico de 269 MB medido en el caso de prueba del autor permiten despliegues con RAM muy limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones propias de continuacion de texto comparando el modelo recortado con el GGUF completo de Animateus:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | si | 100,0% | 93,3% | 1,27 → 1,26 | 35,9% → 35,9% |
| cs | si | 100,0% | 90,3% | 1,01 → 1,01 | 32,9% → 33,0% |
| en | si | 100,0% | 76,8% | 2,26 → 2,29 | 55,3% → 55,2% |
| de | no | 0,0% | 28,3% | 1,82 → 1,18 | 50,4% → 37,1% |

Mediciones para Q5_K_M frente al mismo modelo completo:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | si | 100,0% | 66,4% | 1,27 → 1,32 | 35,9% → 36,3% |
| cs | si | 100,0% | 59,4% | 1,01 → 0,98 | 32,9% → 31,9% |
| en | si | 100,0% | 59,5% | 2,26 → 2,26 | 55,3% → 54,8% |
| de | no | 0,0% | 20,6% | 1,82 → 1,13 | 50,4% → 36,7% |

Coste medido en la prueba de 120 pulsaciones: modelo completo 2,6 s y 0,7 s de CPU con pico de 335 MB; modelo recortado 2,3 s y 0,4 s de CPU con pico de 269 MB.

## Requisitos de hardware

- VRAM/RAM estimada: 0,82 GB para Q6_K y 0,66 GB para Q5_K_M en disco; el pico de memoria medido en CPU durante la prueba del autor es de 269 MB para el modelo recortado.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 1-2 GB de VRAM libre es suficiente (por ejemplo, GTX 1050, RTX 3050, RTX 4090), y tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 1 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Animateus/gemma-3-1b-pt-pl-cs-en-GGUF:Q5_K_M`), y por el formato GGUF, cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). No hay datos sobre soporte en vLLM o TGI.
- Latencia y throughput: 120 pulsaciones en 2,3 s con 0,4 s de CPU para el Q6_K recortado en la prueba del autor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-pl-cs-en-GGUF` (este) | 819.448.192 | no disponible | Gemma Terms of Use | GGUF, Q6_K y Q5_K_M |
| `google/gemma-3-1b-pt` | ~1B (checkpoint original) | no disponible | Gemma Terms of Use | safetensors en Hugging Face |
| `Animateus/gemma-3-1b-pt-GGUF` | mismo modelo base, vocabulario completo (262.144 tokens) | no disponible | Gemma Terms of Use | GGUF, 1,01 GB en Q6_K |

La diferencia clave frente al checkpoint original y al GGUF sin recortar es el vocabulario reducido a 105.514 tokens, que reduce el tamano del archivo y la memoria de inferencia a costa de peor rendimiento en idiomas fuera de polaco, checo e ingles.

## Limitaciones y advertencias

- Es un checkpoint base: no sigue instrucciones en formato chat; debe usarse con texto plano para continuar.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas no cubiertos: en aleman, el 0,0% de las lineas se tokenizan igual y la tasa de primera palabra correcta cae del 50,4% al 37,1% en Q6_K.
- No es una publicacion oficial de Google; "Gemma" es marca registrada de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- La licencia Gemma Terms of Use impone restricciones de uso (seccion 3.2) y la Gemma Prohibited Use Policy; es necesario revisarlas antes de un uso comercial.
- Riesgo de alucinacion propio de un modelo base de 1B sin ajuste por instrucciones; no se han publicado evaluaciones de sesgo ni de seguridad.
- No hay informacion sobre la longitud de contexto soportada.
- El rendimiento en Q5_K_M baja la coincidencia de sugerencia respecto a Q6_K (por ejemplo, 66,4% frente a 93,3% en polaco), aunque los caracteres ahorrados se mantienen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pl-cs-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF sin recortar del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
