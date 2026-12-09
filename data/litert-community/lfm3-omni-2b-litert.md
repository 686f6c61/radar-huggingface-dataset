# litert-community/LFM3-Omni-2B-LiteRT

## Resumen

LFM3-Omni-2B-LiteRT es la conversión al formato LiteRT (`.litertlm` y grafos `.tflite`) del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por la comunidad litert-community. El modelo original, desarrollado por Liquid AI, es un modelo any-to-any de 2,17 mil millones de parámetros en BF16 que acepta texto, imagen, vídeo y audio como entrada, y produce texto o voz como salida. Esta conversión está pensada específicamente para inferencia en dispositivo (edge), ejecutándose sobre el runtime LiteRT-LM de Google en teléfonos Android.

La relevancia de esta ficha radica en que empaqueta un modelo omni-modal completo en un único fichero de 3,23 GB cuantizado a int8 para el decodificador, con los codificadores de visión y audio incluidos, más un conjunto de grafos LiteRT separados para la síntesis de voz. Según la model card, en un Galaxy S26 con GPU y LiteRT-LM 0.18.1 el fichero `.litertlm` decodifica a 27,0 tokens/s con una ventana de contexto de 4.096 tokens, y produce las mismas respuestas que en un Mac en las 14 pruebas de referencia.

