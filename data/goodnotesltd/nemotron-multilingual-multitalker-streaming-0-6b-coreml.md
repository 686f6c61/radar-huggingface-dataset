# GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml

## Resumen

Nemotron multilingual multitalker streaming 0.6B Core ML es una conversión a Core ML de un modelo híbrido de reconocimiento automático del habla (ASR) en streaming, orientado a Macs con Apple silicon. Lo publica GoodnotesLtd para su aplicación Goodmeet, fusionando dos modelos de NVIDIA: `multitalker-parakeet-streaming-0.6b-v1` (multihablante) y `nemotron-3.5-asr-streaming-0.6b` (multilingüe). El resultado transcribe en tiempo real las palabras de un hablante seleccionado incluso cuando otras personas hablan simultáneamente, lo que lo hace útil para reuniones y grabaciones con múltiples voces solapadas.

El modelo tiene aproximadamente 0.6B parámetros, procesa audio en bloques de 560 ms y requiere macOS 14 o superior. La versión actual (segunda) cuantiza el encoder a pesos de 8 bits, pasando de 1.545 MB a 799 MB, sin reentrenamiento y manteniendo el decoder y el tokenizador originales. Necesita un diarizador externo que indique quién habla en cada momento, y se ejecuta una pasada por hablante. El interés radica en que permite ASR multilingüe multihablante en local sobre hardware de consumo Apple, con latencia baja (el 95% de los pasos por debajo de 96 ms por 560 ms de audio en un M4 Pro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida por fusión de dos modelos NVIDIA: 6 capas encoder de `multitalker-parakeet-streaming-0.6b-v1` + capas 7-24 del encoder, prompt de idioma y decoder de `nemotron-3.5-asr-streaming-0.6b`, unidas por una capa lineal |
| Parametros totales | 0.6B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio en streaming de 560 ms por bloque) |
| Tipos de cuantizacion | Encoder con pesos enteros simétricos de 8 bits (un scale por canal de salida); cachés y cálculos en 16 bits; existe versión de 16 bits en el commit `084a830236d162999b693c0c09d143b542bbe3f1` |
| Idiomas soportados | Multilingüe (la model card cita mandarín, francés, neerlandés, finés, vietnamita, alemán, español e inglés en las pruebas; no se publica lista exhaustiva) |
| Licencia | `openmdw-1.1-and-nvidia-open-model-license` (ver `LICENSES.md`) |
| Formato de pesos | Core ML (`.mlmodelc`), con `tokenizer.json` y `metadata.json` |

## Arquitectura y entrenamiento

El modelo combina dos redes de NVIDIA mediante una capa lineal de adaptación. Las seis primeras capas del encoder multihablante (`multitalker-parakeet-streaming-0.6b-v1`) reciben el audio junto con las marcas temporales de cuándo habla el hablante seleccionado y de cuándo hablan los demás. Su salida pasa por una capa lineal a las capas 7-24 del encoder multilingüe (`nemotron-3.5-asr-streaming-0.6b`), que junto con el prompt de idioma y el decoder producen el texto. En los tramos donde nadie más habla, las seis primeras capas del modelo multilingüe se ejecutan en lugar de las multihablante.

Durante el desarrollo se entrenaron tres componentes: un adaptador LoRA de rango 64 sobre 60 matrices de pesos de las seis capas multihablante, las capas que procesan los tiempos de hablante y la capa lineal. No se entrenó el resto de los dos modelos. Los pesos publicados recogen la mitad del cambio de ese entrenamiento y el adaptador está fusionado en los pesos. La conversión a Core ML se hizo con coremltools 9.0 y PyTorch 2.9.1; el decoder y el tokenizador son copias sin cambios de la conversión de FluidInference. Los datos de entrenamiento citados incluyen AliMeeting (197 reuniones, mandarín), AMI (24 reuniones, inglés), NOTSOFAR-1 (10 reuniones, inglés) y FLEURS (32.660 clips en 12 idiomas).

## Capacidades

- Reconocimiento de voz en streaming con bloques de 560 ms.
- Separación por hablante condicionada: transcribe las palabras de un hablante elegido aunque otros hablen a la vez (requiere diarizador externo y una pasada por hablante).
- Multilingüe (12 idiomas en los datos de FLEURS; pruebas documentadas en ocho idiomas).
- Ejecución local en Apple silicon con Neural Engine.
- Salida de texto con puntuación y mayúsculas según el decoder del modelo multilingüe.
- Soporte de tool calling, agentes, visión o audio generativo: no disponible (modelo exclusivamente ASR).

## Casos de uso

- Transcripción de reuniones con varias voces: usando un diarizador que marque los turnos, se ejecuta el modelo una vez por participante y se obtienen transcripciones limpias de cada hablante aunque haya solapamientos.
- Notas automáticas en aplicaciones de reuniones para macOS: integrado en una app nativa (como Goodmeet), el modelo procesa audio en tiempo real con 879 MB de memoria en un M4 Pro.
- Subtitulado en directo en Mac: los bloques de 560 ms y la latencia inferior a 96 ms por paso permiten subtítulos con retardo mínimo en conversaciones.
- Análisis offline de grabaciones largas: las pruebas con flujos de unas tres horas no muestran degradación dependiente de la duración.
- Dictado multilingüe para usuarios de varios idiomas: cubre al menos ocho idiomas en pruebas (español, inglés, alemán, francés, neerlandés, finés, vietnamita y mandarín).
- Extracción de actas por participante en entornos de reunión: al condicionar por hablante, se puede asociar cada frase a su orador sin postprocesado pesado.
- Transcripción de contenido de aprendizaje de idiomas (FLEURS procede de lecturas en voz alta) con dos voces de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye una comparación interna de tasa de error de caracteres entre los pesos de 8 y 16 bits (8 bits menos 16 bits; valores negativos indican menos errores con 8 bits):

