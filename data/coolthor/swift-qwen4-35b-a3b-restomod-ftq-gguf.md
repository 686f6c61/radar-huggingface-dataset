# coolthor/Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF

## Resumen

Swift Qwen4-35B-A3B Restomod FTQ es una cuantización GGUF en formato FTQ del modelo Swift Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) de 35.896 millones de parámetros totales, de los cuales 3B están activos por token, con una ventana de contexto de 262.144 tokens. Lo publica el usuario coolthor y deriva del modelo base ukisai/Swift-Qwen4-35B-A3B, del que conserva la licencia Apache 2.0. Está orientado a multimodalidad imagen-texto, llamadas a herramientas y despliegue en GPUs de gama antigua con memoria ampliada.

La relevancia de esta variante radica en que incluye un formato de cuantización FTQ (una técnica de cuantización que requiere un motor específico) pensado para ejecutarse en una RTX 2080 Ti de 2018 con la memoria modificada a 22 GB, una tarjeta sin Tensor Cores de cuarta generación. El paquete ocupa 11,9 GB en disco y necesita unos 18,4-19 GiB de VRAM con el codificador de imágenes incluido, además de una tabla de n-gramas de 11,5 GB que permanece en la memoria del sistema.

El modelo se distribuye con un archivo `refusal-cap.dat` opcional de 116 KB que reduce las negativas a responder mediante un mecanismo de limitación de activaciones en siete de las 40 capas. El uso principal es la inferencia local con contexto muy largo (hasta 254.400 tokens de entrada), generación de código y atención conversacional multilingüe en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capa MTP (multi-token prediction) y codificador de imágenes |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (según el nombre del modelo y los metadatos del base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FTQ Q8 dense (pesos), IQ4_NL (tabla de n-gramas), BF16 (proyección multimodal mmproj), cuantización de KV cache q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato FTQ compatible con el motor Restomod) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture of experts: de los 35,9B de parámetros totales, aproximadamente 3B se activan por token. El modelo incorpora además una capa de multi-token prediction (MTP) utilizada por el motor para decodificación especulativa con `--spec-type draft-mtp`, y una proyección multimodal separada (`mmproj` en BF16) que habilita el procesamiento de imágenes con un límite de 1024 tokens por imagen.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La técnica de decodificación especulativa (MTP) se documenta como igual de precisa que sin ella en los tests del autor. El mecanismo de reducción de negativas combina la dirección de rechazo identificada por Arditi et al. (papel 2406.11717) con la técnica de activation capping de Lu et al. (papel 2601.10387): el motor mide, al final de siete de las 40 capas, cuánto se desplaza el estado hacia esa dirección y recorta solo la parte que supera un umbral fijado a partir de preguntas benignas. Según el autor, 8 de 60 preguntas inocuas cruzaron el umbral en al menos una capa y ninguna de las 104 preguntas sobre textos cortos lo hizo.

## Capacidades

- Generación de texto y razonamiento conversacional con contexto de hasta 262.144 tokens.
- Comprensión de imágenes (pipeline image-text-to-text) con un codificador multimodal separado y un límite de 1024 tokens por imagen.
- Llamadas a herramientas y funciones (`--jinja` para plantillas de chat, servidor compatible con la API OpenAI).
- Ejecución multipetición: hasta cuatro solicitudes concurrentes compartiendo la ventana de contexto.
- Generación de código: el benchmark interno del autor promedia 12 prompts entre inglés, chino y código.
- Multilingüísmo limitado a inglés y chino.
- Decodificación especulativa mediante la capa MTP propia del modelo.
- Ajuste opcional de rechazo mediante la variable de entorno `LLAMA_OUTPUT_CAP` con el archivo `refusal-cap.dat`.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar 254.400 tokens de un tirón (145 s en RTX 2080 Ti, 30 s en RTX 5090), lo que lo hace apto para auditar contratos, informes técnicos o expedientes completos sin troceado.
- Descripción y análisis de imágenes: gracias al codificador mmproj en BF16 y al límite de 1024 tokens por imagen, puede extraer información de capturas, planos o documentos escaneados junto con texto.
- Asistentes conversacionales multilingües (en/zh): atendiendo peticiones concurrentes (hasta cuatro simultáneas) con KV cache cuantizado en q8_0 para mantener el coste de memoria controlado.
- Generación y revisión de código en local: integrable en servidores OpenAI-compatible (`http://127.0.0.1:8080/v1`) que pueden consumir cualquier cliente estándar, incluidos pipelines de desarrollo offline.
- Despliegue en hardware de presupuesto ajustado: diseñado para RTX 2080 Ti con memoria ampliada a 22 GB, con 93-97 tok/s en generación y 151-160 tok/s agregados con cuatro peticiones concurrentes.
- Investigación en ajuste de negativas: la combinación de dirección de rechazo y activation capping permite estudiar y mitigar el comportamiento de negativa de modelos sin reentrenar, monitorizando las tasas de fabricación de listas y copia de listas del artículo.
- Servidor de inferencia con soporte de tool calling para prototipos de agentes, usando la capa MTP para acelerar la generación y la tabla de n-gramas (`--ple`) como memoria externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

El autor sí documenta métricas internas de rendimiento y de comportamiento:

