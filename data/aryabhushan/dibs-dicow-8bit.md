# aryabhushan/dibs-dicow-8bit

## Resumen

DiCoW v3.3 (8 bits para MLX) es una conversión del modelo BUT-FIT/DiCoW_v3_3, un sistema de reconocimiento automático del habla (ASR) condicionado por diarización y orientado a un hablante objetivo. Lo desarrolla originalmente el grupo BUT Speech@FIT (Alexander Polok y colaboradores) y esta versión concreta la publica Arya Bhushan para la aplicación Dibs, convertida de PyTorch de 32 bits a MLX y cuantizada a 8 bits. El modelo resuelve un problema específico: transcribir únicamente las palabras de un hablante concreto cuando se le proporciona información de quién habla en cada momento (segmentación de hablantes), algo que un Whisper estándar no permite de forma nativa.

La arquitectura subyace sobre Whisper large-v3-turbo (MIT, OpenAI), del que hereda el encoder-decoder y los filtros mel, y añade condicionamiento por diarización. Esta versión MLX incluye los filtros mel como tensor `mel_filters` y cuantiza capas lineales y embeddings a 8 bits en grupos de 64, dejando el resto en 16 bits. El repositorio ocupa 0,9 GB y declara 233.960.208 parámetros de pesos completos en los metadatos del Hub.

Es relevante para desarrolladores que trabajan en ecosistema Apple (MLX / MLX Swift) y necesitan ASR de hablante objetivo en local, sin depender de PyTorch. No es un modelo de propósito general: no carga en transformers ni en mlx-whisper y está pensado para integrarse con el código propio de la app Dibs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo con condicionamiento por diarizacion (DiCoW); encoder-decoder transformer |
| Parametros totales | 233.960.208 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en capas lineales y embeddings (grupos de 64); resto en 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base DiCoW v3.3 es una variante de Whisper large-v3-turbo condicionada por diarización: recibe como entrada el audio y una indicación de qué hablante habla en cada segmento, y genera la transcripción atribuida al hablante objetivo. La innovación principal es ese condicionamiento (DiCoW: Diarization-conditioned Whisper), descrito en los trabajos de Polok et al. (SE-DiCoW, arXiv:2601.19194, y el artículo en Computer Speech & Language, 2026). La arquitectura concreta de capas, dimensión y número de cabezas no se detalla en la información disponible.

Esta versión concreta no ha sido reentrenada: solo se han convertido los pesos de PyTorch de 32 bits a MLX, se han incluido los filtros mel de Whisper como `mel_filters`, se han cuantizado capas lineales y embeddings a 8 bits en grupos de 64 y se ha añadido una entrada `quantization` en `config.json`, eliminando las referencias al código Python original. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés.
- Transcripción de hablante objetivo: dado un audio y una indicación de diarización (quién habla cuándo), transcribe solo las palabras del hablante seleccionado.
- Integración con ecosistema Apple mediante MLX y MLX Swift (uso previsto en la app Dibs).
- Procesamiento de audio con filtros mel de Whisper incluidos en el propio modelo.
- No soporta tool calling ni function calling (no disponible / no aplica).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio generativo; es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones con atribución de hablante: el modelo recibe la diarización de la reunión y genera la transcripción de cada participante por separado, evitando mezclar intervenciones.
- Subtitulado de entrevistas y podcasts: al conocer los turnos de palabra, se transcribe únicamente al entrevistado o al presentador según se necesite, útil para edición posterior.
- Actas y notas de reuniones en apps nativas de macOS/iOS: al estar en MLX, puede ejecutarse en local dentro de la app Dibs sin depender de servidores.
- Análisis de llamadas de atención al cliente: transcribir solo la voz del agente o del cliente para auditar guiones y cumplimiento, usando la diarización previa.
- Investigación en lingüística y ciencias sociales: extraer el discurso de un participante concreto en corpus con múltiples hablantes para análisis de contenido.
- Accesibilidad y documentación de clases o charlas: transcribir al ponente principal a partir de la segmentación de hablantes, generando apuntes limpios sin ruido de preguntas del público.
- Pipelines de transcripción en dispositivos Apple: al ser un modelo MLX cuantizado a 8 bits y de 0,9 GB, encaja en flujos locales con requisitos de privacidad, sin enviar audio a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo pesa 0,9 GB; con cuantización a 8 bits en lineales y embeddings y 16 bits en el resto, la huella de memoria es del orden de 1 GB o algo superior durante la inferencia.
- GPU recomendadas: no disponible. Al ser MLX, está orientado a silicio Apple (M1/M2/M3/M4 y posteriores) en macOS; no se especifican modelos de GPU NVIDIA.
- ¿Cabe en GPU de consumo? Sí, por tamaño (menos de 1 GB de pesos), en equipos Apple Silicon; no se detalla compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: MLX y MLX Swift (código propio de la app Dibs). No carga en transformers ni en mlx-whisper.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| aryabhushan/dibs-dicow-8bit | 233.960.208 | no disponible | en | CC BY 4.0 | ASR de hablante objetivo, MLX 8 bits |
| BUT-FIT/DiCoW_v3_3 | no disponible | no disponible | en | CC BY 4.0 | Modelo base original en PyTorch |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | multilingue | MIT | ASR general, sin condicionamiento por hablante |

## Limitaciones y advertencias

- Solo admite inglés; no cubre otros idiomas.
- Requiere información de diarización (quién habla cuándo) para funcionar como ASR de hablante objetivo; sin ella no cumple su función principal.
- No es un modelo de propósito general: no carga en transformers ni en mlx-whisper, y está pensado para el código MLX Swift de la app Dibs.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos ASR, especialmente con audio ruidoso o solapamiento de hablantes.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Whisper large-v3-turbo, puede heredar sus sesgos de entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución; además, el modelo base Whisper large-v3-turbo es MIT, por lo que conviene conservar ambas atribuciones.
- Esta versión no fue entrenada de nuevo ni revisada por los autores originales; la conversión y cuantización las realizó Arya Bhushan.
- La cuantización a 8 bits puede introducir una ligera degradación de precisión frente al modelo original de 32 bits, aunque no se han publicado métricas que lo cuantifiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aryabhushan/dibs-dicow-8bit
- Modelo base: https://huggingface.co/BUT-FIT/DiCoW_v3_3
- Repositorio BUT Speech@FIT: https://github.com/BUTSpeechFIT
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper SE-DiCoW: arXiv:2601.19194
- Paper DiCoW (Computer Speech & Language, 2026): doi 10.1016/j.csl.2025.101841
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Autor de la conversión: https://aryabhushan.com
