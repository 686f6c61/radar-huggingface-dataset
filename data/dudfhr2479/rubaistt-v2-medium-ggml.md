# dudfhr2479/rubaistt-v2-medium-ggml

## Resumen

rubaistt-v2-medium-ggml es una conversión al formato ggml del modelo de reconocimiento automático del habla islomov/rubaistt_v2_medium, un fine-tune de Whisper medium especializado en uzbeko. Lo publica el usuario dudfhr2479 y su propósito es permitir la inferencia del modelo original con whisper.cpp, la implementación en C/C++ de Whisper que funciona en CPU, GPU y dispositivos Apple Silicon sin necesidad de Python ni de frameworks de deep learning pesados. El repositorio no entrena ni modifica los pesos: solo realiza la conversión de formato y ofrece dos variantes de cuantización.

El modelo hereda la arquitectura encoder-decoder de tipo transformer de Whisper medium, con aproximadamente 764 millones de parámetros, y está orientado a transcripción de audio en uzbeko. La conversión incluye una versión en f16 de 1,53 GB y una versión cuantizada q5_0 de 539 MB, lo que reduce el requisito de memoria en torno a un 44 % con una pérdida de precisión mínima según las comprobaciones del autor.

Su relevancia práctica es doble: por un lado, pone a disposición de la comunidad un modelo de ASR para un idioma de bajos recursos como el uzbeko en un formato desplegable en hardware modesto; por otro, demuestra un flujo de conversión reproducible con hashes verificables y una evaluación rápida sobre el split de test de FLEURS en uzbeko.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | aproximadamente 764 millones (heredados de Whisper medium) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (arquitectura Whisper) |
| Tipos de cuantizacion | f16 y q5_0 (ggml) |
| Idiomas soportados | uzbeko (uz) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (.bin); los pesos originales en safetensors están en el modelo base |
| Tamano del repositorio | 2,1 GB |
| Fecha de conversion | 2026-11-28 |
| Herramienta de conversion | whisper.cpp 1.9.6 (convert-h5-to-ggml.py y whisper-quantize) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium de OpenAI: un transformer encoder-decoder con atención multitesta y procesamiento de espectrogramas mel de 80 canales sobre ventanas de 30 segundos. El modelo base islomov/rubaistt_v2_medium es un fine-tune de este checkpoint sobre datos en uzbeko, cuyo detalle de composición y número de tokens no está disponible en la información proporcionada; la model card original es la referencia para la metodología de entrenamiento.

Esta ficha corresponde exclusivamente a la conversión de formato. Según el autor de la conversión, los pesos no se reentrenaron ni se alteraron más allá del cambio de formato y la cuantización. La conversión se realizó con el script convert-h5-to-ggml.py de whisper.cpp 1.9.6, tomando los valores de los filtros mel del repositorio openai/whisper, y la cuantización q5_0 se generó con la herramienta whisper-quantize de la misma versión. El autor documenta los hashes SHA-256 de ambos ficheros en el README y en un fichero SHA256SUMS, lo que permite verificar la integridad de las descargas.

## Capacidades

- Reconocimiento automático del habla (ASR) en uzbeko, con salida de transcripción en texto.
- Funcionamiento mediante whisper.cpp, lo que permite inferencia en CPU, GPU y Apple Silicon sin dependencias de Python.
- Dos niveles de cuantización (f16 y q5_0) para ajustar el equilibrio entre precisión y consumo de memoria.
- Soporte de decodificación con beam search (la evaluación del autor usa beam size 5).
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multietapa; al ser un modelo ASR puro, su alcance se limita a la transcripción.

## Casos de uso

- Transcripción de audio en uzbeko en aplicaciones de escritorio o móviles: la versión q5_0 de 539 MB puede integrarse en aplicaciones nativas mediante whisper.cpp sin necesidad de un servidor con GPU.
- Subtitulado automático de vídeo y pódcast en uzbeko: el modelo procesa segmentos de hasta 30 segundos y genera texto alineado temporalmente, adecuado para pipelines de generación de subtítulos.
- Archivado y búsqueda de contenido audiovisual: transcripción por lotes de grabaciones para indexar y permitir búsqueda textual sobre audio histórico en uzbeko.
- Asistentes de voz y notas de reuniones: transcripción en local de conversaciones en uzbeko, con la ventaja de que la inferencia con whisper.cpp puede ejecutarse sin enviar el audio a servicios externos.
- Prototipado e investigación en ASR para lenguas de bajos recursos: el formato ggml y la licencia Apache 2.0 facilitan experimentar con el modelo en entornos de investigación con hardware limitado.
- Despliegue en dispositivos con recursos restringidos: la variante q5_0 reduce el pico de memoria a 1,26 GB, lo que permite ejecutarla en máquinas sin GPU dedicada o en equipos Apple con memoria unificada.

