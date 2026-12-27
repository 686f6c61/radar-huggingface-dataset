# basyauma-tech/Basyauma-ASR-Lite

## Resumen

Basyauma-ASR-Lite es un modelo de reconocimiento automático de voz (ASR) en japonés desarrollado por basyauma-tech, diseñado para transcripción local y sin conexión en CPU o GPU CUDA. Se publica como un paquete autónomo con pesos, configuración y módulo de inferencia propios, por lo que no requiere descargar modelos auxiliares durante la inferencia. Con 291.133.254 parámetros en el repositorio (la model card declara 447.838.022, incluyendo los componentes adicionales de decodificación), el modelo ocupa aproximadamente 0,3 GB en disco.

El modelo resuelve la transcripción de audio japonés a texto en entornos con recursos limitados, priorizando la ejecución offline y la estabilidad de la salida. Su formato de pesos es safetensors con cuantización de 5 bits por bloque en las matrices grandes del módulo acústico y 16/32 bits en el resto. Es relevante ahora porque ofrece una alternativa local de bajo consumo para pipelines de transcripción en japonés, con licencia Apache-2.0 y métricas de evaluación publicadas sobre FLEURS.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de voz con módulo acústico de 24 capas (atención relativa al tiempo y filtros temporales locales) y decodificador autoregresivo auxiliar |
| Parametros totales | 291.133.254 en el repositorio Hub; 447.838.022 según la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; procesa ventanas de audio de hasta 30 s y segmenta entradas más largas |
| Tipos de cuantizacion | 5 bits por bloque en 426.770.432 coeficientes de las matrices grandes; 16 y 32 bits en el resto |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El módulo acústico procesa características extraídas a intervalos de 10 ms en 128 bandas, reduciendo la resolución temporal por un factor de 8. Consta de 24 capas que combinan atención concentrada en el tiempo relativo con filtros temporales locales. La representación intermedia tiene 1.024 dimensiones, con anchos no lineales de 1.792, 2.048 y 2.944, y atención de 8 cabezas con anchos de 64, 80 y 112. El historial de caracteres usa 896 dimensiones y la fusión entre audio e historial de texto, 640 dimensiones. El decodificador predice simultáneamente el siguiente símbolo y el avance temporal, con mecanismos de relectura de características acústicas cuando se detectan repeticiones y detección de actividad de voz. La cuantización de 128 columnas por bloque con multiplicador común se restaura al cargar los pesos; en GPU la parte acústica se ejecuta principalmente en 16 bits y en CPU en 32 bits.

El entrenamiento se realizó a partir de la arquitectura de Basyauma-ASR, un modelo orientado a reuniones que no se ha publicado, reentrenando nuevos coeficientes mediante destilación de las representaciones internas y salidas de un profesor público. Los datos de entrenamiento son 2.119 utterances de FLEURS en japonés y 4.655 frases cortas de Common Voice 17.0, con concatenación de frases y aumento con ruido sintético, sumando aproximadamente 12,94 horas de audio. No se usaron los pesos ni las grabaciones de reuniones del sistema privado. No se informa de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en japonés desde archivos de audio o arrays float32 a 16 kHz mono.
- Conversión automática a mono y remuestreo a 16 kHz para entradas multicanal o de otra frecuencia.
- Segmentación automática de audios de más de 30 segundos en cortes por baja energía y reconstrucción del orden original.
- Procesamiento por lotes con `transcribe_batch` y reutilización del modelo cargado.
- Detección de actividad de voz y devolución de cadena vacía cuando no hay habla.
- Normalización de salida: ajusta coletillas, comienzos de frase y repeticiones largas; no incluye etiquetas de hablante ni marcas temporales.
- Ejecución offline total, sin comunicaciones de red ni modelos adicionales durante la inferencia.
- Inferencia en CPU o GPU CUDA con PyTorch.

## Casos de uso

- Transcripción de notas de voz y dictados: el modelo convierte archivos individuales en japonés a texto en CPUs moderadas, gracias a su tamaño reducido y a la ejecución offline.
- Procesamiento de entrevistas y grabaciones de campo: la segmentación automática de audios de más de 30 segundos permite procesar grabaciones largas sin infraestructura en la nube.
- Subtitulación y indexación de archivo audiovisual: la salida limpia con detección de voz y normalización de repeticiones reduce el postprocesado manual en catálogos en japonés.
- Integración en aplicaciones de escritorio y dispositivos periféricos: la ausencia de peticiones de red y el bajo consumo de memoria (en torno a 2,75 GB en GPU según el autor) facilitan el despliegue local en equipos con 8 GB de RAM o GPU de gama media.
- Pipelines industriales de transcripción por lotes: el modo `transcribe_batch` con batches de hasta 16 audios y una velocidad de 1.511 veces el tiempo real en el hardware medido encaja en colas internas de procesamiento masivo.
- Evaluación y anotación de datos en investigación: su CER de 3,40 % en FLEURS y su licencia Apache-2.0 permiten usarlo como línea base reproducible en estudios de reconocimiento de voz japonés.
- Limpieza y verificación de auditorías de audio: la detección de silencios y la salida vacía en ausencia de voz sirven para filtrar grabaciones sin contenido antes de un análisis posterior.

## Benchmarks y rendimiento

