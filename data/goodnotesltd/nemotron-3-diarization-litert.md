# GoodnotesLtd/nemotron-3-diarization-litert

## Resumen

GoodnotesLtd/nemotron-3-diarization-litert es una conversión de primera parte del modelo nvidia/Nemotron-3-Diarization al formato LiteRT (anteriormente TensorFlow Lite), publicada por Goodnotes Ltd para su producto Goodmeet. El modelo original de NVIDIA resuelve la tarea de diarización de hablantes, es decir, segmentar una señal de audio en turnos de habla e identificar qué hablante interviene en cada uno. Esta conversión empaqueta los pesos en FP16 con cómputo en FP32 y un perfil de streaming de 436 filas orientado a escritorio.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de despliegue en el borde (edge) de un modelo de diarización de NVIDIA dentro de una pila de ejecución LiteRT con XNNPACK sobre CPU. Por otro, expone con transparencia un estado de calificación incompleto: el propio autor indica que el candidato no ha superado la matriz L1 del ONNX dinámico original ni la suite L3 completa, y que la publicación se aprobó por separado de las puertas de calificación.

El repositorio ocupa 0,2 GB, cuenta con 335 descargas y no tiene likes en el momento de la consulta. La información disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada; los apartados correspondientes lo indican explícitamente cuando el dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarización de hablantes; arquitectura interna del checkpoint original no detallada en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (perfil de streaming de 436 filas en la conversión LiteRT) |
| Tipos de cuantizacion | pesos FP16 con cómputo FP32 (único formato documentado) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | LiteRT / TFLite (librería litert); el checkpoint original de NVIDIA se distribuye por separado |
| Modelo base | nvidia/Nemotron-3-Diarization (revisión 52a432672732425e4c19765b9fec9b5810e6f4ba) |
| Runtime requerido | LiteRT 2.1.6, XNNPACK CPU, runners inyectados asr-cpp-node ABI 6 |
| Tamaño del repositorio | 0,2 GB |
| Tarea | speaker-diarization |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original nvidia/Nemotron-3-Diarization en la documentación proporcionada. La model card de esta conversión no describe el tipo de red (transformer, SSM, híbrida u otra), el número de parámetros ni la composición del dataset de entrenamiento. Tampoco se documentan fases de RLHF, DPO ni ajuste por preferencias.

Lo que sí está documentado es el proceso de conversión: se trata de una conversión de primera parte a LiteRT con pesos en FP16 y cómputo en FP32, con un perfil de streaming de 436 filas orientado a escritorio. La máscara de atención incorpora una adaptación declarada de int64 a int32 para el runner. El paquete incluye un manifiesto que registra los hashes del checkpoint, la referencia, la implementación y los ficheros. La implementación de referencia del modelo original se encuentra en el repositorio NVIDIA-NeMo/NeMo, en el commit a837f4e588ca778f46e586a8ad1acf5dc9a244a7.

## Capacidades

