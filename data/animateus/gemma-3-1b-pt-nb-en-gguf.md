# Animateus/gemma-3-1b-pt-nb-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-nb-en-GGUF` es una conversion a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptacion del checkpoint original en la que se ha recortado el vocabulario del tokenizador para conservar unicamente los tokens utilizados en noruego bokmal y en ingles estadounidense. El resultado es un fichero de 0,80 GB frente a los 1,01 GB de la version completa, lo que reduce el uso de memoria y acelera la inferencia en dispositivos de bajos recursos.

El modelo conserva intactas las capas y los pesos del checkpoint original de Google: solo se eliminan filas de la matriz `token_embd` y las entradas correspondientes del tokenizador, reasignando los identificadores de token. El objetivo declarado es servir de motor de sugerencias de texto en dispositivo para el producto TypeSeer, de ahi que el recorte se limite a dos idiomas y que las mediciones publicadas se centren en latencia y memoria en CPU.

Por su naturaleza (modelo base, no ajustado a instrucciones) y su tamano reducido (803.937.664 parametros), esta pensado para continuacion de texto y tareas de autocompletado, no para dialogos con formato de chat ni para razonamiento complejo. Es relevante para quien necesite un modelo de generacion de texto muy ligero, ejecutable en CPU, con licencia Gemma y un vocabulario optimizado para noruego e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), segun el checkpoint base `google/gemma-3-1b-pt` |
| Parametros totales | 803.937.664 (checkpoint base en safetensors); el fichero GGUF recortado reduce el numero efectivo al eliminar filas de embedding |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Noruego bokmal e ingles estadounidense (vocabulario recortado); otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use (uso sujeto a la Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp); el modelo base original esta en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint `google/gemma-3-1b-pt` de Google: un transformer decoder-only de aproximadamente 804 millones de parametros, con embeddings de tokens de gran tamano (alrededor de un tercio de los parametros del modelo original corresponden a la tabla `token_embd`). No se ha realizado ningun entrenamiento adicional ni ajuste fino: los pesos de las capas son identicos a los del checkpoint original.

La unica modificacion es el recorte del vocabulario. El tokenizador original de Gemma 3 dispone de 262.144 tokens; en esta version se conservan 92.050. Los criterios de conservacion fueron: todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para reconstruir esos tokens con el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas restantes de `token_embd` y las entradas y merges correspondientes del tokenizador, renumerando los identificadores y remapeando los tokens especiales. El proceso se realizo con los scripts propios de TypeSeer: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115), recorte y cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

## Capacidades

- Generacion y continuacion de texto en noruego bokmal e ingles, en modo base (sin formato de chat).
- Autocompletado y sugerencias de texto en dispositivo, el caso de uso para el que fue creado.
- Manejo de otros idiomas de forma degradada: las palabras ausentes del vocabulario se reconstruyen con tokens mas cortos o bytes, con peor prediccion.
- No dispone de ajuste a instrucciones, tool calling, modo thinking, vision ni audio en esta variante.
- Capacidades multilingues limitadas al par noruego-ingles por el recorte del vocabulario.

## Casos de uso

- Autocompletado en teclados moviles y editores: el modelo esta disenado para sugerir continuaciones de texto en noruego e ingles con baja latencia (1,2 s para 120 pulsaciones segun las mediciones del autor) y bajo consumo de memoria (258 MB de pico), lo que lo hace viable en dispositivos.
- Sugerencias de texto en aplicaciones de escritorio: integrable mediante llama.cpp en herramientas de escritura que necesiten prediccion local sin conexion.
- Procesamiento de texto en local para privacidad: al ejecutarse en CPU y sin llamadas a servicios externos, es adecuado para entornos donde los datos no pueden salir del dispositivo.
- Generacion de texto de relleno o borradores en noruego e ingles: util para plantillas, resumenes sencillos o completar campos en formularios.
- Filtrado y clasificacion ligera de texto: al ser un modelo base, puede usarse para puntuar continuaciones o como componente de sistemas de recuperacion, aunque con limitaciones.
- Prototipado y experimentacion con llama.cpp: sirve como banco de pruebas de bajo coste para pipelines de inferencia en CPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de su prueba de continuacion de texto, comparando el modelo recortado con la version completa:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| nb | si | 100,0% | 76,2% | 1,46 → 1,46 | 38,1% → 38,1% |
| en | si | 97,6% | 76,3% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 14,4% | 1,27 → 0,37 | 35,9% → 13,4% |

Mediciones de rendimiento en 120 pulsaciones: version completa 1,8 s de tiempo total, 0,8 s de CPU y 343 MB de pico de memoria; version recortada 1,2 s, 0,4 s de CPU y 258 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 0,80 GB; en CPU el pico medido es de 258 MB durante la prueba de continuacion, por lo que cabe en practicamente cualquier equipo.
- GPU recomendadas: no requiere GPU; esta pensado para ejecucion en CPU. Cualquier GPU consumer con al menos 1 GB de memoria libre puede cargarlo, aunque no se han publicado cifras de rendimiento en GPU.
- Cabe en GPU consumer: si, en cualquier modelo con memoria suficiente para el fichero (0,8 GB) y el contexto.
- Opciones de despliegue: llama.cpp (probado con la build b11115); tambien compatible con otros runners que lean GGUF.
- Latencia y throughput: 1,2 s para 120 pulsaciones en la prueba del autor (0,4 s de CPU); no se han publicado cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-nb-en-GGUF | 803.937.664 (vocabulario recortado) | no disponible | Q6_K | Gemma Terms of Use | Hugging Face |
| Animateus/gemma-3-1b-pt-GGUF | 803.937.664 (vocabulario completo) | no disponible | GGUF (varias) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-pt | 803.937.664 | no disponible | safetensors (bf16) | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no debe usarse con formato de chat ni esperar respuestas a ordenes; hay que alimentarlo con texto en bruto para continuar.
- El recorte del vocabulario degrada notablemente el rendimiento en idiomas distintos del noruego y el ingles: en polaco la primera palabra correcta cae del 35,9% al 13,4%.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un modelo de 800 millones de parametros sin ajuste.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy; es necesario revisarlas antes de un uso comercial.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre sesgos especificos del checkpoint base.
- Al reasignarse los identificadores de token, no es compatible directamente con tokenizadores o herramientas que asuman el vocabulario original de Gemma 3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-nb-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version GGUF completa: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
