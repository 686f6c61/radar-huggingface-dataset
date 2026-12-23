# beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw es una cuantización de tercera generación del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario beamster. Se trata de un modelo de arquitectura MoE (mixture of experts) de tipo image-text-to-text, es decir, multimodal con entrada de imagen y texto, orientado a inferencia nativa en Apple Silicon mediante el motor sushi. La cuantización emplea el esquema STQ (Sushi Tensor Quantization) con códigos bidimensionales `pair1` para los expertos enrutados, logrando una media de 2,70 bits por peso en esas capas y 6 bits en el tronco y en `lm_head`.

El objetivo de esta versión es que el modelo completo, incluyendo el tower de visión, las tablas Engram y las tres etapas de decodificación especulativa DSpark, quepa en memoria unificada de un Mac de 256 GB. El repositorio ocupa 597,1 GB en disco, de los cuales 183,1 GiB corresponden a pesos y 189,1 GiB a tablas Engram que se transmiten desde SSD. Soporta hasta 1.048.576 tokens de contexto, lo que lo sitúa en la categoría de contexto largo extremo.

Su relevancia actual radica en que demuestra que un MoE multimodal de gran escala puede ejecutarse íntegramente en hardware de consumo de Apple con una degradación de calidad medida y acotada (94,6 % de coincidencia top-1 frente al modelo original en la evaluación interna del autor). La licencia MIT heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text, 40 capas con 384 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ `pair1` (2,70 bits medios) en expertos enrutados; STQ `spec1` (6 bits) en tronco y `lm_head`; embedding 8-bit affine (g=64); Engram en FP8 E4M3 con escalas E8M0; vision tower en bf16; etapas DSpark: expertos a 2,5 bits y tronco a 5 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizados con STQ, para el motor sushi) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas y 384 expertos enrutados por capa. La cuantización STQ sustituye los pesos de los expertos por códigos bidimensionales `pair1` (`pair1-w16-v1`) en orden de tile pair-major, alcanzando 2,70 bits medios; el tronco y la cabeza de salida usan `spec1` (`spec1-w15`) a 6 bits. Los embeddings se cuantizan con affine de 8 bits con grupo 64. Las tablas Engram se mantienen en los pesos originales FP8 E4M3 con escalas E8M0 y se transmiten desde SSD en lugar de residir en memoria.

Incluye tres etapas de decodificación especulativa DSpark: los expertos de cada etapa se cuantizan con `pair1` a 2,5 bits y el tronco de cada etapa con `spec1` a 5 bits. El tower de visión se conserva en bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto.
- Generación de código y matemáticas (categorías evaluadas en la model card).
- Capacidades multilingües (categoría `multilingual` evaluada).
- Contexto largo de hasta 1.048.576 tokens.
- Decodificación especulativa integrada mediante DSpark (3 etapas).
- Inferencia nativa en Apple Silicon a través del motor sushi.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar hasta 1.048.576 tokens de contexto, lo que permite ingerir manuales técnicos completos con figuras y diagramas en una sola pasada sin fragmentación.
- Asistente de código en local para desarrolladores con Mac: al residir íntegramente en 256 GB de memoria unificada, permite autocompletado y revisión de código sin conexión a servicios externos, con la categoría `code` evaluada en 98,3 % de coincidencia top-1 frente al original.
- Investigación con datos sensibles: al ejecutarse localmente en Apple Silicon con licencia MIT, es adecuado para entornos donde no se permite enviar datos a la nube, como análisis de historiales o documentación interna.
- Razonamiento matemático y STEM asistido: las categorías `math` (96,5 %) y `stem` (95,4 %) mantienen alta fidelidad tras la cuantización, lo que lo hace viable para tutoría o verificación de cálculos en local.
- Generación de texto multilingüe: la categoría `multilingual` conserva el 95,6 % de coincidencia, útil para traducción y redacción en varios idiomas en estaciones de trabajo Apple.
- Prototipado de pipelines multimodales: al incluir el vision tower en bf16 y soportar image-text-to-text, sirve para experimentar con flujos de visión y lenguaje en investigación sin infraestructura de GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio documenta métricas v1 frente a v2, lo que lo convierte en referencia práctica para estudiar el impacto de STQ en calidad.

