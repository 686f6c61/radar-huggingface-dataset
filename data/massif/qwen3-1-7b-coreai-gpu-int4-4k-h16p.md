# massif/Qwen3-1.7B-CoreAI-GPU-INT4-4K-h16p

## Resumen

Qwen3-1.7B-CoreAI-GPU-INT4-4K-h16p es una conversion comunitaria del modelo Qwen/Qwen3-1.7B empaquetada como directorio de recursos de Apple Core AI para ejecucion on-device en iOS. La publica el usuario massif en Hugging Face y no es una version oficial de Qwen ni de Apple. Emplea cuantizacion de pesos en bloques de 4 bits (INT4) y una cache KV dinamica en FP16, con ejecucion preferente en GPU y una ventana de contexto de 4096 tokens.

El artefacto esta compilado para iOS 27 con el identificador de hardware `h16p` (familia A17 Pro) y fue verificado en un iPhone 15 Pro fisico. Su interes practico esta en el ahorro de espacio y memoria frente a la variante W8/ANE del mismo autor: el bundle compilado ocupa 924,6 MiB frente a 1714,4 MiB (46,1% menor) y el RSS pico de proceso baja de 2865,0 MiB a 1995,3 MiB (30,4% menos).

El autor publica una comparativa de calidad y rendimiento con incertidumbre estadistica explicita, en lugar de una unica cifra promocional. Sobre un subconjunto congelado de 300 ejemplos de CMRC2018 (validacion), el modelo obtiene EM 57,67 y F1 81,42, frente a EM 59,33 y F1 81,70 de la referencia W8/ANE. La diferencia no resulta estadisticamente detectable con 300 ejemplos, pero el autor indica explicitamente que no declara paridad de calidad ni superacion de la puerta de no inferioridad predefinida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B), pesos cuantizados en bloques de 4 bits; ejecucion Core AI en GPU |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | INT4 blockwise (pesos); cache KV dinamica/creciente en FP16 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | Directorio de recursos Apple Core AI (`.aimodelc`) con `metadata.json` y `tokenizer/`; no es safetensors ni GGUF |
| Modelo base | Qwen/Qwen3-1.7B (relacion: quantized) |
| Plataforma objetivo | iOS 27, Xcode 27, hardware `h16p` / A17 Pro |
| Tamano del repositorio | 1,0 GB |
| Bundle compilado | 924,6 MiB |
| RSS pico de proceso (dispositivo) | 1995,3 MiB |
| Estrategia de cache KV | Creciente/dinamica (`kvCacheStrategy: .auto` selecciona la ruta creciente) |
| Fecha de creacion / actualizacion | 2026-07-20 / 2026-12-25 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso Qwen3-1.7B, sin cambios estructurales mas alla de la cuantizacion y del formato de ejecucion. La conversion aplica compresion de pesos por bloques de 4 bits y mantiene la cache KV en FP16 con crecimiento dinamico, de modo que la memoria consumida por la atencion escala con la longitud real de la secuencia en lugar de reservarse estaticamente para los 4096 tokens maximos. La ejecucion se enruta de forma preferente a la GPU mediante el runtime Core AI de Apple.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni la existencia de fases de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. Lo que si documenta el autor es la metodologia de validacion: un protocolo congelado con 300 ejemplos de validacion de CMRC2018, intervalos bootstrap al 95% para las diferencias emparejadas, test de signos y una regla heuristica de aceptacion (el INT4 no puede ir mas alla de 1,0 punto por debajo del W8 en EM y F1 simultaneamente). El repositorio incluye la receta de conversion, aplicaciones Xcode de benchmark en dispositivo fisico y herramientas de puntuacion deterministas.

## Capacidades

