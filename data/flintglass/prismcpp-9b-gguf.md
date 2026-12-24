# flintglass/PrismCpp-9B-GGUF

## Resumen

PrismCpp-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del ajuste fino PrismCpp-9B, un modelo especializado en programacion de sistemas en C++20 desarrollado por flintglass. Parte del modelo base Qwen/Qwen3.5-9B, que cuenta con 8.953.803.264 parametros, y se ha entrenado sobre el corpus sintetico flintglass/PrismCpp-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test oculto).

La propuesta diferencial del modelo es la verificacion de compilador en el propio proceso de generacion de datos: cada solucion del corpus se valida en vivo con GCC g++ bajo los flags -std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG, tanto contra tests unitarios visibles como contra tests ocultos adversariales. El resultado reportado es un salto de 5,80% a 56,80% en Pass@1 sobre el conjunto hard_test de 500 casos, con una reduccion del 36,3% en tokens de salida medios.

Es relevante ahora porque demuestra que un modelo de ~9B parametros puede superar en tareas estrechas de C++20 verificado a modelos mucho mayores (DeepSeek-V3.2, Qwen3.8-27B, Qwen3.6-35B-A3B e incluso GPT-OSS-120B en Pass@1) cuando el entrenamiento se apoya en verificacion formal por compilador, y porque su distribucion en GGUF Q4_K_M de 5,29 GB permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; ajuste fino mediante PEFT LoRA) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismCpp-9B-Q4_K_M.gguf, 5,29 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante adaptador PEFT LoRA sobre Qwen/Qwen3.5-9B, del que hereda la arquitectura del transformer subyacente (no detallada en la model card). El adaptador se ha entrenado exclusivamente sobre el dataset sintetico flintglass/PrismCpp-Hard-Corpus, compuesto por 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test oculto (hard_test).

La innovacion tecnica principal es el pipeline de verificacion por compilador: cada solucion se compila y ejecuta con GCC g++ en modo C++20 con -O2 -Wall -Wextra -Werror, sanitizador de comportamiento indefinido (UBSan) con -fno-sanitize-recover=all y _GLIBCXX_DEBUG activado. Esta verificacion se aplica tanto a tests unitarios visibles como a tests ocultos adversariales, de modo que el corpus contiene solo codigo que compila sin avisos y pasa las pruebas. La seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=2). No se mencionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de codigo C++20: cabeceras header-only de STL pura, con foco en compilacion limpia bajo -Werror y sin comportamiento indefinido bajo UBSan.
- Razonamiento de programacion de sistemas: estructuras de datos y primitivas de concurrencia (por ejemplo, ring buffers lock-free), segun el ejemplo de uso de la model card.
- Codigo verificado por compilador: el entrenamiento penaliza implicitamente avisos de compilacion y errores de sanitizador, lo que se traduce en una tasa de compilacion sin avisos del 76,4% frente al 19,0% del modelo base.
- Eficiencia de salida: reduce los tokens generados un 36,3% respecto al modelo base en la tarea evaluada (847,3 frente a 1.329,9 tokens medios).
- Conversacional: la etiqueta conversational figura en los metadatos del Hub; no se detallan capacidades de dialogo multi-turno.
- Tool calling, function calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de cabeceras C++20 header-only en proyectos con -Werror: el modelo esta entrenado para producir codigo que compila sin avisos y sin comportamiento indefinido, por lo que encaja en revisiones de codigo que rechazan cualquier warning y en pipelines con UBSan activado.
- Asistente de refactorizacion de contenedores y primitivas de concurrencia: el ejemplo de la model card (ring buffer lock-free) indica que puede abordar estructuras de datos de sistemas; se usaria como generador de borradores que luego pasan por la suite de tests del proyecto.
- Integracion en CI/CD como generador de parches candidatos: los parches se compilan con g++ -std=c++20 -Wall -Wextra -Werror -fsanitize=undefined y solo se aceptan si pasan los tests, aprovechando que el modelo ya reduce la tasa de errores de compilacion.
- Entorno de desarrollo local sin GPU dedicada: al distribuirse en GGUF Q4_K_M de 5,29 GB, puede ejecutarse con llama.cpp u Ollama en portatiles o estaciones de trabajo, lo que permite asistencia de codigo C++20 sin conexion.
- Generacion de tests unitarios adversariales: dado que el corpus incluye tests ocultos adversariales, el modelo puede emplearse para proponer casos limite que complementen los tests visibles de una libreria C++.
- Prototipado rapido de utilidades de sistemas: para tareas acotadas de STL pura (buffers, colas, estructuras de datos basicas), el modelo ofrece respuestas mas cortas que el base (847 frente a 1.330 tokens), lo que reduce el coste de revision manual.
- Evaluacion comparativa de modelos de codigo: sirve como referencia de un ajuste fino pequeno con verificacion por compilador frente a modelos generalistas de mayor tamano en tareas de C++20 estricto.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto hard_test (n=500), identicos para base y modelo entrenado:

