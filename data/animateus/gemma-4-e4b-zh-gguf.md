# Animateus/gemma-4-E4B-zh-GGUF

## Resumen

`Animateus/gemma-4-E4B-zh-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus. No es una version oficial de Google ni una variante afinada: es el mismo modelo base, convertido a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), con el vocabulario recortado a los tokens que el chino utiliza y cuantizado finalmente a Q6_K con matriz de importancia (imatrix). El resultado pesa 3,85 GB frente a los 6,22 GB de la version GGUF sin recortar del mismo autor.

El modelo conserva 4.649.226.794 parametros y una ventana de contexto de 262.144 tokens en el checkpoint original. El recorte afecta unicamente a las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y al tokenizer: se mantienen 46.636 tokens de los 262.144 originales, eliminando las filas no usadas y renumerando los identificadores. Las capas y el resto de pesos permanecen intactos.

La relevancia de esta ficha es acotada: se trata de un artefacto de inferencia en dispositivo (on-device), pensado para el motor de sugerencias de texto TypeSeer, sin descargas ni interacciones registradas en el momento de la consulta. Los encoders de audio y vision no estan incluidos en el GGUF, por lo que solo es utilizable para generacion de texto en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, checkpoint base) |
| Parametros totales | 4.649.226.794 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (checkpoint original; no se especifica en el GGUF) |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Chino como idioma objetivo del recorte; otros idiomas funcionan con peor prediccion (no se publica lista oficial) |
| Licencia | Apache 2.0, con restricciones adicionales de uso de la familia Gemma |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 3,85 GB (`gemma-4-E4B-zh.Q6_K.gguf`) |
| SHA-256 | `6b09c459f6eb71c8ec716ac5696c5b60c66ec6e9d2e7bad21c55e952f4e9dcfa` |
| Vocabulario | 46.636 tokens (recortado desde 262.144) |
| Encoders multimodales | no incluidos (audio y vision ausentes) |

## Arquitectura y entrenamiento

El checkpoint subyacente es `google/gemma-4-E4B`, un transformer decoder-only de la familia Gemma 4 con 4.649 millones de parametros. La model card no detalla la composicion del dataset de preentrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base (no instruction-tuned), no se espera un ajuste por preferencias. Tampoco se documentan innovaciones de atencion o decodificacion en la informacion disponible.

La intervencion de Animateus se limita al pipeline de conversion y cuantizacion: conversion a bf16 con `convert_hf_to_gguf.py`, recorte del vocabulario y cuantizacion Q6_K con la misma importance matrix que su version GGUF completa. El criterio de recorte mantiene todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para reconstruir esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y `per_layer_token_embd`, junto con las entradas del tokenizer y las fusiones (merges) asociadas, renumerando los identificadores y remapeando los tokens especiales.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto sin formato de chat (checkpoint base).
- Prediccion de texto en chino con calidad practicamente identica al modelo completo: 100,0% de coincidencia de tokens y 84,5% de sugerencias identicas en la prueba del autor.
- Prediccion en otros idiomas mediante tokens mas cortos o bytes; funcional pero con degradacion medible.
- Ejecucion local en CPU y GPU mediante llama.cpp, con soporte de `llama-cli` y descarga directa desde Hugging Face (`-hf`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No incluye tool calling, function calling, modo thinking, vision ni audio: los encoders multimodales fueron excluidos del GGUF.
- No es un modelo de instrucciones: no debe usarse con plantillas de chat.

## Casos de uso

- Sugerencia de texto en dispositivo para teclados y editores en chino: el recorte del vocabulario reduce el peso a 3,85 GB y el consumo a 389 MB de pico en la prueba de 120 pulsaciones, lo que permite ejecutarlo en un portatil o movil de gama alta con llama.cpp.
- Autocompletado de bajo consumo en CPU: el autor mide 2,9 s y 0,5 s de CPU para 120 pulsaciones, adecuado para entornos sin GPU dedicada.
- Continuacion de texto en aplicaciones de escritura en chino: el modelo base predice la siguiente palabra con un 30,2% de acierto en la primera palabra segun la metrica del autor, suficiente para sugerencias no intrusivas.
- Prototipado rapido de pipelines de generacion de texto en llama.cpp: al ser un unico fichero GGUF con SHA-256 publicado, se integra en scripts de evaluacion y pruebas de regresion sin dependencias de frameworks pesados.
- Despliegue en entornos con memoria limitada: 3,85 GB en disco y 389 MB de pico permiten ejecutarlo en dispositivos con 8 GB de RAM o menos, algo inviable con el checkpoint completo de 6,22 GB.
- Filtrado y clasificacion ligera de texto en chino en pipelines de datos: la ventana de contexto de 262.144 tokens del modelo original permite procesar documentos largos, aunque la cuantizacion Q6_K introduce una perdida de precision no cuantificada en la model card.

## Benchmarks y rendimiento

La model card solo publica mediciones internas de TypeSeer, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| zh | si | 100,0% | 84,5% | 0,37 → 0,36 | 29,8% → 30,2% |
| en | no | 2,4% | 41,6% | 2,36 → 2,12 | 56,6% → 51,7% |

Medicion de latencia y memoria para 120 pulsaciones: version completa 3,4 s, 1,1 s de CPU y 535 MB de pico; version recortada 2,9 s, 0,5 s de CPU y 389 MB de pico. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q6_K ocupa 3,85 GB y el pico medido en CPU es de 389 MB para la prueba de continuacion corta, por lo que la huella real dependera de la longitud de contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4070); para contextos largos se recomienda 12 GB o mas.
- Cabe en GPU de consumo: si, en modelos con al menos 6 GB de VRAM para contextos cortos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio). No se documenta soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: 2,9 s para 120 pulsaciones con 0,5 s de CPU en la prueba del autor; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-zh-GGUF | 4.649 M | 262.144 (original) | GGUF Q6_K | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 46.636 tokens, solo texto |
| Animateus/gemma-4-E4B-GGUF | 4.649 M | 262.144 (original) | GGUF | Apache 2.0 + restricciones Gemma | Version completa, 6,22 GB, vocabulario original |
| google/gemma-4-E4B | 4.649 M | 262.144 | safetensors | Apache 2.0 + restricciones Gemma | Checkpoint base oficial de Google |

No se dispone de datos de benchmarks comparativos con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- No es una version oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni patrocinado por la compania.
- Aunque el tag de licencia es Apache 2.0, siguen aplicandose los Gemma Terms of Use, la Gemma Prohibited Use Policy y la Gemma Intended Use Statement.
- El recorte del vocabulario degrada la prediccion en idiomas distintos del chino: la coincidencia de tokens en ingles cae al 2,4% y el acierto de la primera palabra del 56,6% al 51,7%.
- Es un checkpoint base, no instruction-tuned: no admite plantillas de chat ni instrucciones; debe usarse con texto en bruto.
- No incluye encoders de vision ni audio, por lo que no puede procesar imagenes ni audio.
- Riesgo de alucinacion no cuantificado; la model card no publica evaluaciones de veracidad ni de sesgos.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- La cuantizacion Q6_K con imatrix no incluye una comparacion de perplejidad frente al checkpoint en bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-zh-GGUF
- Version GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
- FineWeb: no disponible (no se enlaza en la model card)
- FineWeb-2: no disponible (no se enlaza en la model card)
