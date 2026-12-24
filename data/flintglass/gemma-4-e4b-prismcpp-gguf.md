# flintglass/Gemma-4-E4B-PrismCpp-GGUF

## Resumen

Gemma-4-E4B-PrismCpp-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo ajustado `flintglass/Gemma-4-E4B-PrismCpp`, un especialista en C++20 desarrollado por el usuario flintglass sobre el modelo base `google/gemma-4-e4b-it` de Google. El ajuste se realizo mediante un adaptador LoRA PEFT entrenado sobre el corpus sintetico `flintglass/PrismCpp-Hard-Corpus` (3.200 muestras de entrenamiento, 300 de validacion y 500 de test reservado), con verificacion automatica de cada solucion usando GCC `g++` con `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`.

El modelo resuelve un problema concreto: generar codigo C++20 moderno que compile sin avisos y pase pruebas unitarias adversariales ocultas, una tarea donde el modelo base Gemma-4-E4B-IT solo alcanza un 13,40% de Pass@1. Tras el ajuste, el modelo logra un 58,60% de Pass@1 en el conjunto `hard_test` (n=500), una mejora de +45,20 puntos, y reduce la longitud media de salida un 39,9% (de 1.723 a 1.035 tokens). El repositorio GGUF ocupa 5,3 GB y contiene una unica cuantizacion Q4_K_M de 4,94 GB, lista para usar con llama.cpp y Ollama.

La relevancia actual radica en que demuestra que un modelo pequeno (4,5B parametros efectivos) ajustado con datos verificados por compilador puede superar en tareas de sistemas a modelos mucho mayores como GPT-OSS-120B o DeepSeek-V3.2, con una licencia permisiva Apache-2.0 y despliegue local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B-IT; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 (metadatos del Hub); 4,5B efectivos segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada, 4,94 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base `google/gemma-4-e4b-it` (tipo de transformer, mecanismo de atencion, etc.). Lo que si se documenta es el proceso de ajuste: un adaptador LoRA PEFT entrenado sobre el corpus sintetico `flintglass/PrismCpp-Hard-Corpus`, compuesto por 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado (`hard_test`). Cada solucion del corpus fue verificada en vivo con GCC `g++` bajo las flags `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`, tanto en pruebas visibles como en pruebas unitarias adversariales ocultas.

La seleccion de checkpoint se realizo estrictamente sobre el conjunto de validacion (`best_epoch=2`). El corpus se genero con profesores Apache-2.0 y el modelo resultante se distribuye bajo la misma licencia. No se mencionan datos sobre numero total de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de codigo C++20 moderno, en particular cabeceras header-only con STL pura.
- Cumplimiento estricto de compilacion sin avisos bajo `-Wall -Wextra -Werror`.
- Generacion de codigo libre de comportamiento indefinido verificado con UBSan y `_GLIBCXX_DEBUG`.
- Razonamiento de sistemas: estructuras de datos concurrentes (por ejemplo, ring buffers lock-free), utilidades de bajo nivel y algoritmos con requisitos de correccion estrictos.
- Capacidad conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de cabeceras C++20 header-only en pipelines de integracion: el modelo produce codigo que compila con `-Werror` y pasa UBSan, lo que permite integrarlo en comprobaciones de CI/CD donde cualquier aviso o comportamiento indefinido rompe la build.
- Asistencia a desarrolladores de sistemas en revisiones de codigo: dado un fragmento problematico, el modelo puede proponer reescrituras conformes a C++20 con STL pura y sin dependencias externas, reduciendo el tiempo de revision manual.
- Implementacion de estructuras de datos concurrentes: el ajuste sobre el corpus PrismCpp incluye tareas como ring buffers lock-free; el modelo es adecuado para generar esqueletos y variantes de estas estructuras con verificacion de correccion.
- Generacion de pruebas unitarias adversariales: el modelo ha sido entrenado contra pruebas ocultas, por lo que puede ayudar a redactar casos limite y pruebas de estres para codigo C++ existente.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 4,5B efectivos cuantizado a Q4_K_M (4,94 GB), puede ejecutarse en portatiles o estaciones de trabajo con GPU de consumo, sirviendo como asistente local de C++ sin conexion a la nube.
- Educacion y formacion en C++ moderno: el modelo puede explicar y generar ejemplos de C++20 que cumplen estandares estrictos de compilacion, util en cursos y talleres donde se ensena a escribir codigo sin avisos.
- Migracion de codigo C++ heredado a C++20: el modelo puede reescribir fragmentos para eliminar avisos y adaptarlos a caracteristicas modernas del lenguaje, aunque con las limitaciones de distribucion indicadas mas abajo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto `hard_test` (n=500), con la misma evaluacion para el modelo base y el ajustado:

