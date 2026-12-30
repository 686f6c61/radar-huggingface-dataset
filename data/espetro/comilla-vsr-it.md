# espetro/comilla-vsr-it

## Resumen

Comilla VSR Italian reference checkpoint es un modelo de reconocimiento visual del habla (lip-reading) entrenado para leer italiano a partir de vídeo de la boca, sin audio. Lo publica el usuario espetro en Hugging Face como checkpoint de referencia y registro del estado del italiano en esta tarea con solo 119 minutos de vídeo de entrenamiento. El repositorio ocupa 1,4 GB e incluye pesos PyTorch, exportaciones ONNX en int8 y el vocabulario.

El modelo sigue la arquitectura de auto_avsr: front-end de convolución 3D, ResNet-18, encoder Conformer y decoder Transformer con CTC. Se entrenó con 574 clips (118,9 minutos) de 31 hablantes y se evaluó en un único hablante no visto con 37 clips (7,5 minutos). El resultado es un WER del 99,6 %: de 919 palabras de referencia, 882 no aparecen en la salida. El autor lo declara explícitamente inutilizable para dictado o transcripción.

Su relevancia es metodológica y de referencia: documenta el rendimiento alcanzable con un presupuesto de datos muy reducido y publica la cadena completa (datos, atribución, pesos y decoder) para reproducir o comparar experimentos de VSR en italiano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Front-end de convolución 3D + ResNet-18 + encoder Conformer + decoder Transformer con CTC (esquema auto_avsr) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 16 segundos de vídeo de entrada (25 fps, recorte de boca de 88x88 en escala de grises) |
| Tipos de cuantización | int8 (exportación ONNX del encoder y cabeza CTC); pesos PyTorch en precisión original no especificada |
| Idiomas soportados | italiano (it) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model.pth`) y ONNX (`encoder_ctc.int8.onnx`, `decoder_step.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es la de auto_avsr: un front-end de convolución 3D procesa el vídeo de la boca, seguido de una ResNet-18, un encoder Conformer y un decoder Transformer entrenado con CTC. Los pesos no provienen de auto_avsr: el encoder se preentrenó con 10,9 horas de vídeo sin etiquetar con licencia Creative Commons y después se ajustó con los clips italianos. No se empleó ningún checkpoint ni profesor de uso exclusivamente investigador.

Los datos de entrenamiento son 574 clips (118,9 minutos) de 31 hablantes, obtenidos a través de YouTube-Commons y marcados como Creative Commons Attribution por sus subidores. Las transcripciones de referencia son subtítulos de YouTube que coincidían con la salida de NVIDIA Parakeet TDT 0.6b v3, por lo que no están revisadas manualmente. La entrada es un recorte de boca en escala de grises de 88x88 a 25 fps de hasta 16 segundos; los tokens usan un vocabulario SentencePiece unigram en italiano.

## Capacidades

- Reconocimiento visual del habla (lip-reading) en italiano a partir de vídeo de la boca, sin audio.
- Entrada de vídeo de boca en escala de grises, 88x88, 25 fps, hasta 16 segundos por clip.
- Decodificación CTC con vocabulario SentencePiece unigram italiano.
- Exportación ONNX en int8 para el encoder y cabeza CTC, y decoder de un paso en ONNX, pensados para el decoder de ComillaVSR.
- No soporta tool calling, agentes, visión general, audio ni modo de razonamiento: la model card solo describe la tarea de VSR.
- Rendimiento efectivo muy limitado: WER del 99,6 % en el único hablante de test, con 882 de 919 palabras de referencia ausentes en la salida.

## Casos de uso

