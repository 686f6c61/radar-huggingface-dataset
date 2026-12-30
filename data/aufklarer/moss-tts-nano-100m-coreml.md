# aufklarer/MOSS-TTS-Nano-100M-CoreML

## Resumen

MOSS-TTS-Nano-100M-CoreML es una exportación a Core ML de un modelo text-to-speech de 100 millones de parámetros (117.311.232 parámetros en el modelo de voz y 21.042.560 en el codec) desarrollado a partir de MOSS-TTS-Nano-100M y MOSS-Audio-Tokenizer-Nano, ambos del OpenMOSS Team. El autor de la conversión es el usuario aufklarer, que publica el paquete en Hugging Face bajo licencia Apache 2.0.

El modelo resuelve la síntesis de voz local en dispositivos Apple Silicon (macOS 15+ e iOS 18+) mediante grafos Core ML compilados en formato `.mlmodelc`, sin necesidad de PyTorch en tiempo de ejecución. Genera audio estéreo a 48 kHz con capacidad de clonación de voz mediante audio de referencia opcional y modo streaming, con 1024 tokens de contexto (prompt más filas generadas) y prefill de hasta 256 filas por llamada.

Su relevancia radica en que permite TTS de alta fidelidad y clonación de voz completamente offline en móvil y portátil con hardware Apple, con latencias inferiores a 100 ms hasta el primer token de audio en CPU y un consumo de memoria pico de unos 658 MiB de RSS en un proceso Python, lo que lo hace viable para aplicaciones de producción en dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo TTS con decodificadores global/local y codec neuronal; grafos Core ML compilados (ML Programs) |
| Parámetros totales | 117.311.232 (modelo de voz) + 21.042.560 (codec, con weight normalization plegada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 filas de prompt + generadas; prefill de hasta 256 filas por llamada |
| Tipos de cuantización | No disponible (precisión mixta: FP16 en pesos/matmul del decodificador global y codec, FP32 en normalización, fases rotatorias y residuales, y FP32 completo en decodificador y codificador local) |
| Idiomas soportados | zh, en, de, es, fr, ja, it, hu, ko, ru, fa, ar, pl, pt, cs, da, sv, el, tr (20 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program compilado (`.mlmodelc`); también `tokenizer.model` (SentencePiece BPE) y `tokenizer_swift.json` |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro grafos Core ML: `GlobalDecoder` (220,8 MB), `LocalDecoder` (78,7 MB), `CodecDecoder` (22,5 MB) y `CodecEncoder` (45,4 MB), con un tamaño total de grafo de 367,5 MB. El codec emplea 16 codebooks con 1.024 entradas cada uno y produce frames de 3.840 muestras por canal (80 ms) a 48 kHz estéreo, a 12,5 frames por segundo. Cada componente utiliza un único buffer de estado, lo que permite la carga en CPU en macOS 27.2.

La precisión es mixta y deliberada: el decodificador global y el codec mantienen normalización, fases rotatorias y residuales en FP32 para preservar la precisión posicional rotatoria en audio largo; el decodificador local trabaja todo en FP32 para evitar deriva entre pasos; el codificador también en FP32 para proteger la selección de códigos residuales. La tokenización SentencePiece y el muestreo residen en el host. La model card no detalla datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO): esa información no está disponible en la documentación proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) con salida de audio estéreo a 48 kHz.
- Clonación de voz mediante audio de referencia opcional (reference audio conditioning).
- Modo streaming con generación frame a frame y latencia de primer token de audio.
- Soporte de 20 idiomas: chino, inglés, alemán, español, francés, japonés, italiano, húngaro, coreano, ruso, persa, árabe, polaco, portugués, checo, danés, sueco, griego, turco y finlandés.
- Ejecución en dispositivo (on-device) en Apple Silicon, con CPU o GPU mediante `CPU_ONLY` y `CPU_AND_GPU`.
- Vocabulario SentencePiece BPE con mapa de normalización compilado para Swift nativo (`tokenizer_swift.json`).
- No es un modelo de chat ni de razonamiento: no incluye tool calling, agentes ni capacidades de visión o audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Asistentes de voz offline en apps iOS: el modelo genera audio de 80 ms por frame a 48 kHz conlatencia de 21-47 ms hasta el primer token de audio (caliente), lo que permite interfaces conversacionales sin conexión con privacidad total al no enviar datos a la nube.
- Lectura de notificaciones y contenido en español y otros 19 idiomas en dispositivos Apple: la salida estéreo a 48 kHz y la ventana de 1024 filas permiten leer párrafos largos con prefill de 256 filas por llamada.
- Audiolibros y acceso de lectura para personas con discapacidad visual: la clonación de voz con audio de referencia permite mantener la voz de un locutor concreto en la app mediante `CodecEncoder` y el acondicionamiento del decodificador global.
- Doblaje y localización de vídeo: soporte multilingüe (20 idiomas) y streaming permiten sincronizar segmentos de 80 ms con pistas de vídeo en un pipeline local en macOS.
- Atención al cliente en kioscos y terminales Apple: ejecución en CPU con 658 MiB de RSS pico y 0,98 s de carga del modelo hacen viable desplegarlo en hardware con recursos acotados sin GPU dedicada.
- Prototipado de voz en investigación: los scripts `run_coreml.py` y `benchmark_coreml.py` permiten medir paridad frente a PyTorch (coseno mínimo de 0,9997798 en `GlobalDecoder` en CPU) y latencias por grafo para validar cambios en el pipeline de TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para un modelo TTS. La model card sí incluye comprobaciones de paridad frente a PyTorch sin modificar y mediciones en Apple M5 Pro con macOS 27.2.1:

