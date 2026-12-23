# mrjoker17/LeanTTS

## Resumen

LeanTTS es un modelo compacto de síntesis de voz (text-to-speech) con capacidad de clonación de voz, desarrollado por el usuario mrjoker17 y publicado bajo licencia Apache 2.0. Está diseñado para generar audio en streaming a partir de una grabación de referencia corta y su transcripción, reproduciendo una voz similar a la del hablante de referencia. Soporta inglés y mandarín.

El modelo se distribuye como paquetes ONNX para inferencia con ONNX Runtime, lo que permite ejecución en CPU con latencias bajas. Su núcleo es un generador de flow-matching de 58 millones de parámetros que produce latentes acústicos por bloques, junto con el códec RedAE que decodifica cada bloque en audio mono a 24 kHz. Se ofrecen dos variantes: una de 8 pasos orientada a calidad y otra de 4 pasos destilada con DMD orientada a rendimiento en CPU.

Su relevancia radica en combinar clonación de voz, streaming y ejecución en CPU con un tamaño reducido (repositorio de 3,5 GB con ambos paquetes), lo que facilita su despliegue en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador flow-matching (58M parametros) + codec RedAE (encoder/decoder ONNX) + encoder de texto |
| Parametros totales | 58M en el generador flow-matching; total del bundle no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | Ingles (en) y mandarin (zh) |
| Licencia | Apache 2.0 (pesos propios y exports ONNX de text encoder y generator); grafos RedAE con pesos upstream sin modificar sujetos a sus avisos de terceros |
| Formato de pesos | ONNX (paquetes con text encoder, generator y grafos de cache, RedAE encoder/decoder, vocabulario y manifest.json) |

## Arquitectura y entrenamiento

LeanTTS emplea un generador de flow-matching de 58M de parámetros que produce latentes acústicos en bloques (hasta 8 frames latentes, 320 ms de habla, en el primer bloque, y hasta 32 frames por bloque posterior). Un codec RedAE decodifica cada bloque nuevo en audio mono de 24 kHz. El paquete ONNX incluye el encoder de texto, el generador con sus grafos de caché, el encoder y decoder RedAE, el vocabulario y un manifiesto con el campo `preset`.

El modelo base se entrenó con las porciones de inglés y mandarín del dataset Emilia usando un encoder RedAE congelado. La variante de 4 pasos (DMD) se inicializó sobre trayectorias del profesor guiado y se refinó con destilación por emparejamiento de distribuciones (DMD), usando una predicción condicionada por paso de muestreo. La variante de 8 pasos (`base8`) prioriza precisión de transcripción y similitud de hablante; la de 4 pasos (`dmd4`) prioriza throughput en CPU y menor tiempo hasta el primer bloque de audio.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés y mandarín.
- Clonación de voz a partir de una grabación de referencia corta y su transcripción exacta.
- Generación en streaming por bloques, con reproducción progresiva del audio.
- Ejecución en CPU mediante ONNX Runtime (mediciones con cuatro hilos).
- Dos presets de calidad/velocidad: 8 pasos (`base8`) y 4 pasos con DMD (`dmd4`).
- Demo local en navegador con reproducción en streaming (`app.py`).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sintetizar respuestas de voz en tiempo real con una voz de referencia corporativa, aprovechando el streaming por bloques para empezar a reproducir audio antes de completar la frase.
- Lectura de contenidos en aplicaciones móviles o web: integración vía ONNX Runtime en el servidor o en cliente para convertir texto en audio en inglés o mandarín con latencias de primer bloque de 178,9 ms (preset 4 pasos, referencia ya registrada).
- Audiolibros y narración personalizada: clonación de la voz de un narrador autorizado a partir de una grabación corta y su transcripción para generar capítulos completos.
- Accesibilidad: generación de voz para usuarios con discapacidad del habla mediante clonación de su propia voz con permiso explícito.
- Prototipado de asistentes de voz en CPU: despliegue en servidores sin GPU usando el preset `dmd4`, con RTF de 0,1995 cuando la referencia ya está registrada.
- Doblaje y localización de contenido breve: síntesis en inglés y mandarín con una voz de referencia concreta para vídeos, anuncios o tutoriales.
- Sistemas de respuesta de voz interactiva (IVR): integración en pipelines de telefonía donde la baja latencia hasta el primer bloque (532,7 ms incluyendo registro de referencia) reduce el tiempo de espera percibido.

