# anhnq1130/voice-gender-ecapa-int8-onnx

## Resumen

`voice-gender-ecapa-int8-onnx` es una exportación a ONNX con cuantización int8 del clasificador de género por voz `JaesungHuh/voice-gender-classifier`, un modelo ECAPA-TDNN con embedding de 1024 dimensiones afinado sobre VoxCeleb2. Lo publica el usuario anhnq1130 para su extensión de navegador ReadSpeech, que dobla vídeos con voces masculina y femenina y necesita identificar quién habla en cada fragmento.

El modelo resuelve una tarea binaria de clasificación de audio (hombre/mujer) a partir de un espectrograma log-mel de 80 bandas, y su interés práctico está en el tamaño: la cuantización int8 reduce los pesos de 62 MB a 15,8 MB, lo que permite ejecutarlo en `onnxruntime-web` dentro del navegador sin depender de servidores. La arquitectura subyacente es ECAPA-TDNN, una red convolucional con atención de canales y pooling estadístico, no un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (C = 1024), red convolucional con atención de canales y pooling estadístico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de audio; entrada `[1, 80, T]` con T variable) |
| Tipos de cuantizacion | int8 simétrico por canal de salida en Conv y Linear; sesgos y BatchNorm en float32 |
| Idiomas soportados | no disponible (clasificación de género, independiente del idioma; se menciona una muestra real de vietnamita) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), fichero `gender_ecapa_int8.onnx` de 15.798.486 bytes |

## Arquitectura y entrenamiento

El modelo base es `JaesungHuh/voice-gender-classifier`, un ECAPA-TDNN con dimensión de embedding C = 1024 afinado sobre VoxCeleb2. Según el autor original, alcanza un 98,7 % en el split de test de VoxCeleb1. La exportación a ONNX no incluye el extractor de características: la entrada es directamente el espectrograma log-mel (`fbank`, float32 `[1, 80, T]`), calculado con audio mono a 16 kHz, pre-énfasis de 0,97, `n_fft` 512, ventana de 400 muestras (Hamming periódica centrada), hop de 160, 80 bandas mel HTK entre 20 y 7600 Hz, `log(x + 1e-6)` y sustracción de la media temporal por banda.

La cuantización convierte a int8 todos los pesos de convolución y capas lineales, con una escala simétrica por canal de salida restaurada mediante `DequantizeLinear` en el grafo; sesgos y BatchNorm permanecen en float32. La salida es un vector `logits` float32 `[1, 2]`, donde el índice 0 corresponde a hombre y el 1 a mujer. El autor documenta únicamente comprobaciones pequeñas frente a un port en NumPy del `model.py` original: con `onnxruntime-web` y dos clips, los logits quedan a menos de 0,1 de la referencia; simulando el redondeo int8 en NumPy sobre 17 clips de 2 segundos (en su mayoría voces sintéticas, algunas con música o tono elevado, más una voz real vietnamita), ninguna respuesta cambió. Una versión de 4 bits sí cambiaba alguna respuesta y fue descartada.

## Capacidades

- Clasificación binaria de género de la voz (hombre/mujer) a partir de audio a 16 kHz.
- Entrada de longitud variable: acepta clips de distinta duración mediante el eje temporal T del espectrograma.
- Inferencia en navegador mediante `onnxruntime-web` gracias al formato ONNX y al tamaño reducido (15,8 MB).
- No incluye extracción de características: el consumidor debe calcular el espectrograma log-mel con los parámetros exactos documentados.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni visión.
- No hay soporte multilingüe declarado; la tarea es acústica y no depende del idioma, pero no se documenta evaluación por idiomas.

## Casos de uso

