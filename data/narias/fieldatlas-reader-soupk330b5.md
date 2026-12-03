# narias/fieldatlas-reader-soupk330b5

## Resumen

Field Atlas reader soupk330b5 es un modelo derivado de Qwen/Qwen3.5-4B, afinado mediante QLoRA y fusionado por interpolación lineal de pesos ("model soup") para una tarea muy concreta: lectura extractiva de pasajes con citación. Dado un enunciado y hasta ocho pasajes numerados, el modelo responde únicamente a partir de ellos, cita la fuente con el formato `[S2]` y declara explícitamente cuando los pasajes no contienen la respuesta. Lo publica el usuario narias como envío a una recompensa (poidh bounty 45) del proyecto Field Atlas.

El modelo no es un asistente generalista, sino un componente de un pipeline RAG offline: se distribuye como un único GGUF Q4_K_M de 2,6 GB, pensado para ejecutarse con llama.cpp en CPU, GPU o incluso en un móvil ARM64. Su base es un transformer denso de 4B parámetros (4.205.751.296 según los pesos en safetensors del modelo base), con licencia Apache-2.0 heredada.

Su relevancia práctica está en el comportamiento entrenado: reducción drástica de respuestas no soportadas por el contexto, citas válidas y abstención calibrada. El autor reporta un 83,3% de acierto en un conjunto de desarrollo público de 60 preguntas, frente al 36,7% del baseline Qwen3.5 2B sobre el mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B); pesos fusionados por model soup |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (configuración de servicio recomendada por el autor con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (único artefacto publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.5-4B, un transformer denso de 4B parámetros. Sobre esa base se aplicaron dos rondas previas de QLoRA (`merged-knob-r3` y `merged-v15r1`, entrenadas con `train_qlora.py`) y posteriormente una fusión lineal de pesos con la receta `0.65 * Qwen3.5-4B + 0.30 * merged-knob-r3 + 0.05 * merged-v15r1`. El resultado en coma flotante se cuantizó a Q4_K_M con una revisión concreta de llama.cpp (`12e9084dc1c88fe73bdd2886723b4b8b7d790be8`).

Los datos de entrenamiento tienen dos capas: un corpus sintético original de pasajes, preguntas y respuestas inventados para el proyecto (generador con licencia MIT), y mezclas posteriores que incorporan pasajes externos de SQuAD, HotpotQA y RAGBench con respuestas destiladas, sujetas a sus licencias de origen. El conjunto de desarrollo público del benchmark no se usó como fuente de entrenamiento. El comportamiento objetivo del ajuste es: responder solo desde los pasajes numerados, citarlos, cubrir solo la parte que los pasajes respaldan y emitir la frase "The saved sources don't say." cuando no hay respuesta.

## Capacidades

- Lectura extractiva de hasta ocho pasajes numerados por consulta.
- Citación de fuentes en formato `[S2]` con índices válidos (el autor reporta cero índices de cita inválidos en el conjunto de desarrollo).
- Abstención explícita ante contextos insuficientes (100% de admisión de lagunas en las ejecuciones de CPU y Pixel 10 Pro).
- Control de números no soportados por el contexto (0% en el conjunto de desarrollo).
- Síntesis y comparación de información entre pasajes (categorías "compare" y "synthesis" del benchmark).
- Ejecución offline con llama.cpp, sin dependencia de API externa.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repo).
- Modo conversacional básico según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente documental offline: desplegado con `llama-server` en un equipo sin conectividad, responde preguntas sobre un corpus local inyectado como pasajes numerados y cita cada afirmación, lo que permite auditar la respuesta contra la fuente.
- Verificación de respuestas en pipelines RAG: actúa como lector final que solo responde si los fragmentos recuperados contienen la respuesta, reduciendo respuestas alucinadas en sistemas de búsqueda aumentada.
- Atención al cliente sobre base de conocimiento: con contexto de 8192 tokens, gestiona consultas multi-turno sobre manuales y políticas internas, y declina responder cuando la documentación no cubre el caso.
- Procesamiento en dispositivos móviles o edge: el GGUF Q4_K_M de 2,6 GB se ejecuta en CPU ARM64 (el autor lo probó en un Pixel 10 Pro con 4 hilos y unos 7,7 GiB de RSS máximo), útil para aplicaciones de campo sin red.
- Análisis de documentación técnica y normativa: extrae hechos concretos de contratos, especificaciones o guías clínicas y cita el pasaje exacto, con abstención ante ambigüedad.
- Evaluación de calidad de recuperación: al medir la tasa de abstención y de citas válidas sobre un conjunto de recuperación, sirve como juez barato del componente retriever de un sistema RAG.
- Moderación de respuestas médicas de primer auxilio: el autor realizó una comprobación de 24 prompts de primeros auxilios y no encontró procedimientos añadidos que no estuvieran en los pasajes, lo que lo hace apto como capa de contención en dominios sensibles.

## Benchmarks y rendimiento

Conjunto de desarrollo público de Field Atlas (`reader_bench.py`), 60 ítems, mismas instrucciones y mismo GGUF:

| Ejecucion | Correctas | Hechos clave | Lagunas admitidas | Rechazos falsos | Numeros no soportados | Tiempo mediano |
|---|---|---|---|---|---|---|
| CPU llama.cpp | 50/60 (83,3%) | 87,6% | 100% | 4,8% | 0% | 10,4 s |
| CUDA llama.cpp | 47/60 (78,3%) | 84,8% | no disponible | no disponible | no disponible | 0,44 s |
| Pixel 10 Pro, ARM64 CPU, 4 hilos | 45/60 (75,0%) | 82,9% | 100% | 9,5% | 0% | 64,3 s |

Desglose por categoría en CPU: biología 40%, comparación 75%, cripto 66,7%, explicación 100%, hechos 100%, salud 100%, insuficiente 100%, síntesis 75%, viajes 70%. Longitud mediana de respuesta: 43 palabras. Baseline de referencia: Qwen3.5 2B sobre el mismo conjunto, 36,7% de acierto.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa 2.708.804.224 bytes (unos 2,6 GB); con contexto de 8192 tokens conviene reservar entre 3,5 y 4,5 GB de memoria total.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para el modelo completo en Q4_K_M; el autor reportó 0,44 s de tiempo mediano por ítem en CUDA (GPU no especificada).
- Consumer GPU: cabe en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 y superiores; en GPUs de 6-8 GB es ajustado pero viable con contexto reducido.
- CPU: ejecutable en CPU x86 y ARM64; el autor midió 10,4 s por ítem en CPU y 64,3 s en un Pixel 10 Pro con 4 hilos y pico de RSS de unos 7,7 GiB.
- Despliegue: llama.cpp (`llama-server -m soupk330b5-Q4_K_M.gguf --port 8080 -c 8192`), con pensamiento desactivado y temperatura 0. No se documentan otros runtimes (vLLM, TGI, Ollama).
- Throughput: no disponible más allá de los tiempos medianos por ítem reportados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reader_bench (dev público) | Licencia | Formato |
|---|---|---|---|---|---|
| Field Atlas reader soupk330b5 | 4B | 8192 | 83,3% (CPU) / 78,3% (CUDA) | Apache-2.0 | GGUF Q4_K_M |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | Apache-2.0 | safetensors y derivados |
| Qwen3.5 2B (baseline del proyecto) | 2B | no disponible | 36,7% | no disponible | no disponible |

No se dispone de datos de benchmarks de otros lectores extractivos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: fuera de la tarea de lectura extractiva con pasajes numerados su comportamiento no está caracterizado y puede degradarse notablemente.
- El autor no reclama una puntuación sobre el conjunto sellado de 68 preguntas, que no se abrió; los resultados publicados corresponden solo al conjunto de desarrollo.
- CPU y CUDA discrepan en tres ítems (50/60 frente a 47/60); el autor no unifica ambas cifras ni garantiza reproducibilidad exacta entre backends.
- Tasa de rechazos falsos del 4,8% en CPU y 9,5% en Pixel 10 Pro: en algunos casos declina responder aunque los pasajes sí contienen la información.
- En la comprobación de primeros auxilios, dos prompts respaldados omitieron parte de la fuente; no es una revisión de seguridad sellada.
- La atribución componente a componente de las mezclas de datos posteriores (SQuAD, HotpotQA, RAGBench) no se empaquetó con el envío; solo RAGBench tiene fichero de licencia explícito en el repo de entrenamiento.
- Idiomas soportados no documentados; el prompt de referencia y la frase de abstención están en inglés, por lo que el uso en castellano no está validado.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución de los corpus externos de entrenamiento deben evaluarse por separado.
- Solo se publica Q4_K_M; no hay versiones en otros niveles de cuantización ni pesos en safetensors de este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/narias/fieldatlas-reader-soupk330b5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Field Atlas: https://github.com/0x94t3z/fieldatlas
- Recompensa poidh 45: https://poidh.xyz/mainnet/bounty/45
- Revisión de llama.cpp usada para cuantizar: `12e9084dc1c88fe73bdd2886723b4b8b7d790be8`
