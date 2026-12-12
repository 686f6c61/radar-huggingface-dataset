# Animateus/gemma-4-E2B-nb-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-nb-en-GGUF` es una cuantizacion GGUF Q6_K del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus. No es una version oficial de Google: se trata de una redistribucion derivada, con licencia Apache 2.0, pensada para ejecucion local con llama.cpp en dispositivos de consumo. El modelo conserva la arquitectura y los pesos del checkpoint original, pero reduce drasticamente el vocabulario para optimizar el tamano en disco y el uso de memoria.

La particularidad tecnica de esta ficha es el recorte de vocabulario: el modelo original tiene 262.144 tokens y aproximadamente la mitad de sus parametros son tablas de embeddings con una fila por token. Este GGUF conserva solo 85.819 tokens, correspondientes a noruego bokmal (nb) e ingles americano (en), y elimina el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges del tokenizer asociados. El resultado es un archivo de 2,32 GB frente a los 3,85 GB de la version completa.

El modelo esta pensado para el motor de sugerencias de texto en dispositivo de TypeSeer, por lo que su caso de uso principal es la continuacion de texto de baja latencia en CPU. Es un checkpoint base, sin ajuste por instrucciones, y no incluye los codificadores de audio ni de vision del modelo original. Su relevancia radica en mostrar una tecnica de compresion agresiva del vocabulario para despliegues locales con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base; sin codificadores de audio ni vision |
| Parametros totales | 2.796.742.947 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con importance matrix) |
| Idiomas soportados | Noruego bokmal (nb) e ingles americano (en) de forma optima; otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0 (con restricciones adicionales de uso de la familia Gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2.796.742.947 parametros. La model card no detalla la composicion del dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al checkpoint de Google y no se reproduce en esta ficha. Lo que si se documenta es el proceso de derivacion: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, recorte del vocabulario con scripts propios de TypeSeer y cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`.

La innovacion tecnica central es el recorte de vocabulario. Se conservan todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que los merges del tokenizer construyan esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminan las filas restantes de `token_embd` y `per_layer_token_embd`, asi como las entradas y merges correspondientes del tokenizer; los ids de token se renumeran y los ids de tokens especiales se remapean. El resto de capas y pesos permanece inalterado. No se incluyen los codificadores de audio ni de vision.

## Capacidades

- Generacion de texto y continuacion de texto sin formato de chat (checkpoint base, no ajustado por instrucciones).
- Prediccion de siguiente token optimizada para noruego bokmal e ingles americano.
- Sugerencia de texto en dispositivo con latencia baja en CPU (1,9 s para 120 pulsaciones en la medicion del autor).
- Capacidad multilingue residual: el texto en otros idiomas sigue funcionando mediante tokens mas cortos o bytes, pero con calidad notablemente inferior.
- Soporte de tool calling / function calling: no disponible (es un modelo base sin ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no incluidas en este GGUF.
- Modo thinking: no disponible.

## Casos de uso

- Sugerencia de texto en dispositivo para noruego e ingles: el modelo esta disenado especificamente para el motor de TypeSeer, generando continuaciones de baja latencia en CPU con un consumo de memoria de 253 MB en la medicion del autor.
- Autocompletado en editores y campos de texto: su tamano reducido (2,32 GB) y su perfil de memoria permiten integrarlo en aplicaciones de escritorio o moviles sin GPU dedicada.
- Prototipado de modelos Gemma 4 en hardware modesto: sirve para validar pipelines de inferencia con llama.cpp antes de pasar al checkpoint completo.
- Investigacion sobre compresion de vocabularios: el repositorio documenta mediciones de tokens iguales, sugerencias iguales y caracteres ahorrados, lo que lo convierte en un caso de estudio reproducible.
- Generacion de texto en noruego bokmal para tareas de continuacion y redaccion asistida, con la advertencia de que es un modelo base y no sigue instrucciones.
- Despliegue en entornos con almacenamiento limitado: el recorte reduce el archivo de 3,85 GB a 2,32 GB, lo que facilita su distribucion en contenedores o dispositivos con poco espacio.
- Evaluacion comparativa de degradacion multilingue: la tabla de mediciones con polaco (0,0 % de tokens iguales, 13,6 % de sugerencias iguales) permite estudiar el impacto del recorte en idiomas no objetivo.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Sin embargo, aporta mediciones propias de calidad y rendimiento comparando la version recortada con el GGUF completo:

| Idioma | Recortado para el | Tokens iguales | Sugerencia igual | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| nb | si | 100,0 % | 74,6 % | 1,55 → 1,55 | 42,1 % → 41,9 % |
| en | si | 97,6 % | 72,1 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| pl | no | 0,0 % | 13,6 % | 1,75 → 0,40 | 40,4 % → 14,9 % |

Mediciones de rendimiento para 120 pulsaciones: version completa 2,3 s, 0,9 s de CPU y 373 MB de pico de memoria; version recortada 1,9 s, 0,5 s de CPU y 253 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el autor reporta un pico de 253 MB de memoria en CPU para la prueba de 120 pulsaciones.
- GPU recomendadas: no disponible; el modelo esta orientado a ejecucion en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 3 GB de memoria libre, aunque su diseno prioriza CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`), y por extension cualquier runtime compatible con GGUF como Ollama o servidores basados en llama.cpp. vLLM y TGI no estan documentados para este archivo.
- Latencia y throughput: 1,9 s para 120 pulsaciones con 0,5 s de CPU en la medicion del autor; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E2B-nb-en-GGUF` (este) | 2.796.742.947 | no disponible | GGUF Q6_K | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 85.819 tokens; 2,32 GB |
| `Animateus/gemma-4-E2B-GGUF` | 2.796.742.947 | no disponible | GGUF | Apache 2.0 + restricciones Gemma | Vocabulario completo; 3,85 GB |
| `google/gemma-4-E2B` | 2.796.742.947 | no disponible | safetensors (bf16) | Apache 2.0 + restricciones Gemma | Checkpoint original de Google, con codificadores de audio y vision |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni para seguir ordenes directas.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del noruego bokmal y el ingles americano; el polaco cae al 13,6 % de sugerencias iguales y al 14,9 % de primera palabra correcta.
- No incluye los codificadores de audio ni de vision del modelo original, por lo que no puede procesar imagenes ni audio.
- La licencia Apache 2.0 no anula las restricciones de uso de la familia Gemma: siguen aplicando los Terminos de uso, la Politica de uso prohibido y la Declaracion de uso previsto de Google.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un modelo base, la generacion puede producir contenido incorrecto o sesgado.
- Longitud de contexto: no disponible en la informacion proporcionada.
- La renumercion de ids de token y el remapeo de tokens especiales pueden romper compatibilidades con herramientas que asuman el vocabulario original de Gemma 4.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-nb-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- GGUF completo del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
