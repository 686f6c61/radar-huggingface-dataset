# fbrombeer/parakeet-ultra-LiteRT-NPU

## Resumen

`fbrombeer/parakeet-ultra-LiteRT-NPU` es una redistribución precompilada del modelo de reconocimiento automático del habla (ASR) `litert-community/parakeet-ultra`, empaquetado en formato LiteRT/TFLite para ejecutarse sobre la NPU Hexagon de dos chips Snapdragon concretos: SM8750 (Snapdragon 8 Elite, Hexagon v79) y SM8850 (Snapdragon 8 Elite Gen 5, Hexagon v81). El autor, `fbrombeer`, no entrena un modelo nuevo: toma los encoders en `f16` del repositorio base y los compila ahead-of-time (AOT) con LiteRT 2.3.0 y Qualcomm AI Runtime (QAIRT) 2.50.0.260828, de modo que el programa NPU ya viaja dentro del `.tflite` y no hace falta compilar en el dispositivo en el primer arranque.

El modelo subyacente es un sistema ASR Parakeet con decodificador TDT (Token-and-Duration Transducer) que cubre 25 idiomas europeos, entre ellos español, inglés, alemán, francés, italiano, portugués, ruso, ucraniano y la práctica totalidad de las lenguas oficiales de la UE. La relevancia de esta ficha es de despliegue: demuestra que un encoder ASR de aproximadamente 1,2 GB por ventana puede ejecutarse íntegramente en la NPU de un móvil Android con un factor de tiempo real cercano a 0,0078 (unas 128 veces más rápido que tiempo real) y una tasa de error de palabras (WER) de 1,559 % en LibriSpeech test-clean, prácticamente idéntica al 1,540 % obtenido por los encoders `f16` originales en CPU de escritorio.

