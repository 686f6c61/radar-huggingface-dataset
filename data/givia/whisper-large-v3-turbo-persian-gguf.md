# givia/whisper-large-v3-turbo-persian-gguf

## Resumen

Whisper large-v3-turbo — Persian (Farsi), GGUF es una version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla givia/whisper-large-v3-turbo-persian, un ajuste fino de Whisper large-v3-turbo especializado en persa irani. Lo desarrolla el usuario givia y esta pensado para su uso con el motor transcribe.cpp, una implementacion en C/C++ derivada del ecosistema whisper.cpp. El modelo resuelve la transcripcion de audio en persa con una precision cercana a la del modelo original en transformers, pero con un peso mucho menor gracias a la cuantizacion.

La version v5, publicada el 7 de diciembre de 2026, recupera la prediccion de marcas de tiempo, lo que permite dividir audio largo por frases en lugar de ventanas fijas de 30 segundos que cortaban palabras. Segun la model card, esto mejora unos 2 puntos la precision en transcribe.cpp respecto a la v4. El repositorio incluye varias cuantizaciones (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con tamanos de entre 1,6 GB y 536 MB.

El modelo tiene 808.904.208 parametros reales en safetensors, segun los metadatos de Hugging Face, y esta disponible bajo licencia CC-BY-4.0. Su relevancia actual radica en que permite desplegar transcripcion de persa de calidad en CPU y GPU de consumo, con una penalizacion por cuantizacion practicamente nula (0,1 puntos de WER medio respecto a F16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Persa (fa), solo persa irani segun la model card |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (tambien existen pesos transformers en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo, un transformer encoder-decoder con atencion estandar disenado para reconocimiento automatico del habla. El ajuste fino se realizo sobre el modelo base givia/whisper-large-v3-turbo-persian, cuyo entrenamiento utilizo material con licencia CC-BY, incluyendo FLEURS (Google, CC-BY-4.0), YODAS2 (ESPnet/CMU, CC-BY-3.0) y videos y subtitulos de 96 canales de YouTube con licencia Creative Commons, con un total de horas de audio variable por canal (entre 1,6 y 5,0 horas en los canales listados).

La conversion a GGUF se hizo con el script `convert-whisper.py` de transcribe.cpp y la cuantizacion con la herramienta `transcribe-quantize`. La innovacion destacable de la version v5 es la recuperacion de la prediccion de marcas de tiempo, que permite segmentar audio largo por frases y evita el corte de palabras en ventanas fijas. No se detalla en la informacion disponible si hubo RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Transcripcion de voz a texto en persa (farsi) con salida a nivel de segmento y marcas de tiempo aproximadas a nivel de frase.
- Deteccion automatica de idioma (aunque se recomienda forzar `-l fa` para evitar errores en clips cortos o ruidosos).
- Procesamiento de audio largo mediante segmentacion por frases en la version v5.
- Ejecucion en CPU con un rendimiento de aproximadamente 8 veces mas rapido que tiempo real con Q4_K_M en un procesador de escritorio.
- Soporte de GPU mediante compilacion con `-DTRANSCRIBE_CUDA=ON`.
- Salida en formato JSONL por lotes (`--batch-jsonl`) con campo `segments`.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto a voz ni modo de razonamiento.

## Casos de uso

- Transcripcion de podcasts en persa: el modelo divide el audio por frases gracias a las marcas de tiempo de la v5, lo que permite procesar episodios de 70 minutos sin cortar palabras y con un WER de podcast de 12,0 en F16 y 12,4 en Q4_K_M.
- Subtitulado de videos de YouTube en persa: con las marcas de tiempo a nivel de frase y el bajo coste de cuantizacion, se puede generar subtitulos en un pipeline automatizado usando la salida de segmentos.
- Actas y notas de reuniones en persa: la transcripcion por segmentos permite dividir intervenciones y revisar el texto con marcas temporales aproximadas.
- Atencion al cliente y analisis de llamadas: el modelo puede transcribir grabaciones de llamadas en persa para su posterior analisis, con la ventaja de ejecutarse en CPU a 8x tiempo real con Q4_K_M.
- Investigacion linguistica y creacion de corpus: el modelo base se entreno con FLEURS, YODAS2 y canales de YouTube, y esta version GGUF facilita la transcripcion masiva en entornos sin GPU.
- Despliegue en dispositivos con recursos limitados: la cuantizacion Q4_K_M de 536 MB permite ejecutar la transcripcion en portatiles y equipos sin GPU dedicada.
- Archivado y busqueda de contenido audiovisual en persa: la salida por segmentos con marcas de tiempo facilita indexar y buscar fragmentos concretos.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor) sobre los mismos subconjuntos fijos de prueba que la model card principal, ejecutados con `transcribe-cli` clip a clip:

| Archivo | Tamano | FLEURS | YouTube | YODAS2 | Neyshekar | Media | Podcast |
|---|---|---|---|---|---|---|---|
| Modelo transformers (referencia) | 1,6 GB | 6,4 | 14,2 | 23,1 | 5,8 | 12,4 | 12,7 |
| F16.gguf | 1,6 GB | 6,5 | 14,9 | 23,0 | 5,6 | 12,5 | 12,0 |
| Q8_0.gguf | 886 MB | 6,5 | 14,9 | 23,1 | 5,7 | 12,6 | 12,0 |
| Q6_K.gguf | 693 MB | 6,4 | 14,6 | 23,4 | 5,8 | 12,6 | 12,2 |
| Q5_K_M.gguf | 620 MB | 6,5 | 14,7 | 23,2 | 5,8 | 12,6 | 12,1 |
| Q4_K_M.gguf | 536 MB | 6,4 | 14,9 | 23,3 | 5,9 | 12,6 | 12,4 |
| Archivos v4 (comparacion) | — | 6,7–6,9 | 16,5–17,5 | 28,7–30,9 | 5,7–6,1 | 14,4–15,1 | 11,5–12,3 |

Datos adicionales de la model card: la cuantizacion cuesta casi nada (todas las variantes estan dentro de 0,1 puntos de WER medio respecto a F16); los archivos igualan al modelo transformers con una diferencia de 0,2 puntos de WER medio; en 153 clips fuera de muestra de musica, aplausos y silencio, los archivos v5 Q8_0 y Q4_K_M escribieron palabras en 4 clips (0,1 palabras por clip de media).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de archivo, F16 requiere aproximadamente 1,6 GB y Q4_K_M unos 536 MB, mas overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos; se documenta soporte CUDA mediante compilacion con `-DTRANSCRIBE_CUDA=ON` para GPU NVIDIA.
- Cabe en GPU de consumo: si, dado el reducido tamano de las cuantizaciones (Q4_K_M de 536 MB), aunque no se detallan modelos concretos.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`, con soporte de `--batch-jsonl` y `--timestamps segment`); el modelo base esta disponible en transformers y en formato GGML para whisper.cpp/FFmpeg.
- Latencia y throughput: en CPU, Q4_K_M transcribe aproximadamente 8 veces mas rapido que tiempo real en un procesador de escritorio; no se detallan cifras de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (persa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| givia/whisper-large-v3-turbo-persian-gguf (Q4_K_M) | 808.904.208 | no disponible | 12,6 | CC-BY-4.0 | GGUF en HF |
| givia/whisper-large-v3-turbo-persian (transformers) | 808.904.208 | no disponible | 12,4 | CC-BY-4.0 | Pesos transformers en HF |
| Whisper large-v3-turbo original | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Disponible en HF |

No se dispone de datos de benchmarks de otras alternativas de transcripcion en persa en la informacion proporcionada.

## Limitaciones y advertencias

- El habla ruidosa, con solapamiento o muy rapida es mas dificil de transcribir.
- Los nombres raros y el vocabulario literario o tecnico concentran la mayoria de los errores.
- Tramos largos de musica pueden producir alguna palabra suelta (4 clips de 153 con palabras en v5 Q8_0 y Q4_K_M).
- Las marcas de tiempo son a nivel de frase y aproximadas.
- Los numeros se escriben como digitos o como palabras de forma inconsistente.
- Solo se ha probado con persa irani.
- En transcribe.cpp (a partir de diciembre de 2026), la salida `text` puede repetir texto al reanudar la decodificacion dentro de una ventana; debe usarse la salida de segmentos.
- La deteccion automatica de idioma puede fallar en clips cortos o ruidosos; se recomienda forzar `-l fa`.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; el modelo base se entreno con material CC-BY y la model card invita a los titulares de derechos a abrir una discusion si creen que se uso material incorrectamente.
- Riesgo de alucinacion en audio no vocal o silencios, aunque medido como bajo en la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/givia/whisper-large-v3-turbo-persian-gguf
- Modelo base (transformers): https://huggingface.co/givia/whisper-large-v3-turbo-persian
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
