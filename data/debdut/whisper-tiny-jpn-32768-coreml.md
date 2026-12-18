# debdut/whisper-tiny-jpn-32768-coreml

## Resumen

`whisper-tiny-jpn-32768-coreml` es una conversion a CoreML en FP16 sin cuantizar del modelo de reconocimiento automatico del habla `alphaedge-ai/whisper-tiny-jpn-32768`, una variante de Whisper Tiny ajustada para japones con vocabulario ampliado a 32768 tokens. Lo publica el usuario `debdut` en Hugging Face con licencia Apache 2.0 y un tamano de repositorio de aproximadamente 0,1 GB.

El modelo resuelve la transcripcion de audio en japones (kanji, hiragana, katakana y romaji) sobre hardware Apple, aprovechando el Apple Neural Engine (ANE) para el encoder y Metal/MLX para el decoder. Su relevancia radica en que ofrece una alternativa de inferencia local en dispositivos Apple con un rendimiento medido de 67,08x RTFx sobre 8 muestras de FLEURS en japones, frente a 48,73x del modelo original en MPS, manteniendo un uso de memoria pico de 60,87 MB en MLX.

La arquitectura subyacente es el encoder-decoder transformer de Whisper en su variante Tiny, con encoder compilado como `encoder_ane_0.mlmodelc` (entrada `[1, 80, 3000]`, salida `[1, 1500, 384]`) y decoder en FP16 distribuido en `decoder.safetensors` para Python y `decoder_metal.bin`/`decoder_metal.json` para Swift/iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Tiny (encoder-decoder transformer) convertido a CoreML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper: 30 s, inferida de la forma de entrada `[1, 80, 3000]`) |
| Tipos de cuantizacion | FP16 sin cuantizar |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (`encoder_ane_0.mlmodelc`), safetensors (`decoder.safetensors`), binario Metal (`decoder_metal.bin`) |

## Arquitectura y entrenamiento

El modelo es una conversion de formato, no un entrenamiento nuevo. Se parte de `alphaedge-ai/whisper-tiny-jpn-32768`, una variante de Whisper Tiny con vocabulario de 32768 tokens especializada en japones. La conversion separa el encoder y el decoder: el encoder se compila como `encoder_ane_0.mlmodelc` para ejecutarse en el Apple Neural Engine, GPU o CPU, con una entrada de espectrograma mel de `[1, 80, 3000]` y una salida de `[1, 1500, 384]`. El decoder se mantiene en FP16 sin cuantizar y se ofrece en dos formatos: `decoder.safetensors` (44,45 MB) para Python y `decoder_metal.bin` junto con `decoder_metal.json` (69,62 MB) e `ios_ane_config.json` para Swift/iOS. El total del paquete es de 134,78 MB.

