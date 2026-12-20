# GoranSALIH/whisper-large-v3-turbo-kurdish-checkpoints-backup

## Resumen

`whisper-large-v3-turbo-kurdish-checkpoints-backup` es un ajuste fino (fine-tuning) del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo`, desarrollado por el usuario GoranSALIH y publicado en Hugging Face. Su objetivo es la transcripción de audio en kurdo en cinco variantes dialectales: sorani (`ckb`), kurmanji (`kmr`), badini (`sdh`), kurdo meridional (`sdh`/variantes asociadas) y hawrami (`hac`), además de zazaki (`zza`). El modelo se distribuye como un repositorio de checkpoints de respaldo, con un tamaño total de 1096,2 GB, y requiere acceso restringido (gated) en Hugging Face.

El modelo parte de la arquitectura Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder orientado a ASR con capacidad multilingüe y soporte de puntuación. La relevancia de este ajuste radica en que el kurdo es un idioma de bajos recursos con una gran fragmentación dialectal, y los modelos Whisper originales tienen un rendimiento limitado en estas variantes; este fine-tuning busca cubrir esa carencia con un único checkpoint multidiálogo.

El autor declara resultados en un conjunto de test held-out de cinco dialectos (Stage 2, Step 5000): WER del 22,94 %, CER del 8,25 % y F1 de puntuación del 68,2 %. Estos datos no están verificados (`verified: false`) y proceden de la model card del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa audio en ventanas de 30 s; no se especifica contexto textual) |
| Tipos de cuantizacion | no disponible (el repo usa safetensors; se menciona compatibilidad con faster-whisper) |
| Idiomas soportados | ku, ckb (sorani), kmr (kurmanji), sdh (badini), hac (hawrami), zza (zazaki) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-large-v3-turbo |
| Tamano del repositorio | 1096,2 GB |
| Acceso | Restringido (gated) en Hugging Face |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder diseñado para ASR que procesa audio en ventanas de 30 segundos y genera transcripciones token a token. La variante "turbo" de Whisper reduce el número de capas del decoder respecto a large-v3 para aumentar la velocidad de inferencia manteniendo una calidad cercana. El ajuste fino se ha realizado sobre el checkpoint base con datos de audio en kurdo de múltiples dialectos, según indica la model card y las etiquetas del repositorio (`multi-dialect`, `punctuated`).

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (en ASR no son habituales). El nombre del repositorio indica que se trata de una copia de respaldo de checkpoints ("checkpoints-backup"), y el benchmark declarado corresponde al paso 5000 de la etapa 2 ("Stage 2, Step 5000"), lo que sugiere un entrenamiento por etapas. Se menciona compatibilidad con `faster-whisper`, lo que facilita el despliegue con optimizaciones de inferencia (CTranslate2). No se detallan innovaciones técnicas adicionales más allá del fine-tuning multidiálogo y la preservación de puntuación.

## Capacidades

- Reconocimiento automático del habla (ASR) en kurdo en cinco variantes dialectales: sorani, kurmanji, badini, hawrami y zazaki.
- Transcripción con puntuación (la model card declara F1 de puntuación del 68,2 %).
- Soporte multilingüe limitado a los códigos de idioma declarados (`ku`, `ckb`, `kmr`, `sdh`, `hac`, `zza`); no se indica soporte para otros idiomas.
- Compatibilidad con `faster-whisper` para inferencia optimizada.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada adicional ni modo de pensamiento (thinking mode). Al ser un modelo ASR, estas capacidades no aplican.

## Casos de uso

- Transcripción de reuniones y entrevistas en kurdo: el modelo puede convertir audio de hablantes de distintos dialectos (sorani, kurmanji, badini, hawrami, zazaki) en texto con puntuación, lo que resulta útil en contextos institucionales y periodísticos donde convive más de una variante.
- Subtitulado automático de contenido audiovisual en kurdo: integrado en un pipeline de ASR con `faster-whisper`, permite generar subtítulos para vídeo en plataformas donde el kurdo está infrarrepresentado.
- Atención al ciudadano y servicios públicos: transcripción de llamadas o mensajes de voz en kurdo para su posterior clasificación o archivado, aprovechando el soporte multidiálogo para no depender de un único dialecto.
- Archivado y digitalización de patrimonio oral: transcripción de grabaciones históricas o etnográficas en variantes como hawrami o zazaki, donde los modelos ASR generales tienen un rendimiento muy limitado.
- Investigación lingüística y sociolingüística: generación de corpus transcritos con puntuación para estudios de variación dialectal, comparando el rendimiento del modelo entre las cinco variantes.
- Accesibilidad y voz a texto en aplicaciones: dictado y transcripción en tiempo casi real para usuarios de kurdo en aplicaciones de notas o mensajería, siempre que el despliegue use `faster-whisper` y se acepte el acceso restringido del repositorio.
- Evaluación comparativa de ASR de bajos recursos: uso del checkpoint como referencia en experimentos académicos sobre fine-tuning de Whisper en idiomas de bajos recursos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| ASR multidiálogo | Kurdish 5-Dialect Held-Out Test Set (Stage 2, Step 5000) | WER (%) | 22,94 |
| ASR multidiálogo | Kurdish 5-Dialect Held-Out Test Set (Stage 2, Step 5000) | CER (%) | 8,25 |
| ASR multidiálogo | Kurdish 5-Dialect Held-Out Test Set (Stage 2, Step 5000) | Punctuation F1 (%) | 68,2 |

No se han publicado en la información disponible resultados comparativos con otros modelos (por ejemplo, Whisper large-v3 sin ajustar u otros ASR para kurdo), ni desglose por dialecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1096,2 GB, pero se trata de un conjunto de checkpoints de respaldo y no de un único artefacto de inferencia; no se debe inferir el tamaño de un checkpoint individual a partir del tamaño del repo.
- GPU recomendadas: no disponible. Al estar basado en Whisper large-v3-turbo, es esperable que requiera una GPU con memoria suficiente para un modelo de esa familia, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: `faster-whisper` (mencionado en las etiquetas del repositorio). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que en general no están orientados a ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoranSALIH/whisper-large-v3-turbo-kurdish-checkpoints-backup | no disponible (repo de 1096,2 GB, multiples checkpoints) | Whisper (ventanas de 30 s) | WER 22,94 %, CER 8,25 %, Punctuation F1 68,2 % (no verificado) | MIT | Gated en Hugging Face |
| openai/whisper-large-v3-turbo | no disponible en la informacion | Whisper (ventanas de 30 s) | no disponible en la informacion | MIT (modelo base de OpenAI) | Publico en Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | Whisper (ventanas de 30 s) | no disponible en la informacion | MIT | Publico en Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa directa. La principal diferencia cualitativa es que este checkpoint está ajustado específicamente para kurdo multidiálogo, mientras que los modelos base de OpenAI no cubren esas variantes con la misma especialización.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); deben tomarse con cautela.
- El repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face para acceder a los pesos.
- El tamaño del repositorio (1096,2 GB) indica que contiene múltiples checkpoints de respaldo, no un único modelo listo para producción; hay que seleccionar el checkpoint adecuado.
- El WER del 22,94 % en el conjunto de test multidiálogo es relativamente alto para aplicaciones sensibles a la precisión; conviene evaluar por dialecto antes de usarlo en producción.
- No se detalla el desglose de rendimiento por dialecto; el rendimiento puede variar notablemente entre sorani, kurmanji, badini, hawrami y zazaki.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- La licencia MIT permite uso comercial, pero el acceso gated y las condiciones de Hugging Face deben respetarse.
- No se especifican sesgos conocidos ni limitaciones de contexto más allá de las propias de Whisper (ventanas de 30 s).
- No se confirma el soporte de cuantización ni de despliegue fuera de `faster-whisper`.

## Enlaces

- Hugging Face: https://huggingface.co/GoranSALIH/whisper-large-v3-turbo-kurdish-checkpoints-backup
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper (OpenAI): no disponible en la información proporcionada
- Paper de Whisper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
