# Animateus/gemma-4-E2B-es-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-es-en-GGUF` es una redistribucion en formato GGUF del checkpoint base `google/gemma-4-E2B`, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo: los pesos de las capas son identicos al checkpoint original de Google; lo que cambia es el vocabulario, que se ha recortado de 262.144 tokens a 91.172 para reducir el tamano del fichero de 3,85 GB a 2,36 GB.

El recorte se ha optimizado para espanol e ingles americano, y el modelo esta pensado para las sugerencias de texto en dispositivo de la aplicacion TypeSeer. Es un checkpoint base (no ajustado con instrucciones), por lo que debe usarse con texto plano para continuacion, no con formato de chat.

Con 2.852.928.035 parametros totales y licencia Apache 2.0, el modelo es relevante para quienes necesitan un modelo de lenguaje pequeno, ejecutable en CPU, con una ventana de contexto amplia (262.144 tokens en el modelo original) y un vocabulario reducido que acelera la decodificacion en espanol e ingles. El repositorio no incluye los codificadores de audio ni de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base; sin codificadores de vision ni audio |
| Parametros totales | 2.852.928.035 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo original (no se especifica si el recorte de vocabulario altera este valor) |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Espanol e ingles americano (optimizados); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma de Google aplicables |
| Formato de pesos | GGUF (un fichero: `gemma-4-E2B-es-en.Q6_K.gguf`) |
| Tamano del fichero | 2,36 GB |
| SHA-256 | `85e9d7a2aa18a790e759f8cc5c9a6928003b3c5e34a820e2a35e83a900490298` |
| Vocabulario | 91.172 tokens (frente a 262.144 del original) |
| Herramienta de conversion | `convert_hf_to_gguf.py` de llama.cpp, build b11115 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-E2B`: un transformer con aproximadamente la mitad de sus parametros en tablas de embeddings (una fila por token en `token_embd` y `per_layer_token_embd`). No se han modificado las capas ni los pesos; el proceso aplicado fue: conversion a bf16 con la herramienta de llama.cpp, recorte del vocabulario y cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`.

El recorte del vocabulario conserva todo token que aparece al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las merges del tokenizer, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de las tablas de embeddings y las entradas y merges del tokenizer; los ids de token se renumeran y los ids de tokens especiales se remapean. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin ajuste de instrucciones).
- Prediccion de siguiente token optimizada para espanol e ingles americano.
- Sugerencias de texto en dispositivo para teclados y aplicaciones de escritura (caso de uso original de TypeSeer).
- Manejo de contexto largo gracias a la ventana de 262.144 tokens del modelo original.
- Soporte de otros idiomas de forma degradada: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes, con peor prediccion.
- No incluye capacidades de vision ni de audio (los codificadores no estan en el fichero).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; al ser un checkpoint base, no se espera un comportamiento de agente fiable.

## Casos de uso

- Sugerencias de texto en teclados moviles: el modelo predice la continuacion de la frase mientras el usuario escribe, con un consumo medido de 260 MB de pico y 0,5 s de CPU para 120 pulsaciones, adecuado para ejecucion en dispositivo.
- Autocompletado en editores y formularios: al ser un modelo base, se le pasa el texto previo como prompt y se generan unas pocas decenas de tokens; el vocabulario reducido mantiene la latencia baja en CPU.
- Prototipado de aplicaciones de escritura en espanol: sirve para validar pipelines de generacion con llama.cpp antes de pasar a un modelo mayor o ajustado.
- Generacion de texto offline en entornos sin GPU: el fichero de 2,36 GB y la cuantizacion Q6_K permiten ejecutarlo en portatiles con CPU moderna y poca RAM.
- Filtrado y clasificacion de texto bilingue espanol-ingles: la continuacion de texto puede usarse para puntuar o completar fragmentos en tareas de preprocesado.
- Experimentacion academica con vocabularios reducidos: permite estudiar el impacto del recorte de vocabulario en la calidad de prediccion comparando con el checkpoint completo (la model card aporta metricas de referencia).
- Base para ajuste fino ligero en espanol: al ser un checkpoint base con licencia Apache 2.0, puede servir de punto de partida para tareas especificas, aunque el vocabulario recortado limita la cobertura lexica.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Aporta mediciones propias de continuacion de texto comparando el modelo recortado con `Animateus/gemma-4-E2B-GGUF` completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| es | si | 100,0% | 91,0% | 2,10 → 2,12 | 47,6% → 47,9% |
| en | si | 97,6% | 72,4% | 2,36 → 2,38 | 56,0% → 55,8% |
| pl | no | 0,0% | 13,1% | 1,75 → 0,34 | 40,4% → 12,4% |

Mediciones de rendimiento en dispositivo (120 pulsaciones): modelo completo 2,5 s, 0,9 s de CPU, 373 MB de pico; modelo recortado 2,1 s, 0,5 s de CPU, 260 MB de pico.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 2,36 GB; se necesita al menos esa cantidad de memoria mas el espacio de trabajo del contexto. En CPU, el pico medido es de 260 MB para generaciones cortas.
- GPU recomendadas: no se especifican; al ser un modelo de 2,85 mil millones de parametros en Q6_K, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060, RTX 4090 o superiores, aunque el caso de uso declarado es CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (probado con build b11115), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, servidores compatibles con la API de llama.cpp). No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: 120 pulsaciones en 2,1 s con 0,5 s de CPU y 260 MB de pico en el caso de uso de TypeSeer; no se aportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-es-en-GGUF (este) | 2,85 mil millones | 262.144 (heredado) | 91.172 | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 2,36 GB |
| Animateus/gemma-4-E2B-GGUF | 2,85 mil millones | 262.144 | 262.144 | Apache 2.0 + restricciones Gemma | GGUF, 3,85 GB |
| google/gemma-4-E2B | 2,85 mil millones | 262.144 | 262.144 | Apache 2.0 + restricciones Gemma | safetensors |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base: no responde bien a instrucciones ni a formato de chat; debe usarse con texto plano para continuacion.
- El recorte de vocabulario degrada notablemente la calidad en idiomas distintos del espanol y el ingles americano (en polaco, la primera palabra correcta cae del 40,4% al 12,4% y los caracteres ahorrados de 1,75 a 0,34).
- Los ids de token estan renumerados y los ids especiales remapeados: cualquier codigo que dependa de los ids originales de Gemma 4 fallara.
- No incluye codificadores de vision ni de audio, por lo que no puede procesar imagenes ni audio.
- Riesgo de alucinacion inherente a un modelo base de 2,85 mil millones de parametros; no se han publicado evaluaciones de sesgo.
- La licencia Apache 2.0 no anula las restricciones de uso de Google para la familia Gemma (terminos de uso, politica de uso prohibido y declaracion de uso previsto), que siguen aplicando a estos pesos.
- No es una publicacion oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-es-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version GGUF sin recortar: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
