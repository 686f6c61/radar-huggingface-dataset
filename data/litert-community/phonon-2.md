# litert-community/Phonon-2

## Resumen

Phonon-2 en formato LiteRT es una conversión optimizada del modelo de reconocimiento automático del habla (ASR) en inglés FermionResearch/Phonon-2, realizada por la comunidad LiteRT mediante litert-torch 0.9.4 para LiteRT 2.3.0. El modelo transcribe audio de 16 kHz mono a texto y está pensado para ejecutarse en dispositivos Android, aprovechando la NPU, la GPU o la CPU del propio dispositivo sin necesidad de conexión a la nube.

La relevancia de esta ficha radica en su rendimiento en hardware móvil: según la model card, transcribe 178 veces más rápido que en tiempo real en la NPU de un Galaxy S26 (2026-11-08) y 26 veces más rápido en la GPU de un Pixel 11 Pro. En LibriSpeech test-clean, la NPU del Galaxy S26 alcanza un WER del 1,726 %, frente al 1,736 % de la ejecución de referencia en float32 con PyTorch.

El repositorio ocupa 9,4 GB e incluye múltiples variantes del encoder (f16 e i8, con ventanas de 5 a 30 segundos), front-ends mel, un decoder TDT y scripts de ejecución para Android. La licencia es CC-BY-4.0 y el modelo base es FermionResearch/Phonon-2.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transcripcional tipo Parakeet con decoder TDT (Token-and-Duration Transducer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s (479.840 muestras a 16 kHz); buckets de 5, 7,5, 10, 15, 20, 25 y 30 s |
| Tipos de cuantizacion | float16 (f16) para GPU/NPU e int8 (i8) para CPU; depthwise convolutions y tablas de posición relativa en float32 en la versión i8 |
| Idiomas soportados | Inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | TFLite (LiteRT); el fichero `phonon2_encoder_all_f16_sm8850.tflite` está compilado AOT para Qualcomm SM8850 con QAIRT 2.50.0.260828 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet con decoder TDT (Token-and-Duration Transducer). El pipeline es: audio de 16 kHz mono → ventanas de 30 s → front-end log-mel (STFT de 512 puntos, ventana Hann de 400 muestras, hop 160, 128 bins mel Slaney, normalización por ventana) → encoder → decodificación greedy TDT → texto. El decoder TDT se divide en prediction network (`predict`) y joint network (`joint`), ambos cuantizados a int8 en `phonon2_decoder_i8.tflite` (17.866.768 bytes).

El encoder se distribuye en dos familias de cuantización: f16 (pesos en float16 en capas lineales y convoluciones, con entradas de LayerNorm reescaladas para evitar desbordamiento) e i8 (pesos int8 con una escala por canal de salida en capas lineales y las dos convoluciones 1×1 del subsampling, activaciones int8 calculadas en tiempo de ejecución). La versión `sm8850` está compilada por adelantado para la NPU del chip Qualcomm SM8850, de modo que el dispositivo no compila nada en tiempo de ejecución. Los ficheros `all` combinan las siete longitudes de ventana como firmas separadas (`enc5`, `enc7.5`, `enc10`, `enc15`, `enc20`, `enc25`, `enc30`) y deduplican buffers compartidos (1,45 GB en lugar de 8,46 GB para las siete gráficas f16).

El tokenizador es el de nvidia/parakeet-tdt-0.6b-v3, que Phonon-2 conserva. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en inglés (speech-to-text) con decodificación TDT greedy.
- Procesamiento de audio en ventanas de 5 a 30 segundos con selección automática del bucket más pequeño que contenga la ventana.
- Ejecución en NPU, GPU y CPU de dispositivos Android mediante LiteRT, y en CPU de escritorio desde Python.
- Front-end mel incluido como modelo TFLite independiente (sin pesos, solo operaciones).
- Ejecución por línea de comandos en Android mediante los runners `ultra_asr_runner_p8.cc` y `ultra_asr_runner_p.cc`.
- Conversión de IDs de token a texto mediante `tdt_text.py`.
- No se mencionan capacidades de tool calling, agentes, visión, audio bidireccional ni modo thinking.

## Casos de uso

- Transcripción en tiempo real en aplicaciones Android: el modelo se integra con LiteRT y aprovecha la NPU o GPU del dispositivo, con un rendimiento de 178× tiempo real en NPU de Galaxy S26, adecuado para dictado y subtitulado en directo.
- Notas de voz y grabadoras: el pipeline de ventanas de 30 s con buckets de 5 a 30 s permite transcribir grabaciones cortas sin padding innecesario y ahorrar batería en el dispositivo.
- Asistentes de voz offline: al ejecutarse localmente sin conexión, es apto para aplicaciones de accesibilidad o entornos con privacidad estricta donde no se puede enviar audio a la nube.
- Subtitulado de vídeo en inglés en dispositivos móviles: el WER de 1,726 % en LibriSpeech test-clean lo hace viable para generación de subtítulos con revisión humana.
- Integración en pipelines de transcripción por lotes en servidor con CPU: la variante i8 (616–665 MB por encoder) permite procesar audio en CPU sin GPU dedicada.
- Prototipado y evaluación en escritorio: los scripts en Python y los runners C permiten validar la calidad de transcripción antes de desplegar en Android.
- Aplicaciones de dictado médico o legal en inglés en dispositivos con NPU Qualcomm SM8850, donde la compilación AOT elimina la latencia de compilación inicial.

## Benchmarks y rendimiento

| Benchmark | Modelo / plataforma | Resultado |
|---|---|---|
| LibriSpeech test-clean (WER) | Phonon-2 LiteRT en NPU Galaxy S26 | 1,726 % |
| LibriSpeech test-clean (WER) | Phonon-2 referencia PyTorch float32 | 1,736 % |
| Velocidad de transcripción | NPU Galaxy S26 | 178× tiempo real |
| Velocidad de transcripción | GPU Pixel 11 Pro | 26× tiempo real |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder f16 ocupa entre 1,19 GB (10 s) y 1,24 GB (30 s) por fichero; el fichero `all` f16 ocupa 1,45 GB y el `all` i8 902 MB. El decoder i8 ocupa 17,9 MB. El front-end mel ocupa entre 1,3 y 2,9 MB.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; la model card cita GPU de Pixel 11 Pro y NPU de Galaxy S26 (Qualcomm SM8850).
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras GPU de consumo; la ejecución en escritorio se documenta en CPU desde Python.
- Opciones de despliegue: LiteRT 2.3.0 en Android (NPU, GPU, CPU), runner C `ultra_asr_runner_p8` y `ultra_asr_runner_p`, y ejecución en Python en CPU de escritorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 178× tiempo real en NPU Galaxy S26; 26× tiempo real en GPU Pixel 11 Pro. No se proporcionan cifras de latencia absoluta ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phonon-2 (LiteRT) | ASR TDT, ventanas 5–30 s | Inglés | cc-by-4.0 | Hugging Face, LiteRT |
| FermionResearch/Phonon-2 | ASR TDT (modelo base) | Inglés | no disponible | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ASR TDT (tokenizador compartido) | no disponible | no disponible | Hugging Face |
| litert-community/parakeet-ultra | ASR LiteRT (front-end mel compartido) | no disponible | no disponible | Hugging Face |
| litert-community/parakeet-redux | ASR LiteRT (front-end mel compartido) | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de parámetros, contexto o rendimiento para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El corte de audio largo se realiza en puntos fijos de 30 s, no en pausas, por lo que una palabra que cruce un corte puede dividirse, perderse o repetirse.
- Las ventanas de menos de 320 muestras (dos frames mel) se descartan y no generan texto.
- Los buckets de longitud de ventana solo reducen el trabajo de padding; no mejoran la precisión respecto al modelo de referencia.
- El modelo está orientado a LiteRT/Android; no se documenta soporte para otros runtimes (vLLM, llama.cpp, TGI).
- La compilación AOT del fichero `sm8850` es específica para la NPU del chip Qualcomm SM8850, por lo que no es portable a otros chips sin recompilación.
- La licencia CC-BY-4.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- No se proporcionan datos sobre sesgos, alucinaciones o calidad en dominios alejados de LibriSpeech.
- El tamaño del repositorio (9,4 GB) y los ficheros individuales de más de 1 GB pueden ser problemáticos en dispositivos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Phonon-2
- Modelo base: https://huggingface.co/FermionResearch/Phonon-2
- Tokenizador de referencia: nvidia/parakeet-tdt-0.6b-v3 (en Hugging Face)
- Proyectos relacionados con front-end mel compartido: https://huggingface.co/litert-community/parakeet-ultra y https://huggingface.co/litert-community/parakeet-redux
- La model card no incluye enlaces a papers, blogs, repositorios de código adicionales ni demos.