| Grabaciones de prueba | Número | Diferencia (puntos) | Intervalo del 95% |
|---|---:|---:|---|
| Conversaciones en mandarín | 8 | 0.00 | -0.16 a 0.13 |
| Conversaciones en francés | 5 | -0.06 | -0.21 a 0.01 |
| Conversaciones en neerlandés | 4 | 0.12 | -0.02 a 0.28 |
| Finés, dos voces de lectura | 406 | 0.14 | -0.10 a 0.37 |
| Vietnamita, dos voces de lectura | 344 | -0.46 | -0.92 a 0.00 |
| Alemán, dos voces de lectura | 331 | 0.13 | -0.38 a 0.59 |
| Español, dos voces de lectura | 392 | -0.08 | -0.22 a 0.06 |
| Inglés, dos voces de lectura | 378 | -0.41 | -0.78 a -0.06 |

La media de los ocho idiomas es de 0,08 puntos menos de error, interpretada por los autores como ausencia de pérdida. No se ofrecen WER/CER absolutos frente a modelos similares.

## Requisitos de hardware

- Plataforma: macOS 14 o superior con Apple silicon (Core ML y Neural Engine).
- VRAM/memoria: en un M4 Pro con Neural Engine, cinco minutos de una reunión en mandarín con cuatro personas en tiempo real consumen 879 MB de memoria (frente a 1.642 MB de la versión de 16 bits).
- Tamaño en disco: el repo pesa 2,3 GB; el encoder `joined_int8.mlmodelc` ocupa 750,3 MB, el decoder `decoder_joint.mlmodelc` 48,8 MB, el tokenizador 285 KB y los metadatos 3,8 KB (11 archivos en total).
- GPU compatibles: no disponible (el formato Core ML es específico de Apple; no hay despliegue en A100, H100 o RTX 4090).
- Opciones de despliegue: Core ML nativo en macOS; no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el M4 Pro, el 95% de los pasos tarda como máximo 96 ms para 560 ms de audio, lo que da un margen holgado para tiempo real; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / bloque | Licencia | Notas |
|---|---|---|---|---|
| GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml | 0.6B | Streaming, 560 ms | openmdw-1.1 + NVIDIA Open Model License | Solo Core ML (macOS 14+, Apple silicon); requiere diarizador externo |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0.6B | Streaming | no disponible | Modelo base multilingüe de NVIDIA |
| nvidia/multitalker-parakeet-streaming-0.6b-v1 | 0.6B | Streaming | no disponible | Modelo base multihablante de NVIDIA |
| FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-CoreML | 0.6B | no disponible | no disponible | Conversión a Core ML del modelo multilingüe; fuente del decoder y tokenizador reutilizados |

No se dispone de datos comparativos de rendimiento (WER/CER) frente a estos u otros modelos.

## Limitaciones y advertencias

- Requiere un diarizador externo que asigne quién habla en cada instante; debe ejecutarse una pasada por cada participante.
- Solo funciona en macOS 14 o superior sobre Apple silicon; no hay soporte para Linux, Windows, GPU NVIDIA o despliegue en servidores.
- Es una creación de Goodnotes; NVIDIA no lo ha revisado ni lo respalda.
- Multilingüismo limitado a los idiomas vistos en entrenamiento y pruebas (documentados ocho); el rendimiento en otros no está garantizado ni evaluado.
- Entre los pesos de 8 y 16 bits el texto difiere entre un 2 y un 6% de caracteres en conversaciones, pese a diferencias medias pequeñas en CER.
- El entrenamiento se hizo con corpus pequeños de reuniones (AliMeeting, AMI, NOTSOFAR) y lecturas (FLEURS), con dominio acotado a voz; el rendimiento en audio fuera de dominio (música, ruido extremo, llamadas telefónicas) no está documentado.
- Las pruebas de longitudes de tres horas se realizaron con streams de audio extensos, pero no se aseguran la cobertura de todos los contenidos.
- Restricciones legales múltiples: openmdw-1.1 y NVIDIA Open Model License; revisar `LICENSES.md` antes de uso comercial.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que limita la evidencia comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml
- Licencias: https://huggingface.co/GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml/blob/main/LICENSES.md
- Modelo base multihablante: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1
- Modelo base multilingüe: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversión FluidInference: https://huggingface.co/FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-CoreML
- Dataset AliMeeting: https://www.openslr.org/119/
- Dataset AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Dataset NOTSOFAR-1: https://github.com/microsoft/NOTSOFAR1-Challenge
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Revisión de 16 bits: commit `084a830236d162999b693c0c09d143b542bbe3f1` del repositorio de GoodnotesLtd
