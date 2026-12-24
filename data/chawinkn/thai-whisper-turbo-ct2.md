# chawinkn/thai-whisper-turbo-ct2

## Resumen

Thai Whisper Turbo CT2 es una conversión a formato CTranslate2 de los pesos del modelo de reconocimiento automático del habla iapp/OpenThai2.1-ASR-Offline-20261212, desarrollado originalmente por iApp Technology Co., Ltd. y adaptado por el usuario chawinkn. La conversión no implica entrenamiento adicional: los pesos se almacenan en coma flotante de 16 bits para su uso con el motor CTranslate2, lo que permite ejecutar inferencia acelerada mediante faster-whisper.

El modelo resuelve la transcripción de audio a texto en tailandés e inglés, con especial atención a la velocidad del habla tailandesa, que puede requerir segmentaciones más cortas (se recomienda `chunk_length=15`). Su relevancia inmediata radica en que ofrece una alternativa optimizada para despliegue local y offline mediante CTranslate2, con un tamaño de repositorio de 1,6 GB que lo hace viable en hardware de consumo.

Al estar construido sobre la familia Whisper, hereda una arquitectura de encoder-decoder transformer con atención estándar y entrenamiento multilingüe, aunque en esta ficha no se dispone de detalles adicionales sobre parámetros exactos, datos de entrenamiento ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (16 bits) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | CTranslate2 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Whisper, un modelo transformer de tipo encoder-decoder diseñado para reconocimiento automático del habla. Los pesos originales provienen de iapp/OpenThai2.1-ASR-Offline-20261212 (revisión `dc71e78f9f`), que fue publicado bajo la licencia OpenThai Community License 1.1.

Esta versión concreta no ha sido entrenada de nuevo: se trata de una conversión de formato a CTranslate2 en precisión de 16 bits, realizada por chawinkn para su uso con Transcribey y faster-whisper. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés e inglés.
- Transcripción offline mediante CTranslate2, sin necesidad de conexión a internet.
- Integración con faster-whisper para inferencia acelerada.
- Manejo de habla rápida en tailandés mediante segmentación configurable (`chunk_length=15`).
- Salida de segmentos con texto transcrito a través de la API de faster-whisper.
- Compatibilidad con el proyecto Transcribey para transcripción local.

## Casos de uso

- Transcripción de reuniones en tailandés: el modelo puede procesar grabaciones largas segmentadas en bloques de 15 segundos, manteniendo fidelidad en habla rápida y funcionando de forma completamente offline en portátiles con GPU de consumo.
- Subtitulado de vídeos en tailandés e inglés: integración en pipelines de postproducción con faster-whisper para generar archivos de subtítulos con tiempos por segmento, sin coste de API ni envío de contenido a servidores externos.
- Atención al cliente con audio: transcripción de llamadas grabadas en tailandés para análisis posterior de calidad y búsqueda de palabras clave, aprovechando el tamaño reducido del modelo (1,6 GB) para despliegue en servidores modestos.
- Accesibilidad para contenido educativo: convertir clases y conferencias en tailandés a texto para estudiantes con discapacidad auditiva, ejecutando el modelo localmente en equipos de escritorio con GPU.
- Sistemas de dictado y notas de voz: transcripción en tiempo real o diferida de entradas de voz en aplicaciones de productividad, usando la API de faster-whisper con `chunk_length=15` para evitar cortes en habla rápida.
- Archivado y búsqueda de contenido audiovisual: procesamiento por lotes de archivos de audio históricos en tailandés para indexar y buscar por texto, con despliegue en contenedores CTranslate2 en entornos sin acceso a servicios en la nube.
- Investigación lingüística: obtención de transcripciones de corpus orales en tailandés e inglés para estudios fonéticos y de análisis de discurso, con la ventaja de reproducibilidad offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,6 GB y los pesos están en float16, por lo que la inferencia requiere aproximadamente 2-3 GB de VRAM para cargar el modelo y procesar audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; en práctica funciona en GTX 1650, RTX 3060, RTX 4090, A10, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: faster-whisper sobre CTranslate2, servidor CTranslate2, integración con Transcribey. También puede ejecutarse en CPU con CTranslate2, a mayor latencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| chawinkn/thai-whisper-turbo-ct2 | no disponible | no disponible | th, en | OpenThai Community License 1.1 | CTranslate2 (float16) | Hugging Face |
| iapp/OpenThai2.1-ASR-Offline-20261212 | no disponible | no disponible | no disponible | OpenThai Community License 1.1 | no disponible | Hugging Face |
| Whisper large-v3 (OpenAI) | 1550 M | 30 s por ventana | multilingue | MIT | safetensors / GGUF | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para comparar cuantitativamente este modelo con las alternativas.

## Limitaciones y advertencias

- Es una copia no oficial: no está creada ni respaldada por iApp Technology.
- No se ha entrenado de nuevo; solo se convierte el formato a CTranslate2 en float16, por lo que las limitaciones del modelo base se trasladan íntegramente.
- Licencia: uso no comercial gratuito para todos; uso comercial gratuito si la organización y sus afiliadas facturan 10 millones de USD al año o menos. Por encima de ese umbral se requiere una licencia empresarial de iApp Technology.
- Idiomas limitados a tailandés e inglés; el comportamiento fuera de esos idiomas no está documentado.
- Posible degradación en habla rápida si no se ajusta `chunk_length=15`.
- Riesgo de alucinaciones típico de los modelos Whisper en audios con ruido, música o silencios prolongados.
- Sesgos no documentados en la información disponible.
- No se han publicado benchmarks que avalen la calidad de la transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/chawinkn/thai-whisper-turbo-ct2
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212
- Repositorio Transcribey: https://github.com/chawinkn/transcribey
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Licencia: https://huggingface.co/chawinkn/thai-whisper-turbo-ct2/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/chawinkn/thai-whisper-turbo-ct2/blob/main/NOTICE
