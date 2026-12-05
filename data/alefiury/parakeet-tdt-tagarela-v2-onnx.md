# alefiury/parakeet-tdt-tagarela-v2-onnx

## Resumen

Parakeet TDT Tagarela v2 ONNX es la exportación a formato ONNX del modelo `alexandreacff/parakeet-tdt-tagarela-v2`, un ajuste fino para portugués de Brasil del modelo multilingüe Parakeet TDT 0.6B V3 de NVIDIA. Lo publica el usuario alefiury y está empaquetado para su uso nativo con la librería `onnx-asr`, lo que permite ejecutar reconocimiento automático del habla sin depender de PyTorch ni de NeMo.

El modelo parte de una arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) y hereda la base multilingüe de NVIDIA, aunque ha sido adaptado al portugués brasileño mediante el corpus TAGARELA, un conjunto de datos de habla derivado de pódcast. Su relevancia actual radica en que ofrece una alternativa ligera y rápida para inferencia en CPU, con un WER medio de 0.126 en once benchmarks de pt-BR, inferior al de Whisper large-v3, Qwen3ASR, Voxtral, Canary y ElevenLabs Scribe v2 según la model card.

El repositorio ocupa 3.2 GB e incluye pesos en fp32 (unos 2.5 GB) y versiones cuantizadas a int8 (unos 0.66 GB), lo que facilita el despliegue en entornos con recursos limitados. La licencia es CC-BY-4.0 y el modelo está pensado exclusivamente para portugués, especialmente la variante brasileña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0.6B (modelo base Parakeet TDT 0.6B V3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio; se recomienda segmentar con VAD por encima de ~30 s) |
| Tipos de cuantizacion | fp32 e int8 (cuantizacion dinamica de onnxruntime, pesos QUInt8 por canal) |
| Idiomas soportados | Portugues (pt), especialmente portugues de Brasil (pt-BR) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx`, variantes `.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura NeMo Conformer con decodificador TDT, la misma familia que el Parakeet TDT 0.6B V3 de NVIDIA, que originalmente cubre 25 lenguas europeas. Este checkpoint ha sido ajustado específicamente para portugués brasileño utilizando el dataset TAGARELA, un corpus a gran escala derivado de pódcast que aporta habla espontánea y conversacional. La exportación a ONNX elimina la dependencia de PyTorch y NeMo, de modo que la inferencia puede ejecutarse únicamente con onnxruntime.

No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO, algo poco habitual en modelos ASR. La innovación técnica destacable es el decodificador TDT, que predice conjuntamente tokens y duraciones, y el empaquetado en ONNX con soporte para cuantización int8 mediante `quantize_dynamic` de onnxruntime, lo que reduce el tamaño aproximadamente cuatro veces y acelera la inferencia en CPU.

## Capacidades

- Reconocimiento automático del habla en portugués, con especial énfasis en portugués de Brasil.
- Transcripción de habla preparada o leída y de habla espontánea y conversacional.
- Procesamiento por lotes de múltiples archivos de audio.
- Entrada de audio desde archivo WAV o desde arrays NumPy con frecuencia de muestreo.
- Segmentación de audio largo mediante detección de actividad de voz (VAD) con Silero.
- Generación de marcas de tiempo (timestamps) por segmento.
- Inferencia en CPU sin PyTorch ni NeMo, gracias al formato ONNX.
- Soporte de cuantización int8 para despliegues con menos memoria.

## Casos de uso

- Transcripción de pódcast y entrevistas: el modelo rinde especialmente bien en habla espontánea (WER medio de 0.157 en siete conjuntos conversacionales) y obtiene el mejor resultado en audio de WhatsApp (0.116), lo que lo hace adecuado para volcar conversaciones y programas de audio a texto.
- Subtitulado y generación de actas de reuniones: con `with_timestamps()` se obtienen marcas temporales por segmento, útiles para alinear subtítulos o resúmenes con el audio original.
- Atención al cliente y análisis de llamadas: al estar optimizado para pt-BR y habla conversacional, permite transcribir grabaciones de call center para su posterior análisis de calidad o extracción de intenciones.
- Pipelines de accesibilidad en CPU: al ejecutarse con onnxruntime y sin GPU, puede integrarse en servidores modestos o dispositivos de borde para generar subtítulos en directo o transcripciones bajo demanda.
- Procesamiento por lotes de archivos de audio: la API `recognize([...])` acepta listas de archivos, lo que simplifica el procesamiento masivo de un archivo de pódcast o de un lote de grabaciones.
- Investigación en ASR para portugués: sirve como referencia reproducible en CPU (benchmarks ejecutados en Intel Xeon Silver 4316) para comparar con Whisper, Canary u otros sistemas en tareas de pt-BR.
- Integración en aplicaciones de notas de voz: la versión int8 (unos 0.66 GB) permite empotrar el modelo en servicios ligeros que transcriban notas de voz de usuarios brasileños.