- Generacion de texto autoregresiva en chino e ingles.
- Respuesta a preguntas extractivas sobre contexto: tarea medida en el model-index (CMRC2018, question-answering).
- Ejecucion on-device en iOS con runtime Core AI, sin dependencia de servidor.
- API de streaming de respuestas mediante `LanguageModelSession.streamResponse`, con control de temperatura y de numero maximo de tokens de respuesta.
- Gestion dinamica de la cache KV para acotar el consumo de memoria segun la longitud de la secuencia.
- Soporte de instrucciones de sistema mediante el parametro `instructions` de la sesion.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de preguntas y respuestas sobre documentos en chino: el modelo esta validado en CMRC2018, una tarea extractiva en chino, y su ventana de 4096 tokens permite cargar pasajes largos de referencia junto con la pregunta. La ejecucion on-device evita enviar el texto del usuario fuera del dispositivo.
- Funciones de resumen y transformacion de texto en aplicaciones iOS: la integracion mediante `CoreAILanguageModel` con streaming permite mostrar la respuesta progresivamente en interfaz mientras se genera, con un limite explicito de tokens de respuesta.
- Generacion de texto en escenarios sin conectividad: al ejecutarse sobre la GPU del dispositivo con un bundle de 924,6 MiB, cabe en el almacenamiento de una app y funciona sin red, lo que resulta adecuado para entornos con privacidad estricta o conectividad intermitente.
- Autocompletado y redaccion asistida en editores moviles: la ruta de decodificacion sostenida del INT4 alcanza 38,487 tok/s en el escenario controlado de 120 tokens de entrada y 256 de salida, el caso en el que esta variante supera a la referencia W8/ANE.
- Clasificacion y extraccion de campos a partir de formularios o correos: sesiones cortas con preguntas concretas sobre un contexto limitado, aprovechando la cache KV dinamica para no reservar memoria para los 4096 tokens completos cuando la entrada es breve.
- Prototipado de funciones de IA generativa en Xcode antes de decidir despliegue en servidor: el repositorio de reproduccion incluye aplicaciones de benchmark en dispositivo fisico y herramientas de puntuacion, lo que permite medir latencia y calidad en el propio hardware objetivo.
- Evaluacion comparativa de estrategias de cuantizacion: el par INT4/GPU frente a W8/ANE, con protocolos congelados e intervalos bootstrap, sirve como plantilla metodologica para decidir el artefacto a embarcar en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Chinese extractive question answering | CMRC2018 validation, subconjunto congelado de 300 ejemplos | Exact Match | 57,67 |
| Chinese extractive question answering | CMRC2018 validation, subconjunto congelado de 300 ejemplos | F1 | 81,42 |

Comparativa de calidad frente a la referencia W8/static-KV/ANE del mismo autor (mismos 300 ejemplos congelados):

| Criterio | W8 / static KV / ANE | INT4 / dynamic KV / GPU | Interpretacion del autor |
|---|---|---|---|
| CMRC2018 EM (300) | 59,33 | 57,67 | W8 superior en 1,67 puntos |
| CMRC2018 F1 (300) | 81,70 | 81,42 | W8 superior en 0,28 puntos |
| (EM + F1) / 2 | 70,52 | 69,54 | W8 superior en 0,97 puntos |
| Predicciones identicas | — | 187 / 300 (62,3%) | — |
| Bundle compilado | 1714,4 MiB | 924,6 MiB | INT4 un 46,1% menor |
| RSS pico de proceso | 2865,0 MiB | 1995,3 MiB | INT4 un 30,4% inferior |

Significacion estadistica declarada: el intervalo bootstrap al 95% de la diferencia de F1 (W8 menos INT4) es de -2,44 a +3,00 puntos, con p = 0,614 en el test de signos emparejado; para EM, el intervalo es de -3,00 a +6,33 puntos con p = 0,576. Con 300 ejemplos el experimento no establece una diferencia de calidad estadisticamente detectable. No obstante, el INT4 incumple la regla heuristica de aceptacion (-1,67 en EM frente al limite de -1,0) y el autor no reclama paridad de calidad.

Rendimiento en dispositivo fisico (cargas de trabajo controladas):

| Carga de trabajo | W8 / ANE | INT4 / GPU | Ganador |
|---|---|---|---|
| 161 entrada / 60 salida, total | 3,259 s | 2,592 s | INT4 un 20,5% |
| 161 entrada / 60 salida, TTFT | 0,431 s | 1,221 s | W8 por 2,83x |
| 3790 entrada / 10 salida, total | 6,116 s | 13,717 s | W8 por 2,24x |
| 120 entrada / 256 salida, total | 13,292 s | 7,159 s | INT4 un 46,1% |
| 120 entrada / 256 salida, decodificacion visible | 19,615 tok/s | 38,487 tok/s | INT4 por 1,96x |

En la ejecucion completa de las 300 preguntas de CMRC (sesion nueva por pregunta y respuesta corta), W8 promedia 1,025 s por pregunta frente a 5,942 s por pregunta del INT4. El autor senala que este resultado favorece a W8 por su prefill mas rapido y que no contradice el mayor throughput de decodificacion sostenida del INT4.

## Requisitos de hardware

