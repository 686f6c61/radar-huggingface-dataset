# kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF

## Resumen
Gemma-4-31B-it-ROCmFP4-GGUF es una cuantización post-entrenamiento en formato GGUF del modelo denso Gemma 4 31B IT de Google, publicada por el usuario kingjones777 y optimizada específicamente para la APU AMD Ryzen AI Max+ 395 con gráficos Radeon 8060S (arquitectura gfx1151, también conocida como Strix Halo). El modelo base es multimodal (image-text-to-text) e instruction-tuned, y este paquete lo redistribuye comprimido en cuantizaciones propietarias denominadas ROCmFP4 y ROCmFP5, acompañadas de recetas JSON de configuración, para su ejecución con el motor Super Roc (versión 0.27.3 o posterior).

El interés de esta ficha radica en que permite ejecutar un modelo de ~30.700 millones de parámetros con entrada multimodal sobre una APU de memoria unificada, sin GPU discreta: los ficheros ocupan 16,7 GB (variante FAST) y 20,4 GB (variante COHERENT), con tasas declaradas de hasta 563 tok/s en procesamiento de prompt y 55,0 tok/s en generación. Incluye además un modelo asistente MTP (multi-token prediction) cuantizado en Q8_0 para decodificación especulativa, elemento que el autor usa para elevar el throughput.

El repositorio tiene 149,1 GB de tamaño total y 3.320 descargas en el momento de la consulta. No se dispone de información sobre idiomas soportados ni de resultados publicados en benchmarks estándar tipo MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), según el modelo base google/gemma-4-31B-it; el paquete es una cuantización GGUF |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (valor sugerido en el comando de ejemplo con `--context 131072`); el motor sin ese parámetro reserva la longitud máxima del modelo |
| Tipos de cuantizacion | ROCmFP4 (variante FAST y Q4_0) y ROCmFP5 (variante COHERENT); asistente MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma License) |
| Formato de pesos | GGUF (safetensors no disponible en este repo); incluye ficheros `.recipe.json` de configuración |

## Arquitectura y entrenamiento
El modelo subyacente es Gemma 4 31B IT, un transformer denso multimodal de Google con capacidad de aceptar imagen y texto como entrada (`pipeline_tag: image-text-to-text`) y de generar texto. Este repositorio no contiene un entrenamiento propio: son cuantizaciones post-entrenamiento del checkpoint instruction-tuned estándar de Google, realizadas por el autor con su propia técnica ROCmFP4/ROCmFP5, orientada a la arquitectura gfx1151 de AMD.

El paquete no redistribuye los pesos originales sin alterar: cada variante se acompaña de un fichero `.recipe.json` que documenta los ajustes con los que fue medida (`Gemma-4-31B-it-ROCmFP4-FAST-w3.recipe.json`). El autor indica explícitamente que la release QAT de Google (`google/gemma-4-31B-it-qat-q4_0-gguf`) emplea pesos entrenados por separado, y advierte de que hay que mantener el asistente MTP correspondiente a cada objetivo. También se distribuye un asistente MTP Q8_0 (`mtp-gemma-4-31B-it-Q8_0.gguf`) para decodificación especulativa, aunque el modelo puede ejecutarse sin él. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y de código; el autor aporta medidas separadas para tareas de prosa y de programación.
- Entrada multimodal imagen-texto: el pipeline es `image-text-to-text`, y el autor remite a instrucciones específicas de visión publicadas en el repositorio.
- Conversación multi-turno: la etiqueta `conversational` y el ejemplo de chat con `--context` indican uso conversacional.
- Contexto largo de hasta 131.072 tokens, apto para documentos extensos y ventanas de chat muy largas.
- Decodificación especulativa mediante asistente MTP cuantizado en Q8_0, con tres propuestas de borrador por paso.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y servido mediante el motor Super Roc (`superroc serve`).
- Modo "pensamiento" (etiquetas think): las mediciones se realizaron con el razonamiento desactivado, lo que implica que el modelo soporta ese modo.
- Capacidades multilingües: no disponible.

