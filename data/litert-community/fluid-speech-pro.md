# litert-community/fluid-speech-pro

## Resumen

Fluid Speech Pro es un modelo de reconocimiento automático del habla (ASR) de 0,63 mil millones de parámetros desarrollado por FluidVoice-Labs, construido sobre NVIDIA parakeet-tdt-0.6b-v3 y Moondream parakeet-ultra. Transcribe audio con puntuación y mayúsculas en 25 idiomas europeos, e incorpora una arquitectura TDT (Token-and-Duration Transducer) propia de la familia Parakeet.

El repositorio que nos ocupa, litert-community/fluid-speech-pro, no contiene los pesos originales en formato Transformers, sino una conversión a formato LiteRT (`.tflite`) pensada para ejecutar el modelo en teléfonos Android sobre CPU, GPU y NPU Qualcomm. Incluye codificadores cuantizados a int8 para CPU y a float16 para GPU/NPU, además de frontales log-mel de varias longitudes de ventana (5, 7,5, 10, 15, 20, 25 y 30 segundos).

La relevancia de esta conversión es la eficiencia en dispositivo: según la model card, en un Snapdragon Galaxy S26 transcribe 117 veces más rápido que tiempo real en NPU, 74 veces en GPU y 40 veces en CPU, manteniendo una tasa de error de palabra (WER) de en torno al 1,47 % en las 655 locuciones de LibriSpeech test-clean, prácticamente idéntica a la del modelo original en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), derivada de parakeet-tdt-0.6b-v3 |
| Parametros totales | 0,63 mil millones (630 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 30 s (5, 7,5, 10, 15, 20, 25 y 30 s segun fichero) |
| Tipos de cuantizacion | int8 (dynamic_wi8_afp32) para CPU; float16 para GPU/NPU; float32 en tablas de posicion relativa |
| Idiomas soportados | 25: en, bg, hr, cs, da, nl, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT `.tflite` (codificadores, decoder y frontales mel) |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT (Token-and-Duration Transducer) de 0,63 mil millones de parámetros, la misma familia arquitectónica que NVIDIA parakeet-tdt-0.6b-v3, sobre el que FluidVoice-Labs construye su variante con soporte de puntuación y mayúsculas en 25 idiomas europeos. La model card indica que los ficheros LiteRT se generan a partir de los pesos en formato Transformers, que omiten un pequeño bloque extra del modelo y decodifican de forma greedy.

La conversión a LiteRT sigue el mismo procedimiento que litert-community/parakeet-ultra. El codificador int8 aplica cuantización dinámica por canal de salida en sus 242 capas lineales y 2 convoluciones `CONV_2D`, dejando en float32 las 27 convoluciones depthwise y las 24 tablas de posición relativa. El codificador float16 redondea a media precisión los pesos de las 242 capas lineales y 29 convoluciones, y escala las entradas de LayerNorm para evitar desbordamiento en float16. Además, se ofrece un codificador compilado por adelantado (AOT) para la NPU del Qualcomm SM8850, con siete firmas (de `enc5` a `enc30`) que comparten pesos en un único contexto QNN.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla con puntuación y mayúsculas en 25 idiomas europeos.
- Transcripción de audio de 16 kHz con ventanas de hasta 30 segundos.
- Ejecución en dispositivo en CPU, GPU y NPU Qualcomm de teléfonos Android.
- Frontales log-mel precompilados para longitudes de ventana de 5, 7,5, 10, 15, 20, 25 y 30 segundos.
- Decodificación greedy integrada en los ficheros LiteRT.
- No incluye el modo "clean" del editor original (texto sin palabras repetidas ni muletillas).
- No se documentan tool calling, capacidades de agente ni multimodalidad más allá del audio.

## Casos de uso

- Dictado y transcripción en tiempo real en aplicaciones Android: el modelo puede transcribir audio de micrófono con latencia muy baja gracias a sus velocidades de 117× en NPU y 40× en CPU sobre un Snapdragon Galaxy S26, sin enviar audio a la nube.
- Subtitulado automático de vídeo y pódcast: procesa ventanas de hasta 30 segundos con puntuación y mayúsculas, lo que permite generar subtítulos legibles en 25 idiomas europeos directamente en el dispositivo.
- Asistentes de voz offline: al ejecutarse íntegramente en el teléfono, es adecuado para aplicaciones de accesibilidad o asistentes personales que deben funcionar sin conectividad.
- Transcripción de reuniones y notas de voz: con ventanas de 20 o 30 segundos y un WER cercano al 1,5 % en inglés limpio, resulta viable para actas y resúmenes posteriores en el propio dispositivo.
- Análisis de llamadas y atención al cliente en local: permite transcribir conversaciones sin salir del terminal, reduciendo riesgos de privacidad y costes de infraestructura.
- Investigación en ASR multilingüe: la disponibilidad de codificadores en int8 y float16 con distintos tamaños de ventana facilita experimentos de precisión frente a latencia en hardware móvil.
- Integración en pipelines de CI para evaluación de ASR: el runner `ultra_asr_runner_p` permite automatizar pruebas de transcripción sobre corpus como LibriSpeech test-clean mediante `adb shell`.

## Benchmarks y rendimiento

Datos publicados en la model card (655 locuciones de LibriSpeech test-clean, 2026-11-30):

| Plataforma | Backend | Velocidad (× tiempo real) | WER |
|---|---|---|---|
| Snapdragon Galaxy S26 | NPU | 117× | 1,464–1,494 % |
| Snapdragon Galaxy S26 | GPU | 74× | 1,464–1,494 % |
| Snapdragon Galaxy S26 | CPU | 40× | 1,464–1,494 % |
| Pixel 11 Pro | GPU | 23× | no disponible |
| Pixel 11 Pro | CPU | 20× | no disponible |
| Pixel 8a | CPU | 12× | no disponible |
| Modelo original (float32) | — | — | 1,479 % |

Con el codificador AOT para la NPU del SM8850, las mismas 655 locuciones se ejecutaron a 179–180× tiempo real (2026-12-01). En todas las ejecuciones en teléfono el WER se mantuvo en 1,464–1,494 %, frente al 1,479 % del modelo del editor. En LibriSpeech test-clean completo y FLEURS alemán, francés y ruso sobre CPU de un Mac, ningún conjunto empeora más de 0,032 puntos respecto al modelo original.

## Requisitos de hardware

- VRAM/memoria estimada: el codificador int8 de 10 s ocupa 616 MB; el de 30 s, 665 MB. El codificador float16 de 10 s ocupa 1,19 GB y el de 30 s, 1,24 GB. El codificador AOT de siete ventanas ocupa 1,40 GB.
- Picos de memoria medidos: 4,8–6,0 GB durante la compilación inicial en NPU; 7,1–7,6 GB en ejecuciones GPU; 1,63 GB en las ejecuciones con el codificador AOT.
- Hardware objetivo: teléfonos Android con GPU y, para el fichero AOT, NPU Qualcomm SM8850 (Snapdragon Galaxy S26). El fichero AOT se compiló con las librerías QNN de QAIRT 2.50.0.260828.
- No se documenta despliegue en GPU de escritorio (A100, H100, RTX 4090) ni en vLLM, llama.cpp, Ollama o TGI; el formato `.tflite` está orientado a LiteRT en Android.
- Herramientas de ejecución: runner `ultra_asr_runner_p` (compilado con `build_android.sh`) y `fluid_asr_runner_p8` (compilado con `build_android_p8.sh` tras el anterior), desplegados mediante `adb shell`.
- Latencia: el codificador AOT se cargó en 0,84–1,00 s; la primera compilación en NPU de los codificadores f16 tarda 58–155 s por fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| fluid-speech-pro (LiteRT) | 630 M | hasta 30 s | 25 europeos | CC-BY-4.0 | `.tflite` |
| FluidVoice-Labs/fluid-speech-pro (original) | 630 M | no disponible | 25 europeos | CC-BY-4.0 | Transformers |
| nvidia/parakeet-tdt-0.6b-v3 | 600 M | no disponible | no disponible | no disponible | NeMo |
| litert-community/parakeet-ultra | no disponible | no disponible | no disponible | no disponible | `.tflite` |

El modelo original en float32 obtiene un WER de 1,479 % en las 655 locuciones de referencia, frente a 1,464–1,494 % de esta conversión LiteRT, por lo que la pérdida de precisión por cuantización es marginal.

## Limitaciones y advertencias

- El audio se corta en puntos fijos de 30 segundos, no en pausas naturales, lo que puede partir palabras en los bordes de ventana.
- No incluye el modo "clean" del editor original, que elimina palabras repetidas y muletillas.
- Los pesos LiteRT omiten un pequeño bloque extra del modelo Transformers y decodifican de forma greedy, por lo que no reproducen exactamente el checkpoint NeMo.
- El codificador AOT solo se ha probado en un Snapdragon Galaxy S26 con NPU SM8850 y las librerías QNN de QAIRT 2.50.0.260828; en otro hardware no está validado.
- La primera ejecución en NPU requiere compilación en el dispositivo (58–155 s por codificador) salvo con el fichero AOT.
- No se documentan sesgos lingüísticos ni de acento; la cobertura se limita a 25 idiomas europeos.
- Riesgo de alucinación en audio ruidoso o con solapamiento de hablantes no cuantificado en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los modelos base (NVIDIA parakeet-tdt-0.6b-v3 y Moondream parakeet-ultra).
- El repositorio no incluye pipeline de despliegue en servidor; está orientado exclusivamente a LiteRT en Android.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/fluid-speech-pro
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Moondream parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- litert-community/parakeet-ultra: https://huggingface.co/litert-community/parakeet-ultra
