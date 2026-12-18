# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) de 95.192.439.439 parámetros totales y 6.700 millones de parámetros activos por token, desarrollado por Mistral en colaboración con NVIDIA. Este repositorio, publicado por el usuario Me-Daniel, contiene una cuantización GGUF de 30,7 GB en disco (29,8 GB en memoria de GPU) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, pensada para ejecutarse en Macs de 48 GB o en GPUs de 32 GB como la RTX 5090.

La relevancia de esta ficha radica en que la cuantización emplea una mezcla heterogénea de tipos (media de 2,58 bits por peso, etiquetada como Q2_K) construida con una matriz de importancia de unos 520.000 tokens, logrando una divergencia KL un 74 % inferior a la del archivo IQ2_M de AtomicChat (34,7 GB) y un 42 % inferior a la del IQ2_XXS (28,9 GB), según los datos del autor. El modelo es solo de texto por ahora y requiere llama.cpp release b13445 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capas recurrentes y atención dispersa |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6.700 millones (6,7B) por token |
| Longitud de contexto | Hasta 128K (soporte de atención dispersa a partir de 16.384 tokens) |
| Tipos de cuantizacion | GGUF mixto: Q2_K nominal (media 2,58 bits/peso); expertos enrutados IQ2_XXS, up-projections de capas 3-25 en IQ2_XS, down-projections de capas 14-25 en IQ3_XXS, atención/shared expert/latent en Q6_K, router y tensores auxiliares en Q8_0 o superior |
| Idiomas soportados | No disponible (la model card no lista idiomas; los tests incluyen inglés, chino y código) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parámetros con 6,7B activos por token. La arquitectura combina 8 capas de atención con 32 capas recurrentes: solo las 8 capas de atención mantienen una caché creciente, mientras que las 32 recurrentes mantienen un estado de tamaño fijo, de modo que el contexto largo tiene un coste de memoria bajo (0,8 GB adicionales a 32K y 2,8 GB a 128K sobre los 29,8 GB de pesos). Dispone además de atención dispersa que se activa a partir de 16.384 tokens.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La cuantización de este repositorio se construyó con una matriz de importancia de aproximadamente 520.000 tokens de texto y chat mixtos en el formato v15 del modelo, más ocho secuencias de 8.192 tokens para incluir la ruta de atención de contexto largo. Los expertos enrutados se requantizaron desde los pesos MXFP4 originales de Mistral, y el layout se eligió puntuando cada cambio candidato por KL ganada por GB.

## Capacidades

- Generación de texto conversacional en el template de chat v15 del modelo.
- Razonamiento con niveles de esfuerzo configurables (la model card menciona "reasoning effort low" y "default reasoning effort").
- Generación de código (evaluado en el conjunto de test "Code").
- Matemáticas (incluido en los prompts mixtos de evaluación).
- Tool calling / function calling: parsea con `--jinja` en llama.cpp; 10 de 10 en una prueba pequeña.
- Capacidades multilingües parciales: los tests cubren inglés y chino.
- Contexto largo con coste de memoria reducido gracias a las capas recurrentes.
- Solo texto: no hay soporte de visión ni audio.

## Casos de uso

- Asistente conversacional local en Mac de 48 GB: el modelo cabe con 32K de contexto y unos 4 GB de margen, lo que permite ejecutar un chatbot multi-turno completamente en local sin depender de la nube.
- Inferencia en GPU de consumo (RTX 5090 de 32 GB): cabe entero en la GPU a 32K de contexto con unos 2,5 GB de margen, adecuado para prototipado y desarrollo de aplicaciones de texto.
- Generación de código asistida: el modelo obtiene KL de 0,217 en el conjunto de código, el más bajo de los seis evaluados, lo que indica buena fidelidad en tareas de programación.
- Agentes con tool calling: el template v15 y el parseo con `--jinja` permiten integrar el modelo en pipelines de agentes que invocan funciones externas.
- Procesamiento de documentos largos: con 128K de contexto y solo 2,8 GB adicionales de memoria, es viable resumir o analizar documentos extensos en hardware de 48 GB o más.
- Despliegue en servidores con GPU de 48 GB o más (RTX 6000 Ada, RTX PRO 6000, L40S, A6000): permite contexto largo con holgura para cargas de producción.
- Escenarios con presupuesto de memoria ajustado en GPU de 24 GB: descargando parte de las capas de expertos a RAM del sistema con `--n-cpu-moe`, aunque con menor velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de divergencia KL frente al modelo original (menor es mejor):

