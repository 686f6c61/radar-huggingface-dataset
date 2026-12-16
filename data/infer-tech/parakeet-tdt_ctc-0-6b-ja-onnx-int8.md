# infer-tech/parakeet-tdt_ctc-0.6b-ja-onnx-int8

## Resumen

`infer-tech/parakeet-tdt_ctc-0.6b-ja-onnx-int8` es la rama transducer (TDT) del modelo de reconocimiento automático del habla `nvidia/parakeet-tdt_ctc-0.6b-ja` de NVIDIA, exportada a ONNX y cuantizada a int8 para su ejecución en CPU con sherpa-onnx. Se trata de una conversión de formato y precisión, no de un modelo reentrenado: los pesos provienen íntegramente del checkpoint original en japonés.

El modelo resuelve transcripción de voz a texto en japonés con un tamaño de 0,6 mil millones de parámetros, lo que permite desplegarlo en entornos sin GPU. La cuantización dinámica int8 reduce el repositorio a 0,7 GB, con un encoder de 652 MB, un decoder de 8,6 MB y un joiner de 3,1 MB.

Su relevancia radica en que ofrece una alternativa ligera y portable para ASR en japonés dentro de pipelines de sherpa-onnx, con licencia CC BY 4.0 que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Parakeet TDT (transducer: encoder, decoder y joint network); rama CTC no incluida |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder QUInt8, decoder y joiner QInt8, cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo es un transducer TDT (Token-and-Duration Transducer) de NeMo, compuesto por un encoder acústico, una red de predicción (decoder) y una red conjunta (joiner). La exportación a ONNX se realizó con NeMo siguiendo el script `scripts/nemo/parakeet-tdt-0.6b-v2/export_onnx.py` de sherpa-onnx, y la cuantización se aplicó con cuantización dinámica de ONNX Runtime. Se añadieron los metadatos que sherpa-onnx lee en el encoder.

Los pesos no fueron reentrenados ni ajustados finamente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla en japonés (transcripción de audio a texto).
- Decodificación greedy mediante sherpa-onnx (`decoding_method="greedy_search"`).
- Entrada de audio a 16 kHz mono en float32.
- Ejecución en CPU gracias a la cuantización int8.
- No incluye la rama CTC del modelo original.
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones en japonés: el modelo puede procesar audio de 16 kHz mono y generar texto en CPU, adecuado para servidores sin GPU.
- Subtitulado de vídeo en japonés: integración en pipelines de sherpa-onnx para generar subtítulos en tiempo casi real con decodificación greedy.
- Atención al cliente por voz en japonés: transcripción de llamadas para análisis posterior o generación de registros, aprovechando el bajo consumo de recursos.
- Dictado por voz en aplicaciones de escritorio: despliegue local en equipos sin GPU mediante los ficheros ONNX int8.
- Indexación y búsqueda de archivos de audio en japonés: conversión masiva de grabaciones a texto para motores de búsqueda.
- Sistemas embebidos o de borde: ejecución en dispositivos con CPU y memoria limitada gracias al tamaño de 0,7 GB del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el repositorio ocupa 0,7 GB en disco y la memoria en ejecución depende del runtime de ONNX.
- GPU recomendadas: no disponible; el modelo está orientado a CPU con sherpa-onnx.
- Cabe en consumer GPU: no disponible (no se documenta despliegue en GPU).
- Opciones de despliegue: sherpa-onnx (Python y otros bindings), mediante `OfflineRecognizer.from_transducer` con `model_type="nemo_transducer"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| infer-tech/parakeet-tdt_ctc-0.6b-ja-onnx-int8 | 0,6 B | no disponible | ja | CC BY 4.0 | ONNX int8 |
| nvidia/parakeet-tdt_ctc-0.6b-ja | 0,6 B | no disponible | ja | CC BY 4.0 | NeMo |
| Alternativas ASR en japonés | no disponible | no disponible | ja | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no es multilingüe.
- No incluye la rama CTC del modelo original, por lo que no se puede usar decodificación CTC.
- Los pesos no fueron reentrenados ni ajustados; cualquier limitación del modelo base se hereda.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos o vocabulario especializado, aunque no se documentan tasas concretas.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar a NVIDIA como autor original y a infer-tech por la conversión.
- El modelo está pensado para sherpa-onnx; su uso fuera de ese runtime requiere adaptar los metadatos y el formato de entrada.
- No se documentan sesgos específicos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/infer-tech/parakeet-tdt_ctc-0.6b-ja-onnx-int8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