## Benchmarks y rendimiento

Rendimiento en CPU con ONNX Runtime (109 peticiones, cuatro hilos, cinco peticiones de calentamiento):

| Bundle ONNX | Registro de referencia | RTF ↓ | TTFA P50 ↓ | TTFA P95 ↓ |
|---|---:|---:|---:|---:|
| 8-Step | Excluido | 0,5878 | 441,7 ms | 520,1 ms |
| 8-Step | Incluido | 0,6573 | 787,0 ms | 1.032,6 ms |
| 4-Step (DMD) | Excluido | 0,1995 | 178,9 ms | 217,9 ms |
| 4-Step (DMD) | Incluido | 0,2687 | 532,7 ms | 726,7 ms |

Calidad de habla en los subconjuntos completos de Seed-TTS Eval (1.088 prompts en inglés y 2.020 en mandarín; WER en inglés con Whisper large-v3, CER en mandarín con Paraformer-zh, SIM con WavLM-Large con cabeza ECAPA-TDNN):

| Bundle ONNX | Seed-EN WER ↓ | Seed-EN SIM ↑ | Seed-ZH CER ↓ | Seed-ZH SIM ↑ |
|---|---:|---:|---:|---:|
| 8-Step | 2,485% | 0,6081 | 2,748% | 0,7019 |
| 4-Step (DMD) | 3,467% | 0,5875 | 3,557% | 0,6899 |

El repositorio de código reporta por separado los resultados en PyTorch del artículo. No se han publicado en la información disponible resultados comparativos con otros modelos TTS.

## Requisitos de hardware

- Inferencia en CPU: los benchmarks oficiales se midieron con ONNX Runtime y cuatro hilos de CPU, sin GPU.
- VRAM estimada: no disponible; el modelo está pensado para ejecución en CPU.
- GPU recomendadas: no disponible; no se documentan requisitos de GPU.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: ONNX Runtime (runtime `lean-tts`), demo local en navegador con `app.py`, y descarga de paquetes con la CLI de Hugging Face (`hf download mrjoker17/LeanTTS`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,1995 y TTFA P50 de 178,9 ms con el preset 4 pasos y referencia ya registrada; RTF de 0,5878 y TTFA P50 de 441,7 ms con el preset 8 pasos en las mismas condiciones. El tamaño del repositorio es de 3,5 GB e incluye ambos paquetes.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos TTS. Los únicos datos de referencia son los benchmarks internos de Seed-TTS Eval mostrados en la sección anterior.

## Limitaciones y advertencias

- Solo soporta inglés y mandarín; no se documentan otros idiomas.
- Requiere una transcripción exacta de la grabación de referencia; transcripciones erróneas degradan el resultado.
- Los resultados varían según la calidad de la referencia, la pronunciación y el texto de entrada.
- Riesgo de uso indebido para suplantación de voz: el autor recomienda usar grabaciones con permiso y declarar el audio sintético cuando pueda confundirse con una grabación auténtica.
- Los grafos RedAE incluidos usan pesos upstream sin modificar y están sujetos a avisos y licencias de terceros que deben conservarse; la licencia Apache 2.0 cubre los pesos propios de LeanTTS y los exports ONNX del text encoder y el generador.
- No se documentan sesgos específicos del modelo ni tasas de alucinación.
- Las mediciones de latencia excluyen la reproducción en navegador y el tiempo de red.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/mrjoker17/LeanTTS
- Archivos ONNX: https://huggingface.co/mrjoker17/LeanTTS/tree/main
- Demo de audio: https://11jo17e.github.io/LeanTTS-demo-page/
- Código fuente en GitHub: https://github.com/11Jo17e/LeanTTS
- Licencia de pesos: https://github.com/11Jo17e/LeanTTS/blob/main/MODEL_LICENSE.md
- Avisos de terceros: https://github.com/11Jo17e/LeanTTS/blob/main/THIRD_PARTY_NOTICES.md
- Model card upstream de RedAE: https://huggingface.co/FireRedTeam/FireRedAudio
