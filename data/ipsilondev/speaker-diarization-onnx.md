# ipsilondev/speaker-diarization-onnx

## Resumen

`ipsilondev/speaker-diarization-onnx` es un repositorio espejo (mirror) que empaqueta dos modelos ONNX necesarios para ejecutar diarizacion de hablantes (speaker diarization) con la libreria sherpa-onnx. No es un modelo entrenado por el autor: los ficheros son copias sin modificar de las releases oficiales de sherpa-onnx, publicadas por el proyecto k2-fsa. El repositorio existe para servir como asset pack de instalacion de la aplicacion Android WhoSaidNotes, que descarga estos modelos en tiempo de instalacion bajo la ruta `models/speaker-diarization/`.

El primer componente es un modelo de segmentacion de hablantes derivado de pyannote/segmentation-3.0, exportado a ONNX y cuantizado a int8. El segundo es un extractor de embeddings de hablante basado en ERes2Net base de 3D-Speaker, especializado en chino mandarin y muestreo a 16 kHz. La combinacion de ambos permite el pipeline tipico de diarizacion: segmentar el audio en turnos de habla y agrupar esos turnos por identidad de locutor mediante similitud de embeddings.

El interes practico del repositorio es la disponibilidad de los pesos en formato ONNX int8, lo que permite inferencia en CPU y en dispositivos moviles sin depender de PyTorch. La licencia declarada del repositorio es Apache-2.0, aunque el modelo de segmentacion subyacente conserva su licencia MIT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: segmentacion de hablantes (pyannote segmentation 3.0) + embeddings de hablante (ERes2Net base de 3D-Speaker) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio; ventana dependiente de la configuracion de sherpa-onnx) |
| Tipos de cuantizacion | int8 para el modelo de segmentacion (`model.int8.onnx`); el modelo de embeddings se distribuye en ONNX sin cuantizacion indicada |
| Idiomas soportados | no disponible; el modelo de embeddings ERes2Net base esta etiquetado como `zh-cn` (chino mandarin) |
| Licencia | Apache-2.0 para el repositorio; MIT para pyannote segmentation 3.0; Apache-2.0 para 3D-Speaker ERes2Net |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: agrupa dos modelos preentrenados exportados a ONNX. La etapa de segmentacion proviene de pyannote/segmentation-3.0, un modelo neuronal que produce probabilidades de actividad de habla por tramas y permite detectar cambios de turno y solapamientos. La version incluida aqui es la exportacion int8 publicada en la release `speaker-segmentation-models` de sherpa-onnx, pensada para reducir el coste computacional en CPU.

La etapa de embeddings usa `3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx`, un extractor ERes2Net base de 3D-Speaker entrenado para verificacion de hablante (speaker verification) sobre audio a 16 kHz en chino mandarin. En el pipeline de diarizacion, cada segmento detectado se convierte en un vector de embedding y se agrupa por similitud (clustering) para asignar identidades de locutor. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Diarizacion de hablantes: identifica quien habla y cuando a partir de audio, combinando segmentacion y agrupamiento por embeddings.
- Segmentacion de actividad de habla con deteccion de cambios de turno.
- Extraccion de embeddings de hablante para verificacion e identificacion.
- Inferencia en CPU y dispositivos moviles gracias al formato ONNX int8 del modelo de segmentacion.
- Integracion directa con sherpa-onnx (API de diarizacion offline y streaming segun version).
- No soporta generacion de texto, codigo, vision ni tool calling: es un componente de procesamiento de audio, no un modelo de lenguaje.

## Casos de uso

- Transcripcion con etiquetado de hablantes: combinar el pipeline de diarizacion con un ASR (por ejemplo, Whisper o el propio ASR de sherpa-onnx) para producir transcripciones tipo "Hablante 1: ..." en reuniones y entrevistas.
- Actas de reuniones en movil: la aplicacion WhoSaidNotes usa estos modelos como asset pack para diarizar grabaciones localmente en Android sin enviar audio a la nube, lo que reduce coste y mejora la privacidad.
- Analisis de llamadas de atencion al cliente: separar turnos de agente y cliente para medir tiempos de habla, solapamientos e intervenciones por locutor.
- Investigacion cualitativa: procesar entrevistas y grupos focales para segmentar y atribuir intervenciones antes del analisis manual o del ASR.
- Verificacion de hablante: usar el modelo ERes2Net para comparar embeddings de una muestra contra un registro y confirmar identidad (con las cautelas de sesgo por idioma).
- Indexacion de archivos de audio: generar marcas temporales por locutor para busqueda y navegacion en archivos largos.
- Prototipado en entornos sin GPU: el formato ONNX int8 permite desplegar el pipeline en contenedores CPU o en el propio dispositivo movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser modelos ONNX pequenos orientados a CPU, el consumo de memoria es bajo, pero no se proporcionan cifras.
- GPU recomendadas: no disponible; el pipeline esta disenado para ejecucion en CPU.
- Compatibilidad con GPU de consumo: previsiblemente si (RTX 4090, etc.) mediante ONNX Runtime con proveedor CUDA, aunque no hay datos publicados.
- Despliegue: sherpa-onnx (biblioteca principal), ONNX Runtime, y potencialmente integracion en aplicaciones Android mediante el asset pack descrito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / audio | Disponibilidad |
|---|---|---|---|---|---|
| ipsilondev/speaker-diarization-onnx | Pipeline diarizacion (segmentacion + embeddings) | ONNX | Apache-2.0 / MIT | no disponible | Hugging Face (mirror) |
| pyannote/segmentation-3.0 | Segmentacion de hablantes | PyTorch | MIT | no disponible | Hugging Face |
| 3D-Speaker ERes2Net base | Embeddings de hablante | PyTorch / ONNX | Apache-2.0 | audio 16 kHz, zh-cn | GitHub / ModelScope |
| sherpa-onnx speaker-segmentation-models | Segmentacion ONNX oficial | ONNX | segun modelo | no disponible | GitHub releases |

## Limitaciones y advertencias

- No es un modelo original: es un espejo de ficheros publicados por k2-fsa; la calidad y el mantenimiento dependen del proyecto upstream.
- El modelo de embeddings esta etiquetado `zh-cn`; el rendimiento en otros idiomas puede degradarse y no hay evaluacion publicada al respecto.
- La diarizacion depende de la calidad del audio, del numero de hablantes y de los solapamientos; el clustering puede confundir voces similares.
- El modelo de segmentacion se distribuye en int8, lo que puede introducir una perdida de precision frente a la version float original.
- No hay informacion sobre sesgos demograficos, de genero o de acento en los modelos subyacentes.
- Aunque el repositorio declara Apache-2.0, conviene revisar la licencia MIT de pyannote segmentation 3.0 y las condiciones de 3D-Speaker antes de uso comercial.
- El repositorio no incluye pipeline, idiomas ni documentacion de uso mas alla de la tabla de ficheros; la integracion requiere consultar la documentacion de sherpa-onnx.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ipsilondev/speaker-diarization-onnx
- Release de modelos de segmentacion de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-segmentation-models
- Release de modelos de reconocimiento de hablante de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models
- pyannote/segmentation-3.0: https://huggingface.co/pyannote/segmentation-3.0
- 3D-Speaker (ModelScope): https://github.com/modelscope/3D-Speaker
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
