# loom-ai-org/citrinet-1024-loom

## Resumen

Citrinet-1024 (en) es una exportación del modelo de reconocimiento automático del habla (ASR) `nvidia/stt_en_citrinet_1024_gamma_0_25` de NVIDIA NeMo al formato GGUF propietario del runtime loom.cpp. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son idénticos a los del modelo original de NVIDIA y el trabajo del autor (`loom-ai-org`) consiste en empaquetar la topología de grafo, el tokenizador y el script de control dentro de un único fichero GGUF autodescriptivo generado con loom-exporter.

El modelo resuelve transcripción de voz a texto en inglés mediante CTC (Connectionist Temporal Classification) sobre una arquitectura Citrinet, una variante de convolución 1D con subsampling que NVIDIA diseñó para ASR eficiente. Con 141.117.426 parámetros y un repositorio de 1,7 GB, está pensado para despliegue ligero en CPU o GPU modesta a través del ecosistema loom-py, no para competición en benchmarks de precisión absoluta.

Su relevancia actual es acotada pero específica: permite ejecutar un ASR inglés maduro y probado dentro del runtime loom.cpp con una API Python unificada (`loom-py-rt`), incluyendo decodificación en streaming y gestión automática de ventanas de audio. Es útil para quien ya use loom.cpp para otros modelos y quiera añadir transcripción sin introducir un stack distinto (NeMo, Whisper.cpp, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Citrinet (convolucional 1D con subsampling, decodificacion CTC) |
| Parametros totales | 141.117.426 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio por ventanas, no texto) |
| Tipos de cuantizacion | no disponible (el repo distribuye un unico GGUF sin especificar precision) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (`citrinet-1024.gguf`) |

## Arquitectura y entrenamiento

Citrinet es una arquitectura convolucional para ASR propuesta por NVIDIA dentro de NeMo. Sustituye la recurrencia de los modelos tipo QuartzNet/Jasper por convoluciones 1D con strides de subsampling, lo que reduce la longitud de la secuencia antes de las capas profundas y acelera la inferencia manteniendo precisión competitiva. El sufijo `1024` indica el número de canales en las capas principales y `gamma_0_25` hace referencia al factor de compresión de canales aplicado en el modelo original. La salida se decodifica con CTC, sin atención ni decodificador autorregresivo.

Esta exportación concreta no aporta información sobre el dataset de entrenamiento, el número de tokens de audio, ni si hubo ajuste fino adicional. Los pesos son los del modelo base de NVIDIA, sin modificar; el autor solo cambia el contenedor y el formato de serialización. La innovación técnica relevante aquí no está en el modelo sino en el empaquetado: el GGUF incluye topologías de grafo, tokenizador y driver, de modo que `model.infer(...)` puede ejecutarse sin código específico por modelo en el lado del usuario.

## Capacidades

