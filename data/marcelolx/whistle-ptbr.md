# marcelolx/whistle-ptbr

## Resumen

Whistle PT-BR es un modelo de reconocimiento automático del habla (ASR) especializado en portugués de Brasil, desarrollado por marcelolx como un ajuste fino del modelo base Cactus-Compute/whistle. Está diseñado para inferencia en dispositivo (on-device) y entornos de borde, con un tamaño de solo 28,10 MiB tras la cuantización W4A8 (CQ4), lo que lo hace apto para ejecutarse en CPU sin GPU dedicada. El modelo parte de una arquitectura Whistle de 55,15 millones de parámetros y se ha adaptado exclusivamente al portugués brasileño mediante entrenamiento supervisado sobre aproximadamente 622 horas de audio con licencias permisivas.

La relevancia de este modelo radica en su relación entre precisión y eficiencia: alcanza un 19,01 % de WER en el conjunto de test completo de FLEURS pt_br (909 clips) y un 22,49 % en Common Voice 17 pt, superando a faster-whisper-base en precisión media (22,86 % frente a 26,31 % en la media de cuatro benchmarks) con un tamaño 4,9 veces menor y una velocidad de 22 a 28 veces tiempo real en CPU. Está publicado bajo licencia Apache-2.0 y todos los conjuntos de datos de entrenamiento son comercialmente seguros (CC-BY 3.0, CC-BY 4.0, CC0 1.0 y MIT).

