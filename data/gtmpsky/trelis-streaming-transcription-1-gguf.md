# gtmpsky/trelis-streaming-transcription-1-gguf

## Resumen
Trelis Streaming Transcription 1 (Q8_0 GGUF) es la conversión a formato GGUF de cuantización Q8_0 del modelo de reconocimiento automático del habla Trelis/streaming-transcription-1, desarrollado por Trelis. Esta ficha corresponde a un espejo público subido por el usuario gtmpsky, no al repositorio oficial del autor, y su propósito es permitir la inferencia con el motor transcribe.cpp y Scribe en entornos donde se prefiere un único archivo GGUF portable.

El modelo resuelve transcripción de voz en streaming y multilingüe, sobre la arquitectura qwen3_asr, con cerca de 2.038 millones de parámetros (aproximadamente 2,04 B). La relevancia actual reside en que ofrece transcripción en tiempo real con una ventana de idiomas amplia (20 idiomas) y una licencia permisiva Apache-2.0 que facilita su integración en producto.

Al tratarse de una cuantización Q8_0 del modelo base, hereda las capacidades del original, pero conviene tener presente que la información publicada es escasa: se conoce la arquitectura nominal, el tamaño de pesos y la cuantización, mientras que longitud de contexto, composición del entrenamiento y benchmarks no están documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr |
| Parametros totales | 2.038.078.608 (aprox. 2,04 B), según metadatos del Hub |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único archivo publicado en este repositorio) |
| Idiomas soportados | ar, de, el, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, vi, zh (20 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`trelis-streaming-transcription-1-Q8_0.gguf`) |

## Arquitectura y entrenamiento
La model card identifica la arquitectura como `qwen3_asr`, un modelo de reconocimiento automático del habla orientado a streaming y a transcripción multilingüe. El repositorio contiene únicamente la conversión a GGUF con cuantización Q8_0; el autor declara explícitamente que no hay cambios en los pesos más allá de la cuantización.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal. Tampoco se detalla el esquema de streaming (ventana deslizante, troceado de audio o latencia objetivo).

## Capacidades
- Reconocimiento automático del habla (ASR) con etiqueta de pipeline `automatic-speech-recognition`.
- Transcripción en modo streaming, según los tags `streaming-asr` del repositorio.
- Cobertura multilingüe de 20 idiomas: árabe, alemán, griego, inglés, español, francés, hindi, indonesio, italiano, japonés, coreano, neerlandés, polaco, portugués, ruso, sueco, tailandés, turco, vietnamita y chino.
- Uso conversacional según el tag `conversational` del Hub.
- Compatibilidad con el motor transcribe.cpp y la interfaz Scribe.
- Capacidades de tool calling, agentes, razonamiento o visión: no disponibles en la información proporcionada (el modelo está etiquetado como ASR, no como generador de texto general).

## Casos de uso
- Transcripción de reuniones en directo: el modelo puede consumir audio troceado y emitir texto parcial y final en varios idiomas gracias a su naturaleza de streaming y a los 20 idiomas soportados.
- Subtitulado accesible en tiempo real: al funcionar con transcribe.cpp/Scribe sobre un solo archivo GGUF, se puede desplegar en servicios de subtitulado con baja dependencia de dependencias pesadas de Python.
- Atención al cliente por voz: permite transcribir conversaciones multilingües de centros de soporte y alimentar sistemas de análisis posterior o búsqueda en el historial.
- Actas automáticas en entornos corporativos: combinado con postprocesado (resumen, extracción de acciones), convierte grabaciones en transcripciones con marca temporal y estructura.
- Investigación lingüística y etiquetado de corpus: útil para generar transcripciones en idiomas europeos, asiáticos y de Oriente Medio con un único modelo y una licencia permisiva.
- Integración en aplicaciones de escritorio o móviles: al ser GGUF y cuantización Q8_0, encaja en despliegues locales o en el borde con 2,2 GB de peso en disco (size del repo).
- Búsqueda por voz en producto: transcripción en streaming de consultas de usuarios en múltiples idiomas con integración simple vía transcribe.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: en torno a 2,2 a 2,5 GB con cuantización Q8_0 (tamaño del repo 2,2 GB más buffers de KV y overhead del motor; estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no hay datos específicos publicados. Por tamaño (aprox. 2 B de parámetros), cualquier GPU con 4 GB o más de VRAM debería ser suficiente; se desconoce si el kernel transcribe.cpp aprovecha aceleración por GPU de forma nativa.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores, siempre que la cuantización Q8_0 y el motor transcribe.cpp lo soporten; no confirmado por benchmarks.
- Opciones de despliegue: transcribe.cpp / Scribe (motor indicado por el autor); compatibilidad con llama.cpp u Ollama no se menciona y la arquitectura `qwen3_asr` podría no estar soportada por otros motores.
- Latencia y throughput: no disponibles. Al tratarse de streaming-asr, se espera transcripción incremental, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gtmpsky/trelis-streaming-transcription-1-gguf (Q8_0) | 2,04 B | no disponible | ASR streaming multilingüe (qwen3_asr), GGUF | Apache-2.0 | Hub, descargas 0 |
| Trelis/streaming-transcription-1 (upstream) | no disponible en la info | no disponible | ASR streaming multilingüe | Apache-2.0 | Hub oficial del autor |
| Trelis/streaming-transcription-1-GGUF (upstream GGUF) | no disponible en la info | no disponible | ASR streaming multilingüe en GGUF | Apache-2.0 | Hub oficial del autor |

La diferencia principal entre este repositorio y los dos anteriores es que es un espejo público subido por un tercero (gtmpsky) con la misma conversión Q8_0 declarada y sin modificaciones adicionales en los pesos. El rendimiento cuantitativo frente a otros sistemas ASR (Whisper, por ejemplo) no está documentado en la información disponible.

## Limitaciones y advertencias
- Repositorio espejo: no es el repositorio oficial del autor (Trelis). Conviene verificar integridad del archivo GGUF y preferir el build oficial Trelis/streaming-transcription-1-GGUF en producción.
- Repositorio recién creado (26/12/2026) con 0 descargas y 0 likes: no hay evidencia pública de uso ni de validación comunitaria.
- No hay benchmarks publicados ni métricas de error (WER/CER) para el modelo base ni para esta cuantización.
- La cuantización Q8_0 introduce una degradación menor pero no nula respecto a los pesos originales en punto flotante.
- Soporte de herramientas concreto limitado a transcribe.cpp / Scribe: la arquitectura `qwen3_asr` puede no estar implementada en otros motores (llama.cpp, vLLM, Ollama) o requerir versiones específicas.
- Sin datos sobre sesgos, comportamiento en dominios ruidosos (música, acentos marcados) ni sobre la calidad por idioma; los 20 idiomas declarados no implican rendimiento homogéneo.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor del espejo no ofrece garantías adicionales ni soporte.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/gtmpsky/trelis-streaming-transcription-1-gguf
- Modelo base: https://huggingface.co/Trelis/streaming-transcription-1
- GGUF oficial del autor: https://huggingface.co/Trelis/streaming-transcription-1-GGUF
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Perfil del autor del espejo: https://huggingface.co/gtmpsky