## Benchmarks y rendimiento

Resultados de la model card, obtenidos con el modelo ONNX en CPU (Intel Xeon Silver 4316) y pesos fp32. Los valores son WER (menor es mejor).

| Categoria | Conjuntos | WER medio del modelo | Referencia comparativa |
|---|---|---|---|
| Habla preparada | CETUC, Common Voice 21.0, MLS (pt), MTEDx (pt) | 0.073 | Segundo tras ElevenLabs Scribe v2 (0.060); mejor en MTEDx (0.131) |
| Habla espontanea | ALIP, C-ORAL Brasil I, NURC-Recife, SP2010, NURC-SP y otros | 0.157 | Mejor en audio de WhatsApp (0.116) |
| Global pt-BR | 11 benchmarks pt-BR | 0.126 | Inferior a Whisper large-v3, Qwen3ASR, Voxtral, Canary y ElevenLabs Scribe v2 |

No se detallan en la información disponible los resultados individuales por conjunto de datos ni métricas adicionales como RTF o latencia.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso base, ya que el modelo está pensado para inferencia en CPU; en GPU el consumo sería reducido al tratarse de un modelo de 0.6B parámetros.
- Tamaño en disco: unos 2.5 GB en fp32 y unos 0.66 GB en int8.
- GPU recomendadas: no se especifican; la model card documenta resultados en CPU (Intel Xeon Silver 4316) y ofrece instalación con soporte CUDA (`onnx-asr[gpu,hub]`).
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con unos pocos GB de memoria podría alojarlo, aunque no se publican cifras de VRAM.
- Opciones de despliegue: `onnx-asr` (con onnxruntime CPU o GPU), carga directa desde Hugging Face Hub o desde carpeta local, y cuantización int8 para CPU.
- Latencia y throughput: no disponibles; la model card solo indica que la versión int8 es más rápida en CPU con una pequeña pérdida de precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER pt-BR (segun model card) | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT Tagarela v2 ONNX | 0.6B | pt / pt-BR | 0.126 (11 benchmarks) | CC-BY-4.0 | ONNX (fp32, int8) |
| Whisper large-v3 | no disponible en la informacion | Multilingue | Superior a 0.126 segun la model card | no disponible en la informacion | no disponible en la informacion |
| Canary | no disponible en la informacion | Multilingue | Superior a 0.126 segun la model card | no disponible en la informacion | no disponible en la informacion |
| ElevenLabs Scribe v2 | no disponible en la informacion | no disponible en la informacion | 0.060 en habla preparada; superior en el global pt-BR | no disponible en la informacion | servicio propietario |

La model card solo aporta comparaciones agregadas de WER; no se dispone de parámetros, contexto ni licencias de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado para portugués, especialmente pt-BR; el rendimiento en otras lenguas no está garantizado y puede diferir del modelo multilingüe original.
- Riesgo de alucinación y errores en audio con ruido, acentos no brasileños o solapamiento de hablantes; no se documentan métricas específicas para estos casos.
- Para audio de más de ~30 segundos se recomienda segmentar con VAD, y puede ser necesario ajustar los parámetros del VAD para obtener buenos resultados.
- La versión fp32 puede fallar al cargarse directamente desde la caché de Hugging Face con onnxruntime reciente (probado con 1.31) por el error `External data path escapes model directory`; se recomienda descargar a carpeta local o usar la versión int8.
- La cuantización int8 reduce el tamaño y acelera la CPU, pero introduce una pequeña pérdida de precisión; los benchmarks publicados corresponden al modelo fp32.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datos de entrenamiento (TAGARELA) y del modelo base de NVIDIA antes de un despliegue en producción.
- No se documentan sesgos demográficos ni evaluaciones de robustez más allá de los benchmarks de WER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alefiury/parakeet-tdt-tagarela-v2-onnx
- Modelo base: https://huggingface.co/alexandreacff/parakeet-tdt-tagarela-v2
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Dataset TAGARELA: https://huggingface.co/datasets/freds0/TAGARELA
