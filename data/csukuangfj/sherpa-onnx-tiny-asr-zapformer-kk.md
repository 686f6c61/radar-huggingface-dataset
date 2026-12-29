# csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk

## Resumen

TinyASR Zapformer (kk) es una exportación a ONNX del checkpoint kazajo y kirguís del modelo TinyASR, desarrollado por TelegramMessenger y convertido por csukuangfj para su uso con sherpa-onnx. Se trata de un modelo de reconocimiento automático del habla (ASR) orientado a kazajo (código de idioma `kk`), pensado para inferencia local y ligera en entornos sin GPU dedicada.

El modelo resuelve la transcripción de voz a texto en kazajo con un despliegue sencillo: expone encoder, decoder y joiner en grafos ONNX (en FP32 y cuantizado a INT8), lo que permite integrarlo en aplicaciones de escritorio, móviles o servidores modestos mediante runtime ONNX. Su relevancia actual radica en que llena un hueco poco cubierto por los modelos ASR multilingües generalistas: el kazajo tiene pocos modelos abiertos de calidad y este ofrece una alternativa compacta bajo licencia GPL-3.0.

La información pública disponible es escasa: no se detallan parámetros exactos, longitud de contexto ni número de tokens de entrenamiento. El repositorio ocupa 0,3 GB e incluye los ficheros ONNX y el vocabulario `tokens.txt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder-decoder-joiner, estilo transducer/RNN-T) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y INT8 (cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | kazajo (kk) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.onnx`, `*.int8.onnx`), vocabulario en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo procede del checkpoint kazajo/kirguís de TelegramMessenger/TinyASR (SHA-256 `6748de2ff5ff57b2bd66dd311b00f47c011f0611f72989808fcb1d1514f58bb3` en su versión FP32). La arquitectura subyacente es Zapformer, una variante de transducer (encoder, decoder y joiner) propia de la familia TinyASR, exportada con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx.

La exportación divide el modelo en tres grafos ONNX independientes y genera versiones cuantizadas a INT8 mediante cuantización dinámica de ONNX Runtime. El vocabulario original `tokens.json` se convierte a `tokens.txt` para su consumo por sherpa-onnx. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste supervisado; el modelo base es un sistema ASR, por lo que este tipo de ajuste no es habitual en la categoría.

## Capacidades

- Reconocimiento automático del habla en kazajo (transcripción de audio a texto).
- Transcripción offline y local mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Inferencia en CPU y GPU mediante runtime ONNX.
- Versiones cuantizadas INT8 para reducir huella de memoria y latencia en hardware modesto.
- Integración directa con sherpa-onnx (encoder, decoder y joiner separados).
- No se documentan capacidades de traducción, diálogo, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de audio en kazajo en aplicaciones de escritorio: usando sherpa-onnx con los grafos ONNX, se puede ofrecer dictado o subtitulado local sin conexión.
- Subtitulado de vídeo en kazajo: procesar pistas de audio y generar subtítulos en tiempo casi real en máquinas sin GPU dedicada.
- Atención al cliente en kazajo: transcripción de llamadas o mensajes de voz para su registro y análisis posterior en sistemas CRM.
- Archivado y búsqueda de contenido oral: convertir grabaciones en kazajo a texto indexable para búsqueda y cumplimiento documental.
- Aplicaciones móviles o embebidas: la cuantización INT8 y el formato ONNX permiten desplegar en dispositivos con recursos limitados.
- Investigación lingüística en kazajo: generación de corpus transcritos para estudios fonéticos o entrenamiento de modelos posteriores.
- Accesibilidad: transcripción de voz para personas con dificultades auditivas en contextos donde se hable kazajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un modelo TinyASR compacto (repo de 0,3 GB incluyendo FP32 e INT8), la VRAM necesaria es baja; no se publica una cifra exacta.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y probablemente en iGPU o incluso solo CPU con las versiones INT8.
- Despliegue recomendado mediante sherpa-onnx y ONNX Runtime.
- No se dispone de datos de latencia ni throughput publicados.

## Comparativa con modelos similares

No se dispone de información comparativa detallada de otros modelos ASR en kazajo en los datos proporcionados. Como referencia cualitativa, los modelos ASR multilingües generalistas (por ejemplo, de la familia Whisper) cubren el kazajo, pero son considerablemente más grandes y no están optimizados específicamente para este idioma. No se aportan cifras comparativas verificadas.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de código abierto derivadas; conviene revisar su compatibilidad con uso comercial o productos propietarios.
- Solo cubre kazajo (`kk`); no es multilingüe.
- No se publican métricas de precisión (WER/CER) ni datos de entrenamiento, lo que dificulta evaluar su calidad frente a alternativas.
- El modelo base se distribuye para kazajo y kirguís, pero esta exportación está etiquetada solo para kazajo.
- Riesgo habitual de errores de transcripción en audio ruidoso, acentos o dominios especializados; no cuantificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: adopción no validada por la comunidad.
- Los archivos INT8 introducen pérdida de precisión respecto a FP32; debe validarse en el caso de uso concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint kazajo/kirguís FP32: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/kk-ky/model.safetensors
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Dataset Google FLEURS (audio de prueba, CC BY 4.0): https://huggingface.co/datasets/google/fleurs
