# kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF

## Resumen

Gemma-4-26B-A4B-it-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF del modelo instructivo Gemma 4 26B-A4B-it de Google, publicada por el usuario kingjones777 y optimizada especificamente para el chip AMD Ryzen AI Max+ 395 (gfx1151, grafica Radeon 8060S con memoria unificada). Se trata de un modelo de mezcla de expertos (MoE) multimodal con unos 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, capaz de procesar entrada de imagen y texto y generar texto conversacional.

El repositorio ofrece tres variantes con distinto equilibrio entre velocidad y fidelidad a los pesos originales: LEAN (13,7 GB), FAST (13,9 GB) y COHERENT (17,4 GB), medidas con el motor Super Roc 0.27.3 sobre ROCm. Todas incluyen su propio archivo de receta (`.recipe.json`) y, en el caso de uso especulativo, un asistente MTP (multi-token prediction) cuantizado en Q8_0.

La relevancia actual del proyecto reside en que demuestra inferencia de un modelo MoE multimodal de escala 26B sobre hardware de consumo con memoria unificada, alcanzando hasta 4.027 tok/s en procesamiento de prompt y hasta 166,0 tok/s en generacion segun las mediciones del autor, con una tasa de coincidencia del siguiente token frente al modelo de precision completa del 92,4 % (LEAN) al 96,4 % (COHERENT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | No disponible con cifra exacta; la model card indica "unos 4B" por token |
| Longitud de contexto | Hasta 131.072 tokens (parametro `--context` en el ejemplo de arranque) |
| Tipos de cuantizacion | ROCmFP4 (LEAN), ROCmFP5 (FAST y COHERENT), Q4_0_ROCMFP4_COHERENT, Q8_0 (asistente MTP) |
| Idiomas soportados | No disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (biblioteca `gguf`); incluye archivos `.recipe.json` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un modelo de mezcla de expertos con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, con capacidad multimodal de entrada imagen-texto y salida de texto. Esta version es una cuantizacion posterior de entrenamiento (post-training quantization) del checkpoint instructivo estandar, no una reentrenacion: el autor indica que los pesos se derivan de forma directa del modelo original de Google.

Un detalle relevante es que Google publica por separado una version QAT (`google/gemma-4-26B-A4B-it-qat-q4_0-gguf`) con pesos entrenados para cuantizacion; el autor recomienda no mezclar asistente y objetivo de compilaciones distintas. El repositorio incorpora soporte de decodificacion especulativa mediante un asistente MTP cuantizado en Q8_0 (`mtp-gemma-4-26B-A4B-it-Q8_0.gguf`), que puede usarse o no. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo instruccion (`-it`), con plantilla de chat del modelo base.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`); la model card remite a instrucciones separadas para el soporte de vision.
- Mezcla de expertos con activacion reducida: unos 4B parametros activos por token, lo que reduce el coste de inferencia frente a un modelo denso de 26B.
- Decodificacion especulativa mediante asistente MTP Q8_0 incluido en el repositorio.
- Contexto largo de hasta 131.072 tokens configurable en el servidor (`--context`).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, modos de razonamiento o soporte de audio.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD Strix Halo: con la variante FAST (13,9 GB) y 128 GB de memoria unificada se pueden mantener conversaciones de hasta 131.072 tokens sin salir del equipo, con generacion de 162 tok/s en el mejor caso medido.
- Analisis de documentos extensos en local: el contexto configurable de 131.072 tokens permite cargar informes o codigo completo y hacer preguntas sobre ellos; el prefill por encima de 3.000 tok/s (LEAN, prompts cortos) hace viable procesar decenas de miles de tokens en pocos segundos.
- Autocompletado y asistencia de codigo en editor: la model card reporta generacion de 85-121 tok/s en prompts de codigo, adecuada para integracion con clientes tipo IDE mediante servidor local compatible con OpenAI.
- Prototipado de aplicaciones multimodales imagen-texto: el modelo acepta imagenes como entrada, lo que permite clasificacion, descripcion o pregunta-respuesta sobre capturas en un flujo local; el autor remite a instrucciones separadas para vision.
- Laboratorio de investigacion sobre cuantizacion: la publicacion de tres variantes con tasas de coincidencia del siguiente token frente al original (92,4 %, 93,2 %, 96,4 %) permite estudiar el compromiso tamano-calidad-velocidad en un modelo MoE real.
- Despliegue de API local en `127.0.0.1:8080` con Super Roc para alimentar herramientas internas (resumen, redaccion, extraccion) sin depender de la nube, aprovechando el soporte de endpoints compatibles y las recetas de configuracion incluidas.
- Evaluacion comparativa de motores de inferencia ROCm: la model card incluye mediciones reproducibles de Super Roc y de Lemonade sobre gfx1151, utiles como referencia para validar instalaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica mediciones de rendimiento del motor Super Roc 0.27.3 sobre Ryzen AI Max+ 395 (gfx1151, 128 GB, perfil "performance", unos 140 W bajo carga), un request a la vez, temperatura 0, cache de prompt vacia y 128 tokens generados.

| Metrica | LEAN | FAST | COHERENT [quality] |
|---|---:|---:|---:|
| Tamano del archivo | 13,7 GB | 13,9 GB | 17,4 GB |
| Procesamiento de prompt (maximo) | 4.027 tok/s | 3.549 tok/s | 3.295 tok/s |
| Generacion (maximo) | 166,0 tok/s | 162,0 tok/s | 116,0 tok/s |
| Coincidencia del siguiente token | 92,4 % | 93,2 % | 96,4 % |

Desglose por texto (prompt / generacion, tok/s):

| Texto | LEAN | FAST | COHERENT [quality] |
|---|---:|---:|---:|
| Prosa, 4K | 4.027 / 76,6 | 3.549 / 79,2 | 3.295 / 61,0 |
| Codigo, 4K | 3.984 / 110,6 | 3.530 / 121,6 | 3.240 / 85,1 |
| Prosa, 32K | 3.156 / 71,6 | 2.941 / 64,3 | 2.759 / 60,0 |
| Codigo, 32K | 2.796 / 94,2 | 2.634 / 87,7 | 2.499 / 72,0 |

Mediciones de Q4 COHERENT con un solo request:

| Tokens de entrada | Prefill en caliente | Generacion sin MTP | Generacion con MTP Q8 |
|---:|---:|---:|---:|
| 2.048 | 1.977,7 tok/s | 59,85 tok/s | 69,08 tok/s |
| 8.192 | 1.757,6 tok/s | 58,62 tok/s | 59,65 tok/s |

La model card tambien menciona mediciones previas en Lemonade (Super Roc 0.27.1): 3.200 tok/s de prefill en prompts de 15.000 a 23.200 tokens y 115,5 tok/s de generacion como mediana en tres peticiones cortas de codigo.

## Requisitos de hardware

- Entorno de referencia del autor: Ryzen AI Max+ 395 (gfx1151), Radeon 8060S, 128 GB de memoria unificada, perfil de energia "performance" (~140 W bajo carga). Las mediciones se obtuvieron con ROCm 7.13 y un motor compilado con ROCm 7.2.4.
- Huella de pesos: 13,7 GB (LEAN), 13,9 GB (FAST) y 17,4 GB (COHERENT); a estos hay que sumar la memoria del contexto KV (segun `--context`) y, si se usa, el asistente MTP Q8_0.
- La model card indica que un `--context` menor requiere menos memoria y que, si se omite `--context`, el servidor reserva la longitud maxima de chat que admite el modelo.
- El repositorio completo ocupa 150,8 GB; no se recomienda clonarlo entero, sino descargar solo los archivos necesarios (`hf download`) como muestra el ejemplo de la model card.
- Opciones de despliegue documentadas: Super Roc 0.27.3 o superior (`superroc serve`) y Lemonade. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- No hay datos disponibles sobre VRAM para GPUs dedicadas (A100, H100, RTX 4090) ni sobre si las cuantizaciones caben en GPU de consumo de memoria discreta.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF | ~25,2B / ~4B activos | hasta 131.072 | gemma | GGUF | Hub de Hugging Face |
| google/gemma-4-26B-A4B-it | ~25,2B / ~4B activos | no disponible | gemma | pesos originales | Hub de Hugging Face |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | ~25,2B / ~4B activos | no disponible | gemma | GGUF (QAT) | Hub de Hugging Face |

No se dispone de resultados de benchmarks comparativos entre estas versiones en la informacion proporcionada; la model card solo aporta la tasa de coincidencia del siguiente token frente al modelo de precision completa (92,4 %, 93,2 % y 96,4 % segun la variante). No se han identificado en la informacion disponible otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Son cuantizaciones post-entrenamiento, optimizadas para el chip gfx1151 con ROCm; el rendimiento fuera de ese hardware no se ha medido ni documentado.
- Las velocidades publicadas corresponden a un unico request por vez, temperatura 0, sin cache de prompt y con perfil de rendimiento; en cargas concurrentes o con limite de energia menor el rendimiento caera.
- La coincidencia del siguiente token frente al modelo original nunca es del 100 % (LEAN es la mas baja, 92,4 %), por lo que puede haber cambios de calidad en generaciones degenerativas o de razonamiento largo.
- Restricciones de licencia: se distribuye bajo la licencia Gemma; cualquier uso comercial o sujecion a los terminos de uso debe verificarse conforme a la licencia de Google del modelo base.
- Riesgo de alucinacion: al ser una cuantizacion de un modelo instructivo sin garantias de verificacion factual, puede inventar datos; no se proporcionan evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no disponibles en la ficha del repositorio.
- Los pesos no son compatibles de forma intercambiale con el asistente MTP de otras compilaciones (el autor advierte de mantener cada objetivo con su asistente correspondiente).
- El repositorio ocupa 150,8 GB y las descargas parciales mal seleccionadas pueden provocar fallos de arranque del servidor.
- La variante de vision depende de instrucciones separadas que no se recogen en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Release QAT oficial: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Motor Super Roc 0.27.3: https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Prompts de evaluacion Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Video de demostracion: https://huggingface.co/kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF/resolve/main/media/gemma-4-26b-a4b.mp4
