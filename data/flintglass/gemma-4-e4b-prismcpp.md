# flintglass/Gemma-4-E4B-PrismCpp

## Resumen

`flintglass/Gemma-4-E4B-PrismCpp` es un adaptador LoRA (PEFT) de tipo Wave 50 entrenado sobre el modelo base `google/gemma-4-e4b-it`, especializado en programación de sistemas en C++20. Lo desarrolla el usuario flintglass y está publicado bajo licencia Apache-2.0. Su objetivo es mejorar la generación de código C++20 correcto y sin avisos de compilación, un problema donde los modelos generalistas de tamano pequeno fallan con frecuencia.

El adaptador se entrena exclusivamente sobre el corpus sintetico `flintglass/PrismCpp-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test oculto), donde cada solucion se verifica en vivo con GCC `g++` usando `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG` y pruebas unitarias adversariales ocultas. Segun la model card, el adaptador eleva el Pass@1 en el test oculto del 13,40 % al 58,60 % respecto al modelo base identico, y reduce la longitud media de salida un 39,9 %.

Es relevante porque demuestra que un ajuste fino pequeno y verificado por compilador puede acercar a un modelo de 4,5B efectivos al rendimiento de modelos mucho mayores (Gemma-4-31B-IT o GPT-OSS-120B) en una tarea tecnica acotada, con un coste de despliegue muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer `google/gemma-4-e4b-it` |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB en el repo; el modelo base tiene ~4,5B efectivos segun la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe una version GGUF `Q4_K_M` separada (`flintglass/Gemma-4-E4B-PrismCpp-GGUF`, 4,94 GB) |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT); GGUF `Q4_K_M` en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `google/gemma-4-e4b-it`, por lo que hereda la arquitectura transformer del modelo base. El ajuste se realiza sobre el corpus sintetico `flintglass/PrismCpp-Hard-Corpus`, compuesto por 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test oculto. La model card indica que el corpus se sintetizo con profesores Apache-2.0 y que cada solucion se verifico en vivo con GCC `g++` en modo C++20, con `-Werror`, UBSan (`-fsanitize=undefined -fno-sanitize-recover=all`) y `_GLIBCXX_DEBUG`, ademas de pruebas unitarias adversariales ocultas.

La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=2`). No se detalla en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni el numero de tokens de entrenamiento. La innovacion principal es el bucle de verificacion por compilador y sanitizadores durante la construccion del dataset, que garantiza que las respuestas de entrenamiento compilan sin avisos y no incurren en comportamiento indefinido.

## Capacidades

