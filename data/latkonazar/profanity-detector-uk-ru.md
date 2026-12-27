# LatkoNazar/profanity-detector-uk-ru

## Resumen

El detector de blasfemias en habla ucraniana y rusa V1 es un modelo de deteccion de palabras malsonantes en audio desarrollado por LatkoNazar, construido sobre el modelo base TelegramMessenger/TinyASR. Su proposito es identificar palabras soeces en tiempo real a partir de audio en ucraniano, ruso y habla mixta (Surzhyk), ejecutandose localmente en CPU sin necesidad de transcripcion completa. El modelo emite las palabras detectadas en orden, incluidas repeticiones, en formato JSON.

La arquitectura se apoya en un encoder Zipformer congelado de TinyASR (en-ru-uk) seguido de una proyeccion de 512 a 256 con una convolucion depthwise causal residual de anchura cinco, y dos cabezas de salida: logits de caracteres CTC y logits de presencia de blasfemia. El modelo se distribuye en dos variantes ONNX (INT8 de 63,42 MB y FP32 de 230,20 MB) y su relevancia actual radica en que ofrece moderacion de audio en tiempo real en CPU, con una licencia GPL-3.0-or-later que condiciona su uso comercial.

El repositorio ocupa 0,3 GB, acumula 36 descargas y 1 like, y fue actualizado el 26 de diciembre de 2026, cuatro dias despues de su creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder congelado de TinyASR) + proyeccion 512→256 con convolucion depthwise causal residual de anchura 5 + doble cabeza CTC (caracteres y presencia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica como contexto textual; ventana de audio de hasta 30 segundos en modo clip; decodificacion en streaming con ventanas deslizantes cada 320 ms |
| Tipos de cuantizacion | FP32 (referencia) e INT8 (cuantizacion dinamica de multiplicaciones matriciales) |
| Idiomas soportados | uk, ru (incluye habla mixta ucraniano-rusa, Surzhyk) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX (grafos FP32 e INT8) |

## Arquitectura y entrenamiento

Un frontend en NumPy produce 80 bandas log Mel. Cada grafo ONNX acepta caracteristicas de forma `[1,T,80]` y emite logits de caracteres `[1,N,62]` y logits de presencia `[1,N]`. El encoder Zipformer congelado de TinyASR en-ru-uk alimenta la proyeccion 512→256 con convolucion depthwise causal residual de anchura cinco, y las dos cabezas predicen caracteres CTC y presencia de blasfemia. En modo clip, el runtime aplica una compuerta sobre la puntuacion maxima de sigmoide de presencia de 0,855. La busqueda por haz restringida reintenta busquedas agotadas, y su vocabulario de 995 formas de entrenamiento limita las palabras que el modelo puede deletrear.

La cabeza seleccionada (E077, epoca 5) se entreno con 18.670 clips (31,36 horas), incluyendo 4.969 positivos y 10.802 ejemplos de fondo con etiquetado debil. La particion agrupada incluye habla derivada de YODAS y extractos de video en linea. Las etiquetas incluyen transcripciones automaticas y anotaciones asistidas por modelo. El corpus de entrenamiento es mayor que el subconjunto redistribuible, y este repositorio no contiene audio de entrenamiento. La V1 (2026-12-22) sustituye las capas de salida originales de TinyASR por una cabeza de deteccion y un decodificador personalizado.

## Capacidades

- Deteccion de palabras malsonantes en audio en ucraniano, ruso y habla mixta (Surzhyk) en tiempo real.
- Emision de palabras detectadas en orden, incluyendo repeticiones, en formato JSON (por ejemplo, `{"word":"блядь"}`).
- Modo clip (hasta 30 segundos, devuelve un array JSON) y modo streaming continuo con ventanas deslizantes reprocesadas cada 320 ms.
- Entrada desde archivo (wav, mp4 y otros via FFmpeg), microfono en Linux via `arecord`/ALSA y stdin con PCM mono 16 kHz de 16 bits con signo en little-endian.
- API de Python (`Detector`) que acepta arrays float32 mono de 16 kHz en rango nominal −1 a 1.
- Ejecucion local en CPU mediante ONNX Runtime, sin transcripcion completa del audio.
- No incluye identificacion de hablantes ni clasificacion de contenido mas alla de la presencia de blasfemias.

## Casos de uso

- Moderacion de audio en plataformas de contenido: el detector procesa clips de hasta 30 segundos o flujos continuos y emite las palabras soeces detectadas en JSON, lo que permite revisar automaticamente videos subidos antes de su publicacion.
- Filtrado en directo de emisiones y podcasts: el modo streaming con ventanas de 320 ms permite marcar o silenciar blasfemias en tiempo real durante retransmisiones en ucraniano o ruso.
- Moderacion de comunidades de voz en aplicaciones de mensajeria: la ejecucion en CPU con el grafo INT8 de 63,42 MB facilita desplegar el detector en servidores modestos o en el propio dispositivo.
- Control de calidad de conjuntos de datos de audio: el modelo puede prefiltrar corpus de habla ucraniana y rusa para detectar y excluir grabaciones con lenguaje explicito antes de entrenar otros sistemas.
- Cumplimiento de politicas en call centers y atencion al cliente: el analisis de grabaciones permite identificar incidentes con lenguaje ofensivo en conversaciones en ucraniano, ruso o Surzhyk.
- Investigacion en procesamiento de habla: la salida de palabras en orden, con conteo y similitud editable, sirve como linea base para estudios de deteccion de palabras clave en habla mixta ucraniano-rusa.
- Aplicaciones educativas o de accesibilidad: el detector puede alertar en tiempo real sobre lenguaje inapropiado en entornos de escucha asistida, ejecutandose localmente sin enviar audio a la nube.

## Benchmarks y rendimiento

Evaluacion en CPU sobre 4.671 clips de validacion agrupados (7,75 horas, 1.243 positivos, 2.045 palabras etiquetadas) con el mismo umbral para ambas variantes:

| Metrica offline | FP32 | INT8 |
|---|---:|---:|
| Precision de clip | 99,50% | 99,41% |
| Recall de clip | 95,74% | 95,41% |
| F1 de presencia de clip | 97,58% | 97,37% |
| Cota superior de F1 de conteo | 94,37% | 94,31% |
| F1 ponderado por similitud | 82,96% | 83,12% |
| F1 de palabra exacta | 54,73% | 55,58% |
| Palabras falsas por hora de clips negativos | 1,14 | 1,33 |

FP32 emitio seis palabras falsas e INT8 siete sobre 5,27 horas negativas. Un control separado de 64 clips dio 91,80% de F1 de presencia y 48,00% de F1 exacto para ambas variantes. En streaming, ambas variantes perdieron una repeticion en un flujo de 19,32 segundos con 12 palabras de referencia. Las tasas de falsas alarmas en flujo continuo y la latencia de entrega de palabras no estan verificadas.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse localmente en CPU con ONNX Runtime; el grafo INT8 ocupa 63,42 MB y el FP32 230,20 MB.
- VRAM estimada: no requiere GPU; no disponible para ejecucion en GPU.
- GPU recomendadas: no aplica; el modelo no esta pensado para GPU.
- Cabe en GPU consumer: no aplica, ya que se ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime con el runtime Python incluido (`python -m profanity_detector`); entrada via FFmpeg, ALSA y stdin PCM mono 16 kHz de 16 bits; API de Python `Detector`.
- Latencia y throughput: no disponibles; el streaming reprocesa ventanas deslizantes cada 320 ms, pero la latencia de entrega de palabras no esta verificada.
- Requisitos de software: Python 3.12, FFmpeg para archivos o `arecord` de ALSA para microfono en Linux.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatkoNazar/profanity-detector-uk-ru | Deteccion de blasfemias en audio (ONNX, CPU) | uk, ru, Surzhyk | 63,42 MB (INT8) / 230,20 MB (FP32) | GPL-3.0-or-later | Hugging Face y GitHub |
| TelegramMessenger/TinyASR | ASR (modelo base) | en, ru, uk | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Otros detectores de blasfemias en audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El detector puede inventar palabras, pasar por alto blasfemias o confundir grafias; se recomienda revisar el audio antes de tomar decisiones de moderacion.
- No identifica hablantes.
- El vocabulario de entrenamiento de 995 formas limita las palabras que el modelo puede deletrear; palabras fuera de ese conjunto no seran reconocidas.
- La particion de validacion informo el desarrollo, y los hablantes pueden solaparse entre grupos, por lo que las metricas pueden ser optimistas.
- Las tasas de falsas alarmas en flujo continuo y la latencia de entrega de palabras no estan verificadas.
- En una prueba de streaming de 19,32 segundos con 12 palabras de referencia, ambas variantes perdieron una repeticion.
- El vocabulario incluido contiene lenguaje explicito.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft que condicionan el uso comercial y la redistribucion en productos propietarios.
- El repositorio no contiene audio de entrenamiento, lo que dificulta la auditoria del corpus utilizado.
- El modo clip acepta hasta 30 segundos; clips mas largos requieren usar el modo streaming o dividir la entrada.

## Enlaces

- Hugging Face: https://huggingface.co/LatkoNazar/profanity-detector-uk-ru
- Demo en video y guia: https://latkonazar.github.io/profanity-detection/
- Codigo fuente y evaluacion: https://github.com/LatkoNazar/profanity-detection
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset: LatkoNazar/profanity-speech-uk-ru (referenciado en los tags del modelo)