| Test set | Este archivo (30,7 GB) | IQ2_M (AtomicChat, 34,7 GB) | Diferencia | IQ2_XXS (AtomicChat, 28,9 GB) | Diferencia |
|---|---|---|---|---|---|
| Respuestas propias del modelo | 0,334 | 1,303 | -74 % | 0,580 | -42 % |
| Wiki en inglés | 0,366 | 1,261 | -71 % | 0,677 | -46 % |
| Código | 0,217 | 0,649 | -67 % | 0,334 | -35 % |
| Chino | 0,440 | 1,140 | -61 % | 0,743 | -41 % |
| Prosa | 0,399 | 1,403 | -72 % | 0,770 | -48 % |
| Tool calls | 0,128 | 0,443 | -71 % | 0,197 | -35 % |
| Memoria de GPU | 29,8 GB | 33,8 GB | -4,0 GB | 28,1 GB | +1,7 GB |

Otros datos del autor: la ratio geométrica pareada de KL frente a IQ2_M es 0,247 (intervalo 95 %: 0,226-0,272, 10.000 remuestreos bootstrap sobre 41 chunks), con KL inferior en los 41 chunks. En chunks de 16.384 tokens, pasada la activación de la atención dispersa, la KL en respuestas propias es 0,317. Frente a un layout de cuantización dinámica al estilo convencional (30,9 GB), la ratio pareada es 0,84 (intervalo 0,82-0,87) con 0,25 GB menos de memoria. En una comprobación greedy con 20 prompts no se produjeron bucles de repetición.

## Requisitos de hardware

- VRAM estimada: 29,8 GB de pesos; 30,6 GB totales a 32K de contexto; 32,6 GB totales a 128K (medido como suma de buffers CUDA en RTX PRO 6000). La tabla de embeddings (0,9 GB) permanece en RAM del sistema.
- Mac de 48 GB: cabe con 32K de contexto y unos 4 GB de margen (presupuesto de GPU por defecto de 32 o 36 GiB según el Mac).
- Mac de 64 GB o más: cabe con contexto largo (43 GiB o más por defecto).
- GPU de 32 GB (RTX 5090): cabe entera en GPU a 32K con unos 2,5 GB de margen (menos si la tarjeta también maneja pantalla).
- GPU de 24 GB + 32 GB de RAM del sistema o más: cabe descargando parte de las capas de expertos a RAM con `--n-cpu-moe`, a costa de velocidad.
- GPU de 48 GB o más (RTX 6000 Ada, RTX PRO 6000, L40S, A6000): cabe con contexto largo.
- Opciones de despliegue: llama.cpp release b13445 o superior (soporte añadido en el PR #35028, fusionado el 17 de diciembre de 2026); verificado en b13448. No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (NemoChonk 95B A7B, 30,7 GB) | 95B totales / 6,7B activos | Hasta 128K | 29,8 GB | mistral-5-ecosystem-open-weight-license | Hugging Face (Me-Daniel) |
| IQ2_M de AtomicChat (34,7 GB) | 95B totales / 6,7B activos | Hasta 128K | 33,8 GB | misma licencia base | Hugging Face (AtomicChat) |
| IQ2_XXS de AtomicChat (28,9 GB) | 95B totales / 6,7B activos | Hasta 128K | 28,1 GB | misma licencia base | Hugging Face (AtomicChat) |
| Modelo base BF16 con expertos MXFP4 (ox-ox) | 95B totales / 6,7B activos | Hasta 128K | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (ox-ox) |

La comparativa se limita a cuantizaciones del mismo modelo base; no se dispone de datos de modelos de otros autores con los que comparar rendimiento.

## Limitaciones y advertencias

- Solo texto: no hay capacidades de visión ni audio en esta versión.
- La cuantización a 2,58 bits por peso implica pérdida de fidelidad respecto al modelo original, aunque el autor reporta KL inferior a la de las alternativas comparadas.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks estándar no se han publicado.
- Idiomas soportados no declarados oficialmente; los tests solo cubren inglés y chino.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan en la información proporcionada las restricciones concretas para uso comercial; es necesario consultar el archivo LICENSE.md del repositorio.
- Requiere llama.cpp b13445 o superior; versiones anteriores no cargan el archivo.
- En GPU de 24 GB la inferencia es más lenta por la descarga de capas de expertos a RAM del sistema.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.
- No se dispone de datos de latencia ni throughput para planificar cargas de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pull request de llama.cpp con soporte del modelo: #35028 (fusionado el 17 de diciembre de 2026)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
