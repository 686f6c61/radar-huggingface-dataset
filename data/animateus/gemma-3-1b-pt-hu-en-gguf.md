# Animateus/gemma-3-1b-pt-hu-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-hu-en-GGUF` es una version cuantizada en formato GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No es una version oficial de Google: se trata de una adaptacion orientada a la inferencia local con llama.cpp, en la que se ha recortado el vocabulario del modelo para conservar unicamente los tokens relevantes para hungaro e ingles estadounidense, reduciendo el numero de entradas del vocabulario de 262.144 a 90.856.

El modelo cuenta con 802.562.176 parametros (unos 802 millones) y se distribuye en dos cuantizaciones: Q6_K (0,80 GB) y Q5_K_M (0,64 GB), ambas generadas con una matriz de importancia (imatrix). El objetivo declarado es el de servir de motor de sugerencias de texto en dispositivo para el producto TypeSeer, por lo que prioriza un tamano reducido y un consumo de memoria bajo en CPU.

Su relevancia practica radica en que demuestra una tecnica de optimizacion poco habitual: el recorte del vocabulario de un modelo base para reducir el tamano del fichero y la huella de memoria, manteniendo el rendimiento en los idiomas objetivo (hungaro e ingles) a costa de degradar el resto. Es un checkpoint base (no ajustado a instrucciones), pensado para continuacion de texto sin formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, checkpoint base) |
| Parametros totales | 802.562.176 (aprox. 802 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | Hungaro e ingles estadounidense (vocabulario recortado para estos); otros idiomas funcionan con peor rendimiento |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva directamente de `google/gemma-3-1b-pt`, un checkpoint base de la familia Gemma 3 de Google con unos 802 millones de parametros. La arquitectura es de tipo transformer, sin datos adicionales sobre capas, atencion o composicion del dataset de entrenamiento original en la informacion disponible. El checkpoint no ha sido ajustado a instrucciones (no es instruction-tuned), por lo que no incorpora RLHF ni DPO en esta version.

La innovacion tecnica principal de esta publicacion es el recorte del vocabulario. El modelo original tiene 262.144 tokens y aproximadamente un tercio de sus parametros corresponden a la tabla de embeddings (`token_embd`). El autor conserva 90.856 tokens: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y las entradas correspondientes del tokenizador (incluidas las merges), renumerando los ids de token y remapeando los ids de tokens especiales. El resto de capas y pesos permanece sin cambios. El proceso se realizo con scripts propios de TypeSeer: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, recorte del vocabulario y cuantizacion a Q6_K con la misma matriz de importancia que `Animateus/gemma-3-1b-pt-GGUF`.

## Capacidades

- Generacion y continuacion de texto en formato base (raw text), sin formato de chat ni instrucciones.
- Soporte nativo para hungaro e ingles estadounidense con el vocabulario recortado.
- Capacidad residual para otros idiomas (por ejemplo, polaco), aunque las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes y el modelo las predice notablemente peor.
- Inferencia local en CPU y GPU mediante llama.cpp.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al ser un checkpoint base sin ajuste a instrucciones.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado): es el caso de uso principal para el que fue creado, integrado en TypeSeer. El modelo predice continuaciones de texto con una huella de memoria de 256 MB en pico (Q6_K) y 0,3 s de CPU para 120 pulsaciones, lo que lo hace apto para ejecutarse en equipos de usuario final.
- Autocompletado de teclado en aplicaciones de escritorio: al ser un modelo base pequeno y con contexto de continuacion, puede integrarse en un editor o campo de texto para sugerir la siguiente palabra o frase en hungaro o ingles.
- Prototipado rapido de generacion de texto en local: sirve para experimentar con llama.cpp y evaluar el comportamiento de un modelo base de ~800 M en tareas de continuacion sin necesidad de GPU dedicada.
- Investigacion sobre reduccion de vocabulario: util como referencia empirica para estudiar el impacto del recorte de vocabulario en el rendimiento multilingue, con mediciones publicadas de tokens coincidentes, sugerencias iguales y caracteres ahorrados.
- Generacion de texto en entornos con restricciones de memoria: el fichero Q5_K_M de 0,64 GB permite desplegar generacion de texto en dispositivos con poca RAM o en contenedores ligeros.
- Filtrado o completado de texto en pipelines de procesamiento de lenguaje natural en hungaro e ingles: puede usarse como etapa de continuacion o puntuacion de texto en aplicaciones donde no se requiere instruccion explicita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones propias de su prueba de continuacion de texto (longitud media, temperatura 0) comparando el modelo recortado con el completo `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| hu | si | 100,0% | 82,9% | 0,67 → 0,68 | 24,7% → 24,2% |
| en | si | 97,6% | 76,2% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 15,4% | 1,27 → 0,40 | 35,9% → 13,5% |

Para Q5_K_M:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| hu | si | 100,0% | 53,1% | 0,67 → 0,67 | 24,7% → 24,2% |
| en | si | 97,6% | 59,1% | 2,26 → 2,26 | 55,3% → 54,8% |
| pl | no | 0,0% | 14,9% | 1,27 → 0,38 | 35,9% → 12,8% |

Medicion de recursos con 120 pulsaciones: version completa 1,8 s, 0,6 s de CPU y 334 MB de pico; version recortada 1,7 s, 0,3 s de CPU y 256 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,80 GB para Q6_K y 0,64 GB para Q5_K_M, mas la memoria de contexto y el overhead de llama.cpp.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-3-1b-pt-hu-en-GGUF:Q5_K_M`); al ser GGUF, es compatible con el ecosistema llama.cpp (llama-server, Ollama, etc.), aunque la model card solo documenta llama.cpp.
- Latencia y throughput estimados: en CPU, 120 pulsaciones en 1,7 s con 0,3 s de CPU y 256 MB de pico (Q6_K) segun las mediciones del autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-hu-en-GGUF` | 802 M | no disponible | Mediciones propias de continuacion (ver tabla) | Gemma Terms of Use | Hugging Face (GGUF) |
| `Animateus/gemma-3-1b-pt-GGUF` | 802 M (vocabulario completo, 262.144 tokens) | no disponible | Referencia completa usada en las mediciones | Gemma Terms of Use | Hugging Face (GGUF) |
| `google/gemma-3-1b-pt` | 802 M | no disponible | Checkpoint base original de Google | Gemma Terms of Use | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base (no instruction-tuned): no debe usarse con formato de chat ni instrucciones; hay que alimentarlo con texto sin formato para continuacion.
- El recorte del vocabulario degrada notablemente el rendimiento en idiomas distintos del hungaro y el ingles: en polaco, los caracteres ahorrados caen de 1,27 a 0,40 y la primera palabra correcta de 35,9% a 13,5% (Q6_K).
- El modelo puede presentar sesgos y alucinaciones propios de un modelo base pequeno de ~800 M; no se documentan evaluaciones de sesgo ni de seguridad.
- Restricciones de licencia: uso sujeto a las Gemma Terms of Use y a la Gemma Prohibited Use Policy de Google; es necesario revisar las restricciones de la seccion 3.2 antes de un uso comercial.
- No es una publicacion oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- No se documenta la longitud de contexto soportada en la informacion proporcionada.
- El vocabulario recortado implica que palabras de otros idiomas se representan con tokens mas cortos o bytes, lo que puede afectar a la calidad de la tokenizacion y de la generacion.
- Las cuantizaciones Q6_K y Q5_K_M estan optimizadas para el caso de uso de autocompletado de TypeSeer; no se garantiza su comportamiento en otras tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-hu-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version GGUF de referencia (vocabulario completo): https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