| Grafo | Unidades de cómputo | Paridad (mayor es mejor) | Mediana de predicción |
|---|---|---:|---:|
| GlobalDecoder | CPU_ONLY | 0,9997798 coseno mínimo | 35,91 ms |
| GlobalDecoder | CPU_AND_GPU | 0,9999997 coseno mínimo | 171,60 ms |
| LocalDecoder | CPU_ONLY | 0,9999838 coseno mínimo | 1,14 ms |
| LocalDecoder | CPU_AND_GPU | 0,9999840 coseno mínimo | 2,67 ms |
| CodecDecoder | CPU_ONLY | 0,9999244 coseno mínimo | 29,98 ms |
| CodecDecoder | CPU_AND_GPU | 0,9999946 coseno mínimo | 56,73 ms |
| CodecEncoder | CPU_ONLY | 100,0 % de acuerdo de tokens | 43,23 ms |
| CodecEncoder | CPU_AND_GPU | 100,0 % de acuerdo de tokens | 65,72 ms |

Mediciones de memoria y latencia (Apple M5 Pro, proceso Python limpio por backend):

| Backend | RSS pico (MiB) | Primer token de audio, primero / caliente (ms) | Primer audio, primero / caliente (ms) | Tiempo/duración en caliente | Carga del modelo (s) |
|---|---:|---:|---:|---:|---:|
| CPU_ONLY | 658,0 | 62 / 44 | 82 / 57 | 0,289 | 0,98 |
| CPU_AND_GPU | 635,5 | 87 / 21 | 178 / 47 | 0,422 | 1,18 |

Pruebas de humo de síntesis (exportación anterior, macOS 26.6.2, con Whisper tiny.en para transcribir): `hello.wav` en CPU_ONLY dura 1,76 s con tiempo/duración de 0,294 y primer audio a 79 ms; `voice-clone.wav` en CPU_AND_GPU dura 3,12 s con tiempo/duración de 0,413. Se superaron 38 tests, incluyendo clonación de voz por referencia, prompts largos, posiciones rotatorias hasta 16.000 y una comparación de codec de 10,4 s más allá de todas las ventanas de atención.

## Requisitos de hardware

- Tamaño total de grafo de 367,5 MB; RSS pico medido de 658,0 MiB (CPU_ONLY) y 635,5 MiB (CPU_AND_GPU) en un proceso Python con Core ML, sin PyTorch ni ASR cargados.
- Verificado en Apple M5 Pro con macOS 27.2.1 y en iPhone 16 Pro con iOS 27.2.1.
- Requisito de sistema: macOS 15+ / iOS 18+ según la tabla de la model card; las mediciones locales se hicieron solo en macOS.
- No requiere GPU dedicada: la ruta CPU_ONLY es más rápida en la frase corta medida (0,289 frente a 0,422 de tiempo/duración) y el ejemplo usa CPU por defecto.
- Opciones de despliegue: Core ML en apps nativas Swift o vía Python con `coremltools` y `run_coreml.py`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: primer token de audio de 44 ms (caliente, CPU_ONLY) y 21 ms (caliente, CPU_AND_GPU); primer audio decodificado de 57 ms y 47 ms respectivamente; carga del modelo de 0,98 s y 1,18 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-TTS-Nano-100M-CoreML | 117,3 M (voz) + 21,0 M (codec) | 1024 filas | Core ML `.mlmodelc` (Apple Silicon) | Apache 2.0 | Hugging Face, 409 descargas |
| Allinsama/OpenMOSS-Team__MOSS-TTS-Nano-100M | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos base para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo está restringido a entornos Apple: macOS 15+ / iOS 18+, y las mediciones locales solo se han hecho en macOS; no hay verificación documentada en otras plataformas.
- El contexto de 1024 filas (prompt + generado) limita la longitud de texto por llamada; los prompts largos requieren prefill por llamadas consecutivas de 256 filas.
- Los benchmarks de memoria y latencia corresponden a un proceso Python limpio en Apple M5 Pro y no a una carga de producción; el propio autor advierte que las comprobaciones de paridad no son un benchmark de throughput de locución.
- La prueba de humo en GPU transcribió el acrónimo de la frase de saludo de forma distinta ("Hello from Koi Mill." frente al texto esperado), lo que indica que la evaluación automática con Whisper tiny.en no es fiable para siglas.
- Riesgo de alucinación en la transcripción automática de validación, no en la síntesis; la paridad con PyTorch se midió como coseno mínimo de 0,9997798, no como igualdad exacta.
- No se han publicado datos de entrenamiento, sesgos conocidos ni evaluaciones de calidad de voz (MOS) en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni condiciones de atribución más allá de la propia licencia.
- Si se dispone de una copia antigua, es necesario descargar las cuatro carpetas de modelo y `config.json` conjuntamente para mantener la compatibilidad del buffer de estado único.

## Enlaces

- Hugging Face: https://huggingface.co/aufklarer/MOSS-TTS-Nano-100M-CoreML
- Modelo base (voz): https://huggingface.co/Allinsama/OpenMOSS-Team__MOSS-TTS-Nano-100M
- Modelo base (codec): https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- Repositorio, paper, demo o blog adicionales: no disponibles en la información proporcionada.
