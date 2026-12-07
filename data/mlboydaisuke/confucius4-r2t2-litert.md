# mlboydaisuke/Confucius4-R2T2-LiteRT

## Resumen

Confucius4-R2T2-LiteRT es la conversión al formato LiteRT-LM (`.litertlm`) del modelo de reconocimiento automático de voz (ASR) en streaming Confucius4-R2T2, desarrollado originalmente por NetEase Youdao. El artefacto lo publica el usuario mlboydaisuke y está pensado para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google AI Edge. El modelo base se construye sobre Qwen3-ASR-1.7B, con 2.040 millones de parámetros, y combina un codificador de audio de 24 capas con un modelo de lenguaje Qwen3 de 28 capas.

El modelo resuelve la transcripción de audio a texto en un único fichero autocontenido: entrada de audio PCM a 16 kHz, salida de texto con la transcripción. Está optimizado para chino, inglés y japonés, y declara soporte de 30 idiomas. Su modo streaming vuelve a leer el audio acumulado en cada fragmento y continúa a partir del texto ya comprometido. La relevancia actual radica en que permite ASR de calidad cercana a la referencia en PyTorch sobre hardware de consumo (Apple M4 Max, smartphones Android), sin necesidad de GPU dedicada.

El fichero ocupa 2,69 GB y se ejecuta sobre la ruta genérica de audio del runtime LiteRT-LM 0.17.1 sin modificaciones. La ventana de audio por mensaje es de 30 segundos; clips más largos no fueron probados con este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 24 capas + LM Qwen3 de 28 capas (transformer encoder-decoder ASR) |
| Parametros totales | 2.040 millones (2.04 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | KV cache de 1024 tokens en el LM; ventana de audio de 30 s por mensaje (390 tokens de audio por ventana) |
| Tipos de cuantizacion | LM int8 dinámico (pesos) con tabla de embeddings int8; codificador de audio fp16 en pesos, fp32 en cómputo |
| Idiomas soportados | zh, en, ja (declara 30 idiomas en el modelo base; optimizado para chino e inglés) |
| Licencia | netease-model-use-license-agreement (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base original está en PyTorch/safetensors |

## Arquitectura y entrenamiento

La arquitectura es un sistema ASR de dos etapas empaquetado en un único fichero LiteRT-LM. La primera sección, `tf_lite_audio_encoder_hw` (637 MB), contiene el front-end log-mel (STFT, banco de filtros Slaney y normalización del extractor de características original), un codificador de 24 capas y un proyector. La segunda, `tf_lite_prefill_decode` (1,74 GB), aloja el modelo de lenguaje Qwen3 en int8 con KV cache de 1024 tokens. Una tercera sección, `tf_lite_embedder` (313 MB), contiene la tabla de embeddings de tokens en int8. El tokenizer ocupa 2,1 MB y los metadatos del prompt 1,4 kB.

El runtime corta el PCM de 16 kHz en tramas de 10 ms y entrega al codificador una ventana de 30 s; el codificador calcula el espectrograma log-mel internamente. Cada ventana se convierte en 390 tokens de audio, de modo que el coste de codificación y prefill es constante para un clip de 4 s y para uno de 29 s; solo el decodificado crece con la transcripción. El modelo escribe la respuesta con el formato `language <nombre><asr_text><transcript>`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) en streaming con entrada de audio PCM a 16 kHz y salida de texto.
- Transcripción en chino, inglés y japonés; el modelo base declara 30 idiomas.
- Modo streaming: relee el audio recibido hasta el momento en cada fragmento y continúa desde el texto ya comprometido.
- Forzado de idioma: admite un ítem de texto `language <nombre><asr_text>` en el mismo mensaje para fijar el idioma de salida.
- Etiquetado de idioma en la respuesta mediante el prefijo `language <nombre>`.
- Procesamiento de clips de hasta 30 s por mensaje.
- Ejecución on-device en CPU y GPU (WebGPU/Metal en Mac, OpenCL en Android) sin cambios en el runtime.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en tiempo real en dispositivos móviles: el modelo corre sobre un Galaxy S26 con el runtime LiteRT-LM y procesa audio en streaming, adecuado para dictado y subtitulado local sin enviar audio a la nube.
- Subtitulado de reuniones y videollamadas: la ventana de 30 s y el modo streaming permiten transcribir fragmentos sucesivos con latencia mediana de 0,61 s por clip en GPU (M4 Max), suficiente para subtítulos casi en vivo.
- Asistentes de voz embebidos: al ejecutarse en CPU con factor de tiempo real de 0,124 (8,1× más rápido que tiempo real) en M4 Max, puede integrarse en aplicaciones de escritorio y móviles sin GPU dedicada.
- Transcripción de notas de voz y mensajes de audio: clips de 4 a 29 s se procesan con coste de codificación constante, lo que hace predecible el consumo en apps de mensajería.
- Indexación y búsqueda de archivos de audio: la salida de texto permite alimentar pipelines de búsqueda sobre grabaciones en chino, inglés y japonés.
- Aplicaciones de accesibilidad: transcripción local de conversaciones para personas con dificultades auditivas, sin dependencia de conectividad.
- Procesamiento por lotes en el borde: con 18,9× tiempo real en GPU (M4 Max), adecuado para transcribir lotes de clips cortos en equipos de sobremesa.

## Benchmarks y rendimiento

FLEURS test, 50 clips por idioma, transcripción de referencia `raw_transcription`, decodificación greedy:

| Ejecución | WER inglés | CER mandarín | CER japonés |
|---|---|---|---|
| Modelo original, PyTorch fp32, prompt de este fichero | 4,43 % (51/1150) | 6,24 % (122/1954) | 6,21 % (167/2689) |
| Modelo original, PyTorch fp32, prompt del repositorio original | 4,35 % (50/1150) | 7,78 % (152/1954) | 7,47 % (201/2689) |
| Este fichero, LiteRT-LM 0.17.1, M4 Max, CPU | 4,43 % (51/1150) | 6,40 % (125/1954) | 6,21 % (167/2689) |
| Este fichero, LiteRT-LM 0.17.1, M4 Max, LM en GPU (WebGPU/Metal), audio en CPU | 4,52 % (52/1150) | 6,45 % (126/1954) | 6,06 % (163/2689) |

Rendimiento en Apple M4 Max con LiteRT-LM 0.17.1 (155 clips, 4–29 s, 1.836 s de audio):

| Backend | Tiempo total | Factor de tiempo real | Por clip | RSS pico |
|---|---|---|---|---|
| CPU, 4 hilos | 227 s | 0,124 (8,1× tiempo real) | 1,08–2,64 s, mediana 1,42 s | 4,55 GB |
| LM en GPU (WebGPU/Metal), audio en CPU | 97 s | 0,053 (18,9× tiempo real) | 0,49–1,06 s, mediana 0,61 s | 2,68 GB |

En Galaxy S26 (SM-S942Q), con el runtime v0.16.1 y un proceso por clip sobre los 20 clips más cortos (128 s de audio), el rendimiento se midió con la frecuencia de la CPU limitada (de 3,63/4,74 GHz a 1,79/1,75 GHz); los valores son de referencia: CPU a 4 hilos sin caché de pesos, 15 de 20 transcripciones correctas, 10,4–19,6 s por proceso incluyendo carga del motor, huella privada pico de 7,47 GB. La ejecución en GPU (OpenCL) con el codificador en CPU obtuvo 4 de 5 clips correctos en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Confucius4-R2T2-LiteRT (este fichero) | 2,04 B | Ventana de audio 30 s; KV cache 1024 | zh, en, ja (declara 30) | netease-model-use-license-agreement | `.litertlm` |
| Confucius4-R2T2 (modelo base, PyTorch) | 2,04 B | Ventana de audio 30 s | zh, en, ja (declara 30) | netease-model-use-license-agreement | safetensors/PyTorch |
| Whisper large-v3 | 1,55 B | Ventana de audio 30 s | Multilingüe (99 idiomas) | MIT | safetensors, GGUF, etc. |
| Qwen3-ASR-1.7B | 1,7 B | No disponible | Multilingüe | No disponible | No disponible |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la información proporcionada; los únicos datos cuantitativos son los de FLEURS del propio modelo frente a su versión en PyTorch.

## Limitaciones y advertencias

- La ventana de audio es de 30 s por mensaje; clips más largos no fueron probados con este fichero.
- Con el prompt del repositorio original (turno de sistema vacío), clips en chino se etiquetaron como `English` o `None`, los números salieron en numerales chinos y un clip en mandarín y otro en japonés se tradujeron al inglés. El modelo original en PyTorch también empeora con ese prompt (7,78 % / 7,47 % frente a 6,24 % / 6,21 %).
- La plantilla ignora los mensajes de sistema, por lo que el prompt de contexto del repositorio original no está disponible en este fichero.
- La licencia `netease-model-use-license-agreement` no es de código abierto; deben revisarse las restricciones de uso comercial antes de desplegar en producción.
- El rendimiento medido en el Galaxy S26 se obtuvo con la CPU limitada por frecuencia y debe tomarse como referencia, no como cifra de producción.
- La primera carga escribe unos 3,0 GB de cachés de pesos en CPU (codificador 1,27 GB, LM 1,73 GB) en el directorio de caché o junto al fichero del modelo; la ejecución que las generó alcanzó 6,62 GB de RSS pico.
- No se documentan sesgos conocidos ni tasas de alucinación específicas en la información disponible.
- El soporte de 30 idiomas del modelo base no está verificado en este fichero; las pruebas se limitan a inglés, mandarín y japonés.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Confucius4-R2T2-LiteRT
- Modelo base: https://huggingface.co/netease-youdao/Confucius4-R2T2
- Licencia: https://huggingface.co/mlboydaisuke/Confucius4-R2T2-LiteRT/blob/main/MODEL_LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
