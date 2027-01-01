# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt-int8

## Resumen
`sherpa-onnx-tiny-asr-zapformer-lt-int8` es un paquete de modelos ONNX cuantizados a int8 para reconocimiento automatico del habla (ASR) en lituano, derivado del checkpoint multilingue lituano-letón de `TelegramMessenger/TinyASR`. Lo publica csukuangfj (mantenedor de sherpa-onnx) como exportación lista para inferencia en producción con sherpa-onnx, no como un entrenamiento nuevo. El modelo resuelve el despliegue eficiente de ASR lituano en entornos con recursos limitados: los grafos ONNX cuantizados a int8 ocupan apenas 0,1 GB en el repositorio.

El paquete incluye el encoder, decoder y joiner exportados con `scripts/tiny_asr/export_onnx.py`, así como el vocabulario convertido de `tokens.json` a `tokens.txt`. La arquitectura subyacente es la del modelo TinyASR de Telegram, denominada Zapformer, orientada a reconocimiento de voz compacto y de baja latencia. Con licencia Apache 2.0 y formato ONNX, es directamente utilizable con el ecosistema k2-fsa/sherpa-onnx sin conversión adicional.

La relevancia actual radica en cubrir ASR para una lengua de bajos recursos (lituano) con un descriptor de contexto ultraligero (0,1 GB) y cuantización int8, lo que permite ejecución en CPU o dispositivos de borde. El modelo base proviene de un checkpoint conjunto lituano-letón, por lo que el export etiquetado como `lt` también incorpora cobertura de letón.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (modelo ASR de TinyASR; encoder, decoder y joiner en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32); el checkpoint base es float32 |
| Idiomas soportados | lituano (lt); el checkpoint de origen es lituano-letón |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.int8.onnx`); checkpoint base en safetensors (float32) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Zapformer implementada en `TelegramMessenger/TinyASR`, un sistema de reconocimiento de voz compacto por su nombre ("TinyASR"). El export de csukuangfj separa los tres componentes típicos de un modelo ASR tipo transducer (RNN-T): encoder, decoder y joiner, emitidos como grafos ONNX independientes. Sobre esos grafos FP32 se aplica cuantización dinámica de ONNX Runtime (pesos a int8) para generar los ficheros `*.int8.onnx`, reduciendo el tamaño y el coste de inferencia. El vocabulario original `tokens.json` se convierte a `tokens.txt` para su uso en sherpa-onnx.

No se detallan en la información disponible el número de parámetros, el volumen de tokens de entrenamiento, la composición del dataset ni si el entrenamiento del modelo base empleó RLHF o DPO. El checkpoint de origen proviene de la ruta `lt-lv` de TinyASR (lituano y letón), con digest SHA-256 `49e5195f9ba771148849c0aba70f714f156507e1c71c6b9d652e7da55f80f117`, y el export se realizó con `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx.

## Capacidades
- Reconocimiento automático del habla en lituano (ASR) a partir de audio convertido a PCM de 16 bits.
- Paquete completo encoder-decoder-joiner en ONNX, listo para sherpa-onnx.
- Cuantización int8 que reduce el tamaño del despliegue a 0,1 GB.
- Inferencia portable en CPU y dispositivos de borde mediante ONNX Runtime.
- Cobertura adicional de letón derivada del checkpoint lituano-letón de origen.
- No se documenta en la información disponible soporte de tool calling, agentes, visión, audio multimodal ni modo de razonamiento.

## Casos de uso
- Subtitulado en tiempo real de audio lituano en aplicaciones web: la cuantización int8 y el tamaño de 0,1 GB permiten integrar el modelo en un servidor modesto o incluso en cliente mediante ONNX Runtime para transcripción con baja latencia.
- Asistentes de voz y comandos por voz con reconocimiento lituano: el paquete ONNX encaja en pipelines de k2-fsa/sherpa-onnx para activación y decodificación local en dispositivos de borde sin GPU.
- Transcripción de reuniones y llamadas en lituano: el transducer encoder-decoder-joiner procesa audio PCM de 16 bits, adecuado para generación de actas o búsqueda sobre audio archivado.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de contenidos en lituano embebida en una aplicación de escritorio o móvil con un runtime ONNX ligero.
- Servicios de atención al cliente con dictado y clasificación de llamadas: permite transcribir muestras de audio lituano y alimentar sistemas de enrutamiento o análisis de sentimiento.
- Investigación en ASR para lenguas de bajos recursos (lituano y letón): ofrece un punto de partida reproducible en int8 con digest verificado del checkpoint base, útil para experimentos de cuantización y despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/uso de memoria estimado: el repositorio pesa 0,1 GB, por lo que el paquete int8 debería ejecutarse en CPU sin GPU dedicada; no se publica una medición de pico de memoria.
- GPU recomendadas: no disponible; al ser ONNX Runtime int8, puede ejecutarse en CPU o en GPU de gama baja sin especificación oficial.
- Cabe en consumer GPU: sí, por el tamaño de 0,1 GB del paquete, aunque la información no concreta modelos de consumo compatibles.
- Opciones de despliegue: sherpa-onnx (referencia directa del export), ONNX Runtime; vLLM, llama.cpp, Ollama y TGI no aplican a este formato de ASR ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo/Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt-int8 | ASR ONNX (Zapformer) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (repo 0,1 GB) |
| TelegramMessenger/TinyASR (lt-lv float32) | ASR base (Zapformer) | no disponible | no disponible | no disponible | no disponible | Hugging Face checkpoints |
| Otros modelos sherpa-onnx ASR | ASR ONNX | no disponible | no disponible | no disponible | varias | Hugging Face / k2-fsa |

No hay datos oficiales de rendimiento comparativo en la información proporcionada; la comparación se limita a disponibilidad y formato.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo base lituano-letón, su comportamiento fuera de esas lenguas no está garantizado.
- Riesgo de alucinación: en ASR, riesgo de transcripciones incorrectas o plausibles ante audio ruidoso o fuera de dominio; no se publican tasas de WER.
- Limitaciones de contexto o idioma: cobertura orientada al lituano (y letón por herencia del checkpoint); no hay evaluación de precisión por dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base TinyASR y la atribución de datos de prueba FLEURS (CC BY 4.0) usados en la validación.
- Caveats de producción: el export es una cuantización dinámica int8, por lo que puede haber degradación de exactitud frente al FP32; no se documenta un informe de calidad comparativa.
- El repositorio registra 0 descargas y 1 like en la fecha de consulta; no hay ecosistema de usuarios validado.

## Enlaces
- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint lituano-letón float32: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/lt-lv/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset FLEURS (Google): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0 (audio de prueba): https://creativecommons.org/licenses/by/4.0/
- Licencia del modelo base: https://huggingface.co/TelegramMessenger/TinyASR/blob/main/LICENSE