- Diarización de hablantes: segmentación de audio en turnos e identificación de hablantes.
- Procesamiento en streaming: el perfil de 436 filas está pensado para flujo continuo de audio en escritorio.
- Ejecución en CPU mediante XNNPACK: no requiere GPU para inferencia.
- Integración mediante runners inyectados con ABI 6 de asr-cpp-node.
- Generación de texto: no disponible.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Visión, audio generativo o modo thinking: no disponible (el modelo es específicamente de diarización).

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: el modelo segmenta el audio de una reunión y asigna cada intervención a un hablante, lo que permite generar actas con atribución correcta de declaraciones. Es el caso de uso principal declarado por Goodnotes para Goodmeet.
- Subtitulado con identificación de interlocutor: en la generación de subtítulos para vídeo o podcasts, la diarización permite mostrar el nombre o identificador del hablante junto a cada línea de texto.
- Análisis de llamadas de atención al cliente: separar los turnos de agente y cliente permite calcular tiempos de habla, detectar solapamientos y medir la calidad de la interacción.
- Investigación cualitativa y entrevistas: la diarización automática reduce el trabajo manual de etiquetado en transcripciones de entrevistas semiestructuradas o grupos focales.
- Indexación y búsqueda de archivos de audio: al asociar segmentos a hablantes, se pueden construir índices que permitan buscar «qué dijo cada persona» en archivos largos.
- Despliegue en el borde sin GPU: al ejecutarse sobre LiteRT con XNNPACK en CPU, encaja en aplicaciones de escritorio o dispositivos con recursos limitados donde no hay acelerador dedicado.
- Moderación y cumplimiento en grabaciones: la separación por hablante facilita la revisión de contenido y la aplicación de políticas por participante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona explícitamente que el candidato no ha superado la matriz L1 del ONNX dinámico original ni la suite L3 completa, y remite a los documentos de diagnóstico y evidencia del repositorio Goodmeet (docs/benchmarks/2026-11-26-speaker-litert-diagnosis.md y 2026-11-26-speaker-litert-long-evidence.md) sin incluir cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica de forma directa; el modelo está diseñado para ejecución en CPU con XNNPACK. No se documenta el consumo de memoria.
- GPU recomendadas: no disponibles; el perfil documentado es de CPU en escritorio.
- Compatibilidad con GPU de consumo: no documentada; el runtime declarado es LiteRT 2.1.6 con XNNPACK CPU.
- Opciones de despliegue: LiteRT 2.1.6 con runners inyectados asr-cpp-node ABI 6. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato y tarea.
- Latencia y throughput: no disponibles.
- Tamaño del artefacto: 0,2 GB en el repositorio de Hugging Face.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| GoodnotesLtd/nemotron-3-diarization-litert | Diarización de hablantes | LiteRT / TFLite | openmdw-1.1 | no disponible (perfil streaming 436 filas) | Hugging Face |
| nvidia/Nemotron-3-Diarization | Diarización de hablantes | no disponible en la información proporcionada | openmdw-1.1 (según modelo base) | no disponible | Hugging Face (modelo original) |
| Alternativas de diarización de otros proveedores | Diarización de hablantes | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La comparación más directa es con el checkpoint original de NVIDIA, del que esta conversión deriva; las diferencias documentadas se limitan al formato (LiteRT frente al original) y al perfil de ejecución (CPU con XNNPACK).

## Limitaciones y advertencias

- Calificación incompleta: el autor declara que el candidato no ha superado la matriz L1 del ONNX dinámico original ni la suite L3 completa. No debe tratarse como un artefacto validado al mismo nivel que el modelo original.
- Publicación separada de las puertas de calidad: la model card indica que la publicación se aprobó por separado de las puertas de calificación, lo que implica que el proceso de QA no es equivalente al del checkpoint de NVIDIA.
- Dependencia estricta del runtime: requiere LiteRT 2.1.6, XNNPACK CPU y runners inyectados con ABI 6 de asr-cpp-node; otros entornos no están soportados según la documentación.
- Adaptación de máscara de atención: la conversión aplica una adaptación declarada de int64 a int32 en la máscara de atención, un cambio que puede afectar al comportamiento respecto al modelo original en secuencias largas.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento en castellano u otros idiomas distintos del inglés sin datos adicionales.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de error de diarización; en tareas de diarización, el riesgo principal es la confusión de hablantes con voces similares o en condiciones de ruido, pero no hay cifras publicadas.
- Licencia openmdw-1.1: los términos y atribuciones del modelo original siguen siendo aplicables y deben conservarse; conviene revisar la licencia upstream antes de un uso comercial.
- Ausencia de benchmarks: no hay métricas de DER (diarization error rate) ni de latencia publicadas en la información disponible, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.
- Formato no estándar para el ecosistema LLM: al ser un artefacto LiteRT para diarización, no es compatible con herramientas habituales de inferencia de modelos generativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GoodnotesLtd/nemotron-3-diarization-litert
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Checkpoint fuente (revisión concreta): https://huggingface.co/nvidia/Nemotron-3-Diarization/tree/52a432672732425e4c19765b9fec9b5810e6f4ba
- Implementación de referencia en NeMo: https://github.com/NVIDIA-NeMo/NeMo/tree/a837f4e588ca778f46e586a8ad1acf5dc9a244a7
- Documentación de diagnóstico (referenciada, no enlazada directamente en la model card): docs/benchmarks/2026-11-26-speaker-litert-diagnosis.md
- Documentación de evidencia (referenciada, no enlazada directamente en la model card): docs/benchmarks/2026-11-26-speaker-litert-long-evidence.md
