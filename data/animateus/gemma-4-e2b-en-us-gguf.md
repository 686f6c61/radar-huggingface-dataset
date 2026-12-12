# Animateus/gemma-4-E2B-en-US-GGUF

## Resumen

`Animateus/gemma-4-E2B-en-US-GGUF` es una redistribucion no oficial del checkpoint base `google/gemma-4-E2B` de Google, convertida a formato GGUF para su uso con llama.cpp. El cambio principal respecto al original no es de pesos ni de arquitectura: el autor ha recortado el vocabulario del modelo de 262.144 tokens a 73.973, conservando unicamente los que aparecen con suficiente frecuencia en texto web en ingles estadounidense (FineWeb y FineWeb-2). El resultado es un fichero Q6_K de 2,21 GB frente a los 3,85 GB de la version completa, con una perdida minima de calidad en ingles y una degradacion severa en otros idiomas.

El modelo tiene 2.672.407.331 parametros totales y esta pensado para sugerencias de texto en dispositivo (on-device) dentro de la aplicacion TypeSeer. Al ser un checkpoint base, no esta ajustado para instrucciones ni para formato de chat: se le pasa texto en crudo para que lo continue. La licencia declarada es Apache 2.0, aunque el autor advierte de que las restricciones de uso de la familia Gemma de Google siguen aplicandose.

Es relevante porque demuestra una tecnica poco habitual de compresion: en lugar de cuantizar mas agresivamente, elimina filas de las tablas de embeddings (que en este modelo suponen aproximadamente la mitad de los parametros) y renumera los ids de token. El resultado es un modelo mas pequeno en disco y en memoria, a costa de sacrificar cobertura multilingue. El repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), pesos convertidos a GGUF; codificadores de audio y vision no incluidos |
| Parametros totales | 2.672.407.331 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Optimizado para ingles estadounidense (en-US); otros idiomas funcionan pero con calidad notablemente inferior |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma que siguen aplicando |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2.672 millones de parametros. Un detalle estructural clave que el autor documenta es que el vocabulario original tiene 262.144 tokens y que aproximadamente la mitad de los parametros del modelo son tablas con una fila por token (`token_embd` y `per_layer_token_embd`). Esta proporcion explica por que el recorte de vocabulario tiene un impacto tan grande en el tamano del fichero.

El proceso de creacion fue el siguiente: conversion del checkpoint original a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte del vocabulario, y cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. El recorte conserva todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma, todos los tokens necesarios para las fusiones del tokenizer que construyen esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de las tablas de embeddings, las entradas y fusiones del tokenizer, y se renumeran los ids (incluidos los de tokens especiales). No se modifican capas ni pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto por continuacion: es un modelo base, por lo que se usa con texto en crudo, no con instrucciones ni formato de chat.
- Prediccion de siguiente token optimizada para teclado y autocompletado en ingles estadounidense, que es el caso de uso para el que se recorto el vocabulario.
- Inferencia en CPU y en dispositivo: el fichero Q6_K de 2,21 GB cabe en memoria modesta y funciona con llama.cpp.
- Soporte multilingue residual: el texto en otros idiomas sigue generandose, pero las palabras ausentes del vocabulario se deletrean con tokens mas cortos o bytes y la calidad cae de forma acusada.
- No incluye capacidades de vision ni de audio: los codificadores correspondientes no estan en el fichero.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: es el proposito declarado del modelo. Se integra en un teclado o editor para predecir la continuacion de la frase con latencia baja en CPU (el autor mide 2,0 s de reloj y 0,5 s de CPU para 120 pulsaciones, con 247 MB de pico de memoria).
- Aplicaciones de escritorio o moviles sin GPU: al ser un GGUF Q6_K de 2,21 GB, se puede ejecutar con llama.cpp en equipos sin acelerador dedicado, manteniendo el modelo en memoria o cargandolo bajo demanda.
- Procesamiento de texto en ingles a gran escala en local: clasificacion ligera, normalizacion o generacion de borradores sobre corpus en ingles donde no se requiere un modelo instruido.
- Prototipado rapido de pipelines de generacion: sirve como modelo base para experimentar con decodificacion, temperaturas y estrategias de continuacion antes de pasar a un modelo mayor.
- Filtrado y preprocesado de texto en ingles en entornos con recursos limitados: por ejemplo, completar o corregir fragmentos de formularios y campos de texto libre.
- Educacion e investigacion sobre compresion de vocabularios: el repositorio documenta el metodo de recorte y las mediciones, por lo que es util como referencia reproducible para estudiar el impacto del vocabulario en el rendimiento.
- No es adecuado para atencion al cliente multi-turno, agentes ni generacion de codigo en produccion, porque es un modelo base sin ajuste instruccional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de su prueba de continuacion de texto (longitud media, temperatura 0), comparando el modelo recortado con la version completa:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| en-US | si | 97,6% | 71,7% | 2,36 → 2,38 | 56,0% → 55,8% |
| pl | no | 0,0% | 11,5% | 1,75 → 0,29 | 40,4% → 11,2% |

Mediciones de rendimiento para 120 pulsaciones: version completa 2,2 s de reloj, 0,9 s de CPU y 373 MB de pico de memoria; version recortada 2,0 s de reloj, 0,5 s de CPU y 247 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 2,21 GB en disco; en inferencia con llama.cpp el pico medido por el autor es de 247 MB adicionales sobre el modelo cargado en su prueba de 120 pulsaciones, aunque la memoria total necesaria depende del contexto configurado.
- GPU recomendadas: no se especifican. Al ser un modelo de 2,7 mil millones de parametros en Q6_K, cabe holgadamente en GPUs de consumo con 4 GB o mas de VRAM, y funciona en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM; tambien en CPU.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-cli`), y por extension cualquier runtime compatible con GGUF. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: el autor reporta 2,0 s de reloj y 0,5 s de CPU para 120 pulsaciones en su prueba de continuacion, sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-en-US-GGUF | 2,67 B | no disponible | GGUF Q6_K (2,21 GB) | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 73.973 tokens; solo ingles optimizado |
| Animateus/gemma-4-E2B-GGUF | 2,67 B | no disponible | GGUF (3,85 GB) | Apache 2.0 + restricciones Gemma | Version completa, vocabulario de 262.144 tokens; multilingue |
| google/gemma-4-E2B | 2,67 B | no disponible | safetensors (original) | Apache 2.0 + restricciones Gemma | Checkpoint base oficial de Google, sin recorte |

## Limitaciones y advertencias

- Calidad multilingue muy degradada: en polaco la coincidencia de tokens cae al 0,0% y la primera palabra correcta del 40,4% al 11,2%; el propio autor advierte que el modelo predice notablemente peor los idiomas distintos del ingles.
- Es un modelo base, no instruido: no responde a instrucciones ni a formato de chat; hay que alimentarlo con texto en crudo.
- Riesgo de alucinacion: al ser un modelo de generacion de texto base, puede producir continuaciones plausibles pero incorrectas; no hay datos especificos de evaluacion de alucinacion.
- Restricciones de licencia: aunque el repositorio declara Apache 2.0, el autor indica que las condiciones de uso de Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto) siguen aplicandose a estos pesos y no quedan anuladas por la etiqueta Apache.
- No es una version oficial de Google: el nombre Gemma es marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- Sin codificadores de vision ni audio: no se pueden usar capacidades multimodales con este fichero.
- Sin datos publicados de contexto maximo, sesgos conocidos ni evaluacion estandar de benchmarks.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-en-US-GGUF
- Version completa GGUF del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