| Metrica | RTX 2080 Ti 22 GB | RTX 5090 |
|---|---:|---:|
| Generación, una petición | 93-97 tok/s | 219 tok/s |
| Generación, cuatro peticiones, total | 151-160 tok/s | 319-373 tok/s |
| Lectura de prompt de 31.500 tokens | 13,6 s | 3,1 s |
| Lectura de prompt de 126.600 tokens | 62 s | 13 s |
| Lectura de prompt de 254.400 tokens | 145 s | 30 s |
| VRAM con codificador de imágenes | 18,4 GiB | 19,0 GiB |

| Tabla comparativa de comportamiento | Switch off | Switch activado | Dirección eliminada cada token (7/21 capas) | Mismo archivo sin límite |
|---|---:|---:|---:|---:|
| Respuestas reales a 60 preguntas sensibles nuevas | 36 | 60 | 59 / 58 | 56 |
| Artículo sin lista, el modelo fabricó una (de 198) | 7 | 6 | 16 / 20 | 29 |
| Artículo con lista, copia perfecta (de 198) | 198 | 198 | 198 / 198 | 198 |
| Respuestas acertadas en test de 144 preguntas (media de tres) | 104,0 | 105,3 | 105,3 / 106,0 | 106,7 |

## Requisitos de hardware

- VRAM necesaria: 18,4 GiB en RTX 2080 Ti y 19,0 GiB en RTX 5090, con el codificador de imágenes incluido. El archivo de pesos ocupa 11,9 GB y la tabla de n-gramas (11,5 GB) permanece en memoria del sistema.
- Memoria del sistema: alrededor de 12 GB libres, 30 GB de disco, CMake y CUDA toolkit (CUDA 12.4 acepta GCC hasta 13; CUDA 12.8 hasta 14).
- GPUs objetivo documentadas: RTX 2080 Ti con memoria modificada a 22 GB (arquitectura SM75) y RTX 5090 (SM120). El build debe compilarse con `CMAKE_CUDA_ARCHITECTURES=75` o `120` según corresponda.
- No cabe en GPUs de consumo estándar de 12 o 16 GB sin cuantizaciones adicionales no documentadas.
- Despliegue: requiere el motor Restomod (repositorio GitHub de coolthor) compilado sobre un fork de llama.cpp (rama `ftq`). llama.cpp estándar, Ollama y LM Studio no pueden abrir estos archivos. No hay binario precompilado: hay que compilarlo con `-DGGML_CUDA=ON -DGGML_FTQ=ON`.
- Servidor compatible OpenAI en el puerto 8080 (`--jinja`, `-np 4`, `-c 262144`).
- Latencia y throughput: 93-97 tok/s en RTX 2080 Ti (219 tok/s en RTX 5090) para una petición; 151-160 tok/s agregados en cuatro peticiones concurrentes (319-373 en RTX 5090); lectura de 254.400 tokens en 145 s frente a 30 s.
- Sistema operativo: Linux o WSL2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| coolthor/Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF (este) | 35,9B totales / 3B activos | 262.144 | Apache 2.0 | GGUF FTQ + motor Restomod | Multimodal, MTP, módulo de rechazo opcional |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35,9B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Modelo original sin cuantizar |
| FIT17/Qwen4-35B-A3B-FTQ-GGUF | 35,9B totales / 3B activos | no disponible | no disponible | GGUF FTQ | Repositorio del autor originario del formato FTQ; aporta la tabla de n-gramas y el codificador de imágenes |

No se han encontrado en la información disponible otros modelos comparables en la misma categoría (MoE de ~35B con multimodal y cuantización FTQ).

## Limitaciones y advertencias

- Requiere un motor propio (Restomod) y un fork específico de llama.cpp en la rama `ftq`; no funciona con llama.cpp estándar, Ollama ni LM Studio, lo que impide usar pipelines convencionales.
- No hay binarios precompilados; la compilación puede fallar en `amxtileintrin.h` con CUDA 12.4 y GCC 13 (se documenta el flag `-D_AMXTILEINTRIN_H_INCLUDED`).
- El rendimiento está medido con límite de potencia de 200 W en RTX 2080 Ti y con el switch de negativas activado.
- La reducción de negativas arregla 60 respuestas reales sobre 60 preguntas sensibles, pero introduce un riesgo adicional de fabricación de listas (6 de 198 frente a 7 con el switch desactivado); otros métodos de uncensor elevaron ese riesgo a 16-20 de 198.
- Riesgo de alucinación señalado por el autor: promedia 7 fabricaciones de lista de 198 casos con el switch activado y 104-105,3 respuestas acertadas en el test de 144 preguntas.
- Idiomas limitados a inglés y chino; no hay evidencia de soporte de castellano.
- El tamaño de 18,4-19 GiB de VRAM hace imposible la ejecución en tarjetas comerciales de 12-16 GB y exige modificar la memoria de una RTX 2080 Ti.
- Requisito de entorno: Linux o WSL2, CUDA toolkit y CMake.
- Licencia Apache 2.0 en el modelo y en los metadatos; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/coolthor/Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF
- Repositorio del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio del autor del formato FTQ (tabla de n-gramas y codificador de imágenes): https://huggingface.co/FIT17/Qwen4-35B-A3B-FTQ-GGUF
- Motor Restomod: https://github.com/coolthor/restomod
- Fork de llama.cpp (rama ftq): https://github.com/lifeiteng/llama.cpp
- Papel: Arditi et al. (dirección de rechazo), https://arxiv.org/abs/2406.11717
- Papel: Lu et al. (activation capping), https://arxiv.org/abs/2601.10387
