# axsapronov/GigaAM-v4-Legal

## Resumen

GigaAM-v4-Legal es un modelo de reconocimiento automático del habla (ASR) en ruso, especializado en transcripciones de vistas judiciales y lenguaje jurídico. Lo publica el usuario axsapronov en Hugging Face como ajuste fino de ai-sage/GigaAM-v4, un modelo RNN-T de 238 millones de parámetros. La adaptación congela el codificador acústico y actualiza únicamente la capa predictora del RNN-T (1,58 millones de parámetros), de modo que el modelo hereda del base la robustez frente al ruido, el modo en streaming con ventanas de 160/320/640 ms y la puntuación con mayúsculas y minúsculas.

El problema que resuelve es concreto: los ASR generales en ruso confunden términos y siglas jurídicas (ГК РФ, МПК, ИП), escriben los números de expediente y de artículo con letras en lugar de cifras y distorsionan apellidos (е/ё, terminaciones). Este modelo corrige esos errores en los propios pesos, sin diccionarios externos, listas de palabras frecuentes ni postprocesado del texto.

Es relevante ahora porque ofrece una transcripción jurídica en ruso desplegable en tres formatos equivalentes (safetensors, GGUF Q8_0 y ONNX int8), con licencia MIT y funcionamiento en CPU o GPU de consumo, lo que facilita su integración en flujos de trabajo de documentación judicial y legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con codificador acústico y capa predictora; código remoto `modeling_gigaam.py` |
| Parametros totales | 239.446.811 (238 M según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; procesa audio en ventanas de streaming de 160/320/640 ms) |
| Tipos de cuantizacion | Safetensors fp16/fp32; GGUF Q8_0 (255 MB transcribe.cpp, 263 MB CrispASR); ONNX int8 (483 MB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de ai-sage/GigaAM-v4, una arquitectura RNN-T con codificador acústico congelado durante la adaptación. Solo se entrenó la capa predictora del RNN-T, de 1,58 millones de parámetros, lo que concentra el aprendizaje en el vocabulario y las formulaciones jurídicas sin alterar la parte acústica del modelo base. La capa predictora se entrenó para reconocer artículos del Código Penal y del Código Civil, números de expediente, importes, términos y siglas, y nombres de los intervinientes.

Los datasets declarados para el ajuste son kamjke/federal-general-courts-ru (transcripciones de tribunales generales federales), cointegrated/taiga_stripped_rest, axsapronov/ru-legal-podcast-asr (pódcast legal) y irlspbru/RusLawOD. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se aplicaron RLHF o DPO. Se conservan del base el VAD para grabaciones largas (`vad.safetensors`), la puntuación con mayúsculas y minúsculas y el modo de decodificación en streaming.

## Capacidades

- Transcripción de voz a texto en ruso con dos salidas: `raw` (sin formato) y `e2e` (con puntuación y mayúsculas/minúsculas).
- Reconocimiento de terminología jurídica rusa: artículos del Código Penal y del Código Civil, números de expediente, importes, siglas (ГК РФ, МПК, ИП) y nombres de participantes.
- Escritura de números de expediente y de artículos en cifras en lugar de palabras.
- Tratamiento correcto de apellidos rusos, incluyendo е/ё y terminaciones.
- Modo streaming con ventanas de 160, 320 y 640 ms.
- Detección de actividad de voz (VAD) para grabaciones largas.
- Robustez frente al ruido heredada del modelo base.
- No se declaran capacidades de visión, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripción de vistas judiciales: el modelo convierte grabaciones de audiencias en texto con puntuación, registrando correctamente artículos, números de expediente e importes, lo que reduce la revisión manual posterior.
- Elaboración de actas y resúmenes de sentencias: la salida `e2e` con puntuación y mayúsculas sirve directamente como borrador de acta para revisión del letrado.
- Digitalización de archivos de tribunales: con VAD y streaming, se pueden procesar grabaciones largas por lotes en servidores con CPU o GPU de consumo.
- Asistencia a abogados en pódcast y formación jurídica: el modelo está ajustado también con contenido de pódcast legal (axsapronov/ru-legal-podcast-asr), útil para transcribir material de divulgación jurídica.
- Integración en herramientas de escritorio: la versión GGUF Q8_0 (255-263 MB) se importa en Hex y funciona en macOS, Windows y Linux para transcripción local sin conexión.
- Despliegue en CPU con onnxruntime: el grafo ONNX int8 (483 MB) cubre escenarios de escritorio y streaming en equipos sin GPU.
- Servidor con diarización: mediante CrispASR y el archivo `GigaAM-v4-Legal-Q8_0-crispasr.gguf` se combina transcripción y separación de hablantes en un mismo proceso, útil para vistas con varios intervinientes.

## Benchmarks y rendimiento

La model card menciona una sección de benchmarks y verificaciones, pero no se incluyen cifras concretas en la información proporcionada. El único dato de verificación disponible es la equivalencia entre formatos: 1000 de 1000 transcripciones coincidieron exactamente entre GGUF y safetensors.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el peso safetensors ocupa 958 MB; en fp16 el modelo ronda 0,5 GB de pesos (238 M de parámetros), con margen adicional para activaciones y audio.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el código de ejemplo usa `device="cuda"` con `fp16_encoder=True`.
- Cabe en GPU de consumo: sí, por el tamaño de 238 M de parámetros y los formatos cuantizados Q8_0 (255-263 MB) y ONNX int8 (483 MB).
- Opciones de despliegue: Transformers con `trust_remote_code=True` (Python), Hex (GGUF transcribe.cpp), CrispASR (GGUF con backend `gigaam` y diarización), onnxruntime (ONNX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4-Legal | 238 M (RNN-T) | Streaming 160/320/640 ms | Especializado en ruso jurídico; sin cifras publicadas | MIT | Hugging Face: safetensors, GGUF, ONNX |
| ai-sage/GigaAM-v4 (base) | 238 M (RNN-T) | Streaming 160/320/640 ms | ASR general en ruso; no ajustado a terminología jurídica | No disponible en la información | Hugging Face |
| Otros ASR en ruso | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks para comparar el rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Solo cubre ruso; no está entrenado para otros idiomas.
- El ajuste se limita a la capa predictora del RNN-T; los errores acústicos del modelo base se mantienen.
- Riesgo de alucinación en términos jurídicos poco frecuentes o audio de baja calidad; no se han publicado tasas de error (WER) en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia MIT: permite uso comercial con atribución; la model card remite a una sección de licencia y atribuciones no incluida en la información disponible.
- Los archivos GGUF de transcribe.cpp y CrispASR usan esquemas de nombres de tensores distintos y no son intercambiables.
- El uso requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código del repositorio.
- El repositorio se creó y actualizó el 1 de enero de 2027, con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axsapronov/GigaAM-v4-Legal
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Versión GGUF: https://huggingface.co/axsapronov/GigaAM-v4-Legal-GGUF
- Versión ONNX: https://huggingface.co/axsapronov/GigaAM-v4-Legal-ONNX
- Hex (aplicación local): https://anoma.ly/hex
- Hex (repositorio): https://github.com/anomalyco/hex
- CrispASR (servidor con diarización): https://github.com/CrispStrobe/CrispASR
- Dataset kamjke/federal-general-courts-ru: https://huggingface.co/datasets/kamjke/federal-general-courts-ru
- Dataset cointegrated/taiga_stripped_rest: https://huggingface.co/datasets/cointegrated/taiga_stripped_rest
- Dataset axsapronov/ru-legal-podcast-asr: https://huggingface.co/datasets/axsapronov/ru-legal-podcast-asr
- Dataset irlspbru/RusLawOD: https://huggingface.co/datasets/irlspbru/RusLawOD
