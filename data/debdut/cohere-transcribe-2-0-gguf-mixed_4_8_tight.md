# debdut/cohere-transcribe-2.0-gguf-mixed_4_8_tight

## Resumen

`debdut/cohere-transcribe-2.0-gguf-mixed_4_8_tight` es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0`, publicada por el usuario debdut en el Hub de Hugging Face. La conversión emplea una cuantización mixta identificada como `mixed_4_8_tight` y declara la arquitectura `cohere_v2`, pensada para ejecutarse con runtimes compatibles con GGML, como `transcribe.cpp`.

El artefacto contiene 2.125.937.680 parámetros y ocupa 1,5 GB en el repositorio, con un fichero GGUF principal de 1450,1 MB y 1650 tensores distribuidos en tres tipos de precisión (983 en F32, 355 en Q8_0 y 312 en Q4_K). El modelo original cubre 14 idiomas más detección automática y procesa audio de entrada mediante un frontend log-mel de 16 kHz y 128 bins integrado en el propio grafo.

Su relevancia práctica radica en que permite ejecutar localmente un modelo ASR multilingüe de tamaño medio sin depender de frameworks de Python pesados, a través de runtimes C/C++ basados en GGML. No obstante, el repositorio no incluye información sobre licencia, benchmarks ni detalles de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (transformer codificador-decodificador para ASR, según la model card) |
| Parámetros totales | 2.125.937.680 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta `mixed_4_8_tight`: tensores F32 (983), Q8_0 (355), Q4_K (312) |
| Idiomas soportados | 14 + auto-detección: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh, más `unklang` |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `cohere-transcribe-2.0-mixed_4_8_tight.gguf`, 1450,1 MB) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `cohere_v2` y detalla que el modelo integra un frontend de audio log-mel de 16 kHz con 128 bins, `n_fft=512`, ventana de 400 muestras, salto de 160 y preénfasis de 0,97. El tokenizador es un vocabulario BPE de 16.384 tokens con tokens especiales de control como los correspondientes a modo verbatim, modo clean, puntuación y capitalización (`pnc`) y detección de idioma automática (`unklang`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF o DPO, ni sobre innovaciones técnicas concretas del modelo original. La conversión a GGUF conserva los pesos en precisión mixta: la mayoría de tensores permanecen en F32 (983 de 1650), mientras que una parte se cuantiza a Q8_0 y Q4_K, lo que explica que el fichero final pese 1,45 GB pese a declarar más de 2.100 millones de parámetros.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática del idioma de entrada (`unklang`).
- Control del formato de salida mediante tokens especiales: modo verbatim frente a modo clean, y puntuación y capitalización activadas o desactivadas (`pnc`).
- Procesamiento de audio a 16 kHz con extracción log-mel integrada en el propio modelo, sin necesidad de un extractor externo.
- Ejecución local en runtimes GGML compatibles con `cohere_v2` (por ejemplo, `transcribe.cpp`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y llamadas en local: el modelo procesa audio a 16 kHz con detección automática de idioma, lo que permite transcribir conversaciones multilingües sin enviar audio a servicios en la nube.
- Subtitulado de vídeo en varios idiomas: con el modo `pnc` activado se obtiene texto con puntuación y mayúsculas, adecuado para generar subtítulos en español, inglés, francés o alemán desde una única instalación.
- Dictado y accesibilidad en aplicaciones de escritorio: al ejecutarse sobre un fichero GGUF de 1,45 GB mediante un runtime C/C++, puede integrarse en herramientas nativas sin dependencias de Python.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones (pódcast, entrevistas, notas de voz) para alimentar un motor de búsqueda textual o un sistema RAG.
- Atención al cliente con transcripción previa: conversión de llamadas grabadas a texto en el idioma del cliente (14 idiomas soportados) antes de pasarlas a un sistema de análisis o clasificación.
- Investigación en ASR multilingüe: el formato GGUF y la inspección de tensores con la librería `gguf` de Python facilitan experimentos de cuantización y comparación de precisión entre configuraciones (F32, Q8_0, Q4_K).
- Pipelines de transcripción en entornos con recursos limitados: el tamaño reducido frente al modelo original en precisión completa permite desplegar ASR en servidores sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para cargar el fichero GGUF de 1450,1 MB, más el margen del runtime y del búfer de audio.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el modelo es lo bastante pequeño para ejecutarse en GPU de gama media y baja.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas como RTX 3060, RTX 4060 o superiores, y previsiblemente en iGPU con memoria unificada suficiente.
- Opciones de despliegue: runtimes GGML compatibles con la arquitectura `cohere_v2`, en particular `transcribe.cpp`; también es posible inspeccionar los tensores con la librería `gguf` de Python. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `debdut/cohere-transcribe-2.0-gguf-mixed_4_8_tight` | 2.125.937.680 | no disponible | 14 + auto | no disponible | GGUF |
| `CohereLabs/cohere-transcribe-2.0` (modelo base) | no disponible en la información proporcionada | no disponible | 14 + auto (según la conversión) | no disponible | no disponible |
| Whisper large-v3 (referencia de la categoría) | 1.550 millones | 30 s de audio por ventana | ~99 idiomas | MIT | safetensors, GGUF, etc. |

La comparación con Whisper large-v3 se incluye como referencia de la categoría ASR, pero los datos de este modelo no proceden de la información proporcionada en esta búsqueda y deben verificarse antes de usarse en producción. No se dispone de datos de benchmarks que permitan comparar la precisión de esta conversión con alternativas.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, por lo que no puede confirmarse si el uso comercial está permitido; conviene consultar la licencia del modelo base `CohereLabs/cohere-transcribe-2.0` antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en menos de un minuto de diferencia; no hay evidencia de validación por parte de la comunidad.
- La cuantización mixta `mixed_4_8_tight` (con tensores Q4_K y Q8_0) puede degradar la precisión de transcripción respecto al modelo original en precisión completa; no se han publicado métricas que lo cuantifiquen.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en audio con ruido, música o solapamiento de hablantes.
- La longitud de contexto y la duración máxima de audio procesable no están indicadas.
- El soporte de ejecución depende de runtimes específicos compatibles con `cohere_v2` (como `transcribe.cpp`), con un ecosistema mucho menor que el de llama.cpp u Ollama.
- La model card incluye un comando de descarga que apunta a un endpoint local (`127.0.0.1:8080`) y a un repositorio `local/...`, lo que sugiere que la conversión se generó en un entorno privado y no se ha probado su descarga desde el Hub público.

## Enlaces

- Repositorio GGUF: https://huggingface.co/debdut/cohere-transcribe-2.0-gguf-mixed_4_8_tight
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime `transcribe.cpp`: no disponible (no se proporciona URL en la información)
- Paper, blog o demo: no disponibles
