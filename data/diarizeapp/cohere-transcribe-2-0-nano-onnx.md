# diarizeapp/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una exportación al formato ONNX del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere Labs y empaquetado por el usuario diarizeapp para su uso dentro de la herramienta de diarización `diarize`. El modelo base es un sistema ASR multilingüe de aproximadamente 450 millones de parámetros con arquitectura encoder-decoder, donde el encoder es un Conformer de 24 capas que opera sobre 128 bins mel y el decoder es un transformer de 4 capas con caché KV fusionada.

El paquete incluye tanto los grafos ONNX en precisión original como variantes cuantizadas W8A16 mediante `MatMulNBits`, pensadas para ejecución de baja latencia en CUDA, DirectML y CPU a través de ONNX Runtime. Su relevancia actual reside en que permite desplegar un ASR multilingüe de tamano medio en hardware modesto sin depender de PyTorch, lo que facilita la integración en pipelines de transcripción en tiempo real y en aplicaciones de escritorio.

El modelo cubre 14 idiomas (inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano) y se distribuye bajo licencia CC-BY-4.0. El repositorio ocupa 2,6 GB e incluye los pesos en formato ONNX junto con los ficheros de datos externos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Conformer de 24 capas (encoder, 128 mel) + transformer de 4 capas con KV-cache fusionada (decoder) |
| Parametros totales | 450M (aproximado, segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 mediante MatMulNBits (variantes `.int8_w8a16.onnx`); pesos originales sin cuantizar tambien incluidos |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx` y variantes cuantizadas con ficheros `.data`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder orientada a ASR. El encoder es un Conformer de 24 capas que procesa características mel de 128 bins, una elección habitual para capturar dependencias locales y globales en audio. El decoder es un transformer de 4 capas con una caché KV fusionada (`decoder_model_merged.onnx`), lo que simplifica el grafo de inferencia al combinar los pasos de prefill y decodificación en un único modelo ONNX. Esta exportación no incluye información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o técnicas de alineación), por lo que esos datos no están disponibles en la información proporcionada.

La innovación principal de este repositorio no está en el modelo en sí, sino en el empaquetado: la exportación a ONNX con variantes cuantizadas W8A16 permite ejecutar el modelo en ONNX Runtime sobre CUDA, DirectML y CPU, además de una variante complementaria para NPU publicada en un repositorio hermano (`cohere-transcribe-2.0-nano-onnx-qnn`). El mantenimiento corre a cargo de diarizeapp para la resolución automática de hardware dentro de la herramienta `diarize`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 14 idiomas.
- Ejecución en ONNX Runtime con soporte para CUDA, DirectML y CPU.
- Variantes cuantizadas W8A16 para reducir requisitos de memoria y latencia.
- Variante para NPU disponible en repositorio complementario.
- Integración orientada a pipelines de diarización de hablantes (herramienta `diarize`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción multilingüe en aplicaciones de escritorio: el formato ONNX con variantes para CPU y DirectML permite integrar el modelo en aplicaciones nativas de Windows sin dependencias de PyTorch, cubriendo 14 idiomas con un solo binario.
- Diarización de reuniones: al estar mantenido por diarizeapp para su herramienta `diarize`, encaja en pipelines que combinan transcripción y separación de hablantes en conversaciones multi-turno.
- Subtitulado en tiempo real: la variante cuantizada W8A16 y el decoder con KV-cache fusionada reducen la latencia, lo que lo hace adecuado para generar subtítulos en directo en hardware de consumo.
- Procesamiento por lotes de archivos de audio: el encoder Conformer de 24 capas ofrece robustez en audio diverso, y la ejecución en ONNX Runtime permite escalar horizontalmente en servidores CPU o GPU.
- Transcripción en el borde (edge computing): la variante para NPU y las cuantizaciones permiten desplegar el modelo en dispositivos con aceleradores dedicados, útil para asistentes de voz locales.
- Análisis de contenido audiovisual: transcripción de archivos de vídeo en varios idiomas para indexación, búsqueda y generación de metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 450M de parámetros, los pesos en precisión original rondan 1,8 GB y las variantes W8A16 aproximadamente 0,9 GB, aunque estas cifras son estimaciones a partir del tamano, no datos publicados.
- GPU recomendadas: no especificadas por el autor; la model card menciona CUDA y DirectML como backends soportados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamano del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (CUDA, DirectML, CPU), con variante para NPU en repositorio complementario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX (este) | ~450M | No disponible | 14 | CC-BY-4.0 | ONNX |
| Cohere Transcribe 2.0 Nano (base) | ~450M | No disponible | 14 | No disponible en la informacion | No disponible |
| Whisper large-v3 | ~1550M | No aplica | ~99 | MIT | PyTorch, ONNX, GGUF |
| Whisper small | ~244M | No aplica | ~99 | MIT | PyTorch, ONNX, GGUF |

La comparativa con Whisper se incluye por categoria (ASR multilingüe de tamano medio), pero no se dispone de datos de rendimiento comparativo en la información proporcionada. No se dispone de benchmarks que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la exportación.
- Riesgo de alucinación inherente a los sistemas ASR: posibilidad de generar texto plausible en segmentos de audio ruidosos o silenciosos.
- La longitud de contexto de audio no está especificada, lo que dificulta planificar la segmentación de audios largos.
- El modelo cubre 14 idiomas; no se garantiza cobertura de otros idiomas ni de variantes dialectales.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene muy pocas descargas (17) y ningún like, lo que sugiere poca validación comunitaria; conviene probar exhaustivamente antes de usarlo en producción.
- No se documentan garantías de calidad de la cuantización W8A16 frente a los pesos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio NPU complementario: https://huggingface.co/diarizeapp/cohere-transcribe-2.0-nano-onnx-qnn
- Perfil del autor: https://huggingface.co/diarizeapp
