# GAIK-project/whisper-large-v3-fi-dialects

## Resumen

Whisper large-v3 fi-dialects es un ajuste fino mediante LoRA del modelo openai/whisper-large-v3 para reconocimiento automático del habla (ASR) en finés, con especial énfasis en habla dialectal. Lo desarrolla el proyecto GAIK (Generative AI-enhanced Knowledge Management in Business), liderado por la Haaga-Helia University of Applied Sciences junto con la University of Helsinki y la Tampere University, y cofinanciado por la Unión Europea (ERDF). El autor del ajuste es Akseli Leskinen.

El modelo resuelve un problema concreto: los sistemas ASR multilingües generan tasas de error muy elevadas sobre dialectos finlandeses. Según la model card, Whisper large-v3 sin ajustar alcanza un 40,4 % de WER en entrevistas dialectales del conjunto SKN, mientras que este ajuste lo reduce al 19,4 %, escribiendo finés estándar con puntuación a partir de habla dialectal.

Se publica como la versión principal del repositorio desde el 21 de octubre de 2026, sustituyendo a la primera versión (`v1.0`). Mantiene el rendimiento en habla leída (FLEURS) y mejora la transcripción de nombres propios, acrónimos y términos técnicos gracias a la incorporación de 71,6 horas de discurso parlamentario finlandés. El modelo tiene 1.543.490.560 parámetros y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), ajuste fino con LoRA |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper; se recomienda cortar el audio en piezas de 15-25 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, fp16 recomendado en el ejemplo de uso) |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper large-v3 de OpenAI: un transformer encoder-decoder con atención completa, diseñado para transcripción de audio en ventanas de 30 segundos. El ajuste se realizó mediante LoRA sobre los pesos del modelo base, no como un reentrenamiento completo.

Los datos de entrenamiento combinan varias fuentes: 15.042 segmentos dialectales del corpus SKN, 15.529 segmentos (56,5 h) del corpus LA-murre, el split de entrenamiento de FLEURS `fi_fi` (2.704 muestras) y el split de entrenamiento de VoxPopuli `fi` (7.504 muestras). A esta base se añadieron 37.740 segmentos (71,6 h) del Aalto Finnish Parliament ASR Corpus (parte 1, 2015-2020), con un muestreo de 100 h que excluye los hablantes del conjunto de test de 2016 y el test de 2020. La model card no detalla si hubo etapas de RLHF o DPO; el ajuste se describe como supervisado sobre pares audio-transcripción. La decodificación de referencia es greedy mediante el pipeline de transformers.

## Capacidades

- Transcripción de voz a texto en finés, incluyendo habla dialectal, con salida en finés estándar y puntuación.
- Reconocimiento de nombres propios, acrónimos y términos técnicos con mayor precisión que el modelo base (75 % de escritura exacta en el conjunto de nombres y términos, frente al 66 % de Whisper large-v3).
- Transcripción de habla leída (FLEURS) y de discurso parlamentario formal (VoxPopuli, corpus Aalto).
- Manejo de audio largo mediante segmentación manual en piezas de 15-25 s cortadas en puntos de silencio.
- Variante `timestamps` disponible en el mismo repositorio para obtener marcas temporales y procesar audio largo en una sola pasada.
- Variante `glossary` que acepta una lista de palabras como prompt para mejorar aún más la transcripción de nombres y términos (93 % de acierto exacto con lista).
- No se documentan capacidades de traducción, diarización de hablantes ni tool calling; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de entrevistas dialectales para investigación lingüística: el modelo convierte grabaciones con variación dialectal en texto en finés estándar, lo que reduce el trabajo manual de normalización posterior. Es adecuado porque el ajuste se entrenó específicamente sobre corpus dialectales (SKN y LA-murre).
- Subtitulado y documentación de sesiones parlamentarias: con un WER del 8,5 % en hablantes no vistos del corpus Aalto, el modelo sirve para generar actas y transcripciones de debates públicos con nombres de ponentes y términos institucionales.
- Archivo y búsqueda de contenido audiovisual en finés: transcribir grandes volúmenes de audio para indexación permite búsqueda por texto en archivos de radio, televisión o entrevistas, aprovechando el rendimiento estable en habla leída y espontánea.
- Atención al cliente y centros de contacto en Finlandia: el modelo transcribe llamadas con acentos regionales y vocabulario específico, lo que facilita el análisis de calidad y la generación de resúmenes posteriores.
- Accesibilidad: generación de subtítulos automáticos para vídeos y reuniones en finés, incluyendo hablantes con dialectos que los sistemas genéricos transcriben mal.
- Investigación sociolingüística a escala: procesar corpus de habla dialectal para estudiar variación léxica y fonética, con la ventaja de que la salida ya está normalizada a finés estándar.
- Pipeline de datos para entrenamiento de otros modelos: usar las transcripciones como etiquetas de alta calidad en la construcción de datasets de voz en finés.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (WER % tras pasar a minúsculas y eliminar puntuación; decodificación greedy con el pipeline de transformers para todos los modelos):

