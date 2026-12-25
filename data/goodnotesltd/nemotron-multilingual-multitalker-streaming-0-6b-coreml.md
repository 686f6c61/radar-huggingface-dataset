# GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml

## Resumen

Nemotron multilingual multitalker streaming 0.6B Core ML es un reconocedor de voz en streaming para Macs con Apple silicon, desarrollado por Goodnotes para su aplicación Goodmeet. El modelo transcribe en tiempo real las palabras de un hablante seleccionado incluso cuando otras personas hablan simultáneamente, lo que lo hace especialmente útil para reuniones y conversaciones multiparticipante.

Se trata de un modelo híbrido que fusiona dos redes de NVIDIA: las primeras seis capas del encoder de `multitalker-parakeet-streaming-0.6b-v1`, condicionadas por las marcas temporales de quién habla, y las capas 7 a 24 del encoder, el prompt de idioma y el decoder de `nemotron-3.5-asr-streaming-0.6b`. Cuando nadie más habla, las primeras seis capas del modelo multilingüe sustituyen a las del modelo multitalker.

Con aproximadamente 0,6 mil millones de parámetros, ventana de audio de 560 ms por paso y pesos en fp16 convertidos a Core ML, el modelo está pensado para ejecutarse localmente en macOS 14 o superior, sin dependencia de la nube. Requiere un diarizador externo que proporcione los turnos de palabra y se ejecuta una instancia por hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida streaming ASR: encoder multitalker (6 capas) + encoder Nemotron (capas 7-24) + decoder joint (prediction y joint networks), convertida a Core ML |
| Parametros totales | 0,6B (aproximado; tamaño de repo 1,5 GB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de streaming de 560 ms de audio por paso; contexto acumulado gestionado por cachés del modelo (tamaños en `metadata.json`) |
| Tipos de cuantizacion | fp16 (16-bit) en los pesos del encoder; no se documentan otras cuantizaciones |
| Idiomas soportados | Multilingüe; datos de entrenamiento en 12 idiomas (neerlandés, francés, alemán, hindi, italiano, japonés, coreano, mandarín, polaco, portugués, ruso y español). El autor advierte que `metadata.json` lista más idiomas de los que el modelo multilingüe base escribe bien |
| Licencia | OpenMDW-1.1 y NVIDIA Open Model License (ver `LICENSES.md` en el repo) |
| Formato de pesos | Core ML (`joined_fp16.mlmodelc`, `decoder_joint.mlmodelc`), tokenizer en `tokenizer.json`, metadatos en `metadata.json` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo combina dos redes de NVIDIA mediante una capa lineal de paso. Las primeras seis capas del encoder de `multitalker-parakeet-streaming-0.6b-v1` reciben el audio junto con las marcas temporales del hablante objetivo y de los demás hablantes; su salida pasa por una capa lineal hacia las capas 7 a 24 del encoder de `nemotron-3.5-asr-streaming-0.6b`, que junto con el prompt de idioma y el decoder generan el texto. En tramos sin solapamiento de voces, las primeras seis capas del modelo multilingüe sustituyen a las del modelo multitalker. El decoder y el tokenizer son copias sin cambios de la conversión de FluidInference del modelo multilingüe, y el encoder se convirtió con coremltools 9.0 y PyTorch 2.9.1.

El entrenamiento ajustó tres componentes: un adaptador de rango 64 sobre 60 matrices de peso de las seis capas multitalker, las capas que procesan las marcas temporales del hablante y la capa lineal de conexión; el resto de pesos de ambos modelos permaneció congelado. Los pesos publicados contienen la mitad del cambio de ese entrenamiento y el adaptador está fusionado en los pesos. Los datos provienen de AliMeeting (197 reuniones en mandarín), AMI (24 reuniones en inglés), NOTSOFAR-1 (10 reuniones en inglés) y FLEURS (32.660 clips en 12 idiomas): aproximadamente 195 horas de habla de reuniones, cerca del 90 % de AliMeeting, más 91,5 horas de FLEURS. El objetivo de entrenamiento fue el texto que el modelo multilingüe escribe a partir del micrófono de cada persona o del clip limpio de FLEURS, no la transcripción humana. Se usaron 14 reuniones adicionales para parada temprana y selección de checkpoint, y 18 reuniones más 179 clips de FLEURS para inicializar la capa lineal.

## Capacidades

- Reconocimiento de voz en streaming con pasos de 560 ms de audio.
- Transcripción condicionada por hablante: escribe solo las palabras del hablante seleccionado, incluso con solapamiento de voces.
- Multilingüe en 12 idiomas de entrenamiento (neerlandés, francés, alemán, hindi, italiano, japonés, coreano, mandarín, polaco, portugués, ruso y español).
- Integración con diarización externa: consume las marcas temporales de inicio y fin de habla por hablante.
- Ejecución local en Apple silicon mediante Core ML, sin llamadas a servicios en la nube.
- Cambio automático de comportamiento en tramos sin solapamiento, donde delega en las capas del modelo multilingüe.
- Soporte de prompt de idioma para guiar la transcripción.
- No soporta tool calling, agentes, visión ni otras modalidades distintas del audio.

## Casos de uso

- Transcripción de reuniones multiparticipante: el modelo permite generar una transcripción separada por hablante alimentando una instancia por participante con las marcas temporales de un diarizador, manteniendo la coherencia del texto de cada voz aunque varios hablen a la vez.
- Aplicaciones de notas en tiempo real en macOS: integrado en apps nativas para Apple silicon, transcribe en local durante videollamadas o sesiones presenciales sin enviar audio a la nube, lo que reduce latencia y costes de privacidad.
- Subtitulado en directo de sesiones con varios ponentes: el streaming de 560 ms permite emitir subtítulos con retardo bajo mientras se filtra el habla de fondo de otros participantes.
- Actas automáticas de reuniones en inglés o mandarín: los datos de entrenamiento de reuniones reales provienen de AMI, NOTSOFAR y AliMeeting, por lo que el modelo está ajustado a esos escenarios; para inglés el autor recomienda su conversión específica del modelo multitalker.
- Investigación en ASR multihablante: sirve como referencia reproducible en Core ML para estudiar el efecto de la condición de hablante en reconocimiento con solapamiento, con pesos y manifiesto de integridad publicados.
- Transcripción de clips multilingües de lectura: aunque el ajuste en reuniones es solo en mandarín e inglés, los datos de FLEURS cubren 12 idiomas, lo que permite experimentar en otros idiomas con audio relativamente limpio.
- Procesamiento por lotes de grabaciones de reuniones en Mac: el modelo puede ejecutarse sobre archivos almacenados con un diarizador previo, generando transcripciones por hablante para archivo o análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución en Macs con Apple silicon (macOS 14 o superior); el modelo está convertido a Core ML y no se distribuye en formatos para GPU NVIDIA o AMD.
- Tamaño de pesos: aproximadamente 1,5 GB en fp16 para el encoder (`joined_fp16.mlmodelc`) más unos 49 MB para el decoder conjunto; el consumo de memoria en inferencia será algo superior por cachés y activaciones.
- No cabe en GPU consumer con CUDA en el formato publicado; para Apple silicon no se especifican requisitos mínimos de memoria unificada en la información disponible.
- Despliegue mediante Core ML y coremltools; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, que no aplican a Core ML.
- Latencia y throughput: no disponibles; el modelo procesa bloques de 560 ms de audio, pero no se publican cifras de RTF ni de latencia extremo a extremo.
- Requiere un diarizador externo y una ejecución del modelo por cada hablante, lo que multiplica el coste computacional en reuniones con muchos participantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml | 0,6B | 560 ms por paso en streaming | Streaming ASR multihablante multilingüe en Core ML | OpenMDW-1.1 y NVIDIA Open Model License | Hugging Face, formato Core ML |
| nvidia/multitalker-parakeet-streaming-0.6b-v1 | 0,6B (aproximado) | Streaming | Streaming ASR multihablante (base del modelo) | Licencia NVIDIA (ver model card) | Hugging Face, formato original NVIDIA |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B (aproximado) | Streaming | Streaming ASR multilingüe (base del modelo) | OpenMDW-1.1 (según el autor) | Hugging Face, formato original NVIDIA |
| FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-CoreML | 0,6B (aproximado) | Streaming | Conversión Core ML del modelo multilingüe | OpenMDW-1.1 (según el autor) | Hugging Face, formato Core ML |

## Limitaciones y advertencias

- La mejora se obtiene cuando hay habla simultánea; cuando una persona habla sola, el comportamiento es el del modelo multilingüe, sin ganancia adicional.
- En conversaciones de prueba en mandarín, francés y neerlandés, el modelo omitió más texto que el modelo multilingüe por separado, aunque produjo menos texto incorrecto; es decir, hay un compromiso entre cobertura y precisión.
- Las reuniones de entrenamiento solo cubren mandarín e inglés; el resto de idiomas procede de frases leídas de FLEURS, por lo que la generalización a conversaciones reales en esos idiomas es limitada.
- Las pruebas con conversaciones reales solo se realizaron en mandarín, francés, neerlandés y alemán; en dos conversaciones en alemán no se observó una mejora clara.
- `metadata.json` lista más idiomas de los que el modelo multilingüe base escribe bien; consultar la model card de `nvidia/nemotron-3.5-asr-streaming-0.6b` para los idiomas realmente soportados.
- Para inglés, el propio autor recomienda usar su conversión del modelo multitalker (`GoodnotesLtd/multitalker-parakeet-streaming-0.6b-v1-coreml`).
- Las pruebas del autor usaron grabaciones almacenadas, no micrófono en directo; el comportamiento con audio en vivo no está validado.
- Requiere un diarizador externo que determine quién habla cuándo, y una ejecución por hablante; sin diarizador, el modelo no puede aprovecharse como multihablante.
- La licencia es una combinación de OpenMDW-1.1 y NVIDIA Open Model License; es necesario revisar `LICENSES.md` para los términos de uso comercial y atribución.
- NVIDIA no ha fabricado, revisado ni respaldado esta conversión; es un trabajo de Goodnotes.
- El modelo no incluye audio de los corpus de entrenamiento y no se proporcionan datos de sesgo ni de evaluación sistemática; el riesgo de alucinación o de transcripción errónea en audio con ruido o voces muy solapadas no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml
- Licencias: https://huggingface.co/GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml/blob/main/LICENSES.md
- Modelo base multitalker: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1
- Modelo base multilingüe: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversión Core ML de referencia (decoder y tokenizer): https://huggingface.co/FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-CoreML
- Conversión Core ML recomendada para inglés: https://huggingface.co/GoodnotesLtd/multitalker-parakeet-streaming-0.6b-v1-coreml
- Corpus AliMeeting: https://www.openslr.org/119/
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- Desafío y corpus NOTSOFAR-1: https://github.com/microsoft/NOTSOFAR1-Challenge
- Corpus FLEURS: https://huggingface.co/datasets/google/fleurs
