# N0t-Harshil/BHOLE

## Resumen

BHOLE es un modelo text-to-speech (TTS) en ingles desarrollado por el usuario N0t-Harshil, disenado para ejecutarse en CPU sin GPU y sin dependencias de PyTorch en su variante ONNX. Con solo 4,98 millones de parametros mas una red de pronunciacion de 0,83 millones, genera audio a 24 kHz con dos voces fijas (`heart` y `fenrir`) y un peso de 13,7 MB en PyTorch o 26 MB en ONNX Runtime. Su relevancia radica en que un modelo de menos de 6 millones de parametros alcanza un 1,61 % de word error rate en el Open TTS Leaderboard, superando a modelos de tamano mucho mayor como Kokoro-82M (1,84 %) o Qwen3-TTS 1.7B (2,87 %) en ese benchmark concreto.

El modelo esta destilado a partir de Kokoro-82M: todos los audios de entrenamiento fueron generados por Kokoro con las voces `af_heart` y `am_fenrir`, de modo que BHOLE imita esos timbres sin incluir pesos de Kokoro. Ademas, el repositorio incluye un reconocedor de voz complementario (`stt.pt`, 10,1 millones de parametros, 22,4 MB) que, aunque permite inferencia local, queda muy por detras de Whisper en condiciones reales (28,1 % de WER medio en el Open ASR Leaderboard). La licencia Apache-2.0 y el soporte de inferencia en CPU lo hacen adecuado para escenarios de borde y aplicaciones offline donde el ancho de banda o la privacidad son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz (detalles internos no disponibles); modulo STT adicional en `stt.pt` |
| Parametros totales | 4,98 M (TTS) + 0,83 M (red de pronunciacion) = 5,8 M; STT: 10,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de sintesis por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | No disponible (pesos ONNX y PyTorch en precision nativa; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`tts_onnx/`, 26 MB) y PyTorch (`tts.pt`, 13,7 MB; `stt.pt`, 22,4 MB) |

## Arquitectura y entrenamiento

La model card indica que ambas redes (TTS y STT) fueron escritas y entrenadas desde cero, pero no detalla la arquitectura interna del TTS mas alla de que incorpora una red de pronunciacion separada de 0,83 millones de parametros y una cabeza de forma de onda inspirada en tiny-voca. El modelo TTS esta destilado: todo el audio de entrenamiento fue generado por Kokoro-82M usando las voces `af_heart` y `am_fenrir`, sin incluir pesos de Kokoro. El diccionario de pronunciacion proviene de misaki.

El reconocedor STT se entreno con LibriSpeech, People's Speech, AMI y VoxPopuli, con parte de las transcripciones regeneradas mediante Qwen3-ASR-1.7B. No se documenta el numero total de tokens ni el volumen de audio de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a `NOTICE` y al repositorio de GitHub para creditos y recetas de entrenamiento completas.

## Capacidades

- Sintesis de voz en ingles a 24 kHz con dos voces fijas (`heart`, identificador 0; `fenrir`, identificador 1).
- Control de velocidad de habla mediante el parametro `speed`.
- Ejecucion offline en CPU sin GPU ni PyTorch (variante ONNX Runtime).
- Inferencia en Python con `OnnxTTS` o mediante CLI (`say.py`, `python -m bhole.cli tts`).
- Red de pronunciacion dedicada de 0,83 M de parametros para convertir texto en fonemas.
- Modulo STT complementario en ingles (`stt.pt`) para transcripcion de voz a texto.
- No soporta clonacion de voz, tool calling, agentes ni capacidades multimodales.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Narracion offline en aplicaciones de escritorio: BHOLE sintetiza frases en CPU a 49x tiempo real (PyTorch) con 90 ms de latencia mediana al primer sonido, adecuado para lectores de pantalla, asistentes locales o notificaciones por voz sin conexion.
- Dispositivos de borde con RAM limitada: el modelo ONNX cargado ocupa 114 MB (excluyendo Python), lo que permite integrarlo en Raspberry Pi, mini-PC o moviles con inferencia local y privacidad total del texto.
- Prototipado rapido de interfaces de voz: con `pip install huggingface_hub onnxruntime numpy soundfile` y un unico script `say.py`, un desarrollador puede generar audios de prueba en minutos para validar UX de voz antes de invertir en un TTS mayor.
- Generacion de audiolibros o locuciones de bajo coste: las dos voces fijas (`heart` y `fenrir`) y la salida a 24 kHz permiten producir narraciones de frases o parrafos en lotes, con la advertencia de que numeros, fechas y acronimos deben escribirse en palabras.
- Transcripcion de voz en entornos controlados: el STT de 10,1 M de parametros alcanza 10,5 % de WER en LibriSpeech test-clean, util para dictado de voz clara y experimentos academicos, no para reuniones o audio ruidoso.
- Sistemas embebidos con restricciones de licencia: la licencia Apache-2.0 permite uso comercial sin obligacion de compartir pesos derivados, lo que facilita su integracion en productos propietarios que requieran TTS ligero en ingles.
- Educacion e investigacion en sintesis de voz: el repositorio incluye recetas de entrenamiento y codigo, y el modelo sirve como caso de estudio de destilacion desde Kokoro con menos de 6 M de parametros.

## Benchmarks y rendimiento

Resultados publicados en el Open TTS Leaderboard (23 de diciembre de 2026, sin clonacion de voz) para modelos de menos de 10 M de parametros:

| Modelo | Tamano | WER (menor es mejor) | UTMOS (mayor es mejor) |
|---|---|---|---|
| tiny-voca-english | 4,5 M | 1,10 % | 4,55 |
| micro-voca-english | 2,3 M | 1,11 % | 4,53 |
| **BHOLE, heart** | **5,8 M** | **1,61 %** | **4,44** |
| Paradee-8M | 8 M | 1,93 % | 4,38 |
| phonon-6.8m | 9,5 M | 1,95 % | 4,46 |

Modelos mas grandes en el mismo leaderboard:

| Modelo | Tamano | WER | UTMOS |
|---|---|---|---|
| NeuTTS Mini 1 | 47 M | 1,07 % | 4,40 |
| Pokka | 421 M | 1,44 % | 4,35 |
| Kokoro-82M (profesor de BHOLE) | 82 M | 1,84 % | 4,51 |
| Qwen3-TTS 1.7B | 1,9 B | 2,87 % | 4,43 |
| Chatterbox | 800 M | 3,75 % | 4,41 |
| Voxtral-4B-TTS | 4,0 B | 3,96 % | 4,28 |

Notas: el WER de BHOLE se midio sobre 2.241 frases en ingles y corresponde solo a la voz `heart`; segun el autor, `fenrir` obtuvo UTMOS 4,21 en su propia ejecucion. El tamano de 5,8 M incluye la red de pronunciacion. El STT obtuvo 10,5 % de WER en LibriSpeech test-clean y 28,1 % de media en los 8 conjuntos en ingles del Open ASR Leaderboard.

## Requisitos de hardware

- VRAM para inferencia: 0 MB; el modelo no requiere GPU y corre en CPU.
- RAM para el modelo ONNX cargado: 114 MB sin contar Python; sube a ~134 MB para una frase de 3 s y ~266 MB para una de 11 s.
- GPU recomendadas: ninguna necesaria; puede ejecutarse en cualquier CPU x86-64 o ARM con ONNX Runtime.
- Cabe en cualquier consumer: si, en Raspberry Pi, portatiles de gama baja, moviles y mini-PC.
- Opciones de despliegue: ONNX Runtime (variante `tts_onnx/`), PyTorch (`tts.pt`), CLI `say.py` y modulo `python -m bhole.cli`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 49x tiempo real con PyTorch y 34x con ONNX en CPU de portatil con 4 hilos; mediana de 90 ms al primer sonido (PyTorch, 4 hilos).
- Latencia y throughput con otras configuraciones: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Open TTS Leaderboard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BHOLE | 5,8 M (TTS) | No aplica | 1,61 % (voz `heart`) | Apache-2.0 | Hugging Face y GitHub |
| tiny-voca-english | 4,5 M | No aplica | 1,10 % | No disponible | Hugging Face |
| micro-voca-english | 2,3 M | No aplica | 1,11 % | No disponible | Hugging Face |
| Kokoro-82M | 82 M | No aplica | 1,84 % | Apache-2.0 | Hugging Face |
| NeuTTS Mini 1 | 47 M | No aplica | 1,07 % | No disponible | Hugging Face |

BHOLE ocupa el tercer puesto entre los 16 modelos de menos de 10 M de parametros del leaderboard, por detras de tiny-voca-english y micro-voca-english en WER, pero con salida a 24 kHz y soporte ONNX nativo. Frente a Kokoro-82M, su modelo profesor, reduce el tamano en un factor de ~14 y mejora ligeramente el WER del leaderboard (1,61 % frente a 1,84 %), aunque con solo dos voces frente a la variedad de Kokoro.

## Limitaciones y advertencias

- Solo ingles; no admite otros idiomas.
- Dos voces fijas (`heart` y `fenrir`); no hay clonacion de voz ni control de estilo mas alla de `speed`.
- Numeros, fechas y acronimos son su punto mas debil: deben escribirse como palabras si se leen mal.
- Nombres raros pueden pronunciarse de forma incorrecta.
- El STT incluido tiene 28,1 % de WER medio en el Open ASR Leaderboard: no es adecuado para audio ruidoso, reuniones o transcripcion en produccion.
- Licencia Apache-2.0 permitida para uso comercial; revisar `NOTICE` por creditos a terceros (misaki, tiny-voca, Kokoro-82M, Qwen3-ASR-1.7B).
- No se documentan sesgos conocidos, pero al ser un modelo pequeno entrenado por destilacion de dos voces de Kokoro, la variedad y naturalidad pueden ser limitadas.
- Riesgo de alucinacion en el sentido de insercion, omision o mala pronunciacion de palabras en casos dificiles; el WER de 1,61 % indica una tasa baja pero no nula.
- No apto para tareas que exijan contexto largo, razonamiento ni tool calling; es un modelo puramente TTS/STT.
- La version planificada multilingue (ingles, hindi, gujarati y aleman, 8 voces) no esta entrenada aun y no debe considerarse disponible.

## Enlaces

- Hugging Face: https://huggingface.co/N0t-Harshil/BHOLE
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/N0t-Harshil/BHOLE
- Repositorio GitHub: https://github.com/N0t-Harshil/Bhole
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- Kokoro-82M (modelo profesor): https://huggingface.co/hexgrad/Kokoro-82M
- misaki (diccionario de pronunciacion): https://github.com/hexgrad/misaki
- tiny-voca (inspiracion de la cabeza de forma de onda): https://huggingface.co/n4ze3m/tiny-voca
- Qwen3-ASR-1.7B (re-transcripcion del STT): https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Video de lanzamiento: https://huggingface.co/N0t-Harshil/BHOLE/resolve/main/media/bhole_launch.mp4
