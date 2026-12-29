# azemel/whisper-small-ORT-4bit

## Resumen

azemel/whisper-small-ORT-4bit es una cuantizacion en 4 y 8 bits del modelo Whisper small de OpenAI, exportada y optimizada para ONNX Runtime (formato ORT) con el objetivo de ejecutarse en dispositivos Android y en entornos on-device. El autor, azemel, parte del export float32 publicado en sherpa-onnx-whisper-small y reduce el peso del modelo de 969 MB en float32 a aproximadamente 173 MB, manteniendolo listo para ejecucion en ONNX Runtime.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper small y resuelve el problema de desplegar reconocimiento automatico del habla (ASR) en dispositivos con recursos limitados, sin apenas perdida de calidad segun la evaluacion reducida del autor. Es relevante ahora porque el formato ORT con cuantizacion uint4 en bloques de 64 permite inferencia local en Android con una huella de memoria muy baja.

La cuantizacion afecta solo a los pesos internos: las capas centrales usan uint4 en bloques de 64 con escala y punto cero propios (operacion MatMulNBits con acumulacion en int8) y los bordes (tabla de tokens, tablas de posiciones, convoluciones y las 24 proyecciones del encoder que generan claves y valores para el decoder) se mantienen en uint8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | no disponible (base: Whisper small, ~244M en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | 4 bits (uint4 en bloques de 64, MatMulNBits) y 8 bits (uint8 en tablas, convoluciones y proyecciones) |
| Idiomas soportados | en, pl, ru |
| Licencia | MIT |
| Formato de pesos | ORT (ONNX Runtime), encoder y decoder separados |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Whisper small de OpenAI, no un entrenamiento nuevo. La arquitectura subyacente es un transformer encoder-decoder disenado para ASR: el encoder recibe un espectrograma mel de entrada de forma (1, 80, frames) y el decoder genera tokens de transcripcion de forma autorregresiva, tomando un token por llamada despues de la primera invocacion y usando caches internas.

La innovacion tecnica de esta version es el esquema de cuantizacion: los pesos centrales se almacenan como uint4 en bloques de 64 con escala y punto cero independientes, con acumulacion en int8 (MatMulNBits), mientras que los elementos mas sensibles se mantienen en uint8. Ademas, la tabla de entrada lee sus filas de la tabla empaquetada de salida, de modo que dicha tabla se almacena una sola vez. No se ha publicado informacion sobre datos de entrenamiento, RLHF o DPO especificos de esta cuantizacion.

## Capacidades

- Transcripcion automatica del habla (ASR) en ingles, polaco y ruso, incluido ingles leido con acento ruso o polaco.
- Inferencia on-device en Android mediante ONNX Runtime 1.32 o superior (paquete completo, no la version reducida para movil).
- Ejecucion con encoder y decoder separados en formato ORT, con caches de decoder reutilizables en decodificacion autorregresiva.
- Modelo pequeno (173 MB frente a 969 MB en float32) apto para entornos con memoria muy limitada.
- No se describe soporte de tool calling, agentes, vision ni audio adicional en la informacion disponible.

## Casos de uso

- Transcripcion offline en Android: el modelo se integra en una aplicacion movil con ONNX Runtime 1.32 para transcribir audio sin conexion, gracias a su tamano de 173 MB y al formato ORT optimizado.
- Subtitulado local de audio en ingles, polaco o ruso: la separacion encoder/decoder permite alimentar el encoder con el mel de cada segmento y decodificar tokens incrementales con caches.
- Asistentes de voz embebidos en dispositivos con poca memoria: la cuantizacion uint4 reduce la huella de pesos y hace viable la inferencia en hardware de gama media.
- Evaluacion de ASR en entornos de investigacion con recursos limitados: permite reproducir comparativas entre float32, int8 ONNX y esta version uint4 con un coste de almacenamiento minimo.
- Aplicaciones de privacidad: la transcripcion ocurre integramente en el dispositivo, sin enviar audio a servicios externos.
- Validacion rapida de audio en ingles con acentos (ruso o polaco): el informe del autor muestra un rendimiento comparable al float32 en esta prueba sintetica.

## Benchmarks y rendimiento

Evaluacion del autor: 100 grabaciones sinteticas de frases cortas (20 por categoria), texto comparado sin puntuacion; se cuenta el numero de transcripciones completamente correctas.

| Categoria | float32 | int8 ONNX (375 MB) | este modelo (173 MB) |
|---|---:|---:|---:|
| Ruso | 15 | 15 | 16 |
| Polaco | 16 | 17 | 18 |
| Ingles | 18 | 18 | 18 |
| Ingles leido por voz rusa | 14 | 13 | 14 |
| Ingles leido por voz polaca | 5 | 3 | 5 |

El autor indica que no se observa perdida en esta prueba reducida, sin afirmar que supere al original. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos de los ficheros: encoder 68 MB, decoder 106 MB y vocabulario de tokens 1 MB (repo de 0.2 GB en total).
- VRAM estimada: no disponible de forma explicita; el peso de 173 MB mas activaciones permite inferencia en dispositivos moviles con poca RAM.
- GPU recomendadas: no disponible; el uso principal es on-device en Android con CPU/NNAPI via ONNX Runtime.
- Cabe en GPU de consumo: teoricamente si, al ser una cuantizacion de 4/8 bits de un modelo de ~244M parametros, aunque no hay datos publicados al respecto.
- Opciones de despliegue: ONNX Runtime 1.32 o superior (paquete completo), formato ORT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| azemel/whisper-small-ORT-4bit | no disponible (base ~244M) | no disponible | MIT | Hugging Face, 173 MB |
| openai/whisper-small (float32) | ~244M | 30 s de audio | MIT | Hugging Face, ~969 MB |
| sherpa-onnx-whisper-small (float32 ONNX) | ~244M | 30 s de audio | MIT | Hugging Face |
| int8 ONNX de referencia del autor | no disponible | no disponible | no disponible | 375 MB segun la model card |

La ventaja de esta version es el tamano reducido (173 MB frente a 375 MB en int8 y 969 MB en float32) con una calidad comparable en la prueba sintetica del autor. No se dispone de comparativas frente a Whisper medium o large.

## Limitaciones y advertencias

- La evaluacion de calidad es muy limitada: 100 grabaciones sinteticas, sin puntuacion y solo en tres idiomas; no se han verificado voces reales ni otros idiomas.
- Riesgo de alucinacion propio de los modelos Whisper, no cuantificado en esta ficha.
- Solo soporta en, pl y ru segun la model card; otros idiomas no estan validados.
- Requiere ONNX Runtime 1.32 o superior en paquete completo, no la version reducida para movil.
- No esta afiliado ni respaldado por OpenAI; el autor solo hereda la licencia MIT de Whisper.
- El repo tiene 0 descargas y 0 likes, y se creo el 2026-12-29, por lo que la validacion de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azemel/whisper-small-ORT-4bit
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- Export float32 de referencia: https://huggingface.co/csukuangfj/sherpa-onnx-whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
