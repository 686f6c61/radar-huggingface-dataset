# Lucasgitguy-co/Rumble-2.3-ONNX

## Resumen

Rumble-2.3-ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) Rumble-2.3, desarrollado por el usuario Lucasgitguy-co. Su objetivo es reproducir la inferencia del modelo original dentro del ecosistema sherpa-onnx, siguiendo el diseño Qwen3-ASR, de modo que pueda ejecutarse de forma autónoma en entornos de producción sin depender del stack de Transformers. El repositorio ocupa 3,0 GB e incluye el frontend convolucional, el encoder y el decoder, tanto en precisión completa como cuantizados en INT8.

El modelo original Rumble-2.3 se deriva de Reson8/Rumble-2-Flash y se entrenó con datos de FLEURS y Common Voice 17.0, con foco declarado en dos idiomas: galés (cy) y suajili (sw). La model card advierte explícitamente de que la "gate" de calidad ha fallado: Rumble-2.3 es la mejor opción medida para galés, pero para suajili conviene usar Rumble-2.1 (voz leída) o Rumble-2.2 (Common Voice), y para el resto de idiomas el modelo original Rumble-2-Flash rinde igual o algo mejor.

La relevancia práctica de esta ficha reside en el paquete ONNX: permite desplegar ASR multilingüe con sherpa-onnx 2.0.3, con variantes INT8 de 169 MB (encoder) y 407 MB (decoder), y con una degradación de precisión medida de menos de 1,5 puntos de tasa de error frente a la inferencia en Transformers sobre el mismo conjunto de clips. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diseño Qwen3-ASR (frontend convolucional + encoder + decoder autoregresivo) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Caché KV fija de 512 posiciones, compartida entre prompt, tokens de audio y salida; se recomienda audio de hasta unos 25 segundos por turno |
| Tipos de cuantizacion | FP32 y INT8 (cuantización dinámica de pesos del script de exportación) |
| Idiomas soportados | Galés (cy) y suajili (sw) declarados en la model card; la evaluación también cubre neerlandés, alemán, japonés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.onnx, decoder.onnx y variantes .int8.onnx) más ficheros de tokenizer |

Tamaños de ficheros declarados:

| Fichero | Tamano |
|---|---:|
| conv_frontend.onnx | 42 MB |
| encoder.onnx / encoder.int8.onnx | 669 MB / 169 MB |
| decoder.onnx / decoder.int8.onnx | 1,6 GB / 407 MB |
| tokenizer/ | ficheros de tokenizer |

## Arquitectura y entrenamiento

Rumble-2.3-ONNX reproduce en grafos ONNX la arquitectura Qwen3-ASR: un frontend convolucional que procesa la señal de audio, un encoder que produce las representaciones acústicas y un decoder autoregresivo que genera el texto con ayuda de un tokenizer. La exportación se realizó desde los safetensors en BF16 mergeados mediante el script `scripts/qwen3-asr/export_onnx.py` del proyecto sherpa-onnx (Apache 2.0, commit a6c85a24), con los parámetros `--max-total-len 512 --verify`. El paso de verificación comparó el grafo ONNX con PyTorch y reportó una diferencia máxima en el logit del decoder de 0,0016. Las variantes INT8 corresponden a la cuantización dinámica de pesos que aplica el propio script.

No se detalla en la información disponible el número de tokens de entrenamiento ni el esquema de ajuste (RLHF, DPO u otros) del modelo base. Los conjuntos de datos referenciados en las etiquetas y en la model card son google/fleurs y fixie-ai/common_voice_17_0. El modelo base es Lucasgitguy-co/Rumble-2.3, y la cadena de licencias remite al modelo original Reson8/Rumble-2-Flash, también Apache 2.0. El código de entrenamiento y evaluación se publica en el repositorio Gitguy268/rumble.

## Capacidades

- Reconocimiento automático del habla (ASR) offline con salida de transcripción de texto.
- Selección explícita de idioma en tiempo de decodificación (opción `language` del stream, por ejemplo "Welsh").
- Inferencia con sherpa-onnx 2.0.3 mediante `OfflineRecognizer.from_qwen3_asr`.
- Ejecución en CPU o GPU con ONNX Runtime, en precisión FP32 o INT8.
- Procesamiento por turnos de audio de hasta aproximadamente 25 segundos, limitado por la caché KV de 512 posiciones compartida entre prompt, audio y salida.
- Decodificación greedy; no se documentan modos de decodificación adicionales (beam search ni decodificación especulativa).
- No se documentan capacidad de visión, audio generativo, tool calling ni agentes, al tratarse de un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de audio en galés: el modelo es, según la model card, la mejor opción medida en galés tanto en FLEURS como en Common Voice, lo que lo hace indicado para subtitulado y transcripción de contenidos en esa lengua.
- Investigación y evaluación lingüística de idiomas de bajos recursos: con transcripciones de referencia y métricas de tasa de error se pueden comparar variantes (Rumble-2.1, 2.2, 2.3, 2-Flash) sobre corpus propios.
- Despliegue en dispositivos con sherpa-onnx: al ser grafos ONNX independientes del stack de Transformers, se puede integrar en aplicaciones Python, C++ o móviles que ya usen sherpa-onnx, eligiendo INT8 (169 MB + 407 MB) para reducir memoria.
- Transcripción por lotes de clips cortos: la ventana recomendada de hasta unos 25 segundos encaja en pipelines que troceen audio en utterances antes de encolar inferencias.
- Servicios de dictado o notas de voz en entornos con recursos limitados: la variante INT8 permite ejecución en servidores modestos o CPU, con pérdida de precisión medida de menos de un punto en la mayoría de idiomas evaluados.
- Validación de modelos base antes de sustituirlos: la tabla de errores sirve como punto de referencia para decidir si Rumble-2.3-ONNX es adecuado frente a Rumble-2-Flash o Rumble-2.2 según el idioma y el tipo de dominio (voz leída o Common Voice).

