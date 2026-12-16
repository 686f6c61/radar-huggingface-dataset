# darkem0/whisperturbo-fp-ct2-int8

## Resumen

WhisperTurbo-FP V48-MB en formato CTranslate2 INT8 es una exportación optimizada para inferencia en CPU del modelo de reconocimiento automático del habla (ASR) WhisperTurbo-FP, desarrollado por el usuario darkem0. Se trata de un fine-tuning de la familia Whisper orientado específicamente al turco (`tr`), empaquetado en pesos de 8 bits para su uso con `faster-whisper` y CTranslate2, lo que permite ejecutar transcripción de voz sin GPU.

El repositorio no aloja los binarios: es una página de formato que apunta al repositorio canónico `darkem0/whisperturbo-fp`, donde residen los pesos, el tokenizador, los ficheros de configuración y las evidencias de benchmark. La licencia es Apache 2.0, lo que facilita su integración en productos comerciales.

Su relevancia radica en que cubre un nicho poco atendido —ASR en turco con despliegue ligero en CPU— y en que el formato CTranslate2 INT8 reduce el consumo de memoria y la latencia frente a los pesos originales en precisión completa, a cambio de una posible pérdida de precisión que el autor no cuantifica en esta página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) exportado a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`formats/ct2-int8`), compatible con `faster-whisper` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper, un transformer encoder-decoder diseñado para ASR que procesa entradas de audio en ventanas de 30 segundos y genera texto autoregresivamente con un tokenizador multilingüe. La variante aquí publicada es una exportación a CTranslate2 con cuantización INT8 del checkpoint `darkem0/whisperturbo-fp`, que a su vez deriva de un fine-tuning sobre Whisper orientado al turco.

La model card de esta página de formato no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se especifica el tamaño exacto del modelo base (tiny, base, small, medium o large) ni innovaciones técnicas adicionales más allá de la propia cuantización INT8 y del empaquetado para inferencia en CPU. Para obtener esos detalles sería necesario consultar el repositorio principal `darkem0/whisperturbo-fp`.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco, con salida de texto transcrito.
- Inferencia en CPU mediante CTranslate2 y `faster-whisper`, sin requerir GPU.
- Exportación móvil incluida en el paquete: encoder, decoder con KV-cache fusionada, assets del tokenizador, metadatos de exportación y checksums.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Transcripción de audio en turco en servidores sin GPU: el formato INT8 con CTranslate2 permite desplegar el modelo en máquinas con CPU convencional usando `faster-whisper`, reduciendo costes de infraestructura frente a una GPU dedicada.
- Subtitulado automático de contenido en turco: integrable en pipelines de procesado de vídeo o podcast donde se transcriban lotes de audio y se generen ficheros de subtítulos.
- Atención al cliente con voz en turco: transcripción de llamadas o mensajes de voz para alimentar sistemas de análisis de conversaciones o búsqueda sobre el contenido.
- Aplicaciones móviles o de borde: el paquete incluye una exportación móvil con encoder y decoder fusionado, pensada para ejecución en dispositivos con recursos limitados.
- Análisis de reuniones y notas de voz: transcripción de grabaciones para generar actas o resúmenes posteriores con otro modelo de lenguaje.
- Búsqueda y archivado de contenido hablado: indexación de audio turco para recuperación textual en bases de conocimiento internas.
- Evaluación comparativa de cuantización: útil como referencia para medir la degradación de WER al pasar de pesos completos a INT8 en un caso real de ASR en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente de que la prueba de humo incluida en la exportación móvil corresponde a un único clip y "no es un resultado de WER ni un benchmark de teléfono". Para cifras de WER habría que consultar el repositorio principal `darkem0/whisperturbo-fp`.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (diseñado para CPU); no requiere GPU.
- GPU recomendadas: no aplica para este formato; el modelo está pensado para ejecución en CPU.
- Compatibilidad con GPU de consumo: no aplica; para GPU se recomendaría usar los pesos originales del repositorio principal.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2 (formato nativo de esta exportación); también puede cargarse mediante el pipeline de Hugging Face si se dispone de los ficheros del repositorio canónico.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| WhisperTurbo-FP CT2 INT8 (este) | no disponible | ventana de 30 s | Apache 2.0 | Hugging Face, formato CTranslate2 INT8 |
| Whisper original (OpenAI) | 39M–1.55B según variante | ventana de 30 s | MIT | Hugging Face, múltiples formatos |
| faster-whisper (exportaciones CT2 de Whisper) | según variante | ventana de 30 s | MIT | Hugging Face / GitHub |
| Whisper fine-tunes en turco de la comunidad | no disponible | ventana de 30 s | variable | Hugging Face |

La comparación cuantitativa de WER no está disponible porque este repositorio no publica resultados de benchmark. La ventaja diferencial de esta ficha es el empaquetado INT8 para CPU y el ajuste específico al turco.

## Limitaciones y advertencias

- La cuantización INT8 puede degradar la precisión de transcripción (WER) respecto a los pesos en precisión completa; el autor no publica la magnitud de esa degradación.
- El modelo está orientado exclusivamente al turco (`tr`); no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación típico de Whisper en segmentos de silencio, ruido o audio de baja calidad.
- Sesgos conocidos: no documentados en la model card; al ser un fine-tuning sobre Whisper, hereda los sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia.
- Esta página no contiene los binarios: es un puntero al repositorio `darkem0/whisperturbo-fp`, por lo que la disponibilidad y los checksums dependen de ese repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria publicada.
- La prueba de humo incluida no constituye una evaluación de calidad; no debe usarse como evidencia de rendimiento en producción.

## Enlaces

- Página del modelo: https://huggingface.co/darkem0/whisperturbo-fp-ct2-int8
- Repositorio principal: https://huggingface.co/darkem0/whisperturbo-fp
- Ficheros del formato CT2 INT8: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/ct2-int8
