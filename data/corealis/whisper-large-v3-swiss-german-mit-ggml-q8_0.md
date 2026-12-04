# corealis/whisper-large-v3-swiss-german-mit-ggml-q8_0

## Resumen

Whisper Large-v3 Swiss German (MIT) en formato whisper.cpp q8_0 es una conversión del modelo de reconocimiento automático del habla (ASR) `gcoli/whisper-large-v3-swiss-german-mit`, un ajuste fino del Whisper large-v3 de OpenAI sobre corpus de habla suiza alemana. El repositorio lo publica el usuario `corealis` y no introduce ningún cambio en los pesos más allá de la conversión a formato GGML y la cuantización a q8_0 con las herramientas oficiales de whisper.cpp. El resultado es un único fichero `ggml-q8_0.bin` de 1.656.538.283 bytes (aproximadamente 1,7 GB) listo para usarse con `whisper-cli`.

El modelo resuelve un problema concreto: transcribir habla en alemán suizo (código ISO `gsw`) y producir texto en alemán estándar, algo que el Whisper large-v3 original no cubre bien por la escasa presencia de dialectos suizos en sus datos de entrenamiento. La relevancia actual radica en que permite desplegar un ASR especializado en hardware modesto gracias a la cuantización q8_0 y al runtime whisper.cpp, sin necesidad de GPU dedicada ni de framework Python.

La ficha se basa únicamente en la información disponible en el repositorio y en la model card del autor; cualquier dato no documentado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), convertido a GGML |
| Parametros totales | no disponible (Whisper large-v3 tiene 1.550 millones según OpenAI; la model card no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, característica de Whisper) |
| Tipos de cuantizacion | q8_0 (esta version); whisper.cpp soporta otras cuantizaciones |
| Idiomas soportados | gsw (alemán suizo), de (alemán estándar como salida) |
| Licencia | MIT (fichero y modelo base ajustado); modelo original Apache 2.0 |
| Formato de pesos | GGML binario (`ggml-q8_0.bin`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3 de OpenAI: un transformer encoder-decoder con atención multi-cabeza estándar, diseñado para transcripción de audio en segmentos de 30 segundos. El ajuste fino del que procede este fichero lo realizó `gcoli` mediante LoRA fusionado sobre el modelo base, según se indica en la model card. La conversión a GGML replicó el procedimiento de `convert-pt-to-ggml.py` de whisper.cpp, renombrando los pesos a la nomenclatura de OpenAI y escribiéndolos en precisión media antes de cuantizar a q8_0 con `whisper-quantize`.

Los datos de entrenamiento del ajuste fino fueron el FHNW/i4ds Swiss Parliaments Corpus v2 y el Gemeinderat Zürich Audio Corpus, ambos con licencia MIT y publicados por FHNW/i4ds. No se documenta el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; estos datos no están disponibles en la información proporcionada. La innovación técnica de este repositorio es exclusivamente la conversión y cuantización a q8_0, que reduce el tamaño a 1,7 GB manteniendo los pesos originales.

## Capacidades

- Reconocimiento automático del habla en alemán suizo (dialectos `gsw`) con salida en alemán estándar.
- Transcripción de audio en segmentos de hasta 30 segundos, característica del modelo Whisper.
- Ejecución local mediante whisper.cpp, sin dependencias de Python ni de GPU dedicada.
- Soporte de tareas de transcripción (`transcribe`) mediante el flag `-l de` en `whisper-cli`.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documentan modos especiales como thinking mode ni decodificación especulativa.

## Casos de uso

- Transcripción de actas parlamentarias y municipales: el modelo se entrenó con corpus de parlamentos suizos y ayuntamientos, por lo que es adecuado para transcribir sesiones grabadas y generar texto en alemán estándar para su publicación.
- Subtitulado de vídeos y podcasts en alemán suizo: con `whisper-cli` se puede procesar audio por segmentos de 30 segundos y generar subtítulos en alemán estándar.
- Archivado y búsqueda de grabaciones históricas: la transcripción permite indexar audio dialectal suizo y hacerlo consultable por texto.
- Atención al cliente en Suiza: transcripción de llamadas en dialecto suizo para su análisis posterior o para alimentar sistemas de calidad, con la ventaja de ejecutarse en local.
- Investigación lingüística: análisis de corpus de habla suiza con salida normalizada en alemán estándar para estudios comparativos.
- Despliegue en entornos con recursos limitados: al ser un fichero GGML de 1,7 GB, puede ejecutarse en CPU o en GPU de consumo sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, MMLU, HumanEval ni GSM8K, y no se dispone de comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero q8_0 ocupa 1,7 GB, por lo que se puede ejecutar en CPU con memoria RAM suficiente o en GPU con al menos esa cantidad de VRAM.
- GPU recomendadas: no documentadas; al ser whisper.cpp, funciona en CPU y en GPU de consumo (por ejemplo, RTX 4090) mediante compilación con soporte CUDA.
- Cabe en GPU de consumo: sí, dado el tamaño del fichero (1,7 GB), aunque no se documentan requisitos mínimos oficiales.
- Opciones de despliegue: whisper.cpp (`whisper-cli`), con el flag `-m ggml-q8_0.bin -l de -f input.wav`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| corealis/whisper-large-v3-swiss-german-mit-ggml-q8_0 | no disponible (base Whisper large-v3) | no disponible | MIT | GGML q8_0 | Hugging Face |
| gcoli/whisper-large-v3-swiss-german-mit | no disponible (base Whisper large-v3) | no disponible | MIT | safetensors | Hugging Face |
| openai/whisper-large-v3 | 1.550 millones (según OpenAI) | no disponible | Apache 2.0 | safetensors, GGML | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede omitir o inventar texto, tal como advierte la model card del autor original; es un riesgo inherente a Whisper.
- La salida es en alemán estándar aunque la entrada sea dialecto suizo; no se garantiza fidelidad literal al dialecto.
- No se documentan sesgos específicos, pero al entrenarse con corpus parlamentarios y municipales suizos puede reflejar los sesgos de esas fuentes.
- Limitación de idioma: solo se documentan `gsw` y `de`; no se garantiza buen rendimiento en otros idiomas.
- Licencia MIT para este fichero y el modelo ajustado, pero el modelo base original es Apache 2.0; el repositorio no concede derechos adicionales sobre modelos, datos o software upstream.
- No se documentan requisitos de atribución a FHNW/i4ds más allá de la petición de crédito en la model card.
- Al ser una cuantización q8_0, puede haber una ligera pérdida de precisión respecto a los pesos originales en safetensors, aunque no se documenta su magnitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/corealis/whisper-large-v3-swiss-german-mit-ggml-q8_0
- Modelo base ajustado: https://huggingface.co/gcoli/whisper-large-v3-swiss-german-mit
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Corpus FHNW/i4ds: https://www.cs.technik.fhnw.ch/i4ds-datasets
