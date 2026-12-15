# cjvt/Cvetka-R1-27B

## Resumen

Cvetka-R1-27B es una adaptación esloveno-inglés del modelo multimodal Qwen3.8-27B, desarrollada por Marko Kokol en colaboración con el CJVT (Centro de Recursos Lingüísticos de la Universidad de Liubliana). El modelo acepta texto, imágenes y fotogramas de vídeo, y genera texto; sus usos principales son tareas en esloveno, traducción, transcripción de documentos y respuesta a preguntas multimodal. Su rasgo diferencial es el tokenizador Micka-65k, un BPE a nivel de byte con 65.536 identificadores que reduce el número de tokens necesarios para esloveno en torno a un 30 % respecto al tokenizador original de Qwen.

El modelo conserva la torre de visión de Qwen y un decodificador de texto denso de 64 capas, con 25.485.020.400 parámetros almacenados en 12 shards BF16 (50,97 GB). La denominación "27B" hace referencia a la clase del modelo donante; al sustituir el vocabulario cambiaron los tamaños de los embeddings. El techo de contexto configurado es de 262.144 posiciones, aunque la recuperación y el razonamiento efectivos dependen de la tarea y de la longitud del prompt. La entrada de audio no está soportada.

Es relevante ahora porque demuestra que un ajuste de tokenizador específico para una lengua de menor representación puede mejorar la eficiencia y el rendimiento en esa lengua sin sacrificar las capacidades multimodales del modelo base, y lo hace bajo licencia Apache 2.0 con checkpoints completos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + decodificador de texto denso de 64 capas), base Qwen3.8-27B |
| Parametros totales | 25.485.020.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 posiciones configuradas |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Esloveno (sl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 shards BF16, 50,97 GB) |

## Arquitectura y entrenamiento

Cvetka-R1-27B parte de Qwen3.8-27B y mantiene su torre de visión y su decodificador de texto denso de 64 capas. La modificación principal es la sustitución del tokenizador por Micka-65k, un BPE a nivel de byte con 65.536 identificadores (128 de ellos controles reservados). Sobre la misma muestra de 1.012 frases paralelas de FLORES-200 devtest, sin marcado de chat ni tokens especiales añadidos, Micka-65k usa 29.279 tokens para esloveno frente a 44.200 de Qwen (−33,8 %), 30.272 para inglés frente a 27.530 (+10,0 %) y 34.041 para croata frente a 42.562 (−20,0 %). Una muestra separada de 7.617 objetivos de entrenamiento en esloveno usó un 27,9 % menos de tokens.

Se publican tres checkpoints: P14 LongSFT (v1-p14-longsft), que añade entrenamiento de contexto largo, recuperación/OCR multipágina y ajuste final de instrucciones; P20 (v1-p20), continuación densa de P19 con los expertos residuales añadidos eliminados, que es el checkpoint por defecto; y P21 original (v1-p21), una continuación de 62 actualizaciones de P20 sobre selection v181. Cada revisión incluye pesos completos, tokenizador y procesador correspondientes, plantillas de chat, ficheros de licencia y ejemplos de inferencia. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en esloveno e inglés.
- Comprensión de imágenes y fotogramas de vídeo (pipeline image-text-to-text y video-text-to-text).
- OCR y transcripción de documentos, con hasta 2.560 tokens de imagen en el ejemplo de OCR incluido.
- Respuesta a preguntas multimodal.
- Traducción entre esloveno e inglés.
- Modo de razonamiento opcional (thinking mode), activable con la opción `--thinking` y un presupuesto de generación mayor.
- Tareas matemáticas y de conocimiento (evaluadas en GSM8K, MATH500 y TriviaQA).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a esloveno e inglés; el tokenizador muestra también eficiencia en croata.

## Casos de uso

- Procesamiento de documentos administrativos en esloveno: el modelo transcribe páginas mediante OCR con hasta 2.560 tokens de imagen y un presupuesto de 256 tokens de salida, adecuado para digitalizar expedientes y formularios con menos tokens por palabra gracias a Micka-65k.
- Traducción esloveno-inglés de contenido técnico: la reducción del 33,8 % en tokens para esloveno abarata el coste por documento y permite procesar textos largos dentro de la ventana de 262.144 posiciones.
- Atención al cliente en esloveno: conversaciones multi-turno con plantilla de chat y contexto largo, útil para consultas sobre normativa o servicios públicos donde se requiere precisión terminológica.
- Respuesta a preguntas sobre imágenes y vídeo: análisis de fotogramas de vídeo o capturas para extraer información estructurada en esloveno, por ejemplo en inspección de documentos o revisión de material audiovisual.
- Evaluación lingüística y corrección de flexión: el modelo obtiene 95/100 en la prueba de cloze de flexión (P21), lo que lo hace adecuado para tareas de normalización morfológica y revisión de textos eslovenos.
- Investigación en PLN para lenguas eslavas: como base para experimentos de eficiencia de tokenización y adaptación de modelos multimodales a lenguas de menor representación, con licencia Apache 2.0 y checkpoints completos.
- Asistente de razonamiento matemático en esloveno: con 137/150 en GSM8K (P20) en modo directo, puede usarse en tutoría o generación de ejercicios resueltos en esloveno.