## Benchmarks y rendimiento

La model card incluye una evaluación interna del autor (`8cat 16×512`) frente al modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, sobre 16 prompts y 8.192 tokens (7.855 posiciones hasta el primer EOS) en el motor sushi. Los valores son métricas de divergencia (menor es mejor) con porcentaje de coincidencia top-1 entre paréntesis:

| Categoria | 2.7bpw v1 | 2.7bpw v2 (top-1) | Delta vs v1 |
|---|---:|---:|---:|
| code | 0,0070 | 0,0066 (98,3 %) | -5,7 % |
| math | 0,0160 | 0,0135 (96,5 %) | -15,6 % |
| reasoning | 0,0427 | 0,0403 (93,2 %) | -5,6 % |
| design | 0,0603 | 0,0510 (94,0 %) | -15,4 % |
| wikitext | 0,0659 | 0,0505 (94,4 %) | -23,4 % |
| multilingual | 0,0583 | 0,0526 (95,6 %) | -9,8 % |
| story | 0,1057 | 0,0984 (89,8 %) | -6,9 % |
| stem | 0,0262 | 0,0186 (95,4 %) | -29,0 % |
| all | 0,0478 (94,2 %) | 0,0414 (94,6 %) | -13 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: diseñado para residir íntegramente en un Mac con 256 GB de memoria unificada; el repositorio ocupa 597,1 GB en disco (183,1 GiB de pesos y 189,1 GiB de tablas Engram transmitidas desde SSD).
- GPU: exclusivamente Apple Silicon; requiere macOS 26.2 o posterior.
- Compatibilidad con GPU de consumo NVIDIA: no disponible; el formato STQ y el motor sushi son específicos de Apple Silicon.
- Opciones de despliegue: motor sushi (https://github.com/beamivalice/sushi), con instrucciones de instalación y flags en https://github.com/beamivalice/sushi/blob/main/docs/usage.md. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw (v2) | no disponible | 1.048.576 | STQ 2,7 bpw + 6 bits tronco | MIT | Apple Silicon (sushi) |
| DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw (v1) | no disponible | no disponible | STQ 2,7 bpw | MIT | Apple Silicon (sushi) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | FP8 original | MIT | GPU / general |

La v2 mejora a la v1 en todas las categorías evaluadas (13 % de reducción media de divergencia). Frente al modelo base, mantiene un 94,6 % de coincidencia top-1 global. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere exclusivamente Apple Silicon con macOS 26.2 o posterior; no es ejecutable en GPU NVIDIA ni en otros entornos sin el motor sushi.
- La cuantización a 2,70 bits introduce degradación medible: la categoría `story` cae al 89,8 % de coincidencia top-1 y `reasoning` al 93,2 %, lo que puede afectar tareas creativas o de razonamiento complejo.
- Las tablas Engram se transmiten desde SSD, por lo que el rendimiento depende de la velocidad del almacenamiento y puede degradarse si el disco es lento.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de esta cuantización.
- La licencia MIT se hereda del modelo base; conviene revisar la licencia original de deepseek-ai/DeepSeek-V4.1-Flash-1214 para condiciones adicionales.
- No se indica soporte de tool calling ni de agentes; su uso en pipelines de producción con function calling debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor sushi: https://github.com/beamivalice/sushi
- Documentación de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Perfil de STRML (optimizaciones de encoder y kernels Metal): https://github.com/STRML
- Referencia externa sobre consumo energético de modelos de razonamiento: https://gist.github.com/mdodkins/9b49624855cc41570c9d1012e0d5d157
