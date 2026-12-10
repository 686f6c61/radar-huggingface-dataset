# haruuuuu-1256/daifuku-prototype-v1

## Resumen

daifuku-prototype-v1 es un modelo de conversión kana-kanji (かな漢字変換) para entrada de texto en japonés, desarrollado por el usuario haruuuuu-1256 dentro del proyecto denominado "daifuku". No es un modelo de propósito general: está especializado en transformar lecturas fonéticas en kana a la notación mixta de kanji y kana que se usa al escribir japonés, la tarea central de cualquier IME (método de entrada) japonés. Su propuesta de valor es el tamaño extremo: 44,30 MB en cuantización IQ4_XS, lo que permite ejecutarlo en CPU sin dependencia de GPU.

La arquitectura es un transformer GPT-2 denso estándar (12 capas, n_embd=768, 12 cabezas, n_inner=2560) con aproximadamente 80,4 millones de parámetros totales. Deriva de un proceso de destilación de tres profesores (sweet-zenz-v1.2-small, zenz-v2.5-medium y zenz-v3.1-small) combinado con poda estructural, entrenamiento consciente de cuantización y optimización de preferencias a nivel de token orientada a homófonos.

Su relevancia actual reside en que demuestra que un modelo de 44 MB en 4 bits puede superar en la métrica AJIMEE-Bench a un modelo de 90M en FP32 (86,5% frente a 86,0%), con un MinCER de 0,01800, un 19,0% mejor que el de su profesor de 310M. Está pensado para integrarse en IMEs ligeros y en entornos con recursos muy limitados, ejecutándose con llama.cpp sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 denso (12 capas, n_embd=768, 12 cabezas, n_inner=2560) |
| Parametros totales | 80.417.280 (~80,4M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (version Flagship ctx256); 1024 tokens (version ctx1024) |
| Tipos de cuantizacion | GGUF IQ4_XS (token_embd y output protegidos en Q8_0); pesos base en FP32 |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (safetensors para los pesos base) |

## Arquitectura y entrenamiento

El modelo es un transformer GPT-2 denso sin modificaciones estructurales respecto al estándar, lo que garantiza compatibilidad directa con llama.cpp sin parches. El pipeline de entrenamiento y compresión consta de cinco etapas: primero, poda estructural Wanda en el FFN, que reduce de 90,5M a 81,0M parámetros (FFN de 3072 a 2560); segundo, destilación 1:1 de estados ocultos de 12 capas desde un ensemble de tres profesores (sweet-zenz-v1.2-small de 90M, zenz-v2.5-medium de 310M y zenz-v3.1-small de 90M), con eliminación estricta de contaminación de datos mediante n-gramas de 8 y coincidencia exacta; tercero, entrenamiento consciente de cuantización con MSE-Clipped Group-32 Affine QAT (AW-QAT); cuarto, optimización de preferencias TDPO centrada en diferencias posteriores al QAT, con peso en tokens kanji diferenciales de homófonos; y quinto, cuantización no lineal de 4 bits IQ4_XS con imatrix TARQ RAREBAL y recorte sin degradación de position_embd de 1024 a 256 (ahorro de 2,25 MiB).

La innovación diferencial es el enfoque en homófonos: el TDPO post-QAT pondera específicamente los tokens kanji que distinguen palabras de igual lectura, que es donde se concentra el error en la conversión kana-kanji. El resultado es un modelo que, con un 12,5% del tamaño de su profesor de 310M, reduce su tasa de error de caracteres (MinCER) en un 19,0%.

## Capacidades

- Conversion kana-kanji: transforma lecturas en hiragana/katakana a notacion mixta kanji-kana, tarea principal del modelo.
- Prediccion de conversion en contexto: soporta modo con contexto (ctx) y sin contexto (noctx), con rendimiento de 82,0% y 91,0% respectivamente en AJIMEE-Bench.
- Manejo de homofonos: el entrenamiento TDPO especifico mejora la seleccion del kanji correcto entre lecturas identicas.
- Entrada de texto japones en IME: disenado para integracion en motores de conversion tipo Zenzai.
- Ejecucion en CPU: sin requisito de GPU, con 298,0 tok/s en Arm64 a 1 hilo y 441,6 tok/s a 4 hilos.
- Compatibilidad con llama.cpp estandar: metadatos ajustados (tokenizer.ggml.pre = default) para abrirse directamente en el upstream.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking: es un modelo especializado de conversion, no un LLM conversacional.

## Casos de uso

- IME japones de bajos recursos: integrado en un motor de entrada que corre en dispositivos con poca memoria (44,30 MB), convierte lecturas kana a kanji en tiempo real con latencia baja en CPU.
- Entrada en moviles y sistemas embebidos: al caber en 44,30 MB y ejecutarse en Arm64 a 298 tok/s con un solo hilo, es viable en telefonos y dispositivos sin GPU dedicada.
- Procesamiento por lotes de normalizacion de texto japones: conversion masiva de corpus con lecturas foneticas a notacion kanji en pipelines de preprocesamiento, con throughput de 441,6 tok/s a 4 hilos.
- Correccion y sugerencia en editores de texto: el modo con contexto (ctx256) permite desambiguar homofonos usando las palabras previas de la frase.
- Herramientas de accesibilidad: conversion kana-kanji para usuarios que escriben en romaji o kana y necesitan texto en kanji, en entornos sin conectividad ni GPU.
- Investigacion en compresion de modelos: como referencia reproducible de un pipeline completo (poda, destilacion, QAT, TDPO, cuantizacion) que lleva un profesor de 310M a 44 MB sin perdida de calidad en la tarea.
- Sistemas de transcripcion a texto escrito: conversion de salidas foneticas (ASR en kana) a texto japones con kanji en tiempo casi real.

## Benchmarks y rendimiento

| Modelo | Formato | Tamano | AJIMEE-Bench | Lenient | MinCER | ctx | noctx | Arm64 CPU 1T | Arm64 CPU 4T |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| daifuku-prototype-v1 Flagship (ctx256) | IQ4_XS GGUF | 44,30 MB | 86,5% | 87,5% | 0,01800 | 82,0% | 91,0% | 298,0 tok/s | 441,6 tok/s |
| daifuku-prototype-v1 (ctx1024) | IQ4_XS GGUF | 46,55 MB | 86,5% | 87,5% | 0,01800 | 82,0% | 91,0% | 298,0 tok/s | 441,6 tok/s |
| zenz-v3.1-small (referencia) | FP32 | 360 MB | 86,0% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| zenz-v2.5-medium (referencia) | FP32 | 1.240 MB | 88,5% | no disponible | 0,02223 | no disponible | no disponible | no disponible | no disponible |

En registros reales de usuarios de IME (364 casos) el modelo alcanza un 84,62% de coincidencia exacta y un 94,51% si se permite variacion de notacion.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo completo ocupa 44,30 MB en IQ4_XS (version Flagship) o 46,55 MB (version ctx1024).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU con soporte llama.cpp puede ejecutarlo, pero no es el escenario previsto.
- Cabe en cualquier GPU de consumo y en practicamente cualquier dispositivo, incluidos sistemas embebidos y moviles.
- Opciones de despliegue: llama.cpp (upstream estandar, con tokenizer.ggml.pre = default); para el fork especifico de Zenzai que requiere tokenizer.ggml.pre = gpt2-small-japanese-char hay que sustituir los metadatos.
- Latencia y throughput: 298,0 tok/s en Arm64 a 1 hilo y 441,6 tok/s a 4 hilos (medidos en llama.cpp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE-Bench | MinCER | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| daifuku-prototype-v1 | ~80,4M | 256 / 1024 | 86,5% | 0,01800 | CC BY-SA 4.0 | GGUF en Hugging Face |
| zenz-v3.1-small | ~90M | no disponible | 86,0% | no disponible | no disponible | FP32 en Hugging Face |
| zenz-v2.5-medium | ~310M | no disponible | 88,5% | 0,02223 | no disponible | FP32 en Hugging Face |

daifuku-prototype-v1 ofrece un tamano 8 veces menor que zenz-v3.1-small y 28 veces menor que zenz-v2.5-medium, con una precision superior al primero e inferior al segundo en AJIMEE-Bench, pero con mejor MinCER que el profesor de 310M.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversion kana-kanji en japones; no es un LLM conversacional ni soporta generacion de texto general, codigo, matematicas o vision.
- Contexto limitado a 256 tokens en la version Flagship (1024 en la alternativa), lo que restringe la desambiguacion a frases cortas.
- Solo idioma japones; no hay soporte multilingue.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir.
- Es un prototipo (v1); el autor no garantiza estabilidad de API ni de metadatos entre versiones.
- Riesgo de alucinacion en la seleccion de kanji en homofonos poco frecuentes o fuera de dominio; el MinCER de 0,01800 implica una tasa de error de caracteres no nula.
- Los metadatos GGUF usan tokenizer.ggml.pre = default; si se integra en el fork de Zenzai hay que reemplazarlos manualmente.
- No se han publicado datos de sesgo mas alla de la evaluacion en benchmarks de conversion; no hay informacion sobre composicion del dataset de entrenamiento mas alla de la eliminacion de contaminacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1
- Modelo base sweet-zenz-v1.2-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- Modelo base zenz-v2.5-medium: https://huggingface.co/Miwa-Keita/zenz-v2.5-medium
- Modelo base zenz-v3.1-small: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
