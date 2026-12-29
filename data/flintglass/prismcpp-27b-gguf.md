# flintglass/PrismCpp-27B-GGUF

## Resumen

PrismCpp-27B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M, 15,84 GB) del modelo flintglass/PrismCpp-27B, un ajuste fino tipo LoRA sobre Qwen/Qwen3.8-27B orientado a programacion de sistemas en C++20 moderno. Lo desarrolla el usuario flintglass y se entrena exclusivamente sobre el corpus sintetico flintglass/PrismCpp-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido), con cada solucion verificada en vivo mediante GCC `g++` con `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`.

El modelo es relevante porque aborda un cuello de botella concreto en la generacion de codigo C++ de produccion: no basta con que el codigo compile, sino que debe hacerlo sin warnings bajo `-Werror`, sin comportamiento indefinido detectado por UBSan y con comprobaciones de contenedores activas. Segun la model card, el ajuste eleva el Pass@1 en `hard_test` del 41,00 % de la base al 74,80 %, y reduce la longitud media de salida de 1.158,1 a 905,8 tokens.

La ficha se centra en la variante GGUF Q4_K_M, pensada para despliegue local con llama.cpp y Ollama. El modelo base tiene 27.320.697.856 parametros en metadatos del Hub (arquitectura densa, no MoE) y licencia Apache-2.0. No se dispone de informacion sobre longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B); no disponible el detalle interno |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27.300 millones de parametros, y se ajusta mediante un adaptador PEFT LoRA (publicado por separado en flintglass/PrismCpp-27B) sobre el dataset sintetico flintglass/PrismCpp-Hard-Corpus. El corpus se divide en 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido (`hard_test`). La seleccion de checkpoint se hizo estrictamente sobre validacion, con `best_epoch=1`.

La innovacion tecnica principal es el bucle de verificacion del dataset: cada solucion C++ se compila y ejecuta con GCC `g++` usando `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`, tanto frente a tests visibles como frente a tests unitarios ocultos adversariales. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La cuantizacion Q4_K_M se genera con llama.cpp y reduce el peso a 15,84 GB.

## Capacidades

- Generacion de codigo C++20 moderno, con enfasis en cabeceras header-only y STL pura.
- Compilacion limpia bajo `-Werror`: el modelo esta entrenado para evitar warnings, no solo errores.
- Codigo libre de comportamiento indefinido segun UBSan y con comprobaciones de contenedores activas (`_GLIBCXX_DEBUG`).
- Generacion de soluciones mas concisas: la model card reporta una reduccion del 21,8 % en tokens medios de salida tras el ajuste.
- Conversacion multi-turno: el repo incluye la etiqueta `conversational`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling ni modo agente en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Revision de codigo C++ en CI: integrar el modelo en un pipeline que genere o corrija cabeceras y las compile con `-Werror` y UBSan para filtrar warnings y UB antes de fusionar. Es adecuado porque el entrenamiento replica exactamente esas banderas.
- Generacion de estructuras de datos header-only: el modelo esta ajustado sobre cabeceras C++20 de STL pura, por lo que encaja en la creacion de contenedores, buffers y utilidades sin dependencias externas.
- Asistencia a desarrolladores de sistemas: completar o reescribir funciones con requisitos estrictos de compilacion, aprovechando la reduccion de tokens de salida (905,8 frente a 1.158,1 de media) para respuestas mas directas.
- Despliegue local en estaciones de trabajo: la variante Q4_K_M de 15,84 GB cabe en GPU de consumo de gama alta y permite uso offline con llama.cpp u Ollama.
- Prototipado de bibliotecas C++20 en entornos educativos o de investigacion: el modelo puede producir ejemplos pequenos y verificables con las mismas banderas de compilacion.
- Generacion de tests unitarios adversariales para codigo C++: util para construir suites que cubran casos limite, dado que el corpus de entrenamiento incluye tests ocultos adversariales.
- Evaluacion comparativa de modelos de codigo: el modelo sirve como referencia especializada para medir calidad bajo compilacion estricta frente a modelos generalistas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test` (n=500, misma base y modelo entrenado):

| Modelo | All-Cpp20 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismCpp-27B (27B denso) | 74,80 % | 90,4 % | 88,6 % | 74,8 % | 905,8 |
| Gemma-4-31B-IT | 61,40 % | 73,8 % | 73,6 % | 61,4 % | 1.323,0 |
| GPT-OSS-120B | 57,60 % | 79,4 % | 76,8 % | 57,6 % | 2.090,0 |
| DeepSeek-V3.2 | 45,80 % | 73,4 % | 66,2 % | 45,8 % | 1.200,9 |
| Base identica (Qwen/Qwen3.8-27B) | 41,00 % | 62,6 % | 55,8 % | 41,0 % | 1.158,1 |
| Qwen3.8-27B | 29,40 % | 50,6 % | 46,4 % | 29,4 % | 1.621,9 |
| Qwen3.6-35B-A3B | 25,20 % | 49,6 % | 42,8 % | 25,2 % | 1.432,6 |

Nota: los datos corresponden al modelo ajustado (27B denso) y a la base; la model card no desglosa resultados especificos de la variante Q4_K_M, por lo que la degradacion por cuantizacion no esta cuantificada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB para el archivo Q4_K_M de 15,84 GB, mas overhead de contexto y cache KV.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para ejecucion comoda con contexto amplio.
- GPU de consumo: cabe en RTX 4090 (24 GB) y, con contexto reducido y offload parcial a CPU, en tarjetas de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/PrismCpp-27B-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/flintglass/PrismCpp-27B-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF; el repo incluye el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Cpp20 Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCpp-27B-GGUF (Q4_K_M) | 27,3 B densos | No disponible | 74,80 % (modelo ajustado) | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3 B densos | No disponible | 41,00 % | No disponible en esta ficha | Hugging Face |
| Gemma-4-31B-IT | No disponible | No disponible | 61,40 % | No disponible | Hugging Face |
| GPT-OSS-120B | 120 B (no disponible detalle MoE) | No disponible | 57,60 % | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 45,80 % | No disponible | Hugging Face |

La comparativa se limita al benchmark publicado por el autor; los datos de contexto y licencia de los modelos rivales no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: el modelo puede generar codigo que parezca correcto pero falle en compilacion o ejecucion; la verificacion con GCC sigue siendo imprescindible en produccion.
- Alcance del entrenamiento: los benchmarks se limitan a cabeceras C++20 header-only de STL pura; proyectos CMake multi-unidad de traduccion y bibliotecas de terceros quedan fuera de la distribucion evaluada.
- Dominio estrecho: el ajuste esta especializado en C++20 y verificacion con GCC; su rendimiento en otros lenguajes o tareas generales no esta documentado.
- Contexto e idiomas: no disponibles, por lo que no se puede garantizar un comportamiento multilingue ni ventanas largas.
- Cuantizacion: no hay datos de degradacion especificos para Q4_K_M; los benchmarks corresponden al modelo ajustado sin cuantizar.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B, no detalladas aqui.
- Madurez: el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- Distribucion sintetica: el corpus de entrenamiento es sintetico, generado con profesores Apache-2.0 y verificado con GCC; puede no cubrir patrones de codigo real de proyectos grandes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismCpp-27B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismCpp-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
