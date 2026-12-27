# kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF

## Resumen
Gemma-4-26B-A4B-it-ROCmFP4-GGUF es una cuantización post-entrenamiento del checkpoint instruction-tuned Gemma 4 26B-A4B de Google, preparada por el usuario kingjones777 para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 con gráficos Radeon 8060S y 128 GB de memoria unificada). Se trata de un modelo de mezcla de expertos (MoE) multimodal de aproximadamente 26 000 millones de parámetros totales con unos 4000 millones de parámetros activos por token, tal como indica el nombre del modelo base.

El problema que resuelve es la falta de formatos de cuantización optimizados para las GPUs AMD de consumo y APUs Strix Halo: el autor introduce formatos propietarios ROCmFP4 (4,25/4,5 bits por peso con escalas cada 32 pesos) y ROCmFPX (6,5/8,25 bits por peso), que reducen el peso de los ficheros hasta 13,45 GiB en Q4 para permitir la inferencia local en memoria unificada de 128 GB. Incluye además un asistente MTP (Multi-Token Prediction) para decodificación especulativa y un fichero mmproj para entrada de imágenes.

Es relevante en el momento actual porque permite ejecutar un modelo multimodal de 26B MoE en hardware AMD sin GPU dedicada con memoria de más de 24 GB, obteniendo tasas de prefill de casi 2000 tokens/s y de generación de 60-80 tokens/s con decodificación especulativa, y compatible con servidores de la API OpenAI a través de la herramienta Super Roc.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal (pipeline image-text-to-text) según el model card; estructura interna no detallada |
| Parametros totales | 25.233.142.046 (~25,2 B) según metadatos del Hub |
| Parametros activos | ~4B por token (según la model card, "about 4B active parameters per token") |
| Longitud de contexto | No disponible en la información; el autor ofrece un ejemplo de servidor con `-c 10240` |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits/peso), ROCmFPX (6,5 y 8,25 bits/peso), Q6_K, Q8_0; routers, normas y escalas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | GGUF (tipos de tensor ROCmFP4/ROCmFPX personalizados; incompatibles con cargadores GGUF genéricos) |

| Fichero | Cuantización | Bits/peso medio | Tamaño |
|---|---|---:|---:|
| `gemma-4-26B-A4B-it-Q4_0_ROCMFP4_FAST_COHERENT.gguf` | 4 bits ROCmFP4 | 4,33 | 13,66 GB |
| `gemma-4-26B-A4B-it-Q4_0_ROCMFP4_COHERENT.gguf` | 4 bits ROCmFP4 | 4,57 | 14,42 GB |
| `gemma-4-26B-A4B-it-Q6_0_ROCMFPX_AGENT.gguf` | Mixta 6 y 8 bits ROCmFPX | 7,42 | 23,4 GB |
| `gemma-4-26B-A4B-it-Q8_0_ROCMFPX.gguf` | 8 bits ROCmFPX | 8,27 | 26,08 GB |
| `gemma-4-26B-A4B-it-Q8_0_ROCMFPX_AGENT.gguf` | 8 bits Q8_0 + ROCmFPX | 8,39 | 26,47 GB |
| `mmproj-BF16.gguf` | BF16/FP32 | no aplica | 1,19 GB |
| `mtp-gemma-4-26B-A4B-it-Q8_0.gguf` | Q8_0 (asistente MTP) | no aplica | 0,45 GB |

## Arquitectura y entrenamiento
El modelo es una cuantización post-entrenamiento del checkpoint instruction-tuned `google/gemma-4-26B-A4B-it` (la model card señala que Google publica además una versión QAT con pesos entrenados específicamente para cuantización Q4_0, distinta de esta cuantización post-entrenamiento). La arquitectura subyacente es de mezcla de expertos con unos 26 000 millones de parámetros totales y aproximadamente 4000 millones activos por token, con capacidad multimodal image-text-to-text. No se detalla información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; esos datos corresponden al modelo base y no aparecen en la información proporcionada.

Por parte del autor, la innovación técnica está en la cuantización específica para AMD: ROCmFP4 usa 4,25 bits/peso con una escala por cada 32 pesos y 4,5 bits/peso con dos escalas por 32 pesos; ROCmFPX usa 6,5 u 8,25 bits/peso para expertos, capas de atención y feed-forward. Los routers, normas y escalas permanecen en FP32. La model card reporta además una versión de desarrollo con asistente Oneiron MTP para decodificación especulativa y un asistente Q8 MTP incluido en el propio repositorio. Los experimentos de rendimiento se realizaron con la herramienta Super Roc, que incluye soporte para Gemma 4 26B-A4B y servidor compatible con la API OpenAI.