Se trata, por tanto, de una pieza de infraestructura para desarrolladores que quieran llevar un modelo omni-modal a producción móvil sin depender de la nube, con la contrapartida de un soporte limitado a inglés, sin aceleración NPU en esta versión y con una licencia LFM 1.0 que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (modelo base LiquidAI/LFM3-Omni-2B); esta conversión usa LiteRT-LM para el decodificador y grafos LiteRT para la salida de voz |
| Parametros totales | 2,17 B (BF16 en el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Decodificador en int8; grafos de voz en float32; activaciones fp16 o fp32 en GPU |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (other), enlace en el repositorio |
| Formato de pesos | `.litertlm` (3,23 GB) y `.tflite` (grafos de voz); el modelo base también se publica en GGUF |
| Tamano del repositorio | 18,0 GB |
| Runtime | LiteRT-LM 0.18.1 (CPU o GPU) |
| Entrada | Texto, imagen, audio (ventanas de 30 s), vídeo (primeros 13 s: una imagen por segundo con su audio) |
| Salida | Texto y voz (text-to-speech y respuestas habladas) |
| Soporte NPU | No en esta versión |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B es un modelo omni-modal de Liquid AI que procesa texto, imagen, vídeo y audio y responde en texto o en voz. Esta conversión no reentrena el modelo: parte de la revisión `ce2458cb` del modelo original (2,17 B parámetros en BF16) y lo transforma al ecosistema LiteRT. El decodificador se cuantiza a int8 y se empaqueta junto con los codificadores de visión y audio en un único fichero `.litertlm`. La salida de voz requiere, además, cuatro tipos de grafos LiteRT: un decodificador de profundidad por paso (`depth_step`), un decodificador de profundidad por trama completa (`depth_frame2`, que integra las tres pasadas y el muestreo de los 12 códigos), un embedder de trama y un decodificador de códec de audio (en variantes de 12 tramas y de 1 trama).

La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí. La innovación técnica destacable de esta conversión es la ingeniería de despliegue: el decodificador de profundidad por trama incorpora como constantes del grafo la temperatura (0,4) y la penalización por repetición (1,2), y la aplicación pasa un sorteo aleatorio por codebook junto con los códigos usados en las últimas 64 tramas, de modo que el grafo escala cada sorteo por la probabilidad total de su codebook. Cada trama de audio dura 80 ms y se codifica con 12 códigos. El audio de entrada se lee en ventanas de 30 s, y una grabación de 251 s cabe en el contexto de 4.096 tokens mientras que una de 502 s no.

## Capacidades

- Generación de texto a partir de texto, con respuestas conversacionales y de conocimiento general.
- Comprensión de imágenes: descripción de contenido visual y respuesta a preguntas sobre una fotografía.
- Comprensión de audio: reconocimiento automático del habla (ASR) en inglés, con modo de sistema específico ("Perform ASR in English").
- Comprensión de vídeo limitada: los primeros 13 s de un vídeo, muestreados a una imagen por segundo junto con su audio.
- Salida de voz: síntesis text-to-speech y respuestas habladas (modo interleaved) mediante los grafos LiteRT y el runner en Python.
- Procesamiento de grabaciones largas en ventanas de 30 s para respuestas de texto, siempre que el resultado quepa en 4.096 tokens.
- Ejecución en dispositivo sobre CPU o GPU mediante LiteRT-LM, sin dependencia de servicios en la nube.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Asistente de voz en móvil sin conexión: el modelo recibe audio de micrófono, lo transcribe y responde en texto o en voz usando los grafos de TTS, lo que permite construir asistentes que funcionan íntegramente en el dispositivo y preservan la privacidad del usuario.
- Descripción de imágenes para accesibilidad: una aplicación Android puede pasar una foto al fichero `.litertlm` y obtener una descripción en texto para lectores de pantalla, aprovechando el codificador de visión incluido en el mismo fichero.
- Reconocimiento automático del habla en inglés: con `--audio speech.wav --system "Perform ASR in English"` se obtiene la transcripción de grabaciones de hasta 30 s por ventana, útil para notas de voz o subtitulado local.
- Respuestas habladas para interfaces conversacionales: el modo `--speech tts` convierte texto en audio WAV a 16 kHz mono, adecuado para lectores de noticias, avisos o tutores de idiomas que operan offline.
- Análisis de clips de vídeo cortos: el bucle Kotlin de la muestra `photo_voice_chat` procesa los primeros 13 s de un vídeo (imagen por segundo más audio) y permite formular preguntas sobre su contenido, por ejemplo en aplicaciones de inspección o documentación visual.
- Prototipado e investigación en edge AI: el runner en Python y el ejemplo `examples/run_omni.py` permiten validar pipelines multimodales en un Mac antes de portarlos a Android, con la misma lógica de decodificador que en el dispositivo.
- Evaluación comparativa de runtimes: el repositorio incluye fixtures con prompts y respuestas grabadas, lo que facilita verificar que una nueva versión del runtime o un nuevo dispositivo produce respuestas equivalentes a las de referencia.

## Benchmarks y rendimiento

Rendimiento medido en Galaxy S26 (SM-S942Q) con LiteRT-LM 0.18.1, 1.024 tokens de prefill, 256 tokens generados, contexto de 4.096 tokens, mediana de 2 procesos:

| Backend | Prefill (tok/s) | Decode (tok/s) | Time to first token | Memoria pico del proceso (VmHWM) |
|---|---:|---:|---:|---:|
| GPU (por defecto, activaciones fp16) | 1.139 | 27,0 | 0,93–0,94 s | 1,05 GB (+ 3,08 GB de GPU) |
| CPU, 4 hilos | 557 | 25,9 | 1,8–1,9 s | 3,42 GB |

Con activaciones fp32 en la misma GPU, el decodificador baja a 270 tok/s de prefill y 23,5 tok/s de decode. En un Mac M4 Max con CPU, la salida de voz arranca a 0,48 (el dato de la model card queda truncado en ese punto; no se dispone del valor completo). En la muestra Android `photo_voice_chat` sobre Galaxy S26 y Pixel 11 Pro, un vídeo de 12 s estuvo listo para preguntas 11,0 s y 23,6 s después de seleccionarlo (medias de cuatro lecturas).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia de texto, imagen y audio: fichero `.litertlm` de 3,23 GB; memoria pico del proceso de 1,05 GB en GPU (más 3,08 GB de asignaciones GPU) y 3,42 GB en CPU de 4 hilos en un Galaxy S26.
- Salida de voz: requiere además los grafos de voz (435 MB el decodificador de profundidad, 198 MB el embedder de trama, 152 MB por decodificador de códec), que el ejemplo copia a `~/.cache/lfm3-omni-2b-litert/sections/` con un total de 2,05 GB de pesos.
- Dispositivos verificados: Galaxy S26 (GPU y CPU), Pixel 8a (GPU), Pixel 11 Pro (vídeo y voz), Mac M4 Max (CPU para voz).
- Cabe en teléfonos Android de gama alta; no se documentan requisitos mínimos de VRAM para GPU de escritorio.
- Opciones de despliegue: LiteRT-LM 0.18.1 (CPU o GPU) para el `.litertlm`; runner en Python incluido para la voz; muestra Android `photo_voice_chat` para vídeo y voz. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 27,0 tok/s de decode en GPU de Galaxy S26 y 25,9 tok/s en CPU de 4 hilos; time to first token de 0,93–0,94 s en GPU y 1,8–1,9 s en CPU.
- Soporte NPU: no disponible en esta versión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada/salida | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B-LiteRT (esta ficha) | 2,17 B | 4.096 | Texto, imagen, audio, vídeo / texto y voz | lfm1.0 | `.litertlm`, `.tflite` |
| LiquidAI/LFM3-Omni-2B | 2,17 B | no disponible | Texto, imagen, audio, vídeo / texto y voz | lfm1.0 | BF16 (pesos originales) |
| LiquidAI/LFM3-Omni-2B-GGUF | 2,17 B | no disponible | Texto, imagen, audio, vídeo / texto y voz | lfm1.0 | GGUF |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos omni pequeños de otras familias) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Contexto limitado a 4.096 tokens, lo que restringe grabaciones largas: una de 251 s cabe, una de 502 s no.
- El vídeo se limita a los primeros 13 s (una imagen por segundo con su audio).
- La salida de voz solo acepta texto o una grabación de 30 s o menos.
- Sin soporte de NPU en esta versión; el rendimiento depende de la GPU o CPU del dispositivo.
- El decodificador de profundidad por trama fija temperatura (0,4) y penalización por repetición (1,2) como constantes del grafo, lo que limita el ajuste de esos parámetros en tiempo de ejecución.
- Licencia LFM 1.0: es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial; la model card no detalla las restricciones.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de robustez en la información disponible.
- El repositorio ocupa 18,0 GB, aunque el fichero de inferencia principal es de 3,23 GB; conviene planificar el almacenamiento.
- El ejemplo crea un nuevo Engine por cada pregunta, lo que puede añadir latencia en aplicaciones con muchas consultas.
- Los datos de rendimiento proceden de una mediana de solo 2 procesos en un único dispositivo, por lo que su variabilidad no está caracterizada.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Versión GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Licencia: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT/blob/main/LICENSE
- Muestra Android photo_voice_chat: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/photo_voice_chat