- Registro de referencia para investigación en VSR en italiano: sirve como línea base publicada con datos, atribución y pesos para comparar futuros entrenamientos con más horas de vídeo.
- Reproducción de experimentos: la cadena completa (vídeos de YouTube-Commons, `ATTRIBUTION.csv`, pesos y decoder ComillaVSR) permite replicar el entrenamiento y verificar el WER del 99,6 %.
- Evaluación de arquitecturas auto_avsr en un idioma de recursos limitados: útil para medir cuánto rinde el esquema con 118,9 minutos de entrenamiento frente a otros presupuestos de datos.
- Pruebas de integración de pipelines ONNX int8: los ficheros `encoder_ctc.int8.onnx` y `decoder_step.onnx` permiten validar despliegues de inferencia ONNX y medir latencia sin depender de PyTorch.
- Estudio de preentrenamiento no supervisado: el encoder preentrenado con 10,9 horas de vídeo sin etiquetar puede reutilizarse como inicialización en nuevos experimentos italianos.
- Docencia y demostraciones sobre límites del lip-reading: el propio autor lo publica como evidencia de que no debe usarse para dictado ni transcripción, lo que lo hace útil como caso de estudio de fallos.
- No es adecuado para atención al cliente, accesibilidad, subtitulado ni ninguna aplicación en producción que requiera texto fiable.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Word error rate (WER) | 99,6 % |
| Clips de test | 37 (7,5 minutos) |
| Hablantes de test | 1 |
| Clips de entrenamiento | 574 (118,9 minutos) |
| Hablantes de entrenamiento | 31 |
| Palabras de referencia ausentes en la salida | 882 de 919 |

El hablante de test no aparece en los clips italianos de entrenamiento y todos los clips de test provienen de esa única persona, por lo que la cifra dice poco sobre otros hablantes. Las transcripciones de referencia son subtítulos de YouTube contrastados con Parakeet TDT 0.6b v3, sin revisión manual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 1,4 GB, pero no se detalla el desglose por fichero ni el número de parámetros.
- GPU recomendadas: no disponible. Las exportaciones ONNX int8 permiten ejecución en CPU o GPU sin requisitos publicados.
- Cabe en GPU de consumo: no disponible; al no publicarse el tamaño en parámetros ni la VRAM necesaria, no puede confirmarse.
- Opciones de despliegue: PyTorch (`model.pth`), runtime ONNX (`encoder_ctc.int8.onnx`, `decoder_step.onnx`) y el decoder de ComillaVSR. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura de VSR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Comilla VSR Italian reference checkpoint | VSR en italiano | no disponible | hasta 16 s de vídeo 88x88 a 25 fps | WER 99,6 % (1 hablante) | Apache-2.0 | Hugging Face y ONNX |
| NVIDIA Parakeet TDT 0.6b v3 | ASR con audio (usado aquí para validar transcripciones) | 0,6 B (según el nombre del checkpoint) | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| auto_avsr | VSR (referencia de arquitectura y código) | no disponible | vídeo de boca | no disponible en la información proporcionada | Apache-2.0 | GitHub |

No se dispone de otros checkpoints de VSR en italiano con los que comparar en la información proporcionada.

## Limitaciones y advertencias

- WER del 99,6 % y 882 de 919 palabras de referencia ausentes: la model card indica que no puede usarse para dictado ni transcripción.
- Evaluación con un único hablante de test no visto en entrenamiento; la métrica no es generalizable a otras personas.
- Solo 118,9 minutos de vídeo de entrenamiento de 31 hablantes: presupuesto de datos muy reducido.
- Transcripciones de referencia generadas con subtítulos de YouTube contrastados con Parakeet TDT 0.6b v3, sin verificación manual.
- Sesgos no documentados: los datos provienen de vídeos de YouTube-Commons marcados como Creative Commons Attribution, sin análisis de sesgo publicado.
- Riesgo de alucinación no evaluado; con la salida prácticamente vacía, el modo de fallo observado es la omisión de texto más que la invención.
- Restricción de uso: el autor pide explícitamente no usar el modelo para leer los labios de personas que no hayan dado su consentimiento.
- Licencias: los pesos son Apache-2.0, pero los vídeos originales conservan su propia licencia Creative Commons Attribution; `ATTRIBUTION.csv` lista cada vídeo y su canal.
- No apto para producción: cualquier aplicación de accesibilidad, subtitulado o atención al cliente quedaría inservible con este nivel de error.

## Enlaces

- Hugging Face: https://huggingface.co/espetro/comilla-vsr-it
- Decoder ComillaVSR: https://github.com/espetro/comilla-vsr
- Repositorio auto_avsr: https://github.com/mpc001/auto_avsr
- Dataset YouTube-Commons: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- NVIDIA Parakeet TDT 0.6b v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
