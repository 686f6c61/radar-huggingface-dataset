# jadl1/muaalem-fastconformer-int8-inline

## Resumen

muaalem-fastconformer-int8-inline es un modelo de reconocimiento de voz especializado en recitacion del Coran y evaluacion de tajweed (reglas de pronunciacion), derivado de obadx/muaalem-fastconformer-base-v1. Lo publica el usuario jadl1 como una modificacion de empaquetado del archivo TFLite original, no como un modelo reentrenado: los pesos y el grafo son identicos al modelo base.

La aportacion concreta de este repositorio es de compatibilidad de despliegue. El archivo original `fastconformer_streaming_int8.tflite` almacena 581 buffers de pesos fuera del FlatBuffer mediante pares offset/size, lo que impide su carga en runtimes TensorFlow Lite antiguos como TensorFlowLiteC en iOS. Esta version mueve esos buffers dentro del FlatBuffer, con un tamano de 120.185.464 bytes frente a los 120.192.384 del original.

Es relevante para desarrolladores que integren evaluacion de recitacion coranica en aplicaciones moviles o embebidas con LiteRT/TFLite, especialmente en iOS, donde la version original no es cargable. El modelo se distribuye bajo la licencia QML 1.0 (Quran Muaalem License), que impone condiciones especificas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder convolucional-aumentado tipo Conformer), en modo streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (archivo TFLite cuantizado); el procesador asociado se distribuye en float32 |
| Idiomas soportados | no disponible (tarea especifica: recitacion coranica en arabe) |
| Licencia | QML 1.0 (Quran Muaalem License), etiquetada como "other" en Hugging Face |
| Formato de pesos | TFLite / LiteRT FlatBuffer con pesos embebidos inline |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura FastConformer, una variante del encoder Conformer que combina capas convolucionales con mecanismos de autoatencion y se optimiza para reconocimiento de voz con menor coste computacional. La variante incluida aqui es de tipo streaming, pensada para procesar audio de forma incremental en dispositivos con recursos limitados.

El archivo distribuido esta cuantizado a int8 y empaquetado como FlatBuffer TFLite. La unica modificacion respecto al original es el reubicado de 581 buffers de pesos: pasan de almacenarse tras el FlatBuffer (referenciados por offset y size) a quedar dentro del propio FlatBuffer. El autor indica que la conversion es determinista y que ni los pesos ni el grafo cambian. El modelo procesador (`fastconformer_streaming_processor_f32.tflite`) no se modifica y debe tomarse del repositorio original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de voz orientado a recitacion del Coran, con foco en reglas de tajweed.
- Procesamiento en streaming, adecuado para evaluacion incremental de audio.
- Ejecucion en runtime LiteRT/TFLite, incluidos entornos con TensorFlowLiteC en iOS que no soportan buffers de pesos externos al FlatBuffer.
- Integracion con un modelo procesador separado en float32 para el preprocesado de audio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- Soporte multilingue no disponible; la tarea es especifica del arabe coranico.

## Casos de uso

- Evaluacion de tajweed en aplicaciones moviles iOS: el empaquetado inline permite cargar el modelo en TensorFlowLiteC, donde la version original con buffers offset/size falla, habilitando correccion de pronunciacion en tiempo real.
- Aplicaciones de aprendizaje del Coran en Android y escritorio: el modelo int8 de 120 MB cabe en dispositivos de gama media y permite analisis de recitacion sin conexion.
- Herramientas de ensenanza para escuelas y mezquitas: integracion en tablets para dar retroalimentacion automatica al alumno sobre reglas de recitacion, siempre como apoyo y no como sustituto del profesor autorizado.
- Pipelines de verificacion de audio en servidores embebidos: despliegue con LiteRT en dispositivos edge para procesar grabaciones de recitacion y detectar errores de pronunciacion.
- Investigacion en procesamiento de voz arabe: punto de partida reproducible para experimentos de reconocimiento y evaluacion de tajweed, con pesos int8 y un procesador f32 separado.
- Integracion en sistemas de formacion a distancia: analisis de grabaciones subidas por estudiantes para generar informes de errores de tajweed antes de la revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo TFLite ocupa 120.185.464 bytes (aproximadamente 115 MiB) en almacenamiento, lo que sugiere un consumo de memoria en inferencia del orden de unos cientos de MiB segun el runtime y el buffer de audio.
- GPU recomendadas: no disponible; el formato TFLite/LiteRT esta pensado para CPU, GPU movil y aceleradores NPU/Edge TPU, no para GPU de servidor.
- Cabe en GPU de consumo: no aplica directamente; el objetivo son dispositivos moviles y embebidos. En un PC de consumo puede ejecutarse via runtime LiteRT en CPU.
- Opciones de despliegue: LiteRT / TensorFlow Lite (incluido TensorFlowLiteC en iOS), con el procesador `fastconformer_streaming_processor_f32.tflite` del repositorio original. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jadl1/muaalem-fastconformer-int8-inline | no disponible | no disponible | TFLite int8 inline | QML 1.0 | Pesos embebidos en FlatBuffer; compatible con TFLiteC en iOS |
| obadx/muaalem-fastconformer-base-v1 | no disponible | no disponible | TFLite int8 (buffers offset/size) | QML 1.0 | Modelo base original; no cargable en runtimes TFLite antiguos |
| Otros modelos de tajweed | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede cometer errores y es solo una ayuda: no sustituye a un profesor autorizado, ya que el Coran se transmite oralmente (mushafahah). La misma advertencia se incluye en arabe en la model card.
- Riesgo de alucinacion y errores de evaluacion en reglas de tajweed no cuantificado; no hay benchmarks publicados.
- La licencia QML 1.0 impone condiciones de uso, incluida la seccion 2; cualquier uso debe cumplirla. No se detallan aqui sus restricciones comerciales concretas.
- El modelo esta orientado exclusivamente al arabe coranico; no se documenta soporte para otros idiomas ni tareas generales de ASR.
- La modificacion afecta solo al empaquetado: no mejora la precision del modelo base, solo la compatibilidad de carga.
- Requiere el procesador f32 del repositorio original; no se incluye en este repositorio.
- No hay datos de contexto maximo, parametros ni latencia, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jadl1/muaalem-fastconformer-int8-inline
- Modelo base: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Revision del modelo base: 72a26d0765c70f8359b83972d034fbd11022acc8
