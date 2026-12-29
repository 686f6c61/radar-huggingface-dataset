# csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5

## Resumen

csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5 es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) Haas-ja-v1.5 de Third Intelligence, empaquetada para su uso con sherpa-onnx en modo offline y en japonés. El paquete incluye dos precisiones (FP32 e INT8) y los tres grafos propios de un transductor NeMo con decodificación TDT (Token-and-Duration Transducer): encoder, decoder y joiner.

La particularidad de esta exportación es que el grafo del decoder acepta un ID de modo en cada paso de predicción: `0` selecciona el modo `verbatim` (predeterminado) y `1` selecciona `intended`. Este mecanismo permite obtener transcripciones literales o normalizadas según la necesidad, algo poco habitual en modelos ASR empaquetados para inferencia local.

El modelo es relevante para desarrolladores que necesitan ASR japonés sin conexión, con despliegue ligero vía ONNX Runtime y sin dependencias de frameworks de entrenamiento. Su limitación principal es que el runtime C++ actual de sherpa-onnx para transductores NeMo todavía no pasa la entrada de modo al decoder, por lo que los grafos con soporte de modo requieren una actualización del runtime o el uso de Python con ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor NeMo con decodificacion TDT (Token-and-Duration Transducer): encoder + decoder + joiner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio) |
| Tipos de cuantizacion | FP32 e INT8 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con datos externos para el encoder: `encoder.weights` / `encoder.int8.weights`) |

## Arquitectura y entrenamiento

La arquitectura es un transductor NeMo de tipo TDT, compuesto por tres grafos ONNX independientes: encoder, decoder y joiner. El encoder utiliza datos externos almacenados en archivos `.weights` que deben permanecer junto al grafo correspondiente; ONNX Runtime los carga automáticamente cuando están en el mismo directorio. El decoder incorpora una entrada de modo por paso de predicción (`0` = `verbatim`, `1` = `intended`), lo que permite alternar entre transcripción literal y normalizada.

Los pesos de origen proceden de third-intelligence/Haas-ja-v1.5, distribuido bajo Apache-2.0. Los scripts de exportación forman parte del repositorio sherpa-onnx (también Apache-2.0) y se ejecutan en GitHub Actions mediante el flujo `.github/workflows/export-nemo-haas-ja-v1.5.yaml`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO. Tampoco se exportan en este paquete la inscripción de hablantes (speaker enrollment) ni el streaming con búfer.

## Capacidades

- Reconocimiento automático del habla en japonés en modo offline, en precisiones FP32 e INT8.
- Dos modos de transcripción seleccionables mediante el ID de modo del decoder: `verbatim` (literal) e `intended` (normalizado).
- Inferencia con ONNX Runtime en Python, con scripts de prueba incluidos (`scripts/nemo/haas-ja-v1.5/run.sh` y `test_onnx.py`).
- Compatibilidad con el ecosistema sherpa-onnx, que ofrece API en C++, Python y otros lenguajes, si bien el runtime C++ NeMo actual no soporta aún la entrada de modo.
- Incluye archivos de vocabulario (`tokens.txt` y `bpe.vocab`) y audios de prueba en japonés bajo `test_wavs/`.
- No incluye soporte de visión, audio generativo, tool calling ni razonamiento multi-paso: es un modelo estrictamente ASR.

## Casos de uso

- Transcripción offline de reuniones en japonés: el modelo procesa archivos de audio localmente con ONNX Runtime, sin enviar datos a la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Subtitulado automático de vídeo o audio en japonés: el modo `intended` produce transcripciones normalizadas adecuadas para subtítulos, mientras que el modo `verbatim` conserva las formulaciones literales.
- Integración en aplicaciones de escritorio o móviles con sherpa-onnx: el paquete INT8 reduce el peso y permite ejecutar ASR japonés en dispositivos con recursos limitados.
- Procesamiento por lotes de archivos de audio: los tres grafos ONNX son exportables e invocables desde Python, lo que facilita pipelines de transcripción masiva.
- Accesibilidad y dictado por voz: el modelo puede alimentar funcionalidades de entrada por voz en japonés dentro de herramientas ofimáticas, con la ventaja de no requerir conexión.
- Investigación comparativa de cuantización: el paquete ofrece FP32 e INT8 del mismo modelo base, lo que permite medir el impacto de la cuantización en precisión y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño total del repositorio es de 2,5 GB e incluye ambas precisiones, por lo que el paquete FP32 será sustancialmente mayor que el INT8.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible (no se especifican requisitos mínimos; el paquete INT8 está pensado para despliegue ligero, pero no se confirma la compatibilidad con GPU concretas).
- Opciones de despliegue: ONNX Runtime (Python y, previa actualización del runtime, C++ vía sherpa-onnx); también es posible servir los grafos con cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5 | no disponible | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, ONNX (FP32/INT8) |
| third-intelligence/Haas-ja-v1.5 | no disponible | no disponible | sin benchmarks publicados | Apache-2.0 | modelo base en Hugging Face |
| Otros modelos ASR japoneses de sherpa-onnx | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El runtime C++ NeMo actual de sherpa-onnx no pasa la entrada de modo al decoder; los grafos con soporte de modo requieren una actualización del runtime o el uso de Python con ONNX Runtime.
- Speaker enrollment y streaming con búfer no están exportados en este paquete.
- El encoder depende de archivos de datos externos (`.weights`) que deben mantenerse junto al grafo; su ausencia rompe la carga.
- Solo soporta japonés; no está documentado el rendimiento en otros idiomas.
- No hay datos publicados de benchmarks ni de tasas de error, por lo que no puede garantizarse su precisión en producción sin evaluación previa.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribución y distribución de la licencia; conviene conservar los avisos de copyright del modelo base y de sherpa-onnx.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Scripts de exportación: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/haas-ja-v1.5
- Flujo de GitHub Actions: https://github.com/k2-fsa/sherpa-onnx/blob/master/.github/workflows/export-nemo-haas-ja-v1.5.yaml
- Licencia sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
- Audio de prueba `ja2.wav`: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/ja2.wav
