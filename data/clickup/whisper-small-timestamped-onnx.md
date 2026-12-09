# clickup/whisper-small-timestamped-onnx

## Resumen

`clickup/whisper-small-timestamped-onnx` es una réplica byte a byte de nueve archivos del repositorio `onnx-community/whisper-small_timestamped` en la revisión `65caa70f294b46e1c33ff820aae6b16d048ab818`. No se trata de un modelo entrenado por ClickUp, sino de una copia de conveniencia publicada para que la funcionalidad de subtítulos en el dispositivo de ClickUp Creative Studio (el plugin `@time-loop/scene-studio-plugin-transcribe-whisper` de scene-studio) no dependa de un repositorio que ClickUp no controla.

El modelo subyacente es Whisper small de OpenAI, un transformer encoder-decoder para reconocimiento automático del habla, exportado a ONNX para su uso con transformers.js. La variante "timestamped" incorpora un decoder que devuelve las atenciones cruzadas, de las que se derivan las marcas de tiempo a nivel de palabra. El repositorio incluye los pesos en dos precisiones: 4 bits para WebAssembly (`_q4`) y media precisión para WebGPU (`_fp16`), junto con los cinco archivos JSON que lee transformers.js.

Su relevancia es acotada: no aporta mejoras de rendimiento ni cambios sobre el original, y su interés práctico reside en la disponibilidad de pesos ONNX con marcas de tiempo listos para ejecutarse en el navegador mediante transformers.js, con licencia MIT y un tamaño de repositorio de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX con decoder fusionado |
| Parametros totales | 241 M (Whisper small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1500 posiciones de encoder (ventana de audio de 30 segundos) |
| Tipos de cuantizacion | Q4 (WebAssembly) y FP16 (WebGPU) |
| Idiomas soportados | No disponible en la informacion proporcionada (Whisper small original es multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model_q4.onnx`, `decoder_model_merged_q4.onnx`, `encoder_model_fp16.onnx`, `decoder_model_merged_fp16.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small de OpenAI: un transformer encoder-decoder con 12 capas en cada bloque, atención multi-cabeza y una ventana de audio fija de 30 segundos representada como espectrograma mel de 80 canales. El export a ONNX mantiene esta estructura, pero fusiona el decoder en un único grafo (`decoder_model_merged`) que devuelve las atenciones cruzadas necesarias para calcular las marcas de tiempo a nivel de palabra. Los pesos se ofrecen en dos variantes: cuantización de 4 bits para ejecución en WebAssembly y FP16 para WebGPU.

No se ha realizado ningún entrenamiento adicional ni ajuste fino por parte de ClickUp: los archivos son los bytes originales del export de onnx-community, sin modificación. El entrenamiento subyacente corresponde al descrito por OpenAI en "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022), basado en 680 000 horas de audio supervisado débilmente y sin RLHF ni DPO posteriores. La innovación técnica relevante es la exposición de las atenciones cruzadas del decoder para derivar timestamps por palabra, lo que permite alinear la transcripción con el audio sin un modelo de alineación forzada separado.

## Capacidades

- Reconocimiento automático del habla (ASR) con transcripción de audio a texto.
- Generación de marcas de tiempo a nivel de palabra a partir de las atenciones cruzadas del decoder.
- Ejecución en el navegador mediante transformers.js, tanto en WebAssembly (pesos Q4) como en WebGPU (pesos FP16).
- Procesamiento en el dispositivo, sin necesidad de enviar audio a un servidor.
- Capacidad multilingüe heredada de Whisper small (los idiomas concretos no se detallan en la información proporcionada).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo exclusivamente de ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Subtitulado en el navegador para herramientas de edición de vídeo: el modelo transcribe el audio y devuelve timestamps por palabra, lo que permite generar subtítulos sincronizados directamente en el cliente sin infraestructura de servidor. Es el caso para el que ClickUp publicó esta copia.
- Transcripción de reuniones en aplicaciones web: al ejecutarse vía transformers.js en WebAssembly o WebGPU, permite transcribir audio localmente y preservar la privacidad de las conversaciones.
- Generación de subtítulos accesibles en plataformas de contenido: los timestamps por palabra facilitan el resaltado tipo karaoke y la sincronización fina con el vídeo.
- Búsqueda y indexación de audio: la transcripción con marcas temporales permite indexar fragmentos de audio y saltar al instante exacto donde se pronuncia un término.
- Prototipado rápido de pipelines ASR: al estar en ONNX y con licencia MIT, sirve para validar flujos de transcripción en aplicaciones JavaScript sin depender de servicios externos.
- Aplicaciones de notas de voz: transcripción en el dispositivo de grabaciones cortas (hasta 30 segundos por ventana) en herramientas de productividad o aplicaciones móviles basadas en web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional, ya que el modelo está pensado para ejecutarse en el navegador. Los pesos Q4 ocupan aproximadamente 300 MB en disco (66 MB encoder + 233 MB decoder) y los FP16 unos 485 MB (176 MB encoder + 308 MB decoder).
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante FP16; la variante Q4 funciona en CPU mediante WebAssembly.
- Cabe en GPU de consumo: sí, en cualquier GPU integrada o dedicada con WebGPU; también en CPU sin GPU.
- Opciones de despliegue: transformers.js (diseño principal), y potencialmente ONNX Runtime en otros entornos, aunque el repositorio está empaquetado específicamente para transformers.js.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marcas de tiempo | Licencia | Formato |
|---|---|---|---|---|---|
| clickup/whisper-small-timestamped-onnx | 241 M | 30 s de audio | Sí (por palabra) | MIT | ONNX (Q4, FP16) |
| openai/whisper-small | 241 M | 30 s de audio | No nativo | Apache-2.0 | PyTorch (safetensors) |
| onnx-community/whisper-small_timestamped | 241 M | 30 s de audio | Sí (por palabra) | No declarada | ONNX (multiples precisiones) |
| openai/whisper-base | 74 M | 30 s de audio | No nativo | Apache-2.0 | PyTorch (safetensors) |

La diferencia principal frente a `openai/whisper-small` es la disponibilidad de marcas de tiempo por palabra y el formato ONNX listo para navegador. Frente al repositorio de onnx-community, esta copia solo incluye las precisiones Q4 y FP16 y no añade ninguna mejora técnica.

## Limitaciones y advertencias

- No es un modelo nuevo ni ajustado: es una copia sin cambios de un export de terceros, por lo que hereda todas las limitaciones de Whisper small.
- Ventana de audio fija de 30 segundos: los audios más largos requieren segmentación y pueden perder coherencia en las fronteras.
- Riesgo de alucinación en audio con ruido, silencios prolongados o habla no inglesa, un problema conocido de la familia Whisper.
- Sesgos heredados de los datos de entrenamiento de Whisper (680 000 horas de supervisión débil), con posible peor rendimiento en determinados acentos, dialectos y dominios especializados.
- La model card original de `openai/whisper-small` declara Apache-2.0, mientras que esta copia declara MIT; conviene revisar la compatibilidad si se redistribuye.
- El repositorio está empaquetado para transformers.js: los archivos JSON se leen siempre desde `main`, lo que puede complicar la fijación de versiones en producción.
- No soporta tool calling, agentes ni razonamiento; su único uso es ASR.
- El número de descargas y likes es cero, lo que indica que es un artefacto interno de ClickUp sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/clickup/whisper-small-timestamped-onnx
- Repositorio de origen (onnx-community): https://huggingface.co/onnx-community/whisper-small_timestamped/tree/65caa70f294b46e1c33ff820aae6b16d048ab818
- Modelo base en Transformers: https://huggingface.co/openai/whisper-small
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Paper de referencia (Radford et al., 2022): "Robust Speech Recognition via Large-Scale Weak Supervision"
- Sitio de ClickUp: https://clickup.com/