El modelo se distribuye en formato `.cact` (29.468.063 bytes) y requiere el paquete `cactus-compute` para su ejecución. No conserva los siete idiomas europeos del modelo original (en, de, fr, es, it, nl, pl): es un ajuste fino dedicado exclusivamente a pt-BR por decisión de diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whistle (Cactus Compute), transformer ASR con cuantización CQ W4A8 + KV8 |
| Parametros totales | 55,38 M (55,15 M en el checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (CQ4) con KV8, entrenamiento con cuantización consciente (QAT) |
| Idiomas soportados | Portugues de Brasil (pt-BR) exclusivamente |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (29.468.063 bytes, SHA-256 `0FA497E16A82ED80E6D9DB7C2E5A508C88FC887CC4B615A78BDE2C579EB77092`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whistle de Cactus Compute, un sistema ASR orientado a inferencia en dispositivo. El ajuste fino se realizó mediante un port a PyTorch CUDA bit-exacto de la implementación original, con un proceso de cuantización consciente del entrenamiento (QAT) de modelo completo en W4A8 más KV8, resultando en 55,38 M de parámetros. Se extendió el tokenizador SentencePiece con 436 piezas nativas de portugués (`pt_tokens.txt`) que cubren todos los caracteres acentuados (áàâãéêíóôõúçÁÀÂÃÉÊÍÓÔÕÚÇ) y palabras/morfemas frecuentes del portugués brasileño, más una etiqueta `<|pt|>`, alcanzando 8.628 tokens de texto y reduciendo el número de tokens pt-BR en aproximadamente un 45 %.

El entrenamiento se estructuró en cuatro etapas sobre aproximadamente 622 horas de audio con licencias permisivas: las etapas 1-2 (138 h) cubrieron la adaptación al portugués y el pulido de mayúsculas y puntuación; la etapa 3 (v4, 388 h, 2 épocas) añadió 260 h de YODAS-Granary ast/, 45 h de BRSpeech, SpecAugment en GPU, aumentación de hablante/reverberación/EQ/ruido coloreado/velocidad, suavizado de etiquetas 0,05 y EMA en RAM de CPU; la etapa 4 (v5, 588 h, 1 época) añadió 200 h frescas de YODAS-Granary ast/ (460 h totales) con enfriamiento balanceado sin suavizado. El modelo final es un Model Soup lineal de 0,35 × v4 + 0,65 × v5. Todo el entrenamiento se ejecutó en una única NVIDIA GeForce GTX 1650 de 4 GB de VRAM.

## Capacidades

- Transcripción de voz a texto en portugués de Brasil con salida en mayúsculas y puntuación.
- Detección automática de idioma portugués (100 %, 20/20, en la prueba declarada).
- Ejecución en CPU con latencia baja (RTF de 0,0454 en FLEURS y 0,0359 en Common Voice 17).
- Inferencia en dispositivo y entornos de borde gracias a su tamaño reducido (28,10 MiB).
- Manejo de audio con reverberación de sala simulada, ruido ambiental coloreado y variaciones de hablante y micrófono (gracias a la aumentación de entrenamiento).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades de modelos generativos de texto: es un modelo ASR puro.
- No soporta visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Subtitulado automático en dispositivos móviles: el modelo cabe en 28,10 MiB y se ejecuta a 22-28× tiempo real en CPU, por lo que puede generar subtítulos en tiempo real sin conexión a la nube en aplicaciones Android o iOS.
- Transcripción de reuniones y notas de voz en portugués de Brasil: con un WER del 19,01 % en FLEURS y del 22,49 % en Common Voice 17, es adecuado para diarización posterior y resúmenes en herramientas de productividad que requieran privacidad de datos.
- Asistentes de voz embebidos en electrodomésticos o dispositivos IoT: su reducido tamaño y su licencia Apache-2.0 permiten integrarlo en firmware con recursos limitados sin coste de licencia.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de conversaciones presenciales en portugués brasileño en aplicaciones móviles sin depender de servicios en la nube.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: el RTF de 0,0359-0,0454 permite transcribir horas de audio en minutos usando solo CPU, lo que reduce costes de infraestructura.
- Investigación lingüística y creación de corpus: al estar entrenado exclusivamente con datos permisivos y liberar el código de entrenamiento, sirve para generar transcripciones de corpus en portugués brasileño con fines académicos y de anotación.
- Integración en pipelines de atención al cliente: transcripción de llamadas en centros de contacto en Brasil para análisis de calidad y cumplimiento normativo, con la ventaja de que los datos no salen del dispositivo o servidor local.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Tamano (MiB) | FLEURS limpio (150) WER % | CV17 limpio (150) WER % | FLEURS altavoz (100) WER % | CV17 altavoz (100) WER % | Media 4-bench WER % | CV17 p50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cactus-Compute/whistle (zero-shot es) | 16,90 | 97,63 | 92,73 | — | — | — | 290,5 ms |
| faster-whisper-tiny (int8 CPU) | 72,04 | 25,21 | 40,86 | 35,99 | 51,60 | 38,42 | 367,8 ms |
| faster-whisper-base (int8 CPU) | 138,49 | 16,65 | 30,37 | 22,50 | 35,73 | 26,31 | 674,8 ms |
| whistle-ptbr.cact (este modelo) | 28,10 | 18,90 | 22,46 | 24,42 | 25,65 | 22,86 | 152,1 ms |

Conjuntos de test completos:

| Conjunto | WER % | CER % | RTF | Velocidad | p50 |
|---|---:|---:|---:|---|---:|
| FLEURS pt_br test (909 clips, 3,15 h) | 19,01 | 7,94 | 0,0454 | ~22× tiempo real | 528,4 ms |
| Common Voice 17 pt test (300 clips) | 22,49 | 8,38 | 0,0359 | ~28× tiempo real | 162,9 ms |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para CPU. En GPU, el peso de 28,10 MiB ocupa una fracción mínima de VRAM.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU con al menos 1 GB de VRAM puede ejecutarlo. El entrenamiento se realizó en una GTX 1650 de 4 GB.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada, ya que el modelo se ejecuta en CPU.
- Opciones de despliegue: paquete `cactus-compute` (requerido, junto con `huggingface_hub` para la descarga de pesos). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 0,0454 (FLEURS) y 0,0359 (Common Voice 17) en CPU, equivalentes a 22-28× tiempo real; p50 de 528,4 ms en FLEURS y 162,9 ms en Common Voice 17.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio 4-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whistle-ptbr (este modelo) | 55,38 M | No disponible | 22,86 % | Apache-2.0 | Hugging Face (`.cact`) |
| faster-whisper-base | No disponible | No disponible | 26,31 % | MIT (Whisper) | Hugging Face / CTranslate2 |
| faster-whisper-tiny | No disponible | No disponible | 38,42 % | MIT (Whisper) | Hugging Face / CTranslate2 |
| Cactus-Compute/whistle (base) | 55,15 M | No disponible | No disponible (zero-shot es: 97,63 % en FLEURS) | Apache-2.0 | Hugging Face |

El modelo supera a faster-whisper-base en 3,45 puntos de WER de media en los cuatro benchmarks (limpio y reproducción por altavoz) siendo 4,9 veces más pequeño, y es más rápido en latencia p50 en Common Voice 17 (152,1 ms frente a 674,8 ms).

## Limitaciones y advertencias

- Solo soporta portugués de Brasil; no conserva los siete idiomas europeos del modelo base (en, de, fr, es, it, nl, pl) por decisión de diseño.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El WER del 19,01 % en FLEURS y del 22,49 % en Common Voice 17 implica una tasa de error no despreciable para aplicaciones que requieran transcripción literal exacta (por ejemplo, actas judiciales o médicas).
- Riesgo de alucinación inherente a los modelos ASR: pueden generar texto plausible en segmentos de audio ruidosos o silenciosos.
- Sesgos potenciales derivados de la composición del corpus de entrenamiento (FLEURS, Common Voice, YODAS-Granary, BRSpeech, CETUC, Multilingual LibriSpeech), que puede no representar toda la variación dialectal del portugués brasileño.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las licencias de los conjuntos de datos subyacentes si redistribuye derivados.
- Requiere el paquete `cactus-compute` para la inferencia; no se documentan alternativas de despliegue estándar como ONNX, GGUF o TensorRT.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso; su ámbito es exclusivamente la transcripción de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcelolx/whistle-ptbr
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Código de entrenamiento, benchmarks y guía de replicación: https://github.com/marcelolx/whistle-ptbr
- Conjunto de datos FLEURS: https://huggingface.co/datasets/google/fleurs
- Conjunto de datos YODAS-Granary: https://huggingface.co/datasets/espnet/yodas-granary
- Conjunto de datos BRSpeech: https://huggingface.co/datasets/freds0/BRSpeech
- Conjunto de datos Common Voice 17: https://huggingface.co/datasets/fsicoli/common_voice_17_0
- Conjunto de datos Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Conjunto de datos Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Conjunto de datos CETUC: https://huggingface.co/datasets/falabrasil/cetuc
