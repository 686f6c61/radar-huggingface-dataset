# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt` es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) TinyASR Zapformer, en su variante para lituano y letón, publicada por csukuangfj para su uso con el ecosistema sherpa-onnx. El modelo original proviene de `TelegramMessenger/TinyASR` y está orientado a transcripción de voz en entornos con recursos limitados, dado su tamaño reducido y su formato de cuantización dinámica ONNX Runtime (int8).

La ficha y el repositorio (0,5 GB) no describen el número exacto de parámetros, la arquitectura interna ni la longitud de contexto; sí se indica que se exportan las tres piezas habituales de un sistema ASR de tipo transducer (encoder, decoder y joiner) mediante el script `scripts/tiny_asr/export_onnx.py`. La licencia es Apache 2.0 y el modelo está etiquetado únicamente para lituano (`lt`), aunque el checkpoint base es multilingüe lituano-letón.

Su relevancia actual radica en que permite integrar ASR de calidad razonable en dispositivos de borde, aplicaciones móviles o servidores sin GPU, con un formato directamente consumible por sherpa-onnx y sin dependencias de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transducer ASR; encoder, decoder y joiner exportados a ONNX; la model card no describe la arquitectura interna de Zapformer) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (grafos ONNX originales) e int8 (cuantización dinámica con ONNX Runtime, archivos `*.int8.onnx`) |
| Idiomas soportados | Lituano (`lt`); el checkpoint original cubre lituano y letón |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder`, `decoder`, `joiner`, en versiones FP32 e int8); vocabulario en `tokens.txt` convertido desde `tokens.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original. Lo que sí se indica es que se trata de un sistema de reconocimiento automático del habla de tipo transducer (encoder, decoder y joiner), exportado a ONNX mediante el script `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx. El checkpoint de partida es la versión lituano-letón de `TelegramMessenger/TinyASR`, con SHA-256 `49e5195f9ba771148849c0aba70f714f156507e1c71c6b9d652e7da55f80f117`, y los archivos int8 se generan mediante cuantización dinámica de ONNX Runtime a partir de los grafos FP32.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El modelo original TinyASR se presenta como una alternativa ligera ("Tiny") frente a sistemas ASR de mayor tamaño, y el ejemplo de prueba incluido en la model card utiliza audio del conjunto Google FLEURS (lituano) convertido a PCM de 16 bits.

## Capacidades

- Reconocimiento automático del habla (ASR) en lituano, con salida de texto.
- Exportación en ONNX para inferencia ligera en CPU, sin necesidad de GPU.
- Cuantización int8 disponible para reducir el tamaño y acelerar la inferencia.
- Compatible con el ecosistema sherpa-onnx (repositorio k2-fsa/sherpa-onnx), que ofrece ejemplos y utilidades de despliegue.
- Transcripción de audio PCM de 16 bits (formato de entrada probado en la model card).
- No se documentan capacidades de traducción, diarización, puntuación, marcas de tiempo, tool calling, agentes ni modo "thinking".

## Casos de uso

- Transcripción offline en dispositivos de borde: el modelo ONNX int8 puede ejecutarse en CPU o en hardware embebido para dictado o notas de voz en lituano sin conexión a Internet.
- Subtitulado de contenido en lituano en tiempo casi real: integrado en una aplicación de escritorio o móvil con sherpa-onnx, permite generar subtítulos de vídeos o podcasts sin servidores externos.
- Atención al cliente en lituano: como primer paso de un pipeline de voz a texto en sistemas de IVR o chat de voz, usando el modelo para transcribir y enviando el texto a un modelo de lenguaje posterior.
- Análisis de llamadas y grabaciones en lituano: transcripción por lotes de archivos largos para extracción posterior de información, con bajo coste de infraestructura.
- Integración en asistentes de voz locales: combinado con un TTS ligero y un LLM pequeño, para asistentes en lituano que respeten la privacidad al procesar todo localmente.
- Pruebas de reconocimiento de voz en aplicaciones educativas o de investigación sobre lenguas bálticas: el modelo sirve como referencia ligera para comparar con sistemas más grandes o para ajustar pipelines de ASR.
- Prototipado de ASR multilingüe (lituano-letón): aunque la etiqueta del repositorio solo menciona `lt`, el checkpoint original cubre ambos idiomas, lo que facilita experimentar con letón.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM estimada: el repositorio completo ocupa 0,5 GB; los archivos int8 permiten inferencia en CPU con unos pocos cientos de MB de memoria, aunque no se publican cifras exactas.
- GPU recomendadas: no aplica en principio; el modelo está pensado para CPU. No se aportan recomendaciones de GPU.
- Cabe en GPU de consumo: sí, previsiblemente, aunque al ser un modelo pequeño y cuantizado no requiere GPU; cualquier GPU de consumo (por ejemplo, RTX serie 30/40) sería suficiente si se usara el backend ONNX con CUDA.
- Opciones de despliegue: sherpa-onnx (motor principal), ONNX Runtime; el formato ONNX es también compatible con otras herramientas que consuman grafos ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para construir una comparativa fiable: la model card no aporta parámetros, benchmarks ni tamaño de contexto, y no se conocen en la información disponible otros modelos equivalentes de ASR lituano exportados a ONNX. Las únicas referencias conocidas son el propio modelo base `TelegramMessenger/TinyASR` (checkpoint original lituano-letón, FP32, en safetensors) y la familia de modelos ASR de sherpa-onnx, cuyas especificaciones concretas no se detallan aquí. Por tanto, la comparativa queda como "no disponible".

## Limitaciones y advertencias

- El modelo está etiquetado solo para lituano (`lt`); el uso con otros idiomas, incluido el letón, no está garantizado por la ficha aunque el checkpoint base cubra ambos.
- El modelo base es de tipo "Tiny", por lo que es esperable una precisión inferior a modelos ASR grandes; esta afirmación es cualitativa al no haber benchmarks publicados.
- Riesgo de alucinaciones y errores de transcripción en audio ruidoso, con acentos o con vocabulario técnico; no se documenta ningún estudio de errores.
- Al tratarse de una cuantización int8 dinámica, puede haber una degradación adicional de la precisión frente a los grafos FP32; no se cuantifica.
- Licencia Apache 2.0, que permite uso comercial con la condición de conservar avisos de licencia y copyright; sin embargo, conviene revisar también la licencia del modelo base `TelegramMessenger/TinyASR` (la ficha indica "Ver LICENSE para la licencia del modelo original").
- No se documentan sesgos, ni se proporciona información sobre privacidad o seguridad del modelo; el modelo solo transcribe.
- El modelo se distribuye sin garantías y con 0 descargas en el momento de la consulta, lo que sugiere un uso todavía escaso y no validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt
- Modelo base (TelegramMessenger/TinyASR): https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- Script de exportación `scripts/tiny_asr/export_onnx.py` dentro del repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Google FLEURS (lituano) usado como audio de prueba: https://huggingface.co/datasets/google/fleurs
- Checkpoint lituano-letón original citado en la model card: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/lt-lv/model.safetensors
