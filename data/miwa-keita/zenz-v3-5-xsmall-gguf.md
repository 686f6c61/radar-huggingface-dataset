# Miwa-Keita/zenz-v3.5-xsmall-gguf

## Resumen

zenz-v3.5-xsmall-gguf es la version cuantizada en formato GGUF de zenz-v3.5-xsmall, un modelo de conversion de kana a kanji (kana-kanji conversion) para japones desarrollado por Miwa-Keita. El modelo original es la base sobre la que se ha generado esta cuantizacion, orientada a inferencia en CPU y en hardware Apple mediante un fork de llama.cpp.

Se trata de un modelo especializado de pequeno tamano (alrededor de 31 millones de parametros segun la model card, aunque los metadatos del Hub reportan 39.584.128 parametros en los pesos completos) con una longitud maxima de secuencia de 256 tokens. Su relevancia radica en que aborda una tarea concreta del procesamiento del japones (la conversion de lectura en kana a representacion en kanji) con una arquitectura moderna que combina Grouped Query Attention, MoE de Top-1 y mecanismos de residual streams, todo ello ejecutable en equipos de consumo.

La publicacion de la variante GGUF facilita el despliegue local sin GPU dedicada, algo especialmente util para teclados japoneses, correctores y herramientas de escritura que necesitan baja latencia en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer con 4 residual streams (HC4), Engram, Grouped Query Attention (Q: 8 cabezas, KV: 2 cabezas) y FFN MoE Top-1 de 8 expertos en las capas 4, 6 y 8 |
| Parametros totales | 31.195.520 segun la model card; 39.584.128 segun metadatos del Hub |
| Parametros activos | Top-1 MoE: se ejecuta 1 experto de 8 por token en las capas 4, 6 y 8 (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `ggml-model-Q8_0.gguf`) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 8 capas con anchura de 256 dimensiones. Incorpora cuatro residual streams (denominado HC4 en la model card), un mecanismo llamado Engram y Grouped Query Attention con 8 cabezas de query y 2 de key/value. Las capas 4, 6 y 8 sustituyen la FFN densa por una capa MoE de 8 expertos con enrutamiento Top-1, de modo que cada token activa un unico experto. La longitud maxima de secuencia es de 256 tokens.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa. La unica informacion de evaluacion disponible es el benchmark AJIMEE-Bench y mediciones de velocidad de inferencia en Apple M2 Pro.

## Capacidades

- Conversion de kana a kanji en japones (tarea principal del modelo).
- Generacion de texto limitada a la tarea de conversion, con contexto maximo de 256 tokens.
- Evaluacion con y sin contexto: el modelo obtiene mejores resultados cuando se le proporciona contexto previo (72/100 con contexto frente a 78/100 sin contexto en AJIMEE-Bench, segun la tabla de la model card).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo japones.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados japoneses (IME) locales: el modelo convierte la lectura en kana introducida por el usuario a la representacion en kanji mas probable, con inferencia en CPU de baja latencia (0,295 ms por token en 2 hilos de CPU en M2 Pro), lo que permite integrarlo en un IME sin GPU.
- Correctores ortograficos y de escritura en japones: dado un texto en kana, el modelo propone la conversion a kanji adecuada, util en editores y procesadores de texto que necesitan sugerencias en tiempo real.
- Herramientas de accesibilidad y transcripcion: conversion de texto fonetico a kanji en aplicaciones de dictado o subtitulado en japones, donde el contexto de 256 tokens cubre frases cortas.
- Procesamiento por lotes en servidores sin GPU: al ser un GGUF Q8_0 de aproximadamente 0,1 GB, se puede desplegar en contenedores CPU para normalizar grandes volumenes de texto japones en kana.
- Integracion en pipelines de datos: normalizacion de corpus japoneses donde las anotaciones vienen en kana y se requiere la forma kanji para indexacion o busqueda.
- Aplicaciones educativas de aprendizaje del japones: el modelo puede mostrar la conversion kana-kanji para apoyar ejercicios de lectura y escritura, con la ventaja de ejecutarse en portatiles de consumo.
- Prototipado de investigacion en conversion kana-kanji: al ser un modelo pequeno y con licencia CC-BY-SA-4.0, sirve como linea base reproducible para comparar arquitecturas (MoE Top-1, GQA) en tareas de conversion.

