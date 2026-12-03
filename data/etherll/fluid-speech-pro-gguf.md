# Etherll/Fluid-Speech-Pro-GGUF

## Resumen

Fluid Speech Pro GGUF es la conversión al formato GGUF del modelo de reconocimiento automático del habla FluidVoice-Labs/fluid-speech-pro, publicada por el usuario Etherll para su uso con la librería audio.cpp. Se trata de un fine-tune de Parakeet-TDT 0.6B v3 (NVIDIA) al que se le ha añadido un bloque FrameCleaner adicional, orientado a la transcripción de audio en 25 lenguas europeas con detección automática de idioma, puntuación y capitalización.

El modelo resuelve el problema de la transcripción multilingüe en producción dentro del ecosistema europeo: cubre desde búlgaro hasta ucraniano pasando por español, alemán, francés o polaco, sin necesidad de indicar el idioma de antemano. Su tamaño compacto (0,6B de parámetros) y su empaquetado en GGUF lo hacen desplegable en hardware modesto, incluyendo GPU de consumo, algo relevante para pipelines de subtitulado, actas de reuniones o atención al cliente por voz.

La relevancia actual del artefacto es doble: por un lado, democratiza el acceso a un ASR europeo de calidad mediante cuantización Q8_0 y F16; por otro, valida el formato GGUF como vehículo para modelos de audio, no solo de texto, a través de la familia `fluid_speech` de audio.cpp. El repositorio ocupa 3,1 GB e incluye tres variantes de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (Token-and-Duration Transducer) con bloque FrameCleaner adicional |
| Parametros totales | 0,6B (aproximado, indicado en la model card como "0.6B") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | Q8_0 y F16 (tres ficheros: q8_0, f16, clean-q8_0) |
| Idiomas soportados | 25 lenguas europeas: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (convertido desde el checkpoint original `.nemo`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Parakeet-TDT, una arquitectura transducer que predice conjuntamente tokens y duraciones (token-and-duration), lo que permite decodificación no autorregresiva eficiente y alineamiento temporal implícito. Sobre esa base, FluidVoice Labs añade un bloque FrameCleaner que actúa como post-procesador para eliminar repeticiones y muletillas cuando se usa la variante "clean". El checkpoint original es un fine-tune de NVIDIA Parakeet TDT 0.6B v3 y, según la model card, incorpora componentes de Moondream Parakeet Ultra.

La conversión a GGUF se realizó con `tools/gguf/fluid_speech_convert.py` de audio.cpp a partir del fichero `fluid-speech-pro.nemo` (SHA-256 `f3e377b792ae5a52a3c071adb7eba5504306f2f4bdcf933ae9da2cbcab6f0449`). El conversor remapea nombres al layout de Parakeet y divide la proyección de subsampling por 32 para cancelar el plegado de escala de entrada del loader, dado que el checkpoint usa `xscaling: false`. Según el autor, las transcripciones con decodificación greedy son byte-idénticas a la referencia NeMo en los clips de LibriSpeech y FLEURS probados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 lenguas europeas.
- Detección automática de idioma sin necesidad de especificarlo en la entrada.
- Puntuación y capitalización automáticas en la transcripción.
- Modo "clean" que elimina repeticiones y palabras de relleno (variante `clean-q8_0`).
- Transcripción literal (verbatim) en las variantes `q8_0` y `f16`.
- Procesamiento de audio largo mediante chunking con VAD.
- Streaming con búfer, según la documentación de audio.cpp.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Subtitulado automático de vídeo multilingüe: el modelo transcribe directamente audio en cualquiera de las 25 lenguas europeas y añade puntuación, lo que reduce el post-procesado necesario para generar subtítulos SRT.
- Actas de reuniones y transcripción de llamadas: con chunking por VAD y soporte de audio largo en audio.cpp, permite procesar reuniones de una hora o más sin intervención manual.
- Atención al cliente por voz: integrado en un pipeline de telefonía, transcribe la llamada en tiempo real (streaming con búfer) y alimenta un sistema posterior de análisis o resumen.
- Generación de corpus para investigación lingüística: la licencia CC BY 4.0 permite usar las transcripciones en estudios académicos y publicaciones con atribución.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en entornos corporativos o educativos, con despliegue local en GPU de consumo.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un archivo de podcasts o grabaciones para habilitar búsqueda por texto completo, aprovechando la cuantización Q8_0 para abaratar el coste por hora de audio.
- Localización de contenidos: transcripción en la lengua original y traducción posterior en pipelines de subtitulado para distribución paneuropea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las transcripciones en los clips de LibriSpeech y FLEURS probados son byte-idénticas a la referencia NeMo con decodificación greedy, sin aportar cifras de WER.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 3,1 GB; cada variante Q8_0 ronda 0,6-0,7 GB y la F16 alrededor de 1,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (el CLI usa `--backend cuda`); también es viable en CPU.
- Cabe en GPU de consumo: sí, en tarjetas tan modestas como una GTX 1650 o una RTX 3050; también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: audio.cpp mediante `audiocpp_cli` con `--task asr --family fluid_speech`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que estos no soportan modelos de audio de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Fluid Speech Pro GGUF | 0,6B | 25 europeas | no disponible | CC BY 4.0 | GGUF |
| Whisper large-v3 | 1,55B | ~99 | 30 s por ventana | MIT | safetensors, GGUF, etc. |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6B | inglés (principalmente) | no disponible | CC BY 4.0 | NeMo |
| Moondream Parakeet Ultra | no disponible | no disponible | no disponible | no disponible | no disponible |

Fluid Speech Pro se diferencia de Whisper large-v3 en tamaño (0,6B frente a 1,55B) y en cobertura lingüística (25 lenguas europeas frente a ~99), pero no se dispone de datos de WER para comparar calidad. Frente a Parakeet TDT 0.6B v3, añade cobertura multilingüe europea y el bloque FrameCleaner. Moondream Parakeet Ultra aparece citado como base en la model card, pero sin especificaciones públicas en la información disponible.

## Limitaciones y advertencias

- Solo cubre 25 lenguas europeas; no soporta árabe, chino, japonés, coreano ni lenguas africanas o amerindias.
- Es un modelo ASR puro: no genera texto libre, no razona y no admite instrucciones en lenguaje natural.
- Riesgo de alucinación en audio con ruido, música o hablantes superpuestos; el modo "clean" puede eliminar palabras legítimas al confundirlas con muletillas.
- La licencia CC BY 4.0 exige atribución a FluidVoice y a los componentes base (NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra) en cualquier uso, incluido el comercial.
- Los ficheros son una conversión de formato y no están avalados por FluidVoice Labs, según indica el propio autor.
- La licencia y el NOTICE del repositorio original deben conservarse; el autor indica que se copiaron sin cambios.
- No se han publicado métricas de WER ni comparativas de calidad en la información disponible, por lo que la evaluación en producción requiere pruebas propias.
- Dependencia de audio.cpp: no hay soporte documentado en otras herramientas de inferencia, lo que limita la portabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Etherll/Fluid-Speech-Pro-GGUF
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Documentación de la familia fluid_speech: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/fluid_speech.md
- NVIDIA Parakeet TDT 0.6B v3 (referencia base): no disponible en la información proporcionada
- Moondream Parakeet Ultra: no disponible en la información proporcionada