| Modelo | All-Cpp20 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 61,40% | 73,8% | 73,6% | 61,4% | 1323,0 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 57,60% | 79,4% | 76,8% | 57,6% | 2090,0 |
| flintglass/PrismCpp-9B (9B) | 56,80% | 76,4% | 70,0% | 56,8% | 847,3 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 45,80% | 73,4% | 66,2% | 45,8% | 1200,9 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 29,40% | 50,6% | 46,4% | 29,4% | 1621,9 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 25,20% | 49,6% | 42,8% | 25,2% | 1432,6 |
| Identical Base (Qwen/Qwen3.5-9B) | 5,80% | 19,0% | 12,2% | 5,8% | 1329,9 |

Resumen de la mejora frente al base: Pass@1 de 5,80% a 56,80% (+51,00 puntos), tasa de compilacion sin avisos de 19,0% a 76,4% y tokens medios de 1.329,9 a 847,3 (-36,3%). Los benchmarks son self-contained (cabeceras C++20 de STL pura); proyectos CMake multi-unidad de traduccion y librerias de terceros quedan fuera de la distribucion evaluada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,29 GB, por lo que se necesita aproximadamente 5,5-6,5 GB de VRAM o memoria unificada, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con al menos 8 GB de VRAM es suficiente para el archivo Q4_K_M.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y en Apple Silicon con 8 GB o mas de memoria unificada. En GPUs de 8 GB el margen para contexto largo es reducido.
- Opciones de despliegue: llama.cpp (llama-cli con -hf flintglass/PrismCpp-9B-GGUF:Q4_K_M) y Ollama (ollama run hf.co/flintglass/PrismCpp-9B-GGUF:Q4_K_M). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el modelo genera 847,3 tokens medios por solucion en el conjunto evaluado, frente a 1.329,9 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Cpp20 Pass@1 (hard_test) | Zero-Warn Compile | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismCpp-9B-GGUF | 8.953.803.264 | no disponible | 56,80% | 76,4% | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 5,80% | 19,0% | no disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B (no confirmado como MoE en la informacion) | no disponible | 57,60% | 79,4% | no disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 45,80% | 73,4% | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 61,40% | 73,8% | no disponible en la informacion | Hugging Face |

La comparativa se limita al benchmark propio del autor (C++20 verificado con -Werror, UBSan y _GLIBCXX_DEBUG); no hay datos de benchmarks generalistas que permitan comparar en otras tareas. En ese benchmark, PrismCpp-9B queda por debajo de Gemma-4-31B-IT y ligeramente por debajo de GPT-OSS-120B en Pass@1, pero por encima de ambos en eficiencia de tokens (847,3 frente a 1.323,0 y 2.090,0) y con un tamano de 9B.

## Limitaciones y advertencias

- Distribucion sintetica: el entrenamiento usa exclusivamente datos sinteticos generados por profesores Apache-2.0 y verificados con GCC. Los benchmarks evaluan cabeceras C++20 self-contained de STL pura; proyectos CMake multi-unidad de traduccion y librerias C++ de terceros quedan explicitamente fuera de la distribucion evaluada, por lo que el rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion en APIs y detalles de compilador: aunque el corpus esta verificado, el modelo puede generar codigo que compila pero no cumple la especificacion funcional fuera de los patrones del corpus; se recomienda ejecutar siempre los tests del proyecto.
- Sesgo de dominio: es un especialista en C++20 de sistemas; no hay datos de rendimiento en otros lenguajes, en C++ anterior a C++20 ni en tareas generales de texto.
- Idiomas: no disponibles en la informacion; no se puede asumir soporte multilingue mas alla del heredado de Qwen/Qwen3.5-9B.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar tareas que requieran ventanas largas.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de desplegar en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 24 de diciembre de 2026; no hay evidencia de uso en produccion ni de validacion independiente de los resultados.
- Unica cuantizacion publicada: solo existe Q4_K_M; no hay versiones Q8_0, Q5_K_M ni de mayor precision para evaluar el impacto de la cuantizacion en la tasa de compilacion sin avisos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCpp-9B-GGUF
- Adaptador PEFT LoRA fuente: https://huggingface.co/flintglass/PrismCpp-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelos comparados citados en la model card: https://huggingface.co/google/gemma-4-31b-it, https://huggingface.co/openai/gpt-oss-120b, https://huggingface.co/deepseek/deepseek-v3.2, https://huggingface.co/qwen/qwen3.5-27b, https://huggingface.co/qwen/qwen3.6-35b-a3b