Se preservan los identificadores de idioma y tarea del `generation_config.json` original: `<|ja|>` con ID 31169, `transcribe` con ID 31262 y `translate` con ID 31261. El script `infer_coreml.py` mantiene las banderas `--lang`, `--task`, `--timestamps`, `--context` y `--hotwords`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automatico del habla en japones, incluyendo kanji, hiragana, katakana y romaji.
- Transcripcion y traduccion controladas mediante los IDs de tarea (`transcribe` y `translate`).
- Generacion de marcas de tiempo mediante la bandera `--timestamps`.
- Soporte de contexto previo y palabras clave (hotwords) mediante `--context` y `--hotwords`.
- Ejecucion en Apple Neural Engine, GPU y CPU mediante el encoder CoreML.
- Inferencia en Python (con `decoder.safetensors` y MLX) y en Swift/iOS (con `decoder_metal.bin`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz en japones en macOS o iOS: el modelo procesa clips de hasta 30 segundos por ventana con un rendimiento de 67,08x RTFx, lo que permite transcribir grabaciones largas en tiempo muy inferior al de reproduccion.
- Aplicaciones moviles de dictado en iOS: al disponer de `encoder_ane_0.mlmodelc` y `decoder_metal.bin` con configuracion `ios_ane_config.json`, puede integrarse directamente en apps Swift que aprovechen el Neural Engine sin depender de la nube.
- Subtitulado automatico con marcas de tiempo: la bandera `--timestamps` permite generar subtitulos sincronizados para contenido audiovisual en japones.
- Procesamiento por lotes de archivos de audio en servidores Apple Silicon: el script `infer_coreml.py` con `--lang ja` permite automatizar la transcripcion de carpetas de clips mediante un pipeline local.
- Mejora de transcripciones con vocabulario especifico: el soporte de `--hotwords` y `--context` permite sesgar el reconocimiento hacia terminos tecnicos, nombres propios o jerga de dominio.
- Traduccion de audio japones a texto en otro idioma: la tarea `translate` (ID 31261) permite usar el mismo modelo para traduccion de voz sin un pipeline adicional.
- Prototipado e investigacion en ASR japones: el paquete de 134,78 MB y la licencia Apache 2.0 facilitan experimentos reproducibles en entornos locales.

## Benchmarks y rendimiento

El autor publica una comparativa sobre 8 muestras de FLEURS en japones (90,90 s de audio):

| Variante | Carga (s) | Memoria pico MLX (MB) | RTFx | WER % | CER % |
|---|---:|---:|---:|---:|---:|
| Original HF (`float16`, MPS) | 0,448 | no disponible | 48,73x | 109,09% | 142,89% |
| CoreML ANE FP16 | 1,019 | 60,87 | 67,08x | 109,09% | 142,11% |

El WER y el CER son muy elevados en ambas variantes (por encima del 100%), lo que sugiere que el modelo base tiene un rendimiento pobre en esas muestras concretas; la conversion CoreML no degrada la calidad respecto al original y mejora ligeramente el CER y el throughput.

## Requisitos de hardware

- VRAM/memoria: 60,87 MB de memoria pico en MLX segun el benchmark del autor; el paquete completo ocupa 134,78 MB en disco.
- GPU recomendadas: hardware Apple con Neural Engine (Apple Silicon) para el encoder; GPU Metal o CPU como alternativas.
- Cabe en cualquier Mac con Apple Silicon y en dispositivos iOS compatibles con CoreML y ANE.
- Opciones de despliegue: CoreML (`encoder_ane_0.mlmodelc`), MLX/Metal para el decoder en Python, y `decoder_metal.bin` con `ios_ane_config.json` para Swift/iOS. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 67,08x RTFx en el benchmark de 8 muestras FLEURS; tiempo de carga de 1,019 s frente a 0,448 s del original en MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLEURS ja, 8 muestras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `debdut/whisper-tiny-jpn-32768-coreml` | no disponible (Whisper Tiny) | 30 s de audio | RTFx 67,08x, WER 109,09%, CER 142,11% | Apache 2.0 | Hugging Face (CoreML) |
| `alphaedge-ai/whisper-tiny-jpn-32768` (original) | no disponible (Whisper Tiny) | 30 s de audio | RTFx 48,73x, WER 109,09%, CER 142,89% | no disponible | Hugging Face |
| Whisper Tiny estandar (OpenAI) | 39 M (aproximado, no confirmado en la informacion) | 30 s de audio | no disponible | MIT (no confirmado en la informacion) | Hugging Face |

No se dispone de datos de benchmarks de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El WER (109,09%) y el CER (142,11%) publicados son muy altos, lo que indica un rendimiento deficiente en las muestras evaluadas; conviene validar el modelo en el dominio concreto antes de usarlo en produccion.
- Solo soporta japones (`ja`); no se documentan otros idiomas.
- La evaluacion se limita a 8 muestras de FLEURS (90,90 s de audio), una muestra pequena que no permite generalizar.
- La conversion esta orientada a hardware Apple (CoreML, ANE, Metal); no se documenta funcionamiento en GPU NVIDIA u otros entornos.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en audio ruidoso o con acentos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `alphaedge-ai/whisper-tiny-jpn-32768` no tiene licencia indicada en la informacion disponible, por lo que conviene verificar sus terminos antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/whisper-tiny-jpn-32768-coreml
- Modelo base: https://huggingface.co/alphaedge-ai/whisper-tiny-jpn-32768