## Benchmarks y rendimiento

| Tarea | P20 | P21 | Mejor GaMS medido |
|---|---:|---:|---|
| GSM8K, directo, correctas / 150 | 137 | 128 | 122 · GaMS-27B-Instruct-Nemotron |
| MATH500 subset, directo, correctas / 100 | 75 | 78 | 55 · GaMS3-12B-Instruct-Lex |
| TriviaQA, directo, exactas / 100 | 25 | 29 | 47 · GaMS-27B-Instruct-Nemotron |
| Cloze de flexión, directo, exactas / 100 | 93 | 95 | 47 · GaMS-27B-Instruct-Nemotron |

Las celdas de GaMS recogen el mejor resultado observable para cada tarea entre los modelos GaMS evaluados, no una línea base fija. P20 rinde mejor en las pruebas de seguimiento de instrucciones y conocimiento en inglés y produce menos bucles de repetición en el diagnóstico de escritura. P21 mejora la flexión en esloveno y el subconjunto de TriviaQA, y lidera la elección múltiple solo con visión con presupuesto corto de respuesta. Los resultados dependen del prompting, la decodificación y la configuración del tokenizador.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 51 GB solo para pesos, más caché KV y runtime; el ejemplo CUDA requiere una GPU con capacidad BF16 y memoria suficiente para pesos, caché y runtime.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño de pesos, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en BF16 sin cuantización; no se publican pesos cuantizados.
- Opciones de despliegue: el repositorio incluye scripts de inferencia propios (`usage/chat.py`, `usage/ocr.py`) con soporte para `--device cpu`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: unos 51 GB por checkpoint.
- Dependencias del ejemplo: `huggingface-hub==1.33.0`, `torch==2.15.0`, `torchvision==0.29.2`, `Pillow==13.0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (directo) | Cloze de flexion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cvetka-R1-27B (P20) | 25,48 B | 262.144 | 137/150 | 93/100 | Apache 2.0 | Hugging Face (cjvt/Cvetka-R1-27B) |
| Cvetka-R1-27B (P21) | 25,48 B | 262.144 | 128/150 | 95/100 | Apache 2.0 | Hugging Face (cjvt/Cvetka-R1-27B) |
| GaMS-27B-Instruct-Nemotron | No disponible | No disponible | 122/150 | 47/100 | No disponible | No disponible |
| GaMS3-12B-Instruct-Lex | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de parámetros, contexto ni licencia de los modelos GaMS en la información proporcionada; solo se conocen sus resultados en las tareas evaluadas.

## Limitaciones y advertencias

- Se realizaron pruebas básicas de seguridad y memorización, pero la seguridad no se ha evaluado en profundidad.
- El modelo puede inventar hechos, repetir pasajes, leer mal documentos, omitir matices en la traducción y producir respuestas sesgadas o dañinas.
- Se recomienda uso en investigación; el despliegue en producción exige una evaluación específica de la aplicación y sus riesgos, y verificar las salidas cuando los errores tengan consecuencias.
- El alcance lingüístico se limita a esloveno e inglés; el tokenizador es eficiente en croata pero no se declara soporte de otros idiomas.
- La entrada de audio no está soportada.
- La recuperación y el razonamiento efectivos dependen de la tarea y de la longitud del prompt, aunque el techo configurado sea de 262.144 posiciones.
- El tokenizador penaliza el inglés un 10,0 % en número de tokens frente al tokenizador de Qwen.
- Algunas configuraciones de Transformers pueden seleccionar las reglas de normalización y pre-tokenización de Qwen en lugar de las de Micka; se recomienda usar el cargador incluido, que verifica el tokenizador Micka y aplica la plantilla de chat y los identificadores de parada/supresión del checkpoint.
- Los resultados históricos de P14 original preceden a LongSFT y no deben atribuirse al checkpoint LongSFT.
- El recuento de parámetros del alcance de Hugging Face no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjvt/Cvetka-R1-27B
- Checkpoint P14 LongSFT: https://huggingface.co/klokedm/Cvetka-R1-27B/tree/v1-p14-longsft
- Checkpoint P20: https://huggingface.co/klokedm/Cvetka-R1-27B/tree/v1-p20
- Checkpoint P21: https://huggingface.co/klokedm/Cvetka-R1-27B/tree/v1-p21
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Revisión fijada del tokenizador donante: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Página del autor: https://kokol.dev
- Página del modelo Micka: https://micka-ai.si
- CJVT: https://www.cjvt.si/
