# AMAImediacom/MOSS-Transcribe-Diarize-0.9B-MLX-fp16

## Resumen

MOSS-Transcribe-Diarize 0.9B es un modelo de comprensión de audio de extremo a extremo desarrollado por OpenMOSS (con esta versión empaquetada por AMAImediacom en formato MLX fp16) que unifica transcripción automática de voz (ASR) y diarización de hablantes en una sola pasada. Con 908,5 millones de parámetros, convierte grabaciones largas de audio o vídeo en transcripciones con marcas temporales y etiquetas anónimas de hablante (`[S01]`, `[S02]`, etc.), evitando la clásica concatenación de sistemas ASR y diarización independientes.

El modelo destaca por su capacidad de procesar en una única inferencia grabaciones de hasta 90 minutos, soportar más de 50 idiomas y aceptar instrucciones personalizadas (hotwords) para términos de dominio específico. Su relevancia actual se debe a que ganó el primer puesto en el 2nd MLC-SLM Challenge en INTERSPEECH 2026, compitiendo en 14 idiomas, lo que lo posiciona como una referencia puntera para tareas de transcripción larga multihablante.

La ficha describe la variante MLX fp16 publicada por AMAImediacom, orientada a Apple Silicon, aunque el modelo original está disponible en el repositorio OpenMOSS-Team/MOSS-Transcribe-Diarize.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (código remoto personalizado, requiere `trust_remote_code=True`); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 908.513.280 (≈0,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en formato de tokens; la model card indica inferencia en una pasada sobre audio de hasta 90 minutos |
| Tipos de cuantizacion | Esta variante: fp16 (formato MLX); no se especifican otras cuantizaciones en la información disponible |
| Idiomas soportados | Metadatos Hub: en, zh; la model card declara soporte para más de 50 idiomas (incluyendo los 14 del MLC-SLM Challenge: inglés, francés, alemán, italiano, portugués, español, japonés, coreano, ruso, tailandés, vietnamita, tagalo, urdu y turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variante MLX fp16); tamaño del repositorio 1,8 GB |

## Arquitectura y entrenamiento

El modelo es un modelo audio-texto multitarea de tipo generativo ("encoder-decoder" o "audio-text-to-text", según los tags, con "encoder-decoder" no confirmado en la información proporcionada). La model card menciona una figura de arquitectura (`Model_Architecture.png`) pero no detalla la composición exacta de capas, codificador de audio o los datos de entrenamiento empleados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO.

La innovación técnica principal es la unificación en una sola pasada de transcripción y diarización, con generación de marcas temporales y etiquetas de hablante consistentes, además de la emisión de anotaciones de eventos acústicos opcionales. También admite "promptable generation" mediante instrucciones personalizadas y hotwords para vocabulario de dominio. El repositorio incluye el código remoto necesario para cargar el modelo con Transformers (`trust_remote_code=True`) y sugiere despliegue con vLLM y SGLang, aunque esta variante concreta está en formato MLX para Apple Silicon.

## Capacidades

- Transcripción de audio y vídeo de forma larga (long-form) con marcas temporales, en una sola pasada de hasta 90 minutos.
- Diarización de hablantes con etiquetas anónimas (`[S01]`, `[S02]`, ...) integrada en la transcripción.
- Generación guiada por prompt: instrucciones de transcripción personalizadas y hotwords para términos específicos de dominio.
- Anotaciones de eventos acústicos (event awareness) para enriquecer la transcripción.
- Soporte multilingüe declarado de más de 50 idiomas, con metadatos de inglés y chino en el Hub.
- Procesamiento conjunto ASR + diarización + timestamps, sin pipeline externo de segmentación ni separación de hablantes.
- Generación de subtítulos (la model card incluye una aplicación web de subtítulos con interfaz en chino simplificado e inglés).
- Salida en formato de transcripción compacto "speaker-aware", apto para sistemas downstream.
- Compatible con despliegue en vLLM y SGLang (según la model card), además de la variante MLX para Apple Silicon.

## Casos de uso

- **Actas de reuniones y consejos**: el modelo transcribe y etiqueta a cada interviniente en una sola pasada sobre grabaciones de hasta 90 minutos, produciendo un texto con marcas de tiempo y hablante listo para alimentar un sistema de resumen automático o de búsqueda documental.
- **Grabaciones de atención al cliente y call centers**: permite convertir llamadas en transcripciones estructuradas con separación de agente y cliente, lo que facilita el análisis de calidad, compliance y minería de conversaciones sin desplegar un sistema de diarización aparte.
- **Podcasts, entrevistas y contenido audiovisual**: genera transcripciones con timestamps y hablantes para subtitulado, indexación SEO, búsqueda por palabra clave y generación de notas de episodio, con soporte de hotwords para nombres propios y marcas.
- **Actas de conferencias y ponencias**: transcripción de charlas o seminarios largos con múltiples oradores, útil para generar resúmenes, subtítulos y traducción posterior a otros idiomas.
- **Subtitulado y localización audiovisual**: la combinación de marcas temporales y diarización permite producir subtítulos alineados con hablantes, apropiados para pipelines de doblaje y distribución internacional (la model card lo asocia a la plataforma NOESIS de doblaje).
- **Transcripción de investigación cualitativa**: entrevistas, grupos focales y diarios de audio pueden convertirse en texto etiquetado por participante, reduciendo la carga manual en estudios con horas de grabación.
- **Análisis de contenido en archivos y medios**: procesamiento de archivos de noticias, programas de radio o vídeos de archivo para crear bases de datos consultables con información de quién habló, cuándo y de qué, gracias a los eventos acústicos y a los más de 50 idiomas soportados.

## Benchmarks y rendimiento

La model card incluye evaluación con tres métricas objetivas: CER (Character Error Rate), cpCER (concatenated minimum-permutation Character Error Rate) y Delta-cp; en todas, menor es mejor. La tabla original está incompleta en la información proporcionada (se corta antes de mostrar los valores), por lo que no se exponen los resultados numéricos.

No se han publicado resultados de benchmarks numéricos completos en la información disponible. Como dato cualitativo, el modelo ganó el primer puesto en el 2nd MLC-SLM Challenge en INTERSPEECH 2026 abarcando 14 idiomas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no se proporciona en la información disponible. Como referencia orientativa para un modelo de 0,9B en fp16, los pesos ocupan aproximadamente 1,8 GB, a los que hay que sumar la memoria del codificador de audio y del estado de inferencia; las cifras concretas dependen de la implementación.
- **GPU recomendadas**: no disponibles en la información proporcionada. El modelo declara compatibilidad con vLLM y SGLang, lo que permite ejecutarlo en GPUs de datacenter (A100, H100, etc. serían razonables, aunque no se confirma).
- **Variante MLX para Apple Silicon**: esta versión concreta (MLX fp16) está orientada a hardware Apple Silicon, ideal para Mac con memoria unificada; no se especifican modelos concretos.
- **¿Cabe en GPU de consumo?** Muy probablemente sí para modelos de 0,9B en fp16 en GPUs de 6-8 GB o superior, pero no se confirma en la información proporcionada.
- **Opciones de despliegue**: vLLM y SGLang (según la model card), Transformers con `trust_remote_code=True`, y MLX en esta variante. llama.cpp/Ollama no están mencionados en la información disponible.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks ni de comparación explícita con modelos alternativos en la información proporcionada. La propia model card incluye una tabla comparativa con métricas CER/cpCER/Delta-cp, pero los valores están incompletos. Se menciona el 2nd MLC-SLM Challenge como marco comparativo (14 idiomas), sin detallar los resultados de los rivales.

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-Transcribe-Diarize 0.9B | 908,5M | Hasta 90 min en una pasada | Apache 2.0 | Hugging Face (OpenMOSS y AMAImediacom MLX) |
| Alternativas de ASR+diarización end-to-end | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos específicos de alucinación; conviene validar el modelo en dominios propios antes de producción.
- Aunque se declara soporte de más de 50 idiomas, los metadatos oficiales del Hub solo listan inglés y chino; conviene verificar el rendimiento en cada idioma de interés con datos propios.
- La inferencia en una sola pasada de audio de hasta 90 minutos implica un requisito de memoria no detallado; grabaciones más largas podrían requerir segmentación manual, extremo no confirmado.
- Es necesario `trust_remote_code=True` (custom_code), lo que implica ejecutar código remoto del autor; hay que auditar el código antes de usarlo en producción.
- Esta variante concreta es MLX fp16 y está pensada para Apple Silicon; para GPUs CUDA u otros entornos conviene recurrir al repositorio original OpenMOSS-Team/MOSS-Transcribe-Diarize.
- La licencia Apache 2.0 permite uso comercial con obligaciones de atribución; no se mencionan restricciones adicionales.
- La variante está publicada por AMAImediacom (no por el autor original), con 0 descargas y 0 likes en el momento de la consulta; conviene verificar que los pesos coinciden con el modelo original.
- Los datos de rendimiento publicados (CER, cpCER, Delta-cp) están incompletos en la información proporcionada; no se pueden usar como referencia sin consultar la model card completa.

## Enlaces

- Modelo en Hugging Face (variante AMAImediacom MLX fp16): https://huggingface.co/AMAImediacom/MOSS-Transcribe-Diarize-0.9B-MLX-fp16
- Modelo original en Hugging Face (OpenMOSS-Team): https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Repositorio GitHub: https://github.com/OpenMOSS/MOSS-Transcribe-Diarize
- Paper arXiv: https://arxiv.org/abs/2601.01554
- Plataforma NOESIS / AMAImedia: https://www.amaimedia.com
- Perfil del autor en X: https://x.com/AMAImediacom
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/AMAImediacom
- MLC-SLM Challenge (INTERSPEECH 2026): https://www.nexdata.ai/competition/mlc-slm