## Casos de uso
- Atención al cliente multi-turno sobre memoria unificada: con 131.072 tokens de contexto, un asistente desplegado en un Ryzen AI Max+ 395 puede mantener conversaciones largas con historial completo sin fragmentar el contexto, y servirse por HTTP local con `superroc serve`.
- Análisis de documentos extensos en equipo local: prompts de 32.000 y 46.000 tokens en las pruebas del autor alcanzan 406–470 tok/s de prefill, lo que hace viable procesar informes, contratos o transcripciones largas en una estación de trabajo sin GPU dedicada.
- Asistente de código en un entorno de desarrollo: el autor mide 48,1 tok/s en generación sobre prompts de código de 4K (variante FAST), velocidad suficiente para autocompletado y explicación de código en tiempo interactivo.
- Prototipado multimodal local: al aceptar imagen y texto, la cuantización permite describir capturas, diagramas o interfaces desde un equipo de escritorio, evitando el envío de datos a servicios externos.
- Servidor de inferencia personal con API compatible con endpoints: el fichero se sirve por HTTP en localhost, de modo que aplicaciones y scripts pueden consumirlo con el formato estándar de endpoints sin infraestructura de nube.
- Agente de desarrollo con contexto largo: los 131.072 tokens admiten inyectar un repositorio mediano o documentación técnica extensa y mantener pasos intermedios de razonamiento en una misma sesión.
- Punto de partida para evaluación de cuantizaciones: los dos ficheros (FAST y COHERENT) permiten comparar la tasa de coincidencia de siguiente token frente al modelo de precisión completa (93,9 % frente a 96,1 %) para decidir el equilibrio calidad/velocidad en un despliegue concreto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay medidas de rendimiento y fidelidad de cuantización publicadas por el autor:

| Fichero | Tamano | Prefill (hasta) | Generacion (hasta) | Mismo siguiente token que el original |
|---|---:|---:|---:|---:|
| `Gemma-4-31B-it-ROCmFP4-FAST-w3.gguf` | 16,7 GB | 563 tok/s | 55,0 tok/s | 93,9 % |
| `Gemma-4-31B-it-ROCmFP5-COHERENT-w3.gguf` | 20,4 GB | 471 tok/s | 41,0 tok/s | 96,1 % |

Medidas por texto (Super Roc 0.27.3, Ryzen AI Max+ 395, gfx1151, 128 GB, perfil de rendimiento, temperatura 0, una petición simultánea, 128 tokens generados):

| Prompt / generacion (tok/s) | prosa, 4K | codigo, 4K | prosa, 32K | codigo, 32K |
|---|---:|---:|---:|---:|
| FAST | 563 / 19,2 | 556 / 48,1 | 470 / 19,6 | 441 / 33,6 |
| COHERENT | 471 / 16,6 | 467 / 34,0 | 406 / 15,9 | 383 / 31,5 |

Efecto del asistente MTP en Q4 COHERENT (prompts fijos, 128 tokens cronometrados, tres borradores):

| Tokens de entrada | Prefill en caliente | Generacion sin MTP | Generacion con MTP |
|---:|---:|---:|---:|
| 2.048 | 316,3 | 10,88 | 15,33 |
| 8.192 | 290,8 | 10,57 | 18,41 |

Otras referencias del autor: la release 0.26.3 de Super Roc registró 399 tok/s de prefill en un prompt de 4K y 30,6 tok/s en una prueba de generación de código con ruta F16 de prompt y MTP; en Lemonade, con Super Roc 0.27.1, se reportan 470 tok/s de procesamiento en prompts de 15.000 a 23.200 tokens y 35,7 tok/s de generación en tres peticiones cortas de programación.