## Benchmarks y rendimiento

La model card reporta resultados en AJIMEE-Bench (200 preguntas de JWTD v2/v1, Q8_0 GGUF, decodificacion greedy en el mismo decoder de CPU). La metrica es la coincidencia exacta de la primera representacion generada con la respuesta correcta.

| Modelo | acc@1 | Con contexto | Sin contexto |
|---|---:|---:|---:|
| zenz-v3.5-xsmall | 75,0 % (150/200) | 72/100 | 78/100 |
| zenz-v3.2-xsmall | 71,0 % (142/200) | 66/100 | 76/100 |

Velocidad de inferencia (Apple M2 Pro, Q8_0 GGUF, KV cache de 64 tokens, mediana de p50 de 64 repeticiones x 4 rondas, en ms):

| Modelo | Backend | 1 token | 8 tokens | 16 tokens |
|---|---|---:|---:|---:|
| zenz-v3.5-xsmall | CPU 2 hilos | 0,295 | 1,041 | 1,900 |
| zenz-v3.5-xsmall | Metal | 1,006 | 1,239 | 1,636 |
| zenz-v3.2-xsmall | CPU 2 hilos | 0,660 | 2,366 | 4,438 |
| zenz-v3.2-xsmall | Metal | 0,906 | 1,256 | 1,802 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa aproximadamente 0,1 GB, por lo que la inferencia cabe en memoria RAM/VRAM muy reducida (del orden de cientos de MB incluyendo el runtime).
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU y para Metal en Apple Silicon. Cualquier GPU con soporte de llama.cpp puede ejecutarlo, pero no hay datos de rendimiento en GPU dedicada.
- Cabe en GPU de consumo: si, con margen amplio, dado su tamano (inferior a 0,1 GB en Q8_0).
- Opciones de despliegue: llama.cpp mediante el fork de azooKey (https://github.com/azooKey/llama.cpp/pull/1), que es requisito explicito de la model card. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: en Apple M2 Pro con Q8_0, 0,295 ms por token en CPU con 2 hilos para 1 token, y 1,900 ms para 16 tokens; con Metal, 1,006 ms para 1 token y 1,636 ms para 16 tokens. No hay datos de throughput en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE-Bench acc@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenz-v3.5-xsmall-gguf | 31.195.520 (model card) / 39.584.128 (Hub) | 256 tokens | 75,0 % | CC-BY-SA-4.0 | GGUF en Hugging Face |
| zenz-v3.2-xsmall | no disponible | no disponible | 71,0 % | no disponible | no disponible |
| Otros modelos de conversion kana-kanji | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion proporcionada es frente a zenz-v3.2-xsmall, que obtiene 71,0 % frente al 75,0 % de zenz-v3.5-xsmall en AJIMEE-Bench, y muestra peor latencia en CPU (0,660 ms frente a 0,295 ms por token). No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en conversion kana-kanji en japones; no es un modelo de proposito general y no debe usarse para generacion de texto libre, codigo ni otras tareas.
- La longitud de contexto es de solo 256 tokens, lo que limita la cantidad de contexto disponible para desambiguar conversiones en textos largos.
- Los resultados de AJIMEE-Bench muestran un 25 % de fallos (acc@1 del 75 %), por lo que en produccion conviene acompanarlo de un mecanismo de seleccion o correccion.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; es necesario revisar las implicaciones para uso comercial y para productos derivados.
- Requiere un fork especifico de llama.cpp (azooKey), lo que puede complicar el mantenimiento y la integracion en pipelines estandar.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado solo en japones, cualquier uso fuera de ese idioma carece de garantias.
- Existe una discrepancia entre el numero de parametros de la model card (31.195.520) y los metadatos del Hub (39.584.128); conviene verificarlo antes de dimensionar recursos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para flujos agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall
- AJIMEE-Bench: https://github.com/ensan-hcl/AJIMEE-Bench
- Fork de llama.cpp requerido: https://github.com/azooKey/llama.cpp/pull/1