- Doblaje automático en navegador: la extensión ReadSpeech usa el modelo para decidir si cada fragmento se dobla con voz masculina o femenina; los 15,8 MB y ONNX permiten ejecutarlo en cliente sin subir audio a un servidor.
- Segmentación de hablantes en grabaciones de reuniones: aplicar el clasificador por turnos de palabra para etiquetar cada intervención como hombre o mujer antes de un sistema de diarización completo.
- Enrutado de llamadas en atención al cliente: clasificar el género del interlocutor al inicio de una llamada para seleccionar la voz del agente virtual o aplicar políticas de atención.
- Moderación y analítica de contenido en audio: etiquetar automáticamente grandes volúmenes de clips para estudios de representación por género en medios.
- Preprocesado para transcripción con voces diferenciadas: asignar voces distintas en la salida TTS de un sistema de subtitulado o resumen de vídeo según el género detectado en cada segmento.
- Filtrado en pipelines de datos de entrenamiento: anotar corpus de audio con el género estimado para equilibrar datasets de habla antes de entrenar modelos ASR o TTS.
- Aplicaciones de accesibilidad en el navegador: interfaces que adaptan el tono o la voz de lectura según quién habla en un vídeo, sin coste de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es el 98,7 % en el split de test de VoxCeleb1 atribuido al modelo base float32 por su autor, no medido sobre esta exportación int8. Las comprobaciones de la versión cuantizada son cualitativas: logits a menos de 0,1 de la referencia en dos clips con `onnxruntime-web` y ninguna respuesta alterada en 17 clips de 2 segundos simulando el redondeo int8 en NumPy.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para el fichero ONNX (15,8 MB) más las activaciones; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU y en el navegador con `onnxruntime-web` (WebAssembly o WebGPU).
- Cabe en cualquier GPU consumer, incluida una RTX 4090, y en equipos sin GPU dedicada.
- Opciones de despliegue: `onnxruntime` (Python, C++, C#), `onnxruntime-web` (navegador), `onnxruntime-node`; también puede convertirse a otros formatos si se necesita.
- Latencia y throughput: no disponibles. El autor solo indica que se ejecuta en `onnxruntime-web` y que el tamaño se reduce a la cuarta parte (15,8 MB frente a 62 MB).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anhnq1130/voice-gender-ecapa-int8-onnx` | ECAPA-TDNN int8, ONNX | no disponible (15,8 MB en int8) | Espectrograma log-mel `[1, 80, T]` | 98,7 % en VoxCeleb1 test (modelo base, según su autor); sin benchmark propio | MIT | Hugging Face, ONNX |
| `JaesungHuh/voice-gender-classifier` | ECAPA-TDNN float32 | no disponible (62 MB) | Espectrograma log-mel | 98,7 % en VoxCeleb1 test (según su autor) | MIT | Hugging Face, PyTorch |
| Clasificadores de género basados en Wav2Vec2 o HuBERT | Transformer de audio | cientos de millones | Audio crudo a 16 kHz | no disponible | variable | Hugging Face |

La ventaja de esta exportación frente al modelo base es el tamaño (cuatro veces menor) y la ejecución en navegador; frente a clasificadores basados en transformers de audio, es mucho más ligera pero con menor capacidad de generalización potencial y sin evaluación publicada fuera de VoxCeleb.

## Limitaciones y advertencias

- Sesgo de dominio: el autor original advierte de que VoxCeleb puede no representar a la población humana global; el modelo puede degradarse en acentos, edades y condiciones de grabación poco representados.
- Error conocido: una voz femenina bajada 5 semitonos se clasifica como masculina, incluso en la referencia float32.
- Clasificación binaria: solo devuelve hombre o mujer; no contempla otras identidades de género ni voces ambiguas, y puede producir errores en esos casos.
- Riesgo de alucinación no aplica (no es generativo), pero sí de falsos positivos y negativos en audio con música, ruido o solapamiento de voces.
- La cuantización int8 se validó con muy pocas muestras (2 clips en `onnxruntime-web`, 17 en simulación NumPy), en su mayoría voces sintéticas; no hay benchmark exhaustivo de la pérdida de precisión.
- El consumidor debe replicar exactamente el pipeline de características (16 kHz, 80 bandas mel HTK de 20 a 7600 Hz, pre-énfasis 0,97, hop 160, etc.); cualquier desviación altera la salida.
- Licencia MIT: permite uso comercial sin restricciones, manteniendo el aviso de copyright; el aviso de sesgo de VoxCeleb se hereda del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anhnq1130/voice-gender-ecapa-int8-onnx
- Modelo base: https://huggingface.co/JaesungHuh/voice-gender-classifier
- Extensión ReadSpeech: https://readspeech.quocanh.site