- Transcripción de voz a texto en inglés con salida CTC.
- Procesamiento de audio mono en formato float a 16 kHz (requisito explícito de la API).
- Decodificación en streaming: el método `stream()` permite empujar audio por fragmentos y leer la transcripción incremental; `update.revised` indica si se reescribió texto previo.
- Gestión automática de ventanas, muestreo y ensamblado en la API de alto nivel `speech2text.infer`.
- No emite tokens de timestamp: `result.segments` devuelve un único tramo que cubre todo el clip y `result.timestamped` es `False`.
- No acepta argumento de idioma: el decodificador solo opera en inglés y cualquier `language=` se ignora con aviso.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Sin capacidades de visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo procesa audio de 16 kHz y devuelve texto plano; encaja en pipelines donde ya se usa loom.cpp y no se quiere añadir NeMo o Whisper.cpp como dependencia separada.
- Subtitulado por lotes de contenido en inglés: al no emitir timestamps, se usaría para generar el texto y un alineador externo (p. ej. forced alignment) para los tiempos por palabra; útil para podcasts o vídeos donde el coste por hora de audio importa.
- Dictado en aplicaciones de escritorio: con 141 M de parámetros y 1,7 GB de repo, es viable en CPU; la API de streaming permite mostrar la transcripción según se habla.
- Transcripción en vivo de llamadas o soporte telefónico en inglés: `stream.push()` acepta fragmentos de un segundo y devuelve deltas, lo que permite mostrar texto incremental en una interfaz sin esperar al final de la llamada.
- Indexación y búsqueda de archivos de audio: transcripción previa de un corpus en inglés para alimentar un motor de búsqueda textual o un sistema RAG sobre grabaciones.
- Preprocesado en pipelines de datos: convertir audio a texto como paso intermedio antes de análisis de sentimiento, resumen o clasificación, aprovechando la API unificada de loom-py.
- Prototipado y evaluación de ASR: al ser una exportación fiel del modelo de NVIDIA, sirve para comparar el rendimiento del runtime loom.cpp frente a NeMo sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, MMLU, HumanEval ni ninguna otra métrica, y la búsqueda web no devuelve datos del modelo. No se deben asumir cifras del modelo original de NVIDIA sin verificarlas en su propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 141 M de parámetros en FP32 serían unos 0,56 GB de pesos, y en FP16 unos 0,28 GB. El repo ocupa 1,7 GB, lo que sugiere que el GGUF puede incluir metadatos y pesos en una precisión mayor o sin comprimir; conviene inspeccionar el fichero antes de dimensionar.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre debería bastar; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo tendrían sentido si se comparten con otras cargas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GTX/RTX con 2-4 GB libres, y probablemente en CPU sin GPU.
- Opciones de despliegue: `loom-py-rt` (PyPI, `pip install -U "loom-py-rt[hub]>=1.0.0"`) sobre el runtime loom.cpp. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato GGUF aquí es específico de loom.cpp.
- Latencia y throughput: no disponibles. Al ser una arquitectura convolucional CTC sin decodificador autorregresivo, la latencia esperada es baja en relación con modelos seq2seq, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Runtime |
|---|---|---|---|---|---|
| Citrinet-1024 loom (este) | 141 M | ventanas gestionadas por la API | en | cc-by-4.0 | loom.cpp / loom-py |
| nvidia/stt_en_citrinet_1024_gamma_0_25 | 141 M | idéntico (mismo modelo) | en | cc-by-4.0 | NeMo |
| Whisper (variantes small/base) | 39 M - 244 M | 30 s por ventana | multilingüe | MIT | whisper.cpp, faster-whisper, etc. |
| wav2vec 2.0 base | ~95 M | audio variable | multilingüe (según checkpoint) | MIT / Apache-2.0 según checkpoint | fairseq, transformers |

La comparación directa más honesta es contra el propio modelo de NVIDIA: los pesos son los mismos, así que la diferencia está en el runtime y en la ergonomía de la API, no en la calidad de transcripción. Frente a Whisper, Citrinet-1024 ofrece menor tamaño y una arquitectura CTC más simple, pero carece de timestamps nativos y de multilingüismo.

## Limitaciones y advertencias

- Solo inglés: no admite otros idiomas y el parámetro `language=` se ignora con aviso.
- Sin timestamps: `result.timestamped` es `False` y `segments` devuelve un único tramo; no usar los límites de segmento como fronteras reales elegidas por el modelo.
- Riesgo de alucinación y errores en audio ruidoso, con acentos no nativos o con solapamiento de hablantes; es un comportamiento esperable en CTC sin modelo de lenguaje externo, pero no hay métricas publicadas para cuantificarlo.
- Sesgos: no documentados. Al ser un modelo entrenado por NVIDIA sobre corpus no especificados en esta ficha, pueden existir sesgos de dominio y de variedad dialectal del inglés.
- Licencia cc-by-4.0: permite uso comercial con atribución; hay que conservar la atribución a NVIDIA y al autor de la exportación.
- Dependencia de un runtime propietario: el GGUF es específico de loom.cpp y no es portable a llama.cpp, Ollama ni otras herramientas estándar.
- Madurez del ecosistema: `loom-py-rt` requiere versión >=1.0.0 y la API de streaming puede cambiar; el driver embebido es la fuente de verdad de los argumentos aceptados.
- El repo se actualizó por última vez en diciembre de 2026 según los metadatos; verificar que la versión del runtime coincide con la del GGUF antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/citrinet-1024-loom
- Modelo base de NVIDIA: https://huggingface.co/nvidia/stt_en_citrinet_1024_gamma_0_25
- Runtime loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- API Python loom-py: https://github.com/loom-ai-org/loom-py
- Paquete PyPI: https://pypi.org/project/loom-py-rt/