| Test | Whisper large-v3 | v1.0 | la-murre | Este modelo |
|---|--:|--:|--:|--:|
| SKN, entrevistas dialectales, 10 municipios no vistos (600 segmentos) | 40,4 | 21,1 | 19,7 | **19,4** |
| LA-murre, 10 localidades no vistas, contra ortografía dialectal (583) | 62,5 | 58,1 | 57,4 | **57,4** |
| LA-murre, puntos de error de significado por 100 palabras (juez LLM ciego, ronda 5, 583 segmentos) | 24,4 | 14,0 | 12,1 | **11,7** |
| FLEURS finés, frases leídas (918) | **7,4** | 7,6 | 7,8 | 7,6 |
| VoxPopuli finés, discurso parlamentario (478) | 12,7 | **10,8** | 11,4 | 11,1 |
| Parlamento, hablantes fuera del entrenamiento (Aalto 2016-test, 962) | 9,3 | 11,4 | 9,2 | **8,5** |
| Segmentos parlamentarios con nombres, acrónimos o términos (1.525) | 14,5 | 13,7 | 13,7 | **12,4** |
| De esos, acrónimos, palabras en inglés y nombres de persona escritos exactamente | 66 % | 72 % | 71 % | **75 %** |

Notas del autor: el modelo se entrenó con otros hablantes y sesiones del mismo corpus Aalto, por lo que las dos últimas filas están en su dominio. La comparación emparejada por segmentos frente a `la-murre` da -1,35 puntos (intervalo del 95 %: -2,04 a -0,80) en el conjunto de nombres y términos y -0,35 (-0,73 a +0,04) en SKN; FLEURS y LA-murre quedan a la par. VoxPopuli varía más de un punto entre dos semillas de la misma receta, por lo que no separa a estos modelos. Los nombres y términos fueron etiquetados por un LLM (Claude Opus 5.5) y las etiquetas se verificaron sobre una muestra.

