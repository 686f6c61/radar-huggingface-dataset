# Animateus/gemma-4-E4B-de-fr-it-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-de-fr-it-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion a formato llama.cpp con una modificacion sustancial: el vocabulario original de 262.144 tokens se ha recortado a 105.320, eliminando las filas de las tablas de embeddings asociadas a tokens que no aparecen con frecuencia suficiente en textos en aleman, frances, italiano e ingles americano. El resultado es un fichero Q6_K de 4,50 GB frente a los 6,22 GB de la conversion completa del mismo autor.

El modelo conserva la arquitectura, las capas y los pesos del checkpoint original de Google; solo se han eliminado filas de `token_embd` y `per_layer_token_embd`, se han renumerado los identificadores de token y se han remapeado los tokens especiales. Los codificadores de audio y vision no estan incluidos. El objetivo declarado es el uso en el motor de sugerencias de texto en dispositivo TypeSeer, donde el ahorro de memoria y de tiempo de CPU es critico.

Con 5.430.428.202 parametros totales segun los safetensors del modelo base, es un modelo de tamano medio pensado para inferencia local. Su relevancia practica esta en demostrar una tecnica de compresion por recorte de vocabulario que mantiene la calidad en los idiomas objetivo (entre el 72% y el 95% de sugerencias identicas) pero degrada fuertemente el rendimiento en idiomas no cubiertos, como el polaco, donde el ahorro de caracteres cae de 1,84 a 0,45.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B), cuantizada a GGUF Q6_K |
| Parametros totales | 5.430.428.202 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia ponderada, con importance matrix) |
| Idiomas soportados | Aleman, frances, italiano e ingles americano (vocabulario recortado); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con restricciones adicionales de uso de la familia Gemma |
| Formato de pesos | GGUF (llama.cpp), fichero unico de 4,50 GB |
| Vocabulario | 105.320 tokens (frente a 262.144 del original) |
| SHA-256 | `0cd02a32b2b0bbea9488641bf0614b96c8975e22879583a27c26214aa991b617` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B` es un transformer de Google del que no se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO. Lo que si se documenta es el proceso de transformacion aplicado por Animateus: conversion del checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorte del vocabulario y cuantizacion a Q6_K usando la misma importance matrix que la version completa `Animateus/gemma-4-E4B-GGUF`.

El recorte del vocabulario es la innovacion tecnica central. Se conservaron todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos con el tokenizer, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes del tokenizer y las fusiones (merges) cuando existian. Los identificadores de token se renumeraron y los especiales se remapearon. Las capas y el resto de pesos permanecen intactos.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no instruction-tuned): se le debe alimentar con texto sin formato para continuar, no con instrucciones en formato de chat.
- Continuacion de texto y sugerencias de escritura en dispositivo, que es el caso de uso para el que fue recortado.
- Cobertura linguistica efectiva en aleman, frances, italiano e ingles americano.
- Funcionamiento degradado en otros idiomas: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes, con peor prediccion.
- Inferencia local en CPU y GPU mediante llama.cpp.
- No incluye codificadores de vision ni de audio.
- No se documenta soporte de tool calling, function calling, modo de razonamiento ni capacidades de agente.

## Casos de uso

- Sugerencias de texto en dispositivo: es el proposito declarado; el modelo predice continuaciones de teclado con un consumo medido de 431 MB de pico y 0,6 s de CPU en una prueba de 120 pulsaciones, lo que lo hace viable en hardware modesto.
- Autocompletado en editores y navegadores para usuarios de aleman, frances, italiano o ingles: el recorte de vocabulario reduce el peso del fichero sin perdida practica en estos idiomas (entre el 72,1% y el 94,8% de sugerencias identicas a la version completa).
- Prototipado rapido de generacion de texto en local: al ser un GGUF de 4,5 GB, se puede probar con `llama-cli` en un portatil sin infraestructura de servidor.
- Aplicaciones de escritura asistida multilingue limitadas a los cuatro idiomas cubiertos, donde el ahorro de memoria importa mas que la cobertura linguistica amplia.
- Investigacion sobre compresion de vocabularios: sirve como referencia empirica de como afecta el recorte de tokens a la calidad por idioma, con mediciones comparativas publicadas.
- Despliegue en entornos con restricciones de memoria (dispositivos embebidos, moviles, contenedores pequenos) donde un modelo de 6,22 GB no cabria pero uno de 4,50 GB si.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de su prueba de continuacion de texto en TypeSeer (longitud media, temperatura 0), comparando la version completa con la recortada:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| de | si | 100,0% | 83,0% | 2,26 → 2,27 | 53,2% → 53,2% |
| fr | si | 100,0% | 94,4% | 2,07 → 2,08 | 49,7% → 49,9% |
| it | si | 100,0% | 94,8% | 2,10 → 2,10 | 50,3% → 50,7% |
| en | si | 97,6% | 72,1% | 2,36 → 2,38 | 56,6% → 56,4% |
| pl | no | 0,0% | 16,1% | 1,84 → 0,45 | 42,8% → 16,7% |

Mediciones de rendimiento en 120 pulsaciones: version completa 3,7 s, 1,1 s de CPU y 534 MB de pico; version recortada 2,9 s, 0,6 s de CPU y 431 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 4,50 GB; con overhead de contexto y cache KV, el consumo real sera superior, aunque no se publica una cifra exacta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, un fichero de 4,50 GB entra en tarjetas con 6-8 GB de VRAM o mas, aunque el contexto adicional consume memoria extra.
- Despliegue: llama.cpp (probado con `llama-cli` y `-hf`); al ser GGUF tambien es compatible con otros runners basados en llama.cpp como Ollama o servidores compatibles con endpoints.
- Latencia y throughput: el autor reporta 2,9 s para 120 pulsaciones en su prueba concreta, con 0,6 s de CPU y 431 MB de pico; no hay datos de tokens por segundo en generacion libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-de-fr-it-en-GGUF | 5.430.428.202 | no disponible | GGUF Q6_K, 4,50 GB | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 105.320 tokens, 4 idiomas |
| Animateus/gemma-4-E4B-GGUF | 5.430.428.202 | no disponible | GGUF, 6,22 GB | Apache 2.0 + restricciones Gemma | Version completa sin recorte, cobertura multilingue amplia |
| google/gemma-4-E4B | 5.430.428.202 | no disponible | safetensors | Apache 2.0 + restricciones Gemma | Checkpoint original de Google, incluye codificadores de vision y audio |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo instruction-tuned: no debe usarse con formato de chat ni para seguir instrucciones; esta pensado para continuacion de texto.
- El recorte de vocabulario degrada seriamente idiomas no cubiertos: en polaco el ahorro de caracteres cae de 1,84 a 0,45 y la primera palabra correcta del 42,8% al 16,7%.
- Incluso en ingles, el idioma con peor resultado entre los cubiertos, solo el 72,1% de las sugerencias coinciden con la version completa.
- No incluye codificadores de vision ni de audio, por lo que no puede procesar imagenes ni audio.
- La licencia Apache 2.0 no elimina las restricciones de uso de la familia Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Google), que siguen aplicando a estos pesos.
- Es una publicacion no oficial de Google; "Gemma" es marca registrada de Google LLC y el repositorio no esta afiliado ni respaldado por la compania.
- Riesgo de alucinacion inherente a un modelo base de este tamano; no se documentan sesgos especificos en la informacion disponible.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- El recorte del tokenizer puede romper herramientas que asuman el vocabulario original de Gemma o identificadores de token estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-de-fr-it-en-GGUF
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