## Benchmarks y rendimiento

Resultados declarados en la model card: tasa de error en porcentaje sobre los mismos 20 clips de test de FLEURS por idioma (seed 2101), decodificación greedy con idioma indicado. El propio autor advierte de que 20 clips es una muestra pequeña y que diferencias de uno o dos puntos son en su mayoría ruido.

| Entorno y ficheros | Galés | Suajili | Neerlandés | Alemán | Japonés (CER) | Inglés |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 35,69 | 31,41 | 4,23 | 4,10 | 6,90 | 3,13 |
| ONNX FP32 (sherpa-onnx) | 34,07 | 30,94 | 5,03 | 4,10 | 6,90 | 3,13 |
| ONNX INT8 (sherpa-onnx) | 35,08 | 31,65 | 4,83 | 4,71 | 7,45 | 3,55 |

El autor indica que las dos configuraciones ONNX se mantienen a menos de 1,5 puntos de Transformers en estos clips, y que en Rumble-2.2 sherpa-onnx quedaba entre 3 y 6 puntos por detrás en galés, brecha que en Rumble-2.3 no se observa.

## Requisitos de hardware

- Memoria estimada por ficheros: el repositorio suma 3,0 GB; en FP32, encoder (669 MB) más decoder (1,6 GB) más frontend (42 MB), aproximadamente 2,3 GB de pesos, más overhead de runtime ONNX y la caché KV de 512 posiciones.
- En INT8, el conjunto encoder.int8.onnx (169 MB) más decoder.int8.onnx (407 MB) más frontend (42 MB) ronda los 618 MB de pesos, lo que permite ejecución holgada en CPU y en GPUs de consumo.
- GPU recomendadas: no se indican modelos concretos en la documentación; la referencia de precisión utilizada en la evaluación es MPS fp16, lo que sugiere ejecución viable en Apple Silicon. Por tamaño de pesos, cabe en RTX 3060/4060 de 8 GB y superiores en FP32, y en GPUs de consumo y placas integradas en INT8.
- Opciones de despliegue: sherpa-onnx 2.0.3 mediante `OfflineRecognizer.from_qwen3_asr`; ONNX Runtime en CPU o GPU. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI al no ser un GGUF ni un transformer de texto estándar.
- Latencia y throughput: no disponibles. Solo se indica que la verificación de exportación midió una diferencia máxima de logits de 0,0016 frente a PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.3-ONNX | no disponible | Caché KV de 512 posiciones, audio de hasta ~25 s | ERR 34,07 (galés) y 30,94 (suajili) en FP32 sobre 20 clips de FLEURS | Apache 2.0 | ONNX en Hugging Face, sherpa-onnx |
| Rumble-2.3 (base) | no disponible | no disponible | Mismo modelo origen, en safetensors | Apache 2.0 | Hugging Face |
| Rumble-2.2 | no disponible | no disponible | Mejor en Common Voice para suajili; sherpa-onnx quedó 3-6 puntos por detrás en galés | no disponible | Hugging Face |
| Reson8/Rumble-2-Flash (base original) | no disponible | no disponible | Igual o algo mejor que Rumble-2.3 en idiomas distintos del galés | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card declara "Gate: FAILED": el modelo no supera la puerta de calidad declarada por el autor. Para suajili se recomienda Rumble-2.1 en voz leída o Rumble-2.2 en Common Voice; para otros idiomas, Rumble-2-Flash es igual o mejor.
- Las tasas de error en galés (34-35 %) y suajili (31-32 %) son altas, lo que limita su uso en producción sin revisión humana.
- La evaluación se hizo con 20 clips por idioma; los resultados tienen alta varianza y no permiten conclusiones finas.
- La caché KV fija de 512 posiciones obliga a trabajar con utterances de hasta unos 25 segundos; audio más largo requiere segmentación previa y puede provocar truncamientos o errores.
- La decodificación es greedy y en la evaluación se proporciona el idioma de forma explícita; no se documenta el comportamiento con detección automática de idioma.
- Se trata de un modelo de reconocimiento del habla: no cubre otras tareas de texto, visión ni agentes.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin garantías; conviene revisar las condiciones de los conjuntos de datos originales (FLEURS, Common Voice 17.0) para usos derivados.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con acentos no representados; no se publican estudios de sesgos.
- No se ha publicado documentación sobre requisitos de hardware, latencia ni throughput.

## Enlaces

- [Modelo en Hugging Face: Lucasgitguy-co/Rumble-2.3-ONNX](https://huggingface.co/Lucasgitguy-co/Rumble-2.3-ONNX)
- [Modelo base: Lucasgitguy-co/Rumble-2.3](https://huggingface.co/Lucasgitguy-co/Rumble-2.3)
- [Modelo original: Reson8/Rumble-2-Flash](https://huggingface.co/Reson8/Rumble-2-Flash)
- [Repositorio de código y evaluación: Gitguy268/rumble](https://github.com/Gitguy268/rumble)
- [Repositorio sherpa-onnx (k2-fsa)](https://github.com/k2-fsa/sherpa-onnx)
- [Dataset google/fleurs](https://huggingface.co/datasets/google/fleurs)
- [Dataset fixie-ai/common_voice_17_0](https://huggingface.co/datasets/fixie-ai/common_voice_17_0)