Según la model card, el modelo abierto más reciente probado, NVIDIA Nemotron 3.5 Transcribe (publicado el 28 de octubre de 2026), obtiene un 47,6 % en el test dialectal SKN.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.543 millones de parámetros, en fp16 se necesitan aproximadamente 3,1 GB solo para los pesos, más memoria para activaciones y buffers de audio; en la práctica, entre 4 y 6 GB según el tamaño del lote y la longitud del audio. En cuantización de 8 bits, alrededor de 1,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 con lotes pequeños. Una RTX 4090, A100 o H100 permiten procesar audio en lote con mayor throughput; para producción de alto volumen se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). En GPUs con 4-6 GB puede requerir cuantización o lotes de tamaño 1.
- Opciones de despliegue: pipeline de transformers (ejemplo oficial con `dtype="float16"` y `device="cuda"`), vLLM no aplica directamente por ser un modelo de audio, pero es compatible con TGI y con llama.cpp/whisper.cpp si se convierten los pesos a GGUF. El repositorio incluye la etiqueta `endpoints_compatible` para despliegue en Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación de referencia es greedy, lo que minimiza la latencia frente a búsqueda por haz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER SKN dialectal | WER FLEURS fi | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-large-v3-fi-dialects (este modelo) | 1.543 M | ventana de 30 s | 19,4 % | 7,6 % | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.543 M | ventana de 30 s | 40,4 % | 7,4 % | Apache 2.0 | Hugging Face |
| v1.0 (misma familia, versión anterior) | 1.543 M | ventana de 30 s | 21,1 % | 7,6 % | Apache 2.0 | Hugging Face (revision v1.0) |
| la-murre (misma familia, variante) | 1.543 M | ventana de 30 s | 19,7 % | 7,8 % | Apache 2.0 | Hugging Face (revision la-murre) |
| NVIDIA Nemotron 3.5 Transcribe | no disponible | no disponible | 47,6 % | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos medidos en la model card. No se dispone de datos de otros sistemas ASR específicos para finés en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta finés; no se ha evaluado su comportamiento en otros idiomas y no debe usarse como ASR multilingüe.
- Los benchmarks del conjunto parlamentario (Aalto 2016-test y nombres y términos) están en el dominio de entrenamiento, ya que se usaron otras sesiones y hablantes del mismo corpus; los resultados en dominios completamente nuevos pueden ser inferiores.
- La variante `v1.0` obtiene mejor WER en VoxPopuli (10,8 % frente a 11,1 %); el autor señala que la diferencia está dentro de la variabilidad entre semillas, pero conviene validar en el dominio concreto antes de elegir variante.
- El WER en habla dialectal sigue siendo alto en términos absolutos (19,4 % en SKN y 57,4 % en LA-murre contra ortografía dialectal), por lo que la transcripción requiere revisión humana en aplicaciones críticas.
- Riesgo de alucinación inherente a los modelos Whisper: pueden generar texto plausible en segmentos con ruido, silencios o audio ininteligible. No se documenta mitigación específica.
- No se documentan sesgos concretos ni evaluación de equidad entre hablantes o acentos; el corpus de entrenamiento está sesgado hacia entrevistas dialectales, habla parlamentaria y frases leídas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper large-v3 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El audio debe cortarse en piezas de 15-25 s en puntos de silencio para obtener buenos resultados; la variante `timestamps` es la adecuada si se necesita procesar audio largo en una sola pasada.
- El repositorio ocupa 18,5 GB, lo que incluye todas las revisiones y variantes; la descarga completa puede ser costosa en ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GAIK-project/whisper-large-v3-fi-dialects
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset SKN de dialectos finlandeses: https://huggingface.co/datasets/GAIK-project/skn-finnish-dialects-asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Corpus Aalto Finnish Parliament ASR: https://www.kielipankki.fi/corpora/fi-parliament-asr/
- Proyecto GAIK: https://gaik.ai/
- Haaga-Helia University of Applied Sciences: https://www.haaga-helia.fi/en
- Repositorio con código, método y resultados: https://github.com/GAIK-project/finnish-asr
- Toolkit del proyecto: https://github.com/GAIK-project/gaik-toolkit
- Perfil del autor: https://github.com/laguagu
- Historia del proyecto (finés): https://gaik-project.github.io/finnish-asr/story/story.fi.html
- Historia del proyecto (inglés): https://gaik-project.github.io/finnish-asr/story/story.en.html
- Demo para escuchar y comparar modelos: https://gaik-project.github.io/finnish-asr/listen.html
- Model card de la versión v1.0: https://huggingface.co/GAIK-project/whisper-large-v3-fi-dialects/blob/v1.0/README.md
