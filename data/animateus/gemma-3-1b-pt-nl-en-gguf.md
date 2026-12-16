# Animateus/gemma-3-1b-pt-nl-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-nl-en-GGUF` es una cuantizacion en GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No es una version oficial de Google: se trata de una derivacion comunitaria pensada para el motor de sugerencias de texto en dispositivo de TypeSeer.

La particularidad principal es que el vocabulario original de 262.144 tokens se ha recortado a 93.587, conservando solo los tokens relevantes para neerlandes e ingles estadounidense, mas los tokens de control, byte y ASCII imprimible. Como aproximadamente un tercio de los parametros de un modelo de 1B reside en la matriz de embeddings, el recorte reduce el peso del fichero de 1,01 GB a 0,80 GB en Q6_K. El resto de la arquitectura y los pesos permanece inalterado.

El modelo tiene 805.708.288 parametros y se distribuye en dos cuantizaciones (Q6_K y Q5_K_M), ambas con matriz de importancia (imatrix) compartida con la version completa de Animateus. Es relevante para quienes necesitan un modelo de continuacion de texto muy ligero, ejecutable en CPU, con huella de memoria reducida y buen comportamiento en neerlandes e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, checkpoint base `google/gemma-3-1b-pt`) |
| Parametros totales | 805.708.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | Neerlandes e ingles estadounidense (vocabulario recortado para ellos); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 en su variante base (no instruction-tuned) de aproximadamente 1B de parametros. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al ser un checkpoint `-pt` (pre-trained), no incorpora ajuste de instrucciones.

La modificacion respecto al original consiste en un recorte de vocabulario: de los 262.144 tokens originales se conservan 93.587. Se mantienen todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas equivalentes del tokenizer (incluidos merges cuando existen), renumerando los ids y remapeando los ids de tokens especiales. El proceso se hizo con scripts propios de TypeSeer: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorte y cuantizacion a Q6_K con la misma imatrix que `Animateus/gemma-3-1b-pt-GGUF`. Q5_K_M se cuantiza desde el mismo modelo bf16 recortado con la misma imatrix.

## Capacidades

- Generacion y continuacion de texto en modo base: el modelo espera texto plano y lo continua; no esta disenado para instrucciones con formato de chat.
- Buen comportamiento en neerlandes e ingles estadounidense, con vocabulario optimizado para ambos.
- Soporte degradado de otros idiomas: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, con perdida medible de calidad.
- No dispone de tool calling, function calling, modo thinking ni capacidades de vision o audio en esta variante.
- No es un modelo de agentes ni de razonamiento multi-paso: es un checkpoint base de 1B orientado a continuacion de texto.
- Ejecutable en CPU y GPU mediante llama.cpp, con soporte de cuantizacion K-quants e imatrix.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado): es el caso de uso original de TypeSeer; el modelo predice continuaciones cortas con latencia baja en CPU (0,4 s de CPU y 257 MB de pico para 120 pulsaciones en la version recortada Q6_K).
- Autocompletado en editores y formularios para usuarios neerlandeses o angloparlantes: el vocabulario recortado mantiene el 100,0% de los tokens identicos en neerlandes y el 97,6% en ingles respecto al modelo completo, con caracteres ahorrados practicamente identicos (1,81 y 2,26-2,29).
- Prototipado rapido de modelos de lenguaje en local: al ocupar 0,64-0,80 GB, permite experimentar con generacion de texto en portatiles sin GPU dedicada mediante llama.cpp.
- Generacion de texto en entornos con memoria muy limitada (edge, Raspberry Pi, moviles): el recorte de embeddings reduce el pico de memoria de 335 MB a 257 MB en la prueba de 120 pulsaciones.
- Filtrado o puntuacion de texto en pipelines ligeros: el modelo puede usarse para continuar o completar fragmentos en tareas de procesamiento de lenguaje natural de bajo coste.
- Base para ajuste fino posterior en neerlandes o ingles: al ser un checkpoint base con vocabulario reducido, sirve como punto de partida para fine-tuning especifico de dominio con menor huella de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones propias de TypeSeer en su prueba de continuacion de texto (longitud media, temperatura 0), comparando con `Animateus/gemma-3-1b-pt-GGUF` completo:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nl | si | 100,0% | 92,8% | 1,81 → 1,81 | 47,9% → 48,0% |
| en | si | 97,6% | 76,4% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 16,4% | 1,27 → 0,46 | 35,9% → 16,6% |

Para Q5_K_M frente al modelo completo:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nl | si | 100,0% | 64,3% | 1,81 → 1,79 | 47,9% → 46,7% |
| en | si | 97,6% | 59,1% | 2,26 → 2,26 | 55,3% → 54,8% |
| pl | no | 0,0% | 15,6% | 1,27 → 0,47 | 35,9% → 16,5% |

Rendimiento medido en 120 pulsaciones: version completa 1,5 s y 0,7 s de CPU con 335 MB de pico; version recortada 1,1 s y 0,4 s de CPU con 257 MB de pico.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,64 GB (Q5_K_M) y 0,80 GB (Q6_K) solo para los pesos; el pico medido en CPU con la version recortada Q6_K fue de 257 MB en la prueba de continuacion (el fichero en disco ocupa 0,80 GB).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer con 1-2 GB de VRAM libre es suficiente (por ejemplo, GTX 1050, RTX 3050 o superiores); tambien cabe en A100, H100 y similares sin aprovecharlos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (CLI con `llama-cli -hf ...`, servidor y bindings), y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros).
- Latencia y throughput estimados: en la prueba de TypeSeer, 120 pulsaciones en 1,1 s con 0,4 s de CPU para la version recortada Q6_K; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-nl-en-GGUF` (este) | 805,7 M | no disponible | Bueno en nl/en; degradado en otros idiomas (pl: 16,6% primera palabra correcta) | Gemma Terms of Use | GGUF Q6_K y Q5_K_M, 0,80/0,64 GB |
| `Animateus/gemma-3-1b-pt-GGUF` | ~1B (vocabulario completo 262.144) | no disponible | Mejor en idiomas no recortados; mismo rendimiento en nl/en | Gemma Terms of Use | GGUF, 1,01 GB en Q6_K |
| `google/gemma-3-1b-pt` (original) | ~1B | no disponible | Referencia completa multilingue | Gemma Terms of Use | safetensors en Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint base (no instruction-tuned): no debe usarse con prompts de chat ni instrucciones; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada seriamente el rendimiento en idiomas distintos del neerlandes y el ingles: en polaco la tasa de primera palabra correcta cae del 35,9% al 16,6% y los caracteres ahorrados de 1,27 a 0,46.
- Riesgo de alucinacion propio de un modelo base de 1B sin ajuste de instrucciones ni RLHF.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- Restricciones de licencia: sujeto a Gemma Terms of Use y a la Gemma Prohibited Use Policy (seccion 3.2); hay que revisar ambos documentos antes de uso comercial.
- El contexto maximo no se documenta en la informacion disponible; conviene verificarlo en la configuracion del modelo original antes de usarlo en produccion.
- Los ids de tokens estan renumerados y los tokens especiales remapeados: cualquier integracion que asuma los ids originales de Gemma 3 fallara.
- Los datos de rendimiento proceden de una unica prueba interna de TypeSeer (continuacion de texto) y no de benchmarks estandar; la extrapolacion a otras tareas no esta validada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-nl-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