- Plataforma de ejecucion: dispositivo Apple con hardware `h16p` / A17 Pro (verificado en iPhone 15 Pro) sobre iOS 27 con el SDK de Xcode 27.
- Memoria: RSS pico de proceso medido de 1995,3 MiB en el dispositivo de validacion con la variante INT4; la variante W8 requiere 2865,0 MiB.
- Almacenamiento: bundle compilado de 924,6 MiB frente a 1714,4 MiB del W8; el repositorio completo en Hugging Face ocupa 1,0 GB.
- GPU: no se documentan requisitos para GPU de escritorio; el artefacto es especifico de Core AI en iOS y no es un GGUF ni safetensors utilizable en vLLM, llama.cpp, Ollama o TGI.
- Despliegue: carga mediante `CoreAILanguageModel(resourcesAt:mode:kvCacheStrategy:)` pasando el directorio que contiene `metadata.json`, `tokenizer/` y `.aimodelc/`. Requiere los paquetes `coreai-models` de Apple.
- Latencia y throughput medidos: TTFT de 1,221 s con 161 tokens de entrada; 38,487 tok/s de decodificacion visible en el escenario de 120 entrada / 256 salida; 5,942 s por pregunta en el barrido de CMRC2018.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-CoreAI-GPU-INT4-4K-h16p | 1,7B | 4096 | Core AI (`.aimodelc`) | Apache-2.0 | CMRC2018 EM 57,67 / F1 81,42; bundle 924,6 MiB; decodificacion 38,487 tok/s |
| Qwen3-1.7B-CoreAI-ANE-W8-4K-h16p (massif) | 1,7B | 4096 | Core AI (`.aimodelc`) | Apache-2.0 | CMRC2018 EM 59,33 / F1 81,70; bundle 1714,4 MiB; TTFT 0,431 s; 19,615 tok/s |
| Qwen/Qwen3-1.7B (original) | 1,7B | no disponible en la informacion proporcionada | safetensors | Apache-2.0 | Modelo base sin cuantizar; requiere runtime de servidor o framework de inferencia estandar |
| Apple Core AI (runtime) | no aplica | no disponible | `.aimodelc` | no disponible en la informacion proporcionada | Runtime y paquetes `coreai-models` sobre iOS 27 / Xcode 27 |

Las dos primeras filas son artefactos del mismo autor sobre la misma base Qwen3-1.7B, con distinta cuantizacion y unidad de ejecucion (GPU frente a ANE). El modelo original de Qwen es la referencia sin cuantizar, pero no es directamente desplegable en Core AI sin un paso de conversion.

## Limitaciones y advertencias

- No es una publicacion oficial de Qwen ni de Apple: es una conversion comunitaria del usuario massif.
- El autor no declara paridad de calidad frente al W8/ANE: el INT4 incumple la regla heuristica de aceptacion con -1,67 puntos de EM frente al limite de -1,0, y el resultado emparejado es estadisticamente inconcluyente con 300 ejemplos.
- La evidencia de calidad se limita a una unica tarea (QA extractiva en chino, CMRC2018) y no demuestra equivalencia en otros dominios.
- El prefill de prompts largos es lento: 13,717 s con 3790 tokens de entrada, 2,24x mas lento que la referencia W8, y el TTFT empeora 2,83x. En tareas con muchas peticiones cortas y sesiones nuevas el INT4 es notablemente mas lento (5,942 s por pregunta frente a 1,025 s).
- Idiomas soportados limitados a chino e ingles; no hay evaluacion publicada en castellano.
- La ventana de contexto esta fijada en 4096 tokens; no se documenta extension por RoPE scaling.
- Solo funciona en iOS 27 con SDK Xcode 27 y hardware `h16p` (A17 Pro); no es portable a GPU de escritorio con los formatos habituales de cuantizacion.
- No hay datos sobre sesgos, tasas de alucinacion ni comportamiento de rechazo en la informacion disponible.
- La licencia Apache-2.0 del repositorio ampara el artefacto, pero el uso comercial en produccion exige verificar independientemente el modelo base Qwen3-1.7B y el runtime Core AI de Apple, cuya licencia no se detalla.
- El modelo solo tiene 5 descargas y 2 likes en el momento de la consulta, y los resultados de benchmark estan marcados como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massif/Qwen3-1.7B-CoreAI-GPU-INT4-4K-h16p
- Repositorio de reproduccion (receta de conversion, apps de benchmark y evidencia): https://github.com/massif-01/qwen3-1.7b-coreai-reproduction
- Referencia W8 / static-KV / ANE del mismo autor: https://huggingface.co/massif/Qwen3-1.7B-CoreAI-ANE-W8-4K-h16p
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paquetes `coreai-models` de Apple: https://github.com/apple/coreai-models
- Dataset CMRC2018: https://huggingface.co/datasets/hfl/cmrc2018
- Articulo referenciado en las etiquetas del repositorio: arXiv:2612.35585 (sin enlace verificado en la informacion proporcionada)
- Informe de comparativa de calidad en chino (ruta citada en la model card): evidence/QUALITY_COMPARISON.zh-CN.md dentro del repositorio de reproduccion