## Capacidades
- Generación de texto conversacional en formato chat, con recorrido multiturno y compatibilidad con endpoints de la API OpenAI.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), siempre que se cargue el fichero `mmproj-BF16.gguf`.
- Mezcla de expertos con ~4B activos por token, orientada a reducir coste computacional por token frente a modelos densos de 26B.
- Decodificación especulativa mediante un modelo asistente MTP incluido en el repositorio (hasta 2 tokens propuestos por paso), que mejora la velocidad de generación.
- Ejecución local en GPUs AMD gfx1151 (Strix Halo) con cuantizaciones mixtas que mantienen en FP32 routers, normas y escalas.
- Los datos disponibles no detallan soporte de tool calling, razonamiento multimodal avanzado, idiomas concretos ni modos especiales de pensamiento; esa información no está disponible en la ficha proporcionada.

## Casos de uso
- Servidor de chat local en un Ryzen AI Max+ 395: el repositorio está optimizado para esta plataforma y permite servir un modelo MoE de 26B con 13,45–14,42 GB de pesos en una GPU integrada con 128 GB de memoria unificada, usando Super Roc y la API compatible con OpenAI.
- Inferencia multimodal en local: cargando `mmproj-BF16.gguf` (1,19 GB) en el mismo servidor, el modelo puede gestionar entradas de imagen junto con texto para aplicaciones de escritorio o prototipos de visión.
- Generación de código asistida: en los experimentos de desarrollo del autor, el modelo escribió una función Python cuyo rendimiento pasó 3 280 entradas; la tasa de generación fue de 135,96 tok/s con MTP, lo que lo hace viable para autocompletado y asistentes de código en máquinas AMD.
- Atención al cliente y redacción de textos: los tests del autor muestran respuestas coherentes para redacción a partir de notas y explicaciones en dominio (por ejemplo, fases lunares) con tiempos de extremo a extremo de 1,30–2,23 s y prefill cercano a 2 300 tok/s en contextos de ~2 000 tokens.
- Evaluación de modelos en investigación con hardware AMD: el formato ROCmFP4/ROCmFPX permite estudiar el impacto de cuantizaciones a 4 bits con escalas compartidas en modelos MoE, y la tabla de BPW de la model card facilita comparar calidad y tamaño entre ficheros.
- Despliegue en entornos con restricciones de memoria: la variante Q4 (13,45–14,42 GB) permite ejecutar el modelo en GPUs de 16 GB o en memoria unificada de 32 GB, mientras que Q6/Q8 (23–26 GB) están pensados para máquinas con más margen.
- Almacenamiento de un asistente MTP de 0,45 GB para decodificación especulativa en servidores existentes, sin cambiar el modelo principal ni su cuantización.
- Inferencia en un único servidor local para prototipos de IA de agentes y pipelines de pruebas, aunque la compatibilidad con tool calling no está documentada en la información disponible.

## Benchmarks y rendimiento
Las mediciones disponibles son de velocidad (no de calidad tipo MMLU o HumanEval), realizadas por el autor en una GPU gfx1151 (Ryzen AI Max+ 395) con Super Roc en diciembre de 2026:

| Entrada (tokens) | Prefill en caliente (tok/s) | Generación sin MTP (tok/s) | Generación con Q8 MTP (tok/s) |
|---:|---:|---:|---:|
| 2 048 | 1 977,7 | 59,85 | 69,08 |
| 8 192 | 1 757,6 | 58,62 | 59,65 |

Las columnas de prefill y sin borrador son medianas de tres ejecuciones; la columna MTP usa dos propuestas y 128 tokens de salida. Resultados de build de desarrollo con asistente Oneiron MTP:

| Tarea | Tokens de entrada | Tokens de salida | Prefill (tok/s) | Generación (tok/s) | Extremo a extremo |
|---|---:|---:|---:|---:|---:|
| Redactar un anuncio a partir de notas | 2 102 | 91 | 2 330,55 | 76,66 | 2,23 s |
| Explicar las fases lunares | 51 | 93 | 350,96 | 81,74 | 1,30 s |
| Escribir una función Python | 54 | 103 | 375,72 | 135,96 | 0,91 s |