## Requisitos de hardware
- VRAM/memoria: 16,7 GB para el fichero FAST y 20,4 GB para COHERENT, más el asistente MTP Q8_0 si se usa decodificación especulativa y la caché KV correspondiente a la longitud de contexto elegida. El autor indica que un `--context` menor reduce el consumo.
- GPU/Acelerador recomendado: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) y 128 GB de memoria unificada, con alrededor de 140 W para el chip completo bajo carga. Con un límite de potencia inferior, el rendimiento baja.
- Cabe en GPU de consumo: el tamaño de los ficheros queda dentro de los 16–24 GB típicos de GPUs discretas de consumo, pero el autor no aporta medidas en ese hardware y el motor Super Roc está orientado a ROCm/gfx1151, por lo que la compatibilidad efectiva con RTX 4090 u otras GPU no está documentada.
- Despliegue: motor propio Super Roc (versión 0.27.3 o posterior) mediante `superroc serve`, con parámetros `--context`, `--recipe` y `--mtp-model`; también se menciona Lemonade como cliente. No se documenta compatibilidad con vLLM, TGI, llama.cpp estándar ni Ollama.
- Latencia y throughput: ver la tabla de benchmarks; las cifras del autor son de una sola petición, temperatura 0 y caché de prompt vacía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF` (esta ficha) | 30,7B denso | 131.072 tokens | 563/55,0 tok/s (FAST) en Strix Halo; 93,9 % de coincidencia de token | gemma | GGUF en Hugging Face, motor Super Roc |
| `google/gemma-4-31B-it` (base) | 30,7B denso | no disponible | punto de referencia de precisión completa usado por el autor | gemma | pesos originales en Hugging Face |
| `google/gemma-4-31B-it-qat-q4_0-gguf` | 30,7B denso | no disponible | no disponible | gemma | GGUF QAT oficial, pesos entrenados por separado |
| `kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF` variante COHERENT | 30,7B denso | 131.072 tokens | 471/41,0 tok/s; 96,1 % de coincidencia | gemma | mismo repositorio |

No se dispone de datos de rendimiento de los modelos oficiales de Google en la información proporcionada, por lo que la comparativa de velocidad se limita a las variantes del autor.

## Limitaciones y advertencias
- Fidelidad reducida: la variante FAST coincide con el modelo original en el 93,9 % de las elecciones de siguiente token, lo que implica divergencias medibles; no se cuantifica el impacto en tareas de razonamiento o code.
- Sesgos: no hay información específica en la documentación disponible; los sesgos heredados del checkpoint original de Google no están evaluados aquí.
- Riesgo de alucinación: inherente a un modelo cuantizado de 31B sin modo de pensamiento activado en las pruebas medidas; el autor midió con el razonamiento desactivado.
- Contexto e idiomas: el contexto máximo declarado por el autor es 131.072 tokens, pero las pruebas solo cubren hasta ~46.000 tokens; los idiomas soportados no constan.
- Licencia: Gemma License, con condiciones que deben revisarse antes de un uso comercial; no es una licencia permisiva tipo Apache 2.0.
- Acoplamiento al motor: las tasas anunciadas corresponden a Super Roc 0.27.3 sobre gfx1151; otro runtime o otra GPU puede dar resultados muy distintos.
- Origen de los pesos: cuantizaciones post-entrenamiento no oficiales, no las QAT de Google; el autor advierte de no mezclar un objetivo con el asistente MTP de otra release.
- Compatibilidad de endpoints: aunque el repositorio está marcado como `endpoints_compatible`, no se detalla el contrato exacto ni el soporte fuera del servidor Super Roc.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Release QAT oficial de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Motor Super Roc (release 0.27.3): https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Changelog de Super Roc 0.26.3 (benchmark de release): https://github.com/kingjones30/superroc/blob/v0.26.9/CHANGELOG.md#0263---2026-12-19
- Strix Benchmarks (prompts de prueba): https://github.com/JohannesBertens/strix-benchmarks
- Fichero Q4 COHERENT: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/resolve/main/gemma-4-31B-it-Q4_0_ROCMFP4_COHERENT.gguf
- Asistente MTP Q8_0: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/resolve/main/mtp-gemma-4-31B-it-Q8_0.gguf
- Video de velocidad: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/resolve/main/media/gemma-4-31b.mp4