Evaluación sobre 266 utterances del conjunto de desarrollo de FLEURS japonés (3.389,5 segundos), no usado en entrenamiento ni en ajustes de configuración. Las cifras de CER excluyen puntuación y espacios, normalizan el ancho de caracteres y unifican algunas cifras kanji con arábigas. Los intervalos del 95 % proceden de 10.000 remuestreos sobre 135 grupos de grabaciones de la misma transcripción.

| Audio | CER | Intervalo 95 % | CER sin normalizar números | Salidas vacías | Mediana en lote | Rango de 3 ejecuciones | Velocidad |
|---|---:|---:|---:|---:|---:|---:|---:|
| Audio normal | 3,40 % | 2,70–4,16 % | 3,91 % | 0 | 2,244 s | 2,239–2,861 s | 1.511× tiempo real |
| Ruido blanco a 10 dB SNR | 3,82 % | 3,13–4,56 % | 4,37 % | 0 | 2,256 s | 2,254–2,396 s | 1.502× tiempo real |

Mediciones realizadas en NVIDIA GB10 con PyTorch 2.14.0+cu130 y CUDA 13.0, excluyendo la carga del modelo y del archivo, con lotes de hasta 16 audios. La carga tarda 2,25 s, la primera transcripción (audio de 16,7 s) tarda 0,624 s y el pico de memoria asignada en GPU durante la medición por lotes es de aproximadamente 2,75 GB. En procesamiento de un solo archivo sobre 40 audios ordenados por duración, la mediana es de 20,1 ms y el percentil 95 de 32,8 ms; en 1 de esos 40 audios la salida difiere de la obtenida por lotes. La configuración estándar con lotes de 8 audios da una mediana de 2,406 s (1.409× tiempo real) y coincide con la salida de lotes de 16. Sobre 1.728 fondos sintéticos (ruido ambiental y sonidos intermitentes), un único audio produjo un error de un carácter. No hay más benchmarks publicados (MMLU, HumanEval, GSM8K y otros no aplican ni están disponibles).

## Requisitos de hardware

- Inferencia en GPU: alrededor de 2,75 GB de VRAM asignada como máximo durante la evaluación por lotes; la model card indica que la memoria en tiempo de ejecución supera el tamaño del archivo de pesos (0,3 GB).
- GPU recomendadas: NVIDIA GB10 es el único hardware con rendimiento publicado. Por su huella de memoria, el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (8 GB) o RTX 4090 (24 GB), aunque no se han publicado mediciones sobre esas tarjetas. A100 y H100 son compatibles por arquitectura CUDA pero no están evaluadas.
- CPU: soportado con `--device cpu` en PyTorch a 32 bits; no se publican tiempos de inferencia en CPU.
- Opciones de despliegue: paquete Python propio `basyauma_asr_lite.py` con clase `BasyaumaASRLite`; no se publican integraciones con vLLM, llama.cpp, Ollama, TGI ni ONNX. Opciones incluidas: `--device cpu/cuda`, `--batch-size 1`, `--no-graphs`, y verificación de integridad con `SHA256SUMS`.
- Latencia y rendimiento: véase la sección de benchmarks; solo con hardware y versiones de PyTorch indicadas. No hay datos de latencia para CPUs ni para GPUs no medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basyauma-ASR-Lite | 291,13 M (Hub) / 447,84 M (model card) | Ventanas de 30 s, segmentación automática | CER 3,40 % en FLEURS ja (266 utterances) | Apache-2.0 | Hugging Face, local |
| Whisper (OpenAI) | 39 M–1.550 M en distintas variantes | 30 s por ventana | No disponible en esta ficha | MIT | Open Source, local/API |
| Modelos ASR japoneses de FLEURS/Common Voice | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de benchmarks de modelos alternativos en la información proporcionada, por lo que no se comparan cifras de rendimiento.

## Limitaciones y advertencias

- El modelo está diseñado para texto legible, no para transcripción literal; puede omitir repeticiones o respuestas cortas e incluir muletillas o repeticiones no naturales.
- Aumenta el error con habla simultánea, silencios largos, dialectos, nombres propios, voces de bajo volumen y palabras a caballo entre segmentos; el autor recomienda verificar contra el audio todo dato sensible (fechas, importes, nombres, negaciones).
- No incluye identificación ni separación de hablantes, resumen ni streaming; solo produce texto plano, sin marcas temporales.
- El entrenamiento cubre aproximadamente 12,94 horas de audio (FLEURS y Common Voice 17.0), una cantidad reducida, y no se ha validado sobre reuniones o diálogo real.
- La huella de memoria en tiempo de ejecución es mayor que los 0,3 GB del repositorio; se debe prever margen en memoria RAM o GPU.
- Las entradas de más de 30 s se cargan completas en memoria, lo que puede ser problemático con grabaciones largas en equipos con poca RAM.
- La licencia Apache-2.0 permite uso comercial, pero la model card remite al archivo NOTICE para las condiciones de los datos de origen y recomienda verificar los derechos de tratamiento del audio.
- No se ha confirmado la ausencia de duplicidad de hablantes o audios similares entre entrenamiento, desarrollo y evaluación, ni coincidencias con los datos de preentrenamiento del modelo profesor.
- No hay resultados publicados en benchmarks estándar generalistas ni comparativa con otros modelos ASR japoneses.

## Enlaces

- Hugging Face: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite
- Licencia: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite/blob/main/LICENSE
- NOTICE (origen de datos y pesos): https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite/blob/main/NOTICE
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
- Paper y repositorio de inferencia: no disponibles en la información proporcionada.