| Modelo | All-Cpp20 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 61,40% | 73,8% | 73,6% | 61,4% | 1323,0 |
| **Gemma-4-E4B-PrismCpp (4,5B efectivos)** | **58,60%** | 79,4% | 73,2% | 58,6% | 1034,9 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 57,60% | 79,4% | 76,8% | 57,6% | 2090,0 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 45,80% | 73,4% | 66,2% | 45,8% | 1200,9 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 29,40% | 50,6% | 46,4% | 29,4% | 1621,9 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 25,20% | 49,6% | 42,8% | 25,2% | 1432,6 |
| Base identico (`google/gemma-4-e4b-it`) | 13,40% | 24,2% | 21,0% | 13,4% | 1723,1 |

Mejoras del ajuste respecto al base identico: +45,20 puntos en Pass@1, tasa de compilacion sin avisos de 24,2% a 79,4% y reduccion del 39,9% en tokens medios de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (archivo de 4,94 GB) mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M; para mayor contexto o mayor throughput, GPU de 12-24 GB (RTX 3090, RTX 4090, A10, L4). En A100/H100 el modelo queda sobredimensionado en memoria pero ofrece maxima velocidad.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060 6 GB, RTX 4060 Ti, RTX 4070, RTX 4090), y tambien en CPU via llama.cpp con RAM suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismCpp-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. vLLM y TGI no estan mencionados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | All-Cpp20 Pass@1 | Zero-Warn Compile | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCpp (este) | 4,5B efectivos (7,46B totales en metadatos) | 58,60% | 79,4% | Apache-2.0 | GGUF Q4_K_M en el Hub |
| Gemma-4-31B-IT | 31B (no confirmado en la informacion) | 61,40% | 73,8% | no disponible | modelo base de Google |
| GPT-OSS-120B | 120B | 57,60% | 79,4% | no disponible | `openai/gpt-oss-120b` |
| DeepSeek-V3.2 | no disponible | 45,80% | 73,4% | no disponible | `deepseek/deepseek-v3.2` |
| Qwen3.8-27B | 27B | 29,40% | 50,6% | no disponible | `qwen/qwen3.5-27b` |
| Base identico (Gemma-4-E4B-IT) | 4,5B efectivos | 13,40% | 24,2% | Apache-2.0 | `google/gemma-4-e4b-it` |

La comparativa se limita a la tarea evaluada (C++20 con `-Werror` y UBSan); no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Limitaciones y advertencias

- Distribucion sintetica: los benchmarks se basan en cabeceras C++20 puras de STL; proyectos CMake multi-unidad de traduccion y bibliotecas C++ de terceros quedan fuera de la distribucion evaluada, por lo que el rendimiento en esos escenarios no esta garantizado.
- Riesgo de alucinacion en APIs o caracteristicas de C++20 no presentes en el corpus de entrenamiento; conviene compilar y ejecutar siempre el codigo generado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el modelo base es Gemma-4-E4B-IT, pero no se documenta la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de `google/gemma-4-e4b-it`, cuyos terminos de uso deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-24; se trata de un artefacto muy reciente sin validacion comunitaria.
- Solo se ofrece una cuantizacion (Q4_K_M); no hay versiones de mayor precision (Q8, FP16) ni de menor tamano (Q3, Q2) en el repositorio.
- La evaluacion se realizo con un conjunto de test reservado del propio autor; no hay evaluacion independiente de terceros.
- El pipeline no esta disponible en el Hub, lo que limita la integracion automatica con algunos servicios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCpp-GGUF
- Adaptador LoRA PEFT fuente: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCpp
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Modelo de comparacion Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it
- Modelo de comparacion GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b
- Modelo de comparacion DeepSeek-V3.2: https://huggingface.co/deepseek/deepseek-v3.2
- Modelo de comparacion Qwen3.8-27B: https://huggingface.co/qwen/qwen3.5-27b
- Modelo de comparacion Qwen3.6-35B-A3B: https://huggingface.co/qwen/qwen3.6-35b-a3b