- Generacion de codigo C++20 con foco en programacion de sistemas (STL pura, cabeceras autocontenidas).
- Produccion de codigo que compila con `-Werror` y pasa UBSan y `_GLIBCXX_DEBUG` en la distribucion evaluada.
- Reduccion de la verbosidad: la model card reporta una disminucion del 39,9 % en tokens de salida medios frente al modelo base.
- Razonamiento tecnico sobre problemas de programacion de sistemas.
- Capacidades heredadas del modelo base `google/gemma-4-e4b-it` (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de cabeceras C++20 autocontenidas: el adaptador esta entrenado especificamente para producir cabeceras STL puras que compilan con `-Werror` y pasan UBSan, lo que lo hace adecuado para prototipado rapido de utilidades de sistemas.
- Asistencia en pipelines de CI con compilacion estricta: al reducir la tasa de avisos de compilacion (24,2 % a 79,4 % de compilacion sin avisos en el test oculto), el modelo puede integrarse como generador de parches que se validan automaticamente con `g++ -Werror`.
- Revision y correccion de codigo C++20: el modelo puede proponer correcciones orientadas a eliminar comportamiento indefinido, dado que fue entrenado con UBSan activo.
- Generacion de pruebas unitarias adversariales: el corpus incluye pruebas ocultas adversariales, por lo que el modelo puede ayudar a redactar casos limite para funciones de sistemas.
- Educacion y formacion en C++ moderno: util como asistente para explicar y generar ejemplos de C++20 correctos sin avisos.
- Despliegue local en entornos con recursos limitados: al ser un adaptador sobre un modelo de ~4,5B efectivos, puede ejecutarse en GPU de consumo mediante la version GGUF `Q4_K_M` con llama.cpp u Ollama.
- Automatizacion de tareas de refactorizacion acotadas: el modelo puede reescribir funciones para cumplir restricciones de compilacion estricta en un bucle de verificacion automatica.

## Benchmarks y rendimiento

Resultados del test oculto `hard_test` (`n=500`) reportados en la model card, comparando el modelo base identico con el adaptador entrenado y con otros modelos:

| Modelo | All-Cpp20 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 61,40 % | 73,8 % | 73,6 % | 61,4 % | 1323,0 |
| `flintglass/Gemma-4-E4B-PrismCpp` (4,5B efectivos) | 58,60 % | 79,4 % | 73,2 % | 58,6 % | 1034,9 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 57,60 % | 79,4 % | 76,8 % | 57,6 % | 2090,0 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 45,80 % | 73,4 % | 66,2 % | 45,8 % | 1200,9 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 29,40 % | 50,6 % | 46,4 % | 29,4 % | 1621,9 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 25,20 % | 49,6 % | 42,8 % | 25,2 % | 1432,6 |
| Base identico (`google/gemma-4-e4b-it`) | 13,40 % | 24,2 % | 21,0 % | 13,4 % | 1723,1 |

Mejora del adaptador frente al modelo base identico: +45,20 puntos en All-Cpp20 Pass@1, +55,2 puntos en tasa de compilacion sin avisos y -39,9 % en tokens de salida medios. Los benchmarks son auto-contenidos y se limitan a cabeceras C++20 con STL pura; proyectos CMake multi-unidad de traduccion y bibliotecas de terceros quedan fuera de la distribucion evaluada.

## Requisitos de hardware

- VRAM estimada para el adaptador solo: muy baja (el repo ocupa 0,3 GB en safetensors); requiere cargar ademas el modelo base `google/gemma-4-e4b-it`.
- VRAM estimada para el modelo base en precision completa: no disponible en la informacion proporcionada.
- Version GGUF `Q4_K_M`: 4,94 GB de pesos, apta para GPU de consumo con al menos ~6-8 GB de VRAM efectiva.
- GPU recomendadas: no detalladas en la informacion disponible; por tamano, cabe en RTX 4090, RTX 3090 y GPUs de gama media-alta en cuantizacion Q4_K_M; para precision completa se requeririan GPUs de datacenter tipo A100 o H100.
- Opciones de despliegue: `llama.cpp` y Ollama mediante el repo GGUF `flintglass/Gemma-4-E4B-PrismCpp-GGUF`; carga del adaptador via PEFT + Transformers con el snippet de la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Cpp20 Pass@1 | Zero-Warn Compile | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `flintglass/Gemma-4-E4B-PrismCpp` | ~4,5B efectivos (base) | No disponible | 58,60 % | 79,4 % | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| `google/gemma-4-31b-it` | 31B | No disponible | 61,40 % | 73,8 % | No disponible en la informacion | Hugging Face |
| `openai/gpt-oss-120b` | 120B | No disponible | 57,60 % | 79,4 % | No disponible en la informacion | Hugging Face |
| `deepseek/deepseek-v3.2` | No disponible | No disponible | 45,80 % | 73,4 % | No disponible en la informacion | Hugging Face |
| `qwen/qwen3.5-27b` | 27B | No disponible | 29,40 % | 50,6 % | No disponible en la informacion | Hugging Face |
| `qwen/qwen3.6-35b-a3b` | 35B (A3B) | No disponible | 25,20 % | 49,6 % | No disponible en la informacion | Hugging Face |
| `google/gemma-4-e4b-it` (base) | ~4,5B efectivos | No disponible | 13,40 % | 24,2 % | No disponible en la informacion | Hugging Face |

El adaptador iguala o supera en Pass@1 a modelos de 27B, 35B y 120B en la tarea C++20 evaluada, con la mejor tasa de compilacion sin avisos junto a GPT-OSS-120B y la menor longitud media de salida de la tabla.

## Limitaciones y advertencias

- Distribucion evaluada restringida: los benchmarks cubren cabeceras C++20 autocontenidas con STL pura; proyectos CMake multi-unidad de traduccion y bibliotecas de terceros quedan fuera y su rendimiento en esos escenarios no esta medido.
- Naturaleza sintetica del corpus: los datos de entrenamiento son sinteticos y generados por profesores Apache-2.0, con el sesgo que ello implica hacia los patrones de esos profesores.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion fuera de la tarea C++20; el comportamiento en dominios generales depende del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el adaptador esta orientado a codigo y no se documenta su comportamiento multilingue.
- Contexto maximo: no disponible.
- Licencia: Apache-2.0 para el adaptador; el uso comercial tambien depende de los terminos del modelo base `google/gemma-4-e4b-it`, que no se detallan en la informacion proporcionada.
- El adaptador no es autonomo: requiere cargar el modelo base para la inferencia en formato PEFT; para despliegue local independiente debe usarse el repo GGUF.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad registrada.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCpp
- Repositorio GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCpp-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Modelo comparado Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it
- Modelo comparado GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b
- Modelo comparado DeepSeek-V3.2: https://huggingface.co/deepseek/deepseek-v3.2
- Modelo comparado Qwen3.5-27B: https://huggingface.co/qwen/qwen3.5-27b
- Modelo comparado Qwen3.6-35B-A3B: https://huggingface.co/qwen/qwen3.6-35b-a3b
