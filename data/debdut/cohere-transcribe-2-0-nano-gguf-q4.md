# debdut/cohere-transcribe-2.0-nano-gguf-q4

## Resumen

`debdut/cohere-transcribe-2.0-nano-gguf-q4` es una conversión a formato GGUF (cuantización `q4`) del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario `debdut` en el Hub de Hugging Face. Se trata de un modelo especializado en transcripción de audio a texto, no de un modelo de lenguaje generativo generalista: su función es convertir señal de audio en transcripciones con soporte para 14 idiomas más detección automática de idioma.

El artefacto principal es un único fichero `cohere-transcribe-2.0-nano-q4.gguf` de 240,5 MB, con arquitectura `cohere_v2` y 834 tensores (499 en F32 y 335 en Q4_K). Los metadatos del Hub reportan 442.533.392 parámetros en los pesos completos del modelo original. La conversión está pensada para ejecutarse con runtimes compatibles con GGML/`transcribe.cpp`, lo que permite inferencia local en CPU o GPU sin depender de la pila de PyTorch.

Su relevancia radica en que ofrece una vía de despliegue ligera y portable para un modelo ASR multilingüe de tamaño nano, con frontend de audio ya incorporado (log-mel de 16 kHz y 128 bins) y vocabulario BPE embebido de 16.384 tokens, lo que simplifica la integración en aplicaciones de transcripción en local. No obstante, la ficha del repositorio es mínima y no incluye información sobre licencia, benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (modelo de transcripción de audio a texto; arquitectura interna no detallada) |
| Parametros totales | 442.533.392 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo ASR; no se especifica ventana de audio máxima) |
| Tipos de cuantizacion | Q4 (`Q4_K` en 335 tensores; 499 tensores en F32) |
| Idiomas soportados | 14 + autodetección: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh, más `unklang` |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `cohere-transcribe-2.0-nano-q4.gguf`, 240,5 MB) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `cohere_v2` y describe un pipeline de transcripción con frontend de audio integrado: log-mel de 16 kHz con 128 bins, `n_fft=512`, ventana de 400 muestras, salto de 160 y preénfasis de 0,97. El tokenizador es un vocabulario BPE embebido de 16.384 tokens que incluye tokens de control específicos: `verbatim`, `clean`, `pnc` (puntuación y mayúsculas) y `unklang` (detección automática de idioma). Estos tokens sugieren que el modelo permite controlar el estilo de salida (transcripción literal frente a limpia, con o sin puntuación).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá de lo indicado. La conversión a GGUF conserva 499 tensores en F32 (probablemente capas normativas, embeddings o componentes sensibles a la precisión) y cuantiza 335 tensores a Q4_K, lo que reduce el peso a 240,5 MB frente a los 442,5 millones de parámetros del modelo original.

## Capacidades

- Transcripción de audio a texto (speech-to-text) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `unklang`.
- Control del estilo de transcripción mediante tokens especiales: `verbatim` (literal), `clean` (limpia) y `pnc` (puntuación y mayúsculas).
- Procesamiento de audio a 16 kHz con extracción de características log-mel integrada en el propio modelo.
- Ejecución local mediante runtimes GGML/`transcribe.cpp` compatibles con la arquitectura `cohere_v2`.
- No se documentan capacidades de generación de texto libre, razonamiento, código, visión, tool calling ni agentes; el modelo está orientado exclusivamente a ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en local: el modelo puede convertir audio de 16 kHz en texto con puntuación (`pnc`) sin enviar datos a servicios en la nube, gracias a su tamaño reducido (240,5 MB en Q4) y a su ejecución sobre runtimes GGML.
- Subtitulado multilingüe de vídeo: con soporte para 14 idiomas y autodetección (`unklang`), es adecuado para generar subtítulos en contenido con cambios de idioma o material en lenguas minoritarias del conjunto soportado.
- Dictado y notas de voz en aplicaciones de escritorio: el modo `verbatim` permite transcripciones literales para actas o registros legales, mientras que `clean` sirve para notas de uso personal.
- Indexación y búsqueda de archivos de audio: la transcripción local permite alimentar un índice de texto sobre grabaciones históricas sin coste de API ni dependencia de conectividad.
- Atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad y extracción de motivos de contacto, ejecutable en infraestructura propia por su bajo requisito de memoria.
- Prototipado e investigación en ASR: al ser una conversión GGUF de un modelo nano, sirve para experimentar con cuantización Q4_K, comparar calidad frente al modelo original en F32 y validar pipelines de `transcribe.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4 ocupa 240,5 MB; con overhead de runtime y buffers de audio, la huella esperada es inferior a 1 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con al menos 1-2 GB de VRAM libre debería ser suficiente, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna (incluidas integradas) dado el tamaño del fichero; no hay validación publicada.
- Opciones de despliegue: runtimes GGML/`transcribe.cpp` compatibles con la arquitectura `cohere_v2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo ASR es probable que no sean aplicables directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (GGUF Q4) | 442,5 M | no disponible | no disponible | GGUF | Conversión comunitaria de `debdut` |
| CohereLabs/cohere-transcribe-2.0-nano | 442,5 M | no disponible | no disponible | no disponible | Modelo original referenciado |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- La model card no especifica la licencia del modelo original ni de la conversión; no se puede asumir uso comercial sin verificar la licencia de `CohereLabs/cohere-transcribe-2.0-nano`.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo minuto: es una conversión reciente y sin validación comunitaria.
- No hay benchmarks ni evaluación de calidad de la cuantización Q4_K frente al modelo original en F32; la pérdida de precisión en ASR es un riesgo no cuantificado.
- El modelo solo cubre 14 idiomas; no se documenta el rendimiento por idioma ni el comportamiento con acentos, ruido o audio de baja calidad.
- No se indica la duración máxima de audio soportada ni si existe segmentación interna para audios largos.
- Al ser un modelo especializado en ASR, no debe esperarse generación de texto, razonamiento ni otras capacidades de un LLM.
- La ejecución depende de runtimes `transcribe.cpp`/GGML con soporte explícito para `cohere_v2`; la compatibilidad con herramientas estándar como llama.cpp no está confirmada.
- Riesgo de alucinación en transcripciones con audio ininteligible o silencios, comportamiento habitual en modelos ASR y no evaluado en esta conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-gguf-q4
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
