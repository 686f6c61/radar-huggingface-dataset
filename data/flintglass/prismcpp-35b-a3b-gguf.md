# flintglass/PrismCpp-35B-A3B-GGUF

## Resumen

PrismCpp-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismCpp-35B-A3B, un ajuste fino tipo LoRA sobre Qwen/Qwen3.6-35B-A3B especializado en programacion C++20 de sistemas. Lo desarrolla el usuario flintglass y su proposito es generar codigo C++20 que compile sin avisos y pase pruebas unitarias bajo compilacion estricta con GCC (g++, -std=c++20, -Werror, UBSan y _GLIBCXX_DEBUG).

El modelo parte de una arquitectura MoE de 35.505.251.456 parametros totales con aproximadamente 3B activos (segun la nomenclatura A3B), lo que permite ejecutar un modelo de gran tamano con un coste computacional por token cercano al de un modelo de 3B. El ajuste se realizo sobre el corpus sintetico flintglass/PrismCpp-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado), con verificacion en vivo de cada solucion mediante el compilador GCC.

Su relevancia radica en que eleva la tasa de compilacion sin avisos del 42,4% al 88,4% y el Pass@1 en el conjunto de test reservado del 24,80% al 69,80% respecto al modelo base, manteniendo licencia Apache-2.0 y un tamano de archivo de 20,25 GB que cabe en GPUs de consumo de gama alta con cuantizacion Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), derivada de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el adaptador PEFT de origen, no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35.505.251.456 parametros totales y aproximadamente 3B activos por token. Sobre esta base se aplico un ajuste fino con adaptadores PEFT LoRA (repositorio flintglass/PrismCpp-35B-A3B), posteriormente fusionado y convertido a GGUF con cuantizacion Q4_K_M.

El entrenamiento utilizo exclusivamente el dataset sintetico flintglass/PrismCpp-Hard-Corpus, compuesto por 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado (hard_test). Cada solucion fue verificada en vivo con GCC g++ bajo los flags -std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG, tanto en pruebas unitarias visibles como en pruebas ocultas adversariales. La seleccion de checkpoint se realizo estrictamente sobre el conjunto de validacion (best_epoch=2). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo C++20 orientado a sistemas: cabeceras header-only, estructuras de datos y utilidades de bajo nivel.
- Cumplimiento estricto de compilacion: genera codigo que compila sin avisos bajo -Werror y pasa comprobaciones de comportamiento indefinido con UBSan y _GLIBCXX_DEBUG.
- Razonamiento sobre problemas de programacion de sistemas con pruebas unitarias adversariales.
- Generacion de texto conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Reduccion media de tokens generados: 899,3 tokens de media frente a 1301,0 del modelo base, un 30,9% menos.
- Soporte de tool calling, function calling, capacidades de agentes, modo thinking o multimodalidad: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de cabeceras C++20 header-only: el modelo produce codigo STL puro que compila con -Werror y UBSan, adecuado para bibliotecas de utilidades sin dependencias externas.
- Revision y correccion de codigo C++ existente: puede detectar y corregir avisos de compilacion, comportamiento indefinido y errores de estilo que rompen la compilacion estricta en pipelines de integracion continua.
- Asistencia en programacion de sistemas de bajo nivel: estructuras como buffers circulares, contenedores lock-free y utilitarios de concurrencia, con verificacion mediante pruebas unitarias generadas.
- Integracion en pipelines de CI/CD como generador de pruebas unitarias: su entrenamiento con pruebas visibles y ocultas lo hace util para crear tests que validen codigo C++ bajo flags estrictos.
- Despliegue local en estaciones de trabajo de desarrolladores: con cuantizacion Q4_K_M (20,25 GB) puede ejecutarse mediante llama.cpp u Ollama en GPUs de consumo de gama alta.
- Educacion y formacion en C++ moderno: sirve como asistente que explica y genera codigo conforme a estandares estrictos de C++20.
- Prototipado rapido de utilidades de sistemas: generacion de implementaciones funcionales verificables en cuestion de segundos con latencia reducida gracias a los 3B parametros activos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto hard_test (n=500), con el mismo protocolo de compilacion estricta para todos los modelos:

| Modelo | Pass@1 C++20 | Compilacion sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismCpp-35B-A3B (35B MoE / 3B activos) | 69,80% | 88,4% | 85,6% | 69,8% | 899,3 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 61,40% | 73,8% | 73,6% | 61,4% | 1323,0 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 57,60% | 79,4% | 76,8% | 57,6% | 2090,0 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 45,80% | 73,4% | 66,2% | 45,8% | 1200,9 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 29,40% | 50,6% | 46,4% | 29,4% | 1621,9 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 25,20% | 49,6% | 42,8% | 25,2% | 1432,6 |
| Base identico (Qwen/Qwen3.6-35B-A3B) | 24,80% | 42,4% | 38,4% | 24,8% | 1301,0 |

Mejora respecto al base: +45,00 puntos en Pass@1, +46,0 puntos en compilacion sin avisos y -30,9% en tokens medios generados.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 20,25 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, mas overhead de contexto y cache KV (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: NVIDIA A100 40GB o superior, H100, o GPUs de consumo con 24 GB o mas (RTX 4090, RTX 3090).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM o mas (RTX 4090, RTX 3090) con Q4_K_M; en tarjetas de 16 GB no cabe la cuantizacion Q4_K_M completa.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; tags del Hub indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo activa aproximadamente 3B parametros por token, lo que reduce el coste computacional respecto a un modelo denso de 35B.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 C++20 (hard_test) | Compilacion sin avisos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCpp-35B-A3B-GGUF | 35,5B MoE (aprox. 3B activos) | 69,80% | 88,4% | Apache-2.0 | Hugging Face (GGUF Q4_K_M) |
| Gemma-4-31B-IT | 31B (no disponible si MoE) | 61,40% | 73,8% | No disponible en la informacion | google/gemma-4-31b-it |
| GPT-OSS-120B | 120B (no disponible si MoE) | 57,60% | 79,4% | No disponible en la informacion | openai/gpt-oss-120b |
| Qwen3.6-35B-A3B (base) | 35,5B MoE (aprox. 3B activos) | 24,80% | 42,4% | Apache-2.0 | Qwen/Qwen3.6-35B-A3B |

La comparativa se limita al benchmark publicado por el autor sobre C++20 header-only con STL puro. No se dispone de datos de contexto, idiomas ni otros benchmarks para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Distribucion sintetica: los benchmarks evaluan cabeceras C++20 header-only con STL puro; proyectos con multiples unidades de traduccion, CMake y bibliotecas de terceros quedan fuera de la distribucion evaluada.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes o comportamiento incorrecto en casos no cubiertos por el corpus; la verificacion con compilador y pruebas unitarias sigue siendo necesaria en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el modelo hereda las limitaciones del base Qwen/Qwen3.6-35B-A3B, pero no se detallan en la model card.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial con atribucion y conservacion de avisos; el corpus de entrenamiento se declara 100% Apache-2.0.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion comunitaria extensa.
- Cuantizacion unica: solo se publica Q4_K_M; no hay variantes de mayor o menor precision en este repositorio, lo que limita el ajuste de calidad frente a recursos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCpp-35B-A3B-GGUF
- Adaptador PEFT LoRA de origen: https://huggingface.co/flintglass/PrismCpp-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