En dos prompts de prosa de 2 030 y 2 038 tokens, la media de cuatro ejecuciones dio prefill de 2 388 a 2 472 tok/s y generación de 72,07 a 74,35 tok/s con salida limitada a 128 tokens. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM/memoria: según el fichero, 13,45 GiB (Q4 COHERENT), 13,66 GB (Q4 FAST), 23,4 GB (Q6 ROCmFPX AGENT), 26,08–26,47 GB (Q8), más 1,19 GB para mmproj BF16 y 0,45 GB para el asistente MTP.
- GPU recomendada por el autor: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada; todas las mediciones de la model card se hicieron en esta plataforma.
- GPUs con memoria suficiente para Q4: equipos con 16 GB o más de memoria de vídeo o unificada; Q6/Q8 requieren 24 GB o más.
- Opciones de despliegue: Super Roc (servidor con API OpenAI); la model card indica que un cargador GGUF genérico puede rechazar los tipos ROCmFP4/ROCmFPX. También se mencionan mediciones previas con llama.cpp y ROCm 7.2.4, aunque con pesos ROCmFPX originales y pruebas de decodificación de 300 tokens.
- Latencia y throughput: 1,30–2,23 s de extremo a extremo en tareas de ~100 tokens de salida; generación de 54–136 tok/s según la tarea y si se usa MTP; prefill de 350–2 472 tok/s según la longitud de entrada.
- CPU/plataforma: se presupone soporte ROCm en la GPU; no se especifican requisitos de CPU ni de sistema operativo distintos de ROCm 7.2.4 en las pruebas de llama.cpp.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-ROCmFP4-GGUF (este) | ~25,2 B totales, ~4 B activos | no disponible (ejemplo de servidor: 10 240) | 59–136 tok/s en gfx1151 según tarea | Gemma | Hugging Face, ~2 208 descargas, 105,8 GB de repo |
| google/gemma-4-26B-A4B-it | ~26 B totales, ~4 B activos | no disponible | no disponible | Gemma | Hugging Face (modelo base) |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | ~26 B totales, ~4 B activos | no disponible | no disponible | Gemma | Hugging Face, pesos QAT Q4_0 |
| oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF | asistente MTP | no disponible | no disponible | no disponible | Hugging Face (asistente MTP alternativo) |

## Limitaciones y advertencias
- Los tipos de tensor ROCmFP4 y ROCmFPX son propietarios: un cargador GGUF genérico (por ejemplo, llama.cpp estándar o Hugging Face) puede no reconocerlos; la model card advierte además que la etiqueta de tamaño mostrada por Hugging Face puede no coincidir con la suma real de los ficheros.
- Las cuantizaciones Q4 a 4,25/4,5 bits por peso reducen considerablemente la fidelidad numérica; el propio autor recomienda usar Q4 COHERENT como punto de partida y ofrece variantes Q6/Q8 para casos que exijan mayor precisión.
- Los benchmarks de velocidad se midieron en una única configuración (un GPU, una petición a la vez, gfx1151, Super Roc), por lo que no son extrapolables a otras GPUs ni a cargas concurrentes.
- No hay datos de evaluación de calidad (MMLU, HumanEval, GSM8K, etc.) ni de sesgo, alucinación o idiomas soportados en la información disponible.
- El fichero QAT de Google usa pesos entrenados de forma separada; mezclar pesos QAT con el asistente MTP de este repositorio puede degradar la decodificación especulativa, según indica la model card al pedir que cada objetivo use su asistente correspondiente.
- El asistente Oneiron MTP usado en los resultados de desarrollo es externo al repositorio; el asistente Q8 MTP incluido (0,45 GB) produjo resultados distintos (59–69 tok/s) y no garantiza la misma mejora.
- La licencia Gemma impone condiciones de uso (incluidas restricciones y obligaciones de atribución) que deben revisarse antes de un despliegue comercial; no se detalla en la ficha el texto completo de la licencia.
- La longitud de contexto real del modelo no está documentada; el valor `-c 10240` del ejemplo es solo una configuración de servidor y no debe interpretarse como contexto máximo.
- El repositorio pesa 105,8 GB, por lo que el almacenamiento local y el tiempo de descarga son elevados aunque solo se usen algunos ficheros.
- Los ficheros mmproj-BF16 y el asistente MTP son componentes adicionales; olvidar cargarlos deshabilita la entrada de imagen y la decodificación especulativa respectivamente.

## Enlaces
- Hugging Face: https://huggingface.co/kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión QAT de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente MTP Oneiron: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF
- Super Roc (repositorio): https://github.com/kingjones30/superroc/releases
