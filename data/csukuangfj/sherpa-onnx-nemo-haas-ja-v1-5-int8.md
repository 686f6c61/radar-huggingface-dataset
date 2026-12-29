# csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int8

## Resumen

`sherpa-onnx-nemo-haas-ja-v1.5-int8` es el paquete de exportación a ONNX en precisión INT8 del modelo de reconocimiento automático del habla (ASR) Haas-ja-v1.5, desarrollado por Third Intelligence y redistribuido por csukuangfj dentro del ecosistema sherpa-onnx. Está pensado para transcripción offline de japonés con el runtime NeMo transducer de sherpa-onnx, sin necesidad de conexión a red ni de un servidor de inferencia.

El modelo se distribuye como un grafo transducer TDT (Token-and-Duration Transducer) en formato ONNX: un encoder, un decoder y un joiner. El decoder acepta un identificador de modo en cada paso de predicción (`0` para modo `verbatim` y `1` para modo `intended`), lo que permite alternar entre una transcripción literal y una interpretación más natural del audio. El paquete incluye además los ficheros de vocabulario (`tokens.txt` y `bpe.vocab`) y muestras WAV de prueba.

Su relevancia actual es práctica: ofrece una opción ligera (unos 0,7 GB de repositorio) con licencia Apache-2.0 para integrar ASR japonés en entornos de escritorio, móviles o dispositivos embebidos, aunque con una advertencia importante: el runtime C++ actual de sherpa-onnx todavía no pasa la entrada de modo al decoder, por lo que estos grafos requieren una actualización del runtime para cargarse desde la API en C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo transducer TDT (Token-and-Duration Transducer) exportado a ONNX: encoder, decoder y joiner |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (este paquete) y FP32 (paquete `sherpa-onnx-nemo-haas-ja-v1.5/`) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder con ficheros de datos externos `encoder.int8.weights`, decoder y joiner en ONNX); vocabulario en `tokens.txt` y `bpe.vocab` |

## Arquitectura y entrenamiento

La arquitectura es la propia de un transducer NeMo TDT, una variante de RNNT (Recurrent Neural Network Transducer) en la que cada predicción del decoder emite conjuntamente un token y una duración, lo que reduce el número de pasos de decodificación frente a un transducer clásico. La exportación divide el modelo en tres grafos ONNX independientes: `encoder.int8.onnx`, `decoder.int8.onnx` y `joiner.int8.onnx`. El grafo del encoder utiliza datos externos, por lo que el fichero `encoder.int8.weights` debe permanecer junto a él para que ONNX Runtime lo cargue automáticamente.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el esquema de optimización (RLHF, DPO u otros) ni detalles internos del entrenamiento del modelo base `third-intelligence/Haas-ja-v1.5`. La innovación destacable de esta exportación concreta es el soporte de modo en el decoder: cada paso de predicción recibe un ID (`0` = `verbatim`, `1` = `intended`), lo que permite seleccionar entre transcripción literal e interpretada. El script de exportación y las pruebas se ejecutan mediante GitHub Actions en el repositorio de sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla en japones en modo offline, sin dependencia de servicios en la nube.
- Dos modos de transcripcion seleccionables mediante un ID en el decoder: `verbatim` (literal) e `intended` (interpretado).
- Inferencia con ONNX Runtime, lo que permite ejecucion en CPU y en dispositivos con recursos limitados.
- Soporte de cuantizacion INT8 para reducir el tamano del modelo y los requisitos de memoria.
- No se documentan capacidades de puntuacion, diarizacion, enrolamiento de hablante, traduccion ni deteccion de idioma.
- El enrolamiento de hablante y el streaming con buffer no estan exportados en este paquete.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo, al tratarse de un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en japones: el modelo puede procesar grabaciones completas offline, lo que resulta adecuado para aplicaciones de escritorio o móviles donde no se quiere enviar audio a un servicio externo.
- Subtitulado de contenido audiovisual japonés: al disponer de los modos `verbatim` e `intended`, se pueden generar subtítulos literales o versiones más legibles según el destino del contenido.
- Sistemas de atención al cliente en japonés: integración en plataformas de soporte para convertir llamadas grabadas en texto consultable, con la ventaja de ser 100 % local.
- Asistentes de voz para dispositivos embebidos: el paquete INT8 y la ejecución con ONNX Runtime permiten desplegar ASR en hardware con memoria limitada, como Raspberry Pi o dispositivos IoT con CPU.
- Accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en entornos de habla japonesa.
- Pipeline de investigación en ASR: como base de referencia o punto de partida para experimentos de transcripción japonesa con sherpa-onnx, thanks a que el repositorio incluye scripts de exportación y WAV de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible como cifra publicada; el repositorio completo ocupa 0,7 GB, por lo que el paquete INT8 cabe holgadamente en memoria de dispositivos con 1-2 GB de RAM disponibles.
- GPU recomendadas: no se especifican; ONNX Runtime permite ejecución en CPU y en GPU compatibles con las ejecuciones de ONNX Runtime (CUDA, DirectML, CoreML, etc.).
- Cabe en GPU de consumo: sí, siempre que el runtime ONNX soporte la ejecución; no se publican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (Python y C++ a través de sherpa-onnx), con scripts de prueba en `scripts/nemo/haas-ja-v1.5/`.
- Latencia y throughput estimados: no disponible.
- Advertencia de despliegue: el runtime C++ NeMo transducer de sherpa-onnx todavía no pasa la entrada de modo al decoder, por lo que la API en C++ no puede cargar estos grafos hasta que se actualice el runtime.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `sherpa-onnx-nemo-haas-ja-v1.5-int8` | NeMo TDT (ASR) | `ja` | ONNX INT8 | Apache-2.0 | Paquete de exportación de Haas-ja-v1.5; modo `verbatim`/`intended`; runtime C++ pendiente de actualización |
| `third-intelligence/Haas-ja-v1.5` | ASR (modelo base) | `ja` | Pesos originales NeMo | Apache-2.0 | Modelo base del que deriva este paquete; no se detallan specs adicionales en la información disponible |
| Otros modelos NeMo ASR de sherpa-onnx | NeMo transducer | Diversos | ONNX | Apache-2.0 | No se dispone de datos específicos para comparar |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El runtime C++ de sherpa-onnx todavía no suministra la entrada de modo al decoder; los grafos con modo requieren una actualización del runtime para poder cargarse desde la API en C++.
- El enrolamiento de hablante y el streaming con buffer no están exportados en este paquete.
- Solo se soporta japonés (`ja`); no hay capacidades multilingües documentadas.
- No se publican datos de arquitectura interna (número de parámetros), datos de entrenamiento ni benchmarks, por lo que no es posible evaluar el rendimiento de forma cuantitativa.
- Licencia Apache-2.0: permite uso comercial y modificación, pero es obligatorio conservar los avisos de copyright y la propia licencia; el modelo base también está bajo Apache-2.0.
- Riesgo de alucinación y errores de transcripción no cuantificado; en producción conviene validar con muestras propias y, si es posible, con un modelo de verificación posterior.
- El repositorio tiene pocas descargas y likes en el momento de la consulta, por lo que puede considerarse un paquete recién publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int8
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Script de exportación: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/haas-ja-v1.5
- Workflow de exportación: https://github.com/k2-fsa/sherpa-onnx/blob/master/.github/workflows/export-nemo-haas-ja-v1.5.yaml
- Licencia sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
- Release de modelos ASR (incluye `ja2.wav`): https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/ja2.wav
