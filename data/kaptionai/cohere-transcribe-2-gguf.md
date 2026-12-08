# kaptionai/cohere-transcribe-2-GGUF

## Resumen

Cohere Transcribe 2.0 (2B) GGUF es una conversión a formato GGUF del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere y Cohere Labs. Este repositorio concreto es un espejo byte a byte mantenido por kaptionai a partir de la conversión de handy-computer, pensado para su uso en runtimes basados en ggml como transcribe.cpp. No introduce ninguna modificación sobre el modelo original: los pesos son idénticos a los del upstream en la revisión fijada.

El modelo resuelve la transcripción de audio a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) con un tamaño de 2.147.302.279 parámetros, lo que lo sitúa en la gama de 2B. Su relevancia radica en que permite ejecutar un modelo de ASR de Cohere en entornos locales y ligeros mediante cuantización Q4_K_M o Q8_0, sin depender de infraestructura en la nube.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. El repositorio incluye únicamente dos ficheros GGUF (Q4_K_M y Q8_0) y documentación de licencia y aviso, con un tamaño total de 3,8 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de ASR; arquitectura interna no especificada en la información proporcionada) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para runtimes ggml como transcribe.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Cohere Transcribe 2.0 en la documentación proporcionada. Se trata de un modelo de reconocimiento automático del habla (pipeline automatic-speech-recognition) con 2.147.302.279 parámetros. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de este repositorio es la conversión a GGUF para su ejecución en runtimes ggml (transcribe.cpp), lo que permite inferencia local con cuantizaciones Q4_K_M y Q8_0. La conversión original fue realizada por handy-computer y este repositorio es un espejo byte a byte de la misma, sin modificaciones. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de audio a texto (automatic-speech-recognition) en 14 idiomas.
- Soporte multilingüe: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución local mediante runtimes ggml (transcribe.cpp) gracias al formato GGUF.
- Dos niveles de cuantización (Q4_K_M y Q8_0) para ajustar el equilibrio entre calidad y requisitos de memoria.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio en texto en 14 idiomas, adecuado para generar actas o resúmenes posteriores en entornos locales sin enviar datos a la nube.
- Subtitulado automático de vídeo: puede emplearse en pipelines de postproducción para generar subtítulos en varios idiomas, ejecutándose en local con la cuantización Q4_K_M para minimizar requisitos de memoria.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse mediante transcribe.cpp con GGUF, puede integrarse en aplicaciones de escritorio que requieran transcripción offline y privada.
- Atención al cliente con transcripción de llamadas: permite convertir grabaciones de llamadas a texto para su análisis, cumplimiento normativo o búsqueda, manteniendo los datos en infraestructura propia.
- Investigación en ASR multilingüe: sirve como modelo de referencia de 2B parámetros para comparar calidad de transcripción entre idiomas y frente a otras cuantizaciones.
- Procesamiento por lotes de archivos de audio: la versión Q8_0 ofrece mayor fidelidad para tareas de transcripción masiva donde la precisión prima sobre el consumo de memoria.
- Evaluación de runtimes ggml: útil para desarrolladores que quieran validar el rendimiento de transcribe.cpp con un modelo de ASR de Cohere en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que Kaption aún no ha medido la calidad con sus propios clips y remite a los números del modelo base en su model card original.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 1.404.711.296 bytes (aproximadamente 1,3 GB) y el Q8_0 ocupa 2.352.361.856 bytes (aproximadamente 2,2 GB); la memoria necesaria para inferencia será algo superior a estos tamaños según el runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, ambos ficheros caben en GPUs de consumo con suficiente memoria.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en GPUs con 4 GB o más de VRAM para Q4_K_M y con 4-6 GB o más para Q8_0, aunque no se confirma en la documentación.
- Opciones de despliegue: transcribe.cpp (runtime ggml) es el destino principal; no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de ASR, por lo que no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- No se han publicado mediciones de calidad de Kaption sobre este espejo; la calidad real de transcripción no está verificada en la información disponible.
- El repositorio es un espejo no oficial: no está respaldado por Cohere ni Cohere Labs, y no debe interpretarse como una distribución oficial.
- Al ser una cuantización, puede existir una pérdida de calidad respecto al modelo original en precisión completa, especialmente en Q4_K_M.
- No se documentan sesgos conocidos, pero al ser un modelo multilingüe de ASR puede presentar diferencias de rendimiento entre idiomas.
- Riesgo de alucinación o errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE y la licencia del modelo base para cumplir con las atribuciones.
- No se especifican limitaciones de longitud de contexto ni de duración máxima de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión fijada del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Conversión original de handy-computer: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
