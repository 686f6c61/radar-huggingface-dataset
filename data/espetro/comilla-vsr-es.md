# espetro/comilla-vsr-es

## Resumen

Comilla VSR, Spanish reference checkpoint es un modelo de reconocimiento visual del habla (VSR, *visual speech recognition*) o lectura de labios en castellano, publicado por el usuario espetro en Hugging Face. El modelo toma exclusivamente vídeo de la zona de la boca (sin audio) y produce texto, con el objetivo de documentar el estado del arte en castellano con un presupuesto mínimo de datos. El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache-2.0.

El modelo se presenta explícitamente como un *checkpoint de referencia* y no como una herramienta utilizable: sobre hablantes no vistos alcanza un WER del 99,9 %, con 1921 de las 1927 palabras de referencia ausentes en la salida. El autor lo publica como registro del rendimiento obtenido en castellano con solo 71 minutos de vídeo de entrenamiento, por lo que no sirve para dictado ni para transcripción.

Arquitectónicamente sigue el esquema de auto_avsr: frontend de convolución 3D, ResNet-18, encoder Conformer y decoder Transformer con CTC. Los pesos se entrenaron desde cero sobre 10,9 horas de vídeo sin etiquetar (pretraining del encoder) y 70,7 minutos de vídeo etiquetado en castellano, sin usar checkpoints ni profesores restringidos a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend de convolucion 3D + ResNet-18 + encoder Conformer + decoder Transformer con CTC (esquema auto_avsr) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada de hasta 16 segundos de video |
| Tipos de cuantizacion | ONNX int8 (encoder + cabeza CTC); pesos PyTorch en punto flotante |
| Idiomas soportados | castellano (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (model.pth) y ONNX (encoder_ctc.int8.onnx, decoder_step.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de auto_avsr: un frontend de convolución 3D procesa recortes de boca en escala de grises de 88x88 píxeles a 25 fps durante un máximo de 16 segundos; a continuación, una ResNet-18 extrae características, un encoder Conformer modela la secuencia temporal y un decoder Transformer con CTC genera los tokens de una vocabulario SentencePiece unigram de castellano. Los pesos no provienen de auto_avsr: el encoder se preentrenó sobre 10,9 horas de vídeo sin etiquetar con licencia Creative Commons y después se ajustó con los clips etiquetados.

El conjunto de entrenamiento consta de 346 clips (70,7 minutos) procedentes de 66 hablantes. El conjunto de test tiene 56 clips (11,7 minutos) de 7 hablantes ausentes del entrenamiento, el mayor con 30 clips. Las transcripciones de referencia son subtítulos de YouTube validados contra NVIDIA Parakeet TDT 0.6b v3, no revisados manualmente. No se empleó ningún checkpoint ni profesor restringido a investigación. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Generación de texto a partir de vídeo de la boca (lectura de labios) sin audio.
- Reconocimiento visual del habla en castellano con vocabulario SentencePiece unigram.
- Procesamiento de clips de hasta 16 segundos a 25 fps sobre recortes de 88x88 en escala de grises.
- Inferencia mediante archivos ONNX int8 con el decoder ComillaVSR.
- No dispone de detección de voz, traducción, tool calling, razonamiento multietapa ni capacidades de agente.
- No se documentan capacidades multimodales adicionales (audio, visión generalista, matemáticas o código).

## Casos de uso

- Registro del estado del arte en VSR en castellano: sirve como línea base publicada para comparar futuros modelos con el mismo presupuesto de datos (70,7 minutos) y evaluar la brecha respecto a modelos con más recursos.
- Reproducción de experimentos de investigación: el repositorio incluye pesos PyTorch y ONNX, vocabulario y ATTRIBUTION.csv, lo que permite reproducir el pipeline de evaluación sobre los 56 clips de test.
- Desarrollo y depuración de decodificadores VSR: el decoder ComillaVSR puede probarse contra un modelo deliberadamente débil para validar el funcionamiento del pipeline de decodificación antes de usar checkpoints productivos.
- Conjunto de referencia para calibración de métricas: los subtítulos validados con Parakeet TDT 0.6b v3 permiten estudiar el sesgo de evaluar VSR contra transcripciones automáticas frente a transcripciones manuales.
- Enseñanza y demostración de limitaciones del aprendizaje con datos escasos: ejemplifica cuantitativamente qué ocurre con 70,7 minutos de vídeo (WER del 99,9 %) frente a corpus de miles de horas.
- No es adecuado para dictado, transcripción, accesibilidad ni atención al cliente automatizada, ya que el modelo apenas produce texto sobre hablantes no vistos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Word error rate (test) | 99,9 % |
| Clips de test | 56 (11,7 min) |
| Hablantes de test | 7 (el mayor con 30 clips) |
| Clips de entrenamiento | 346 (70,7 min) |
| Hablantes de entrenamiento | 66 |
| Palabras de referencia ausentes en salida | 1921 de 1927 |

Los hablantes de test no aparecen en los clips de entrenamiento. El autor advierte de que, con tan pocos hablantes de test, el número debe tomarse como una indicación aproximada. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto: el modelo no es de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con carácter oficial; el repositorio pesa 1,4 GB y los archivos ONNX int8 del encoder son considerablemente menores que los pesos PyTorch, por lo que cabe previsiblemente en GPU de consumo, aunque el tamaño exacto de cada archivo no figura en la información disponible.
- GPU recomendadas: no disponibles en la documentación.
- Cabe en GPU de consumo: previsiblemente sí, al menos en cuanto a memoria, por el reducido tamaño del repo; no está confirmado por el autor.
- Opciones de despliegue: inferencia ONNX con el decoder ComillaVSR; los archivos PyTorch permiten cargar el modelo en un entorno Python con PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Comilla VSR, Spanish reference (espetro) | VSR castellano | no disponible | hasta 16 s de video | WER 99,9 % | Apache-2.0 | Hugging Face |
| auto_avsr (mpc001) | VSR en ingles (arquitectura de referencia) | no disponible | no disponible | no disponible | Apache-2.0 (codigo) | GitHub |
| NVIDIA Parakeet TDT 0.6b v3 | ASR con audio (validacion de transcripciones) | 0,6 B | no disponible | no disponible | CC BY 4.0 | Hugging Face |

La comparativa es limitada: el modelo es un checkpoint de investigación en castellano y no hay en la información disponible otros modelos VSR en castellano con los que contrastarlo de forma directa.

## Limitaciones y advertencias

- Rendimiento inservible para uso práctico: WER del 99,9 % y ausencia de 1921 de 1927 palabras de referencia sobre hablantes no vistos. No debe usarse para dictado ni transcripción.
- Evaluación con solo 7 hablantes de test y 56 clips; el autor la califica de indicación aproximada.
- Las transcripciones de referencia son subtítulos de YouTube validados automáticamente con Parakeet TDT 0.6b v3, no verificados manualmente, por lo que pueden contener errores.
- Sesgos no analizados: el corpus procede de 66 hablantes de YouTube-Commons y no se documenta su diversidad demográfica, acento o calidad audiovisual.
- Solo castellano; no hay soporte de otros idiomas.
- Entrada restringida a recortes de boca de 88x88 en grises a 25 fps y clips de hasta 16 segundos; el rendimiento fuera de esas condiciones no está documentado.
- Licencia Apache-2.0 para los pesos, pero los vídeos de origen mantienen su licencia Creative Commons Attribution: el uso derivado debe respetar la atribución (ATTRIBUTION.csv).
- El autor advierte explícitamente de no usar el modelo para leer los labios de personas que no hayan dado su consentimiento.
- El pipeline declarado en Hugging Face es `automatic-speech-recognition`, aunque la entrada es vídeo sin audio: las herramientas estándar de ese pipeline no lo ejecutan directamente.
- Riesgo de alucinación bajo: con este rendimiento el modelo casi no produce texto, pero cualquier salida no puede tratarse como transcripción fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espetro/comilla-vsr-es
- Decoder ComillaVSR (GitHub): https://github.com/espetro/comilla-vsr
- Arquitectura de referencia auto_avsr (GitHub): https://github.com/mpc001/auto_avsr
- Dataset YouTube-Commons: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- NVIDIA Parakeet TDT 0.6b v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
