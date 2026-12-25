# cstr/audar-asr-v1-flash-GGUF

## Resumen

Audar-ASR-V1-Flash GGUF es una conversión a formato GGUF del modelo de reconocimiento automático de voz audarai/Audar-ASR-V1-Flash, un fine-tune de la arquitectura Qwen3-ASR-0.6B desarrollado por AudarAI. El modelo original está especializado en árabe, sus dialectos y habla mixta de árabe e inglés, con soporte adicional para otros 28 idiomas. Esta conversión la publica el usuario `cstr` para utilizarla con el motor CrispASR, e incluye el codificador de audio completo dentro de los propios ficheros GGUF.

Con 938 millones de parámetros y un repositorio de 3,6 GB, la conversión ofrece cuatro ficheros: F16 (1,88 GB), Q8_0 (1,01 GB, opción por defecto), Q4_K (669 MB) y una matriz de importancia para la cuantización Q4_K. Los ficheros GGUF permiten ejecutar el modelo en CPU con CrispASR, lo que facilita el despliegue en entornos sin GPU y en aplicaciones de transcripción en tiempo real o procesamiento por lotes.

La relevancia de esta ficha radica en que es una conversión no oficial: AudarAI no respalda esta publicación, y para usar el modelo con llama.cpp hay que acudir a los GGUF del repositorio original de AudarAI. Aun así, las mediciones publicadas muestran una tasa de error por palabra (WER) de entre el 11,0 % y el 12,5 % en el conjunto de test FLEURS `ar_eg`, frente al 15,7 %–20,0 % del Qwen3-ASR-0.6B base en las mismas condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de codificador de audio y decodificador de texto (base Qwen3-ASR-0.6B, segmento ASR) |
| Parametros totales | 938.034.704 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible para esta conversión (la arquitectura base es Qwen3-ASR-0.6B; no se detalla la ventana de audio en la información disponible) |
| Tipos de cuantizacion | F16, Q8_0 (por defecto), Q4_K con matriz de importancia (Q4_K + imatrix); el codificador de audio se mantiene en Q8_0 con proyecciones de salida en F16 y las matrices `attn_v` y `ffn_down` del decodificador de texto en Q6_K dentro del Q4_K |
| Idiomas soportados | Árabe (y dialectos), inglés y habla mixta árabe-inglés; según el autor, 28 idiomas adicionales no detallados en la información disponible |
| Licencia | AudarAI Open License v1.0 (permite uso comercial y redistribución, con obligación de conservar avisos y texto de licencia) |
| Formato de pesos | GGUF |

Tamaños de ficheros:

| Fichero | Tamano | WER (FLEURS ar_eg) | sha256 |
|---|---|---|---|
| `audar-asr-v1-flash-q8_0.gguf` (por defecto) | 1,01 GB | 11,0 % | `cc978d0d3e604773d4143d7733d5872fec0ffc6ad192d0e2fcfeba034ecb352f` |
| `audar-asr-v1-flash-q4_k.gguf` | 669 MB | 12,5 % | `67f465369f88937cb548ac8ae067e9426765df82fa50fded781e2faf731227d5` |
| `audar-asr-v1-flash-f16.gguf` | 1,88 GB | 11,6 % | `e820b1a4718ce50bbc606cf2fe533a25cb223005faae5a9fed04cc84bf83ecb8` |
| `audar-asr-v1-flash-ml10ar.imatrix.gguf` | 0,9 MB | No aplica (matriz de importancia) | `7e65d60555e53a98615c54061d9c9b8c55ebf9c6459bcdde0d51b76aab660d7f` |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Qwen3-ASR-0.6B, una arquitectura de reconocimiento de voz compuesta por un codificador de audio y un decodificador de texto de tipo Transformer. En esta conversión participan ambos componentes: los GGUF contienen el modelo completo, incluido el codificador de audio, de modo que pueden ejecutarse directamente con CrispASR sin depender del modelo base en formato original.

La conversión se realizó con el script `models/convert-qwen3-asr-to-gguf.py` para el fichero F16 y con `crispasr-quantize` para las cuantizaciones. La matriz de importancia usada en el Q4_K se generó con 156 clips: 120 del conjunto `cstr/crispasr-imatrix-calib` (carpeta `ml10/`, diez idiomas, doce en árabe) y 36 del conjunto de desarrollo FLEURS `ar_eg`, sin solapamiento con el conjunto de test. No se ha reentrenado ningún peso: las diferencias respecto al original son únicamente de conversión de formato y cuantización.

El autor de la conversión verificó la correspondencia con el original: en 27 etapas comparadas entre el F16 y el original en 32 bits de coma flotante (CPU, `qwen-asr` 0.0.6), la similitud coseno fue de 0,999998 o superior, y el F16 produjo exactamente el mismo texto en 40 de 40 clips en árabe.

## Capacidades

- Reconocimiento automático de voz en árabe, con cobertura de dialectos árabes y habla mixta árabe-inglés.
- Reconocimiento de voz en inglés y en los otros 28 idiomas indicados por el autor original.
- Detección automática de idioma cuando no se especifica el parámetro `-l`.
- Funcionamiento en CPU, sin requerir GPU, gracias al formato GGUF y al soporte de CrispASR.
- Transcripción mediante prompt de idioma explícito (`-l ar`), recomendado por AudarAI.
- Ejecución con cuantizaciones agresivas (Q4_K) manteniendo el codificador de audio en Q8_0 para preservar calidad acústica.
- No se han documentado en la información disponible capacidades de traducción, diarización de hablantes, marcas de tiempo, puntuación explícita o razonamiento multilingüe más allá del ASR.

## Casos de uso