## Benchmarks y rendimiento

El autor de la conversión publica una comprobación rápida sobre el split de test de FLEURS en uzbeko (cada tercera utterance: 288 utterances, 56,5 minutos), con whisper.cpp 1.9.6, Metal en un Apple M4 Pro y beam size 5. Antes de puntuar, el texto se normaliza (minúsculas, apóstrofos unificados, puntuación eliminada y guiones sustituidos por espacios).

| Fichero | WER | CER | Memoria pico |
|---|---|---|---|
| f16 | 7,7 % | 3,6 % | 2,25 GB |
| q5_0 | 7,9 % | 3,7 % | 1,26 GB |

El propio autor advierte de que el modelo original se entrenó con datos que incluyen FLEURS (filtrado), por lo que estas cifras son probablemente optimistas y no son comparables con el WER de aproximadamente 17 % que figura en la model card original. Solo demuestran que la conversión y la cuantización q5_0 pierden poca precisión. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria estimada: 2,25 GB de pico para la variante f16 y 1,26 GB para la variante q5_0, según la medición del autor en Apple M4 Pro con Metal.
- GPU recomendadas: cualquier GPU compatible con whisper.cpp (CUDA, Metal, Vulkan); el autor verificó el funcionamiento con Metal en Apple M4 Pro. Para la variante f16 en GPU dedicada, se recomienda al menos 4 GB de VRAM para dejar margen.
- GPU de consumo: el modelo cabe en GPUs de consumo con 4 GB o más de VRAM en cualquiera de las dos variantes; la q5_0 también puede ejecutarse en CPU.
- Opciones de despliegue: whisper.cpp (whisper-cli), con soporte de aceleración por Metal, CUDA y Vulkan según la compilación.
- Latencia y throughput: no disponibles en la información proporcionada; solo se documenta la configuración de la prueba (beam size 5) sin tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rubaistt-v2-medium-ggml (esta ficha) | aproximadamente 764 M | 30 s por segmento | uzbeko | Apache 2.0 | ggml (f16, q5_0) |
| Whisper medium original (OpenAI) | aproximadamente 764 M | 30 s por segmento | multilingüe | MIT | safetensors, ggml, etc. |
| islomov/rubaistt_v2_medium (modelo base) | aproximadamente 764 M | 30 s por segmento | uzbeko | Apache 2.0 (según el modelo base) | safetensors |

La comparación con otras alternativas específicas para uzbeko en formato ggml no está disponible en la información proporcionada. Frente a Whisper medium original, la diferencia principal es la especialización en uzbeko mediante fine-tuning; frente al modelo base, la diferencia es el formato y la cuantización, no la arquitectura ni los pesos.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado para uzbeko; no se garantiza un comportamiento correcto en otros idiomas.
- Las cifras de WER y CER publicadas son optimistas porque el conjunto de evaluación (FLEURS) forma parte de los datos de entrenamiento del modelo original, según reconoce el propio autor.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento con acentos, dialectos o audio ruidoso.
- Como todo modelo ASR, puede producir transcripciones incorrectas o alucinaciones en segmentos con silencio, ruido o habla solapada.
- La licencia Apache 2.0 permite uso comercial, pero los ficheros incluyen valores de filtros mel de openai/whisper bajo licencia MIT; el autor incluye el fichero LICENSE-openai-whisper correspondiente.
- Esta conversión no está afiliada ni respaldada por el autor del modelo original; para metodología, datos de entrenamiento y limitaciones del modelo base debe consultarse la model card original.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dudfhr2479/rubaistt-v2-medium-ggml
- Modelo base: https://huggingface.co/islomov/rubaistt_v2_medium
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Repositorio openai/whisper: https://github.com/openai/whisper
- Paper de Whisper: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
