# NaresSup/visai-openspeech-offline-flash-preview

## Resumen

VISAI OpenSpeech (offline, research preview) es un modelo de reconocimiento automático del habla (ASR) desarrollado por VISAI AI, especializado en tailandés, inglés y chino. Se trata de un modelo de 337 millones de parámetros construido sobre un encoder FastConformer con cabeza CTC y un decoder de atención, exportado a ONNX en precisión fp32. Su principal particularidad es que un único checkpoint permite tres configuraciones de velocidad y precisión (Flash con CTC greedy, Normal con decoder greedy y Performance con decoder y beam 4), lo que facilita ajustar el coste computacional en función del caso de uso.

El modelo resuelve el problema del reconocimiento de voz multilingüe en escenarios donde el tailandés es el idioma principal, pero convive con términos en inglés y chino, algo habitual en entornos académicos, medios de comunicación y reuniones profesionales en Tailandia. Según los resultados publicados por el autor, el modelo alcanza un CER ponderado del 15,61 % en tailandés, superando a alternativas de mayor tamaño como Typhoon Qwen-ASR 1.7B (22,30 %) o Typhoon Whisper large-v3 (24,78 %).

Es relevante ahora porque demuestra que un modelo compacto (337M) puede superar en precisión a modelos de 1,7B en una familia lingüística concreta cuando se entrena y evalúa de forma específica. Su exportación a ONNX y su servidor de inferencia permiten despliegues en CPU o GPU sin depender de frameworks de deep learning pesados, lo que lo hace atractivo para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + cabeza CTC + decoder de atención |
| Parametros totales | 337M (encoder 247M, cabeza CTC 16M, decoder 74M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de cualquier duración, segmentado en ventanas de hasta 30 s cortadas en pausas |
| Tipos de cuantizacion | no disponible (exportación en fp32) |
| Idiomas soportados | tailandés, inglés, chino |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (fp32), requiere ONNX Runtime 1.20 o superior |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer, una variante de Conformer optimizada para reducir el coste computacional en el procesamiento de secuencias de audio largas. Sobre el encoder se sitúan dos cabezas: una cabeza CTC de 16M de parámetros que permite decodificación greedy rápida sin bucle de autoregresión, y un decoder de atención de 74M que aporta mayor precisión y funcionalidades adicionales como timestamps de segmento, números escritos y puntuación. El encoder concentra la mayor parte de los parámetros (247M).

La model card no detalla el número de horas de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Se menciona que el modelo se evaluó en conjuntos públicos como FLEURS, GigaSpeech2, Isan, TV y reuniones cercanas y lejanas, además de un conjunto privado de clases universitarias. La innovación principal es la capacidad de un único checkpoint para ofrecer tres modos de decodificación con distintos compromisos de velocidad y precisión, así como el soporte de word boost en los tres modos.

## Capacidades

- Transcripción de audio en tailandés, inglés y chino, con detección automática de idioma o selección manual por petición en los modos con decoder.
- Tres modos de decodificación: Flash (CTC greedy, coste mínimo, sin bucles), Normal (decoder greedy, mejor relación precisión/coste) y Performance (decoder con beam 4, máxima precisión).
- Generación de timestamps de token en todos los modos y timestamps de segmento, números escritos y puntuación en los modos con decoder.
- Soporte de word boost en los tres modos para mejorar el reconocimiento de términos específicos como nombres de empresas o vocabulario técnico.
- Procesamiento de audio de cualquier duración mediante segmentación en ventanas de hasta 30 segundos cortadas en pausas.
- Entrada de audio a 16 kHz.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de clases universitarias: el modelo se evaluó específicamente en un conjunto de ocho clases de 10 a 15 minutos con términos en inglés mezclados con tailandés, y su modo Performance alcanza un CER del 21,17 % en ese dominio, lo que lo hace adecuado para generar apuntes automáticos o subtítulos de cursos.
- Subtitulado de medios de comunicación: con un CER del 4,67 % en el conjunto TV, el modelo puede emplearse para generar subtítulos de programas de televisión en tailandés con alta fidelidad.
- Actas de reuniones: los conjuntos de reunión cercana (19,88 %) y lejana (43,14 %) indican que el modelo es usable en reuniones con micrófono próximo, y el modo Flash permite procesar en tiempo casi real con menor coste.
- Atención al cliente en tailandés: el modo Flash con CTC greedy evita bucles de repetición y ofrece el menor coste por transcripción, adecuado para transcribir llamadas o chats de voz en un centro de contacto.
- Procesamiento de audio multilingüe en inglés y chino: aunque los resultados publicados se centran en tailandés, el modelo soporta inglés y chino, lo que permite transcribir contenido mixto en entornos empresariales con presencia en los tres mercados.
- Despliegue en entornos con recursos limitados: al exportarse a ONNX y ejecutarse con ONNX Runtime en CPU o GPU, puede integrarse en servidores sin GPU dedicada o en dispositivos edge para transcripción offline.
- Investigación en ASR de bajos recursos: al ser un research preview con licencia CC BY-SA 4.0, sirve como base para experimentación académica en reconocimiento de voz tailandés y comparación con modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor. CER (%) para tailandés y chino, WER (%) para inglés. Menor es mejor. Decodificación greedy (Performance: beam 4), sin modelo de lenguaje, exportación ONNX fp32.

Tailandés (CER %):

| Modelo | Parametros | Indice | FLEURS | Isan | TV | GigaSpeech2 | Meeting close | Meeting far | Lecture |
|---|---|---|---|---|---|---|---|---|---|
| VISAI OpenSpeech, Performance | 337M | 15,61 | 6,62 | 4,79 | 4,67 | 9,51 | 19,88 | 43,14 | 21,17 |
| VISAI OpenSpeech, Normal | 337M | 16,04 | 6,66 | 4,84 | 4,77 | 9,64 | 20,52 | 44,16 | 21,90 |
| VISAI OpenSpeech, Flash (CTC) | 337M | 17,36 | 7,36 | 5,69 | 6,21 | 10,83 | 21,74 | 48,49 | 22,80 |
| PoopeyASR-50M | 50,5M | 16,19 | 7,27 | 5,49 | 5,28 | 10,29 | 16,58 | 45,45 | 24,13 |
| Pathumma ASR RNNT 0.6B | 0,6B | 16,63 | 5,72 | 7,34 | 6,00 | 11,27 | 18,77 | 48,12 | 22,05 |
| Pathumma STT FastConformer | 114M | 18,91 | 6,13 | 7,97 | 7,73 | 13,04 | 21,97 | 53,63 | 24,49 |
| Typhoon Qwen-ASR 1.7B | 1,7B | 22,30 | 6,32 | 20,48 | 5,99 | 11,41 | 24,30 | 61,85 | 30,69 |
| Typhoon Whisper turbo | 809M | 23,45 | 7,90 | 20,23 | 6,38 | 12,12 | 25,19 | 66,50 | 32,14 |
| Lomasub-open | 166M | 23,53 | 8,66 | 18,74 | 5,50 | 11,62 | 25,72 | 76,03 | 30,38 |
| Typhoon Whisper large-v3 | 1,55B | 24,78 | 7,43 | 12,21 | 5,72 | 12,08 | 27,56 | 84,50 | 33,94 |
| Qwen3-ASR 1.7B | 1,7B | 25,88 | 6,55 | 27,44 | 10,07 | 11,96 | 26,33 | 73,20 | 34,34 |
| Typhoon ASR Edge | 33M | 26,19 | 8,55 | 17,41 | 8,26 | 13,39 | 30,16 | 73,77 | 35,98 |
| Thonburian Whisper large-v3 | 1,55B | 27,15 | 7,05 | 27,49 | 12,32 | 16,30 | 29,53 | 77,22 | 31,54 |

Ponderación del índice: online lecture 0,25; meeting close 0,20; TV 0,15; GigaSpeech2 0,15; Isan 0,10; FLEURS 0,075; meeting far 0,075. El conjunto Lecture son 8 clases universitarias de 10 a 15 minutos (tailandés con términos en inglés).

No se han publicado en la información disponible resultados de inglés y chino en forma de tabla, solo se menciona que existen y que se comparan con líneas base publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 337M en fp32, los pesos ocupan aproximadamente 1,35 GB (337M × 4 bytes). El repo completo pesa 3,5 GB, lo que sugiere que incluye los tres modos de decodificación y posiblemente ficheros adicionales. La VRAM necesaria para inferencia es baja, del orden de 2 a 4 GB incluyendo activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. Se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100, H100 sin problema. El servidor de inferencia proporciona Dockerfiles para CPU y GPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna con 4 GB o más.
- Opciones de despliegue: el autor proporciona un servidor de inferencia en GitHub con Docker (Dockerfile.cpu y Dockerfile.gpu) que expone una API HTTP con parámetros lang, mode y decode. Se ejecuta sobre ONNX Runtime 1.20 o superior. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje, no a ASR.
- Latencia y throughput: no disponibles en la información proporcionada. El modo Flash (CTC greedy) está diseñado para el menor coste computacional y el modo Performance (beam 4) para la mayor precisión, pero no se publican cifras de latencia o RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | CER indice tailandés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISAI OpenSpeech Performance | 337M | ventanas de hasta 30 s, audio de cualquier duración | 15,61 | CC BY-SA 4.0 | Hugging Face, ONNX |
| PoopeyASR-50M | 50,5M | no disponible | 16,19 | no disponible | no disponible |
| Pathumma ASR RNNT 0.6B | 0,6B | no disponible | 16,63 | no disponible | no disponible |
| Typhoon Qwen-ASR 1.7B | 1,7B | no disponible | 22,30 | no disponible | no disponible |
| Typhoon Whisper large-v3 | 1,55B | no disponible | 24,78 | no disponible | no disponible |

VISAI OpenSpeech ofrece el mejor CER ponderado en tailandés de la comparativa con solo 337M de parámetros, superando a modelos de hasta 1,7B. Su licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual. La principal desventaja frente a alternativas como Whisper es que no cubre tantos idiomas (solo tres) y que su ecosistema de despliegue es más específico (ONNX Runtime y servidor propio).

## Limitaciones y advertencias

- Es un research preview: el autor lo etiqueta explícitamente como vista previa de investigación, lo que implica que puede contener errores y no está garantizado para producción sin validación adicional.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al estar entrenado principalmente para tailandés, puede tener un rendimiento desigual en inglés y chino, para los que no se publican tablas de resultados completas.
- Riesgo de alucinación: en ASR, el riesgo se manifiesta como transcripciones incorrectas o palabras inventadas, especialmente en audio con ruido o acentos no representados. El modo Flash (CTC) evita bucles de repetición, pero el decoder de atención podría generar texto no presente en el audio en condiciones adversas.
- Limitaciones de contexto o idioma: solo soporta tailandés, inglés y chino. No cubre español ni otros idiomas. El audio se segmenta en ventanas de hasta 30 segundos, lo que puede afectar a la coherencia en transcripciones muy largas si los cortes no coinciden con pausas naturales.
- Restricciones de licencia: CC BY-SA 4.0 permite uso comercial, pero exige atribución y que las obras derivadas se compartan bajo la misma licencia. Esto puede ser problemático para productos propietarios que no quieran liberar sus modificaciones.
- Caveat para producción: la licencia ShareAlike puede obligar a abrir el código o los modelos derivados. Además, el modelo se distribuye en fp32 sin cuantizaciones oficiales, lo que limita la optimización en entornos con restricciones de memoria muy severas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaresSup/visai-openspeech-offline-flash-preview
- Modelo en Hugging Face (repo oficial del autor): https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
- Modelo streaming: https://huggingface.co/VISAI-AI/visai-openspeech-streaming-flash-preview
- Informe técnico (arXiv): https://arxiv.org/abs/2611.41102
- Paper adicional citado: https://arxiv.org/abs/2407.04051
- Servidor de inferencia (GitHub): https://github.com/visai-ai/visai-openspeech-inference-server
- Leaderboard de ASR tailandés: https://thai-asr-leaderboard.visai.ai
- Sitio web de VISAI AI: https://visai.ai