- Transcripción de audio en árabe en aplicaciones de subtitulado: el modelo puede transcribir grabaciones con habla en árabe estándar o dialectos y exportar texto para subtítulos; el Q8_0 ofrece un WER del 11,0 % en habla leída de FLEURS `ar_eg`.
- Procesamiento por lotes en servidores sin GPU: con el fichero Q4_K de 669 MB se puede transcribir en CPU, lo que reduce costes en pipelines de archivo masivo de audio.
- Atención al cliente en árabe: transcripción de llamadas o mensajes de voz de usuarios para clasificación y generación de respuestas en sistemas de soporte, aprovechando el soporte de dialectos árabes.
- Aplicaciones en dispositivos con recursos limitados: el Q4_K cabe en memoria de equipos modestos (menos de 1 GB de pesos) y puede integrarse en utilidades locales de dictado o notas de voz.
- Análisis de contenido audiovisual en árabe e inglés: transcripción de entrevistas, podcasts o vídeos para búsqueda y generación de resúmenes combinando habla mixta árabe-inglés.
- Automatización de documentos de voz en entornos empresariales: transcripciones de reuniones en inglés y árabe usando CrispASR en servidores Linux con CPU.
- Investigación en ASR árabe: evaluación comparativa de cuantizaciones (F16 frente a Q8_0 y Q4_K) y estudios de robustez dialectal usando los ficheros GGUF como referencia reproducible.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a WER sobre 120 clips (2.240 palabras) del conjunto de test FLEURS `ar_eg`, habla leída, en CPU, con `-l ar` y normalización de marcas vocálicas, puntuación y formas de alef, ya y ta marbuta.

| Modelo | F16 | Q8_0 | Q4_K |
|---|---|---|---|
| Audar-ASR-V1-Flash | 11,6 % | 11,0 % | 12,5 % |
| Qwen3-ASR-0.6B | 15,7 % | No medido | 20,0 % |

El Q4_K se generó con matriz de importancia; sin ella la tasa fue del 13,0 %. Con 120 clips, el autor indica que la diferencia entre el Q4_K y el F16 no es estadísticamente significativa (los intervalos del 95 % incluyen cero). Los dialectos, las grabaciones ruidosas y los otros idiomas no se midieron en esta conversión; la model card original de AudarAI contiene resultados para seis conjuntos de test de árabe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de pesos, F16 requiere en torno a 1,88 GB de memoria, Q8_0 en torno a 1,01 GB y Q4_K en torno a 669 MB, más el espacio de trabajo de inferencia.
- GPU recomendadas: no se especifican; la conversión está orientada a ejecutarse en CPU con CrispASR, por lo que cualquier GPU consumer con soporte GGUF (por ejemplo, RTX 4090 o gamas inferiores) podría ejecutarla, aunque no hay mediciones publicadas.
- Cabida en GPU consumer: sí, según el tamaño de los ficheros, con margen amplio en tarjetas de 4 GB o superiores; no se han documentado pruebas concretas en la información disponible.
- Opciones de despliegue: CrispASR con los ficheros de este repositorio (`crispasr --backend audar-asr-v1-flash -m auto --auto-download -l ar -f audio.wav`); para llama.cpp hay que usar los GGUF del repositorio propio de AudarAI.
- Latencia y throughput estimados: no disponibles; las mediciones publicadas se hicieron en CPU sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS ar_eg (Q8_0 / Q4_K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audar-ASR-V1-Flash GGUF (esta conversión) | 938 M | No disponible | 11,0 % / 12,5 % | AudarAI Open License v1.0 | GGUF para CrispASR (este repo); GGUF para llama.cpp en el repo de AudarAI |
| Qwen3-ASR-0.6B | 0,6 B (aprox.) | No disponible | No medido / 20,0 % (F16: 15,7 %) | No disponible en la información | Modelo base de Qwen |
| Audar-ASR-V1-Flash original (audarai/Audar-ASR-V1-Flash) | 938 M | No disponible | Resultados para seis conjuntos de test de árabe según su card | AudarAI Open License v1.0 | Hugging Face, formato original |

## Limitaciones y advertencias

- Conversión no oficial: AudarAI no respalda esta publicación y no es una release oficial de AudarAI.
- Los resultados de WER se limitaron a un único conjunto (FLEURS `ar_eg`, habla leída); no se midieron dialectos, grabaciones ruidosas ni los otros 28 idiomas.
- Con 120 clips de test, la diferencia entre Q4_K y F16 no es estadísticamente significativa según el propio autor.
- La cuantización Q4_K retiene el codificador de audio en Q8_0 y parte del decodificador en Q6_K; degradarla más podría afectar a la calidad de transcripción.
- Para llama.cpp no sirven estos ficheros: hay que usar los GGUF del repositorio de AudarAI.
- Licencia AudarAI Open License v1.0: permite uso comercial y redistribución, pero exige conservar el texto de la licencia y los avisos; cualquier distribución debe incluir la nota de modificación (conversión a GGUF y cuantización por el proyecto CrispASR, sin reentrenamiento).
- Riesgo de alucinación en ASR: no hay datos publicados sobre inserciones espurias, repeticiones o comportamiento en silencio o ruido.
- El soporte de idioma depende del prompt; sin `-l` se activa la detección automática, que no está evaluada en esta conversión.
- No se dispone de contexto máximo de audio documentado en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/audar-asr-v1-flash-GGUF
- Modelo base original: https://huggingface.co/audarai/Audar-ASR-V1-Flash
- Proyecto CrispASR: https://github.com/CrispStrobe/CrispASR
- Conjunto de calibración para la matriz de importancia: https://huggingface.co/datasets/cstr/crispasr-imatrix-calib
- Texto de licencia: https://www.audarai.com/license/audarai-open-license-v1.0
- Model card original incluida en el repositorio: `UPSTREAM_MODEL_CARD.md` en el propio repo