El repositorio ocupa 7,4 GB e incluye tres variantes de encoder (ventanas de 10, 20 y 30 segundos), el front-end log-mel, el decodificador TDT cuantizado a `i8`, el tokenizador, un runner de línea de comandos para Android y los scripts de compilación. La licencia es CC-BY-4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (Parakeet) + decodificador TDT (Token-and-Duration Transducer); front-end log-mel |
| Parametros totales | no disponible (el repositorio ocupa 7,4 GB; cada encoder compilado pesa aproximadamente 1,2 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventanas de audio de 10, 20 o 30 segundos (tres encoders independientes) |
| Tipos de cuantizacion | Encoder en `f16`; decodificador TDT en `i8`; front-end mel sin cuantizar |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT/TFLite (`.tflite`), con programa NPU Hexagon precompilado; tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El sistema sigue el esquema Parakeet con decodificador TDT: un encoder Transformer procesa la representación log-mel del audio y un decodificador TDT predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y alinear de forma implícita la salida con el audio sin necesidad de un modelo de lenguaje externo. En esta redistribución, el encoder se compila para la NPU Hexagon y el decodificador y el front-end mel permanecen en CPU, sin cambios respecto al repositorio de origen.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base `litert-community/parakeet-ultra` y no se reproducen en esta ficha. La innovación técnica destacable de esta variante es la compilación ahead-of-time: el compilador de LiteRT colocó las 3.782 operaciones del encoder en una única partición sobre la NPU, conservando nombres de firma, formas y tipos del fichero original. El programa NPU compilado queda ligado a la versión exacta de QAIRT (2.50.0.260828) y al chip objetivo, por lo que un fichero solo se ejecuta en el SoC para el que fue compilado.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 25 idiomas europeos, con detección de idioma implícita en el modelo base.
- Procesamiento de audio en ventanas de hasta 10, 20 o 30 segundos mediante tres encoders seleccionables.
- Decodificación TDT con emisión de tokens y duraciones, sin modelo de lenguaje externo.
- Ejecución íntegra del encoder en NPU Hexagon (Qualcomm) con el decodificador y el front-end mel en CPU.
- Modo pipeline (`--pipeline 1`) en el runner de Android para solapar carga de audio y decodificación.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido; es un modelo exclusivamente ASR.
- No es un modelo de chat ni genera texto libre: su salida es la transcripción del audio de entrada.

## Casos de uso

- Transcripción en tiempo real en Android: el runner `ultra_asr_runner_p` con `--accel npu+cpu` procesa ventanas de 10 segundos en 37,9 ms (mediana de 20 llamadas) y de 30 segundos en 161,6 ms, lo que permite subtitulado o dictado en directo con un factor de tiempo real de 0,0078.
- Dictado por voz offline en aplicaciones móviles: al ejecutarse en la NPU del propio dispositivo, no requiere conexión ni envío de audio a la nube, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Subtitulado de reuniones y notas de voz: con ventanas de 30 segundos y 128 veces más rápido que tiempo real, un audio de una hora se transcribe en menos de 30 segundos de cómputo, siempre que se trocee en ventanas.
- Transcripción multilingüe en la UE: el soporte de 25 idiomas (incluidos español, francés, alemán, italiano, portugués, polaco, neerlandés, sueco, checo, rumano, griego, húngaro, búlgaro, croata, esloveno, letón, lituano, estonio, finés, danés, eslovaco y maltés) cubre la mayoría de los casos de atención ciudadana y documentación europea.
- Integración en pipelines de accesibilidad: transcripción de audio para personas con discapacidad auditiva en dispositivos de gama alta con Snapdragon 8 Elite o 8 Elite Gen 5.
- Evaluación y prototipado de ASR en dispositivo: los scripts de compilación (`scripts/compile_aot.py`) y el runner permiten reproducir el flujo completo y comparar el rendimiento de la NPU frente a CPU de escritorio con el mismo conjunto de audio.
- Procesado por lotes en el propio teléfono: el runner acepta un directorio `audio/` con `index.tsv` y un número de rondas (`--rounds`), lo que sirve para transcribir colecciones de ficheros WAV de 16 kHz mono sin intervención manual.

## Benchmarks y rendimiento

Resultados publicados por el autor en SM8850 (Xiaomi 17, 12 GB, Android 17, 2026-12-23), sobre 200 utterances de LibriSpeech test-clean (1.933,8 s; 120 en ventana de 10 s, 60 en 20 s y 20 en 30 s), dos ejecuciones:

| Metrica | Valor |
|---|---|
| WER en NPU del telefono | 1,559 % |
| WER de los encoders `f16` originales en CPU de escritorio, mismas utterances | 1,540 % |
| Utterances con tokens identicos a la ejecucion en escritorio | 183 de 200 |
| Factor de tiempo real (reloj de pared, sin carga) | 0,00782 y 0,00784 (128x mas rapido que tiempo real) |
| Memoria pico del runner (VmHWM, muestreada cada segundo) | 2,00 y 2,49 GB (1.948.512 y 2.434.720 kB) |

Primera ejecución, cada encoder cargado por separado:

| Encoder | Tiempo por ventana, mediana de 20 llamadas (ms) | Tiempo de carga (s) |
|---|---|---|
| 10 s | 37,9 | 1,2 |
| 20 s | 75,8 | 1,2 |
| 30 s | 161,6 | 1,2 |

El WER se calcula con el normalizador inglés de Whisper y la librería `jiwer`. El autor advierte que el conjunto es pequeño y que los resultados demuestran que los ficheros compilados funcionan, no una tasa de error precisa. No hay resultados publicados para SM8750.

## Requisitos de hardware

- NPU: Qualcomm Hexagon v79 (Snapdragon 8 Elite, SM8750) o Hexagon v81 (Snapdragon 8 Elite Gen 5, SM8850). El fichero compilado solo funciona en el chip para el que se compiló; el SoC se comprueba con `adb shell getprop ro.soc.model`.
- Memoria: el runner alcanzó un pico de 2,00 a 2,49 GB (VmHWM) con los tres encoders cargados y `--pipeline 1`; el dispositivo de prueba tenía 12 GB de RAM.
- Almacenamiento: cada encoder compilado ocupa aproximadamente 1,2 GB; el repositorio completo, 7,4 GB.
- Librerías en el dispositivo: `libLiteRt.so`, `libLiteRtDispatch_Qualcomm.so` y las librerías QNN de QAIRT 2.50.0.260828 (`libQnnHtp.so`, `libQnnSystem.so`, `libQnnHtpV79/V81Stub.so` y `libQnnHtpV79/V81Skel.so`), que no se redistribuyen en el repositorio y deben descargarse de Qualcomm.
- Compilación del runner: Android NDK r29 (`build_android.sh`).
- Recompilación de los encoders: Docker sobre Linux x86_64 (o emulado), unos 8 GB de memoria libre por encoder y QAIRT 2.50.0.260828 desempaquetado.
- No cabe en GPU de consumo ni en CPU de escritorio como destino de despliegue: el formato LiteRT con programa NPU Hexagon está orientado exclusivamente a Android con SoC Qualcomm. La ejecución en CPU de escritorio solo se menciona como referencia comparativa con los encoders `f16` originales.
- Opciones de despliegue: runner de línea de comandos `ultra_asr_runner_p` vía `adb`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,9 ms por ventana de 10 s, 75,8 ms por ventana de 20 s y 161,6 ms por ventana de 30 s (medianas de 20 llamadas); factor de tiempo real de 0,00782-0,00784 con los tres encoders y pipeline activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fbrombeer/parakeet-ultra-LiteRT-NPU` | no disponible (encoder ~1,2 GB en `f16`) | 10, 20 o 30 s de audio | WER 1,559 % en LibriSpeech test-clean (NPU, SM8850) | CC-BY-4.0 | LiteRT/TFLite para NPU Hexagon v79 y v81 |
| `litert-community/parakeet-ultra` (modelo base) | no disponible | 10, 20 o 30 s de audio | WER 1,540 % en LibriSpeech test-clean (CPU de escritorio, encoders `f16`) | CC-BY-4.0 | LiteRT; compila en el dispositivo en el primer arranque |
| `moondream/parakeet-ultra` (origen citado) | no disponible | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| NVIDIA `parakeet-tdt-0.6b-v3` (origen citado) | 0,6 B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks de `moondream/parakeet-ultra` ni de `parakeet-tdt-0.6b-v3` en la información proporcionada.

## Limitaciones y advertencias

- El encoder SM8750 no se ha probado en ningún dispositivo: el autor indica explícitamente que se compiló y verificó solo en el host. Solo SM8850 tiene resultados en teléfono real.
- Un fichero `.tflite` compilado solo se ejecuta en el chip para el que se compiló; mezclar carpetas o usar un SoC distinto provoca fallo de carga.
- El programa NPU está ligado a QAIRT 2.50.0.260828: deben usarse las librerías QNN de esa misma versión en el teléfono.
- Las librerías QNN de Qualcomm no se redistribuyen en el repositorio y requieren descarga desde el centro de software de Qualcomm.
- El WER de 1,559 % se midió sobre 200 utterances de LibriSpeech test-clean, un conjunto pequeño y solo en inglés; no es una estimación precisa del error en otros idiomas ni en audio real con ruido.
- No hay resultados publicados para SM8750 ni para idiomas distintos del inglés.
- El repositorio no documenta sesgos del modelo base; al ser un ASR multilingüe hereda los sesgos y las tasas de error desiguales del modelo `litert-community/parakeet-ultra` según idioma y acento, datos no disponibles en esta ficha.
- Riesgo de alucinación en transcripciones: como todo modelo ASR sin modelo de lenguaje externo, puede emitir texto incorrecto en segmentos de silencio o ruido; no se aportan métricas de este comportamiento.
- `tdt_text.py` requiere `tokenizers` en versión inferior a 1.0, porque la versión 1.0.0 no incluye `Tokenizer.decode`.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es obligatorio acreditar al autor y al modelo base.
- El pico de memoria del runner (hasta 2,49 GB) puede ser problemático en dispositivos con poca RAM o con otras aplicaciones en primer plano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fbrombeer/parakeet-ultra-LiteRT-NPU
- Modelo base: https://huggingface.co/litert-community/parakeet-ultra
- Modelo de origen citado: https://huggingface.co/moondream/parakeet-ultra
- Modelo de NVIDIA citado: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Descarga de QAIRT 2.50.0.260828: https://softwarecenter.qualcomm.com/api/download/software/sdks/Qualcomm_AI_Runtime_Community/All/2.50.0.260828/v2.50.0.260828.zip
