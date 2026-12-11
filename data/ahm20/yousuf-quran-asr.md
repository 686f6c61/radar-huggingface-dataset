# Ahm20/yousuf-quran-asr

## Resumen

Yousuf-quran-asr es una conversion al formato ggml del modelo `tarteel-ai/whisper-base-ar-quran`, un Whisper base ajustado para el reconocimiento de recitacion coranica en arabe. Lo publica el usuario Ahm20 en Hugging Face y su proposito es servir de motor de transcripcion en el dispositivo (on-device) para la aplicacion movil gratuita «يوسف» (Yousuf), que verifica la recitacion del Coran en modo de memorizacion (hifz) sin que el audio salga nunca del telefono.

El modelo no introduce ningun ajuste fino adicional: los pesos se convierten directamente desde el checkpoint PyTorch original a float16 en formato ggml y se ofrece ademas una cuantizacion q8_0 de 8 bits. Se apoya en la arquitectura encoder-decoder transformer de OpenAI Whisper en su variante base (unos 74 millones de parametros) y hereda las capacidades multilingues del original, aunque esta especializado en arabe coranico.

Su relevancia practica reside en el binario compacto (81 MB en q8_0) y en la latencia medida en un telefono de gama media: entre 0,9 y 1,3 segundos para clips de 6 a 7 segundos con 6 hilos, frente a 1,5-2,0 segundos del f16, con salida identica en los clips de prueba. La licencia Apache 2.0 permite uso comercial y distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | ~74 millones (variante base de Whisper; no confirmado explicitamente en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos (heredada de Whisper; no indicada en la model card) |
| Tipos de cuantizacion | f16 y q8_0 (8 bits) en formato ggml |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (`.bin`); el checkpoint original en PyTorch esta en Hugging Face |

## Arquitectura y entrenamiento

El modelo es una conversion de pesos, no un reentrenamiento. La arquitectura es la de Whisper base: un encoder que procesa espectrogramas mel de 80 canales y un decoder autorregresivo que genera tokens de texto, ambos con atencion multi-cabeza estandar. El checkpoint de origen, `tarteel-ai/whisper-base-ar-quran`, fue ajustado por Tarteel AI sobre Whisper base de OpenAI para recitacion coranica en arabe; los detalles del dataset y del procedimiento de ajuste no se recogen en la model card de esta conversion.

La unica transformacion aplicada es la conversion de PyTorch a ggml en float16, sin fine-tuning ni otras modificaciones, y la posterior cuantizacion q8_0 mediante la herramienta `quantize` de whisper.cpp. El autor reporta que la salida del modelo q8_0 es identica a la del f16 en los clips de prueba, lo que sugiere que la cuantizacion a 8 bits no degrada la transcripcion en este dominio concreto.

## Capacidades

- Reconocimiento automatico de voz (ASR) de recitacion coranica en arabe, orientado a la verificacion de memorizacion (hifz).
- Transcripcion de clips cortos de audio, con latencia inferior a 1,5 segundos en movil de gama media para clips de 6-7 segundos.
- Inferencia completamente local y offline mediante whisper.cpp, sin envio de audio a servidores externos.
- Ejecucion en CPU con hilos configurables (6 hilos en la prueba del autor).
- Soporte de decodificacion greedy (configuracion usada en la prueba de latencia).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Verificacion de memorizacion del Coran en aplicaciones moviles: el modelo transcribe la recitacion del usuario y la compara con el texto esperado, gracias a su tamano reducido (81 MB en q8_0) y a la inferencia offline, que preserva la privacidad del audio.
- Aplicaciones educativas de aprendizaje de tajwid y recitacion: permite dar retroalimentacion inmediata sobre la pronunciacion sin depender de conectividad.
- Herramientas de accesibilidad para personas con discapacidad visual que recitan el Coran y necesitan confirmacion automatica de su recitacion.
- Dispositivos embebidos y de bajo consumo: el binario q8_0 y el soporte de whisper.cpp en CPU lo hacen viable en telefonos de gama media y en hardware sin GPU.
- Transcripcion por lotes de grabaciones coranicas cortas en servidores sin GPU, usando whisper.cpp en modo CPU con multiples hilos.
- Prototipado rapido de pipelines de ASR en arabe coranico dentro de proyectos de investigacion, al partir de un checkpoint ya ajustado y con licencia permisiva.
- Distribucion en aplicaciones de escritorio o moviles de codigo abierto: la licencia Apache 2.0 permite integrar el modelo en productos comerciales y redistribuirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta mediciones de latencia en un Galaxy A17 con 6 hilos y decodificacion greedy:

| Configuracion | Tamano del archivo | Latencia (clips de 6-7 s) |
|---|---|---|
| q8_0 | 81.768.585 bytes | 0,9-1,3 s |
| f16 | 147.951.465 bytes | 1,5-2,0 s |

La salida fue identica entre ambas configuraciones en los clips de prueba.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo q8_0 ocupa unos 82 MB en disco y requiere un consumo de memoria similar en tiempo de ejecucion; el f16 ocupa unos 148 MB. Cabe holgadamente en cualquier telefono o equipo moderno.
- GPU recomendadas: no requiere GPU; esta pensado para CPU. En caso de usarse GPU, cualquier tarjeta con mas de 1 GB de memoria es suficiente, aunque no se documentan aceleraciones.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque el caso de uso principal es CPU.
- Opciones de despliegue: whisper.cpp (formato nativo ggml), con soporte de cuantizacion q8_0 y f16; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 0,9-1,3 s por clip de 6-7 s en Galaxy A17 con 6 hilos (q8_0); 1,5-2,0 s con f16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ahm20/yousuf-quran-asr | ~74 M (base) | 30 s (heredado de Whisper) | arabe | Apache 2.0 | ggml |
| tarteel-ai/whisper-base-ar-quran | ~74 M (base) | 30 s | arabe | Apache 2.0 | PyTorch |
| openai/whisper-base | ~74 M | 30 s | multilingue (99 idiomas) | MIT | PyTorch, ggml (via whisper.cpp) |

La diferencia principal frente al checkpoint original es el formato (ggml frente a PyTorch) y la cuantizacion q8_0, que reduce el tamano a la mitad con salida identica en las pruebas del autor. Frente a whisper-base original, este modelo esta especializado en arabe coranico, por lo que deberia rendir mejor en ese dominio concreto, aunque no se aportan metricas comparativas (WER) que lo confirmen.

## Limitaciones y advertencias

- Especializado exclusivamente en arabe coranico; su rendimiento en arabe coloquial, arabe moderno estandar u otros idiomas no esta documentado y probablemente sea deficiente.
- No se han publicado metricas de calidad (WER, CER) ni comparaciones con el checkpoint original, por lo que la mejora real en el dominio coranico no esta cuantificada.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o recitacion no coranica.
- La model card no documenta sesgos especificos, pero al derivar de Whisper base hereda los sesgos del modelo original y del ajuste de Tarteel AI.
- El modelo solo transcribe; la verificacion de la recitacion (comparacion con el texto esperado) la realiza la aplicacion que lo integra, no el modelo.
- La cuantizacion q8_0 se valido con clips de prueba limitados; no hay garantia de que la equivalencia con f16 se mantenga en todos los casos.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Tarteel AI y a OpenAI Whisper (MIT) segun indica el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahm20/yousuf-quran-asr
- Modelo base: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- OpenAI Whisper (modelo original): https://github.com/openai/whisper
