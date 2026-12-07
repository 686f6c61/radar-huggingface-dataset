# loom-ai-org/conformer-ctc-small-loom

## Resumen

Conformer-CTC Small (en) es un modelo de reconocimiento automático del habla (ASR) en inglés, exportado al formato GGUF propietario de loom.cpp a partir del modelo original de NVIDIA NeMo `nvidia/stt_en_conformer_ctc_small`. Lo desarrolla y publica el colectivo loom-ai-org, y su función es ofrecer inferencia ASR autocontenida dentro del ecosistema loom.cpp / loom-py, con el grafo, el tokenizador y el script de decodificación embebidos en un único fichero GGUF. Los pesos son idénticos a los del modelo base; el trabajo del autor es exclusivamente de empaquetado y definición del driver de inferencia.

El modelo resuelve el problema de desplegar ASR de forma ligera y portable: con 14,9 millones de parámetros y un repositorio de 0,5 GB, está pensado para transcripción de voz en inglés en entornos donde no se quiere depender del stack completo de NeMo. La arquitectura es un Conformer con cabecera CTC, una combinación habitual de convoluciones y atención para capturar dependencias locales y globales en la señal de audio.

Es relevante ahora por dos motivos: el formato GGUF autocontenido permite ejecutar el modelo con una sola dependencia de Python (`loom-py-rt`) y sin el resto de infraestructura de NeMo, y la API incluye decodificación en streaming con actualizaciones incrementales del texto. La licencia CC-BY-4.0, heredada del modelo base, permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera CTC (encoder convolucional + atención) |
| Parametros totales | 14.929.844 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no documentada en la información disponible) |
| Tipos de cuantizacion | no disponible (el repo distribuye un único GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (fichero `conformer-ctc-small.gguf`), exportado desde safetensors del modelo base |
| Modelo base | nvidia/stt_en_conformer_ctc_small |
| Entrada de audio | mono, float, 16 kHz |
| Salida | texto transcrito con marcas de tiempo opcionales |
| Librería de ejecución | loom-py-rt (PyPI), motor loom.cpp |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo original de NVIDIA NeMo: un Conformer-CTC, es decir, un encoder Conformer (bloques que intercalan módulos de atención multi-cabeza con convoluciones depthwise y conexiones feed-forward) seguido de una capa de clasificación CTC. La decodificación CTC evita el modelo de lenguaje externo y permite alinear la salida con el audio de forma directa, lo que simplifica el pipeline y favorece la latencia baja.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO; estos datos pertenecen al modelo base y no se reproducen en la información disponible. La innovación técnica de esta publicación no está en el modelo en sí, sino en el empaquetado: el GGUF es autocontenido e incluye las topologías de grafo, el tokenizador y el script de driver, de modo que el motor loom.cpp puede ejecutarlo sin código específico por modelo. La API de alto nivel `model.speech2text.infer` aplica automáticamente el ventaneo, el muestreo y el ensamblado necesarios, y la variante `stream()` permite alimentar audio por fragmentos y leer la transcripción a medida que crece.

## Capacidades

- Transcripción de voz a texto en inglés sobre audio mono a 16 kHz.
- Decodificación CTC sin modelo de lenguaje externo, con salida directa de texto.
- Marcas de tiempo opcionales: el modelo no emite tokens de timestamp, por lo que `segments` devuelve un único tramo que cubre todo el clip y `result.timestamped` es `False`.
- Streaming en tiempo real: `stream.push()` acepta fragmentos de audio y devuelve actualizaciones incrementales; `update.revised` indica si el texto previo ha cambiado y `finish()` decodifica el resto.
- Ejecución mediante una única dependencia (`loom-py-rt[hub]>=1.0.0`), sin stack NeMo.
- Acceso al driver embebido mediante `model.infer(...)` y `model.driver_source` para ajustar parámetros no expuestos en la API de alto nivel.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de salida ni modo thinking; es un modelo ASR puro.
- Multilingüismo: únicamente inglés; no acepta argumento `language=` (se ignora con aviso).

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio mono a 16 kHz en texto con una dependencia mínima, adecuado para integrarlo en herramientas internas de documentación sin desplegar NeMo.
- Subtitulado en directo de emisiones en inglés: la API `stream()` permite alimentar fragmentos de un segundo y mostrar la transcripción a medida que se genera, con la salvedad de que las marcas de tiempo no son fiables al no emitir tokens de timestamp.
- Búsqueda sobre archivos de audio: transcribir lotes de grabaciones y indexar el texto resultante en un motor de búsqueda; el tamaño reducido (14,9 M de parámetros) permite procesar volúmenes altos en CPU.
- Asistentes de voz locales: al ejecutarse con loom.cpp y un GGUF único, encaja en dispositivos con recursos limitados donde no cabe un ASR de mayor tamaño.
- Prototipado rápido de pipelines ASR: la instalación con `pip install` y la carga con `from_pretrained` permiten validar una idea en minutos antes de invertir en un modelo mayor.
- Preprocesado de datos para entrenamiento: transcribir corpus de audio en inglés para generar pares texto-audio o para anotación semiautomática, dado el bajo coste computacional por hora de audio.
- Evaluación comparativa de motores de inferencia: al ser un export de un modelo NeMo conocido, sirve para medir el rendimiento de loom.cpp frente a NeMo en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 14,9 M de parámetros en el GGUF de 0,5 GB, el modelo cabe holgadamente en cualquier GPU consumer, aunque no se detalla el desglose exacto de memoria en la información disponible.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; también es viable en CPU, dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; el cuello de botella será el preprocesado de audio, no los pesos.
- Opciones de despliegue: loom.cpp a través de `loom-py-rt` (PyPI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| conformer-ctc-small-loom | 14,9 M | no disponible | en | cc-by-4.0 | GGUF (loom.cpp) |
| nvidia/stt_en_conformer_ctc_small | no disponible en la información | no disponible | en | cc-by-4.0 (heredada) | NeMo (.nemo) |
| Otros ASR pequeños (p. ej. Whisper tiny) | no disponible en la información | no disponible | multilingüe | no disponible | safetensors, GGUF |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas de WER ni de latencia para este export, y los resultados de búsqueda web no aportan información sobre modelos ASR comparables.

## Limitaciones y advertencias

- Solo inglés: no admite otros idiomas y el argumento `language=` se ignora con un aviso.
- Sin marcas de tiempo reales: el modelo no emite tokens de timestamp, por lo que `result.timestamped` es `False` y los segmentos devueltos no reflejan fronteras elegidas por el modelo; no deben usarse como límites fiables en producción.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en audio con ruido, acentos no vistos o solapamiento de hablantes; no se documentan evaluaciones de robustez.
- Sesgos: no se dispone de información sobre la composición del dataset de entrenamiento ni sobre sesgos demográficos o dialectales del modelo base.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar la atribución a NVIDIA y a loom-ai-org.
- Dependencia del ecosistema loom: la ejecución requiere `loom-py-rt` y el motor loom.cpp; no hay rutas de despliegue documentadas para otros runtimes.
- Madurez: 58 descargas y 0 likes en el momento de la consulta, con última actualización en diciembre de 2026; conviene validar el comportamiento en el caso de uso concreto antes de llevarlo a producción.
- El repositorio distribuye un único GGUF sin variantes de cuantización documentadas, lo que limita el ajuste fino entre calidad y memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/conformer-ctc-small-loom
- Modelo base: https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
