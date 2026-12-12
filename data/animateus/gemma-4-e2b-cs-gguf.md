# Animateus/gemma-4-E2B-cs-GGUF

## Resumen

`Animateus/gemma-4-E2B-cs-GGUF` es una cuantizacion GGUF (Q6_K) del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. La particularidad del repositorio es que no se trata de una conversion directa: el vocabulario original de 262.144 tokens se ha recortado a 42.485 entradas, conservando solo los tokens relevantes para checo, lo que reduce el tamano del fichero de 3,85 GB a 1,94 GB. El modelo esta pensado para las sugerencias de texto en dispositivo de TypeSeer.

El modelo base es un Gemma 4 de la variante "E2B", con 2.341.909.283 parametros totales segun los safetensors del checkpoint original. Aproximadamente la mitad de esos parametros corresponden a tablas de embeddings con una fila por token, de ahi que el recorte del vocabulario tenga un impacto tan grande en el tamano del fichero.

Es relevante para desarrolladores que necesiten un modelo de generacion de texto de unos 2.300 millones de parametros, ejecutable en CPU, con huella de memoria reducida y enfocado a continuacion de texto en checo. No es un modelo de instrucciones ni incluye los codificadores de vision y audio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E2B); detalles de capas y atencion no disponibles |
| Parametros totales | 2.341.909.283 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Entrenado/optimizado para checo; el texto en otros idiomas funciona con peor calidad (vocabulario recortado) |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma de Google aplicandose adicionalmente |
| Formato de pesos | GGUF (`gemma-4-E2B-cs.Q6_K.gguf`, 1,94 GB, SHA-256 `d39a0a6ab9c1240bb4ef8f9e88f505f41e54d3f0ddad2089d34b17a4ee1f8dff`) |

## Arquitectura y entrenamiento

El checkpoint deriva directamente de `google/gemma-4-E2B`, un modelo base (no ajustado a instrucciones) de la familia Gemma 4. La informacion disponible no detalla el numero de capas, la configuracion de atencion ni el volumen de tokens de entrenamiento del modelo original; solo se confirma que el vocabulario tiene 262.144 tokens y que cerca de la mitad de los parametros residen en tablas con una fila por token (`token_embd` y `per_layer_token_embd`).

La innovacion tecnica de este repositorio es el recorte de vocabulario. Se conservaron los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para las merges del tokenizer, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron las filas restantes de las tablas de embeddings junto con las entradas y merges correspondientes del tokenizer, renumerando los ids de token y remapeando los ids de tokens especiales. El proceso se hizo con scripts propios de TypeSeer: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115), recorte y cuantizacion a Q6_K con la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. Las capas y los pesos no se modificaron; los codificadores de audio y vision no se incluyen.

## Capacidades

- Generacion y continuacion de texto en modo base: el modelo espera texto plano para continuar, no instrucciones en formato de chat.
- Prediccion de texto en checo optimizada mediante vocabulario recortado: mantiene el 100,0% de coincidencia de tokens en pruebas en checo respecto al modelo completo.
- Sugerencia de texto en dispositivo (autocompletado): caso de uso declarado por el autor, con latencias de 2,4 s para 120 pulsaciones de tecla en CPU.
- Generacion de texto en otros idiomas con calidad degradada: en ingles solo coincide el 22,9% de los tokens y el 49,9% de las sugerencias.
- Soporte de tool calling / function calling: no disponible (es un checkpoint base, no ajustado a instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no incluidas; los codificadores de vision y audio se eliminaron en la conversion.

## Casos de uso

- Autocompletado en dispositivo para checo: el modelo esta disenado para las sugerencias de texto de TypeSeer, con 228 MB de pico de memoria y 0,5 s de CPU en 120 pulsaciones, lo que lo hace viable en equipos modestos.
- Integracion en editores de texto y correctores: la ventana de contexto y el formato base permiten continuar texto plano, util para sugerir la siguiente frase en herramientas de escritura en checo.
- Procesamiento por lotes en CPU: al ser un GGUF Q6_K de 1,94 GB, se puede ejecutar con llama.cpp en servidores sin GPU para tareas de generacion de texto a gran escala en checo.
- Prototipado rapido de funciones de NLP: el modelo sirve como base para experimentar con continuacion de texto sin necesidad de infraestructura de GPU.
- Filtrado y normalizacion de texto checo: la prediccion de tokens del idioma permite tareas de limpieza o generacion de variantes de texto con bajo coste computacional.
- Investigacion sobre recorte de vocabulario: el repositorio documenta el proceso y las mediciones, por lo que es util como referencia para estudiar el impacto de reducir el vocabulario en modelos multilingues.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a `Animateus/gemma-4-E2B-GGUF` (modelo completo) en su test de continuacion de texto (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| cs | si | 100,0% | 88,5% | 1,37 → 1,37 | 39,3% → 39,4% |
| en | no | 22,9% | 49,9% | 2,36 → 2,16 | 56,0% → 53,4% |

Rendimiento en 120 pulsaciones de tecla: modelo completo 2,3 s, 0,9 s de CPU, 373 MB de pico; modelo recortado 2,4 s, 0,5 s de CPU, 228 MB de pico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 1,94 GB; con overhead de llama.cpp se puede ejecutar en CPU con un pico de unos 228 MB adicionales en el caso de uso medido.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU consumer: si, cualquier GPU con al menos 2-3 GB de memoria libre (por ejemplo, GTX 1650, RTX 3050 o superiores), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Animateus/gemma-4-E2B-cs-GGUF:Q6_K`), y por extension cualquier frontend compatible con GGUF (Ollama, servidores compatibles con la API de llama.cpp).
- Latencia y throughput estimados: 2,4 s para 120 pulsaciones de tecla en CPU con 0,5 s de CPU y 228 MB de pico de memoria; no se publican mas datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-cs-GGUF | 2.341.909.283 | no disponible | Checo optimizado; otros degradados | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 1,94 GB |
| Animateus/gemma-4-E2B-GGUF | 2.341.909.283 | no disponible | Multilingue completo | Apache 2.0 + restricciones Gemma | GGUF, 3,85 GB |
| google/gemma-4-E2B | 2.341.909.283 | no disponible | Multilingue completo | Apache 2.0 + restricciones Gemma | Safetensors (checkpoint original) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del checo: en ingles solo el 22,9% de los tokens coinciden y la primera palabra correcta baja del 56,0% al 53,4%.
- No incluye los codificadores de vision ni de audio del modelo original.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo base, la generacion puede producir texto incoherente o factualmente incorrecto.
- Restricciones de licencia: aunque el repositorio se distribuye bajo Apache 2.0, se aplican adicionalmente los Terminos de uso de Gemma, la Politica de uso prohibido de Gemma y la Declaracion de uso previsto de Gemma de Google, que no quedan anulados por la etiqueta Apache.
- No es una publicacion oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- Los ids de token estan renumerados: cualquier herramienta que espere el vocabulario original de Gemma 4 E2B no sera compatible con este fichero.
- No se dispone de informacion sobre la longitud de contexto soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-cs-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version GGUF completa: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
