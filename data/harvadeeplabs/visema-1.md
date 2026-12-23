# harvadeeplabs/Visema-1

## Resumen

Visema-1 es un modelo de reconocimiento visual del habla (VSR, por sus siglas en ingles) de extremo a extremo desarrollado por Asimov Super Intelligence Lab (bajo el identificador harvadeeplabs en Hugging Face). Transcribe video silencioso de un unico hablante a texto a partir exclusivamente de los movimientos de labios y boca, sin ninguna dependencia de audio. El modelo tiene 250,4 millones de parametros y se distribuye con licencia Apache 2.0.

La arquitectura combina un frontend visual ResNet 3D/2D, un encoder Conformer de 12 bloques (d=768, 12 cabezas) y un decodificador hibrido de 6 bloques Transformer junto con un scorer de prefijos CTC sobre un vocabulario de 5.049 subpalabras. El pipeline completo es 100 % offline y sin telemetria, con alineamiento affine de la boca en una sola pasada mediante landmarks faciales de MediaPipe y recortes de boca en escala de grises de 96x96 (entrada normalizada de 88x88).

Es relevante porque cubre un nicho poco poblado en IA abierta: la lectura de labios automatica con un modelo ligero (250 M de parametros), ejecutable en CPU, con soporte para fusion tardia de dos decodificadores y una aplicacion de escritorio Windows autocontenida (Visema-Studio.exe). La model card no proporciona la longitud de contexto en tokens ni el numero de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend visual ResNet 3D/2D + encoder Conformer de 12 bloques (d=768, 12 cabezas) + decodificador Transformer de 6 bloques con CTC prefix scorer |
| Parametros totales | 250.383.410 (250,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Visema-1.safetensors) |

## Arquitectura y entrenamiento

El modelo procesa video a 25 FPS mediante un filtro fps=25 con conciencia de timestamps (PyAV/FFmpeg), ignorando las pistas de audio. A partir de la cara completa, MediaPipe FaceDetection localiza landmarks faciales, interpola y suaviza las trayectorias entre frames (radio <= 6) y aplica una deformacion affine LMEDS en una sola pasada para obtener un ROI de boca de 96x96 en escala de grises. La entrada final al modelo es un tensor [B, T, 1, 88, 88] tras recorte central, escalado /255 y normalizacion con media 0,421 y desviacion 0,165.

El frontend visual ResNet 3D/2D produce representaciones de 512 dimensiones que se proyectan a 768 mediante una capa lineal; el encoder Conformer de 12 bloques las procesa y alimenta un decodificador hibrido Transformer de 6 bloques junto con un scorer de prefijos CTC sobre un vocabulario de 5.049 subpalabras (unigramas). El modelo incorpora un modo opcional de fusion tardia (Fusion) que re-puntua hipotesis candidatas entre dos checkpoints o plugins de decodificador personalizados. El repositorio incluye una CLI visema-dataset para evaluacion WER con separacion de hablantes y adaptacion ligera de la proyeccion de salida guardada en safetensors.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Reconocimiento visual del habla de extremo a extremo: transcribe video silencioso de un unico hablante directamente a texto.
- Soporte de video completo con deteccion y alineamiento automatico de la boca, o modo --cropped para recortes de boca ya preparados.
- Decodificacion configurable con beam search (por ejemplo, --beam 8).
- Fusion tardia opcional (--fusion) para re-puntuar hipotesis entre dos checkpoints o plugins de decodificador.
- Ejecucion 100 % offline y en CPU o GPU, sin telemetria ni dependencia de audio.
- Interfaz de linea de comandos (visema) con salida JSON y API Python (Visema1).
- Aplicacion de escritorio Windows autocontenida (Visema-Studio.exe) con WebView2, seguimiento de labios en vivo, visualizacion de forma de onda y exportacion de subtitulos.
- Evaluacion WER con separacion de hablantes via CLI visema-dataset.
- No soporta tool calling, function calling, agentes, vision general, audio ni generacion de texto libre.

## Casos de uso

- Subtitulado de video silencioso: el modelo transcribe directamente videos sin pista de audio (por ejemplo, grabaciones de seguridad o material de archivo), ya que el pipeline ignora por completo las pistas de audio y procesa solo los frames de video a 25 FPS.
- Accesibilidad para personas con discapacidad auditiva: genera subtitulos automaticos de videos donde no existe audio o donde el audio no es fiable, con salida JSON o exportacion de subtitulos desde la aplicacion de escritorio.
- Comunicacion asistida en entornos ruidosos: transcribe el habla de un unico hablante a partir de la imagen de la boca, lo que permite operar en contextos con ruido extremo donde un ASR clasico falla.
- Videollamadas y reuniones con privacidad reforzada: el modelo nunca decodifica audio ni envia telemetria, por lo que es adecuado para escenarios donde no se puede procesar la voz del usuario.
- Analisis forense y de archivo: la CLI visema-dataset permite evaluar WER con separacion de hablantes y adaptar la proyeccion de salida a un dominio concreto (por ejemplo, un corpus de un locutor especifico) guardando el resultado en safetensors.
- Investigacion en VSR: el modelo sirve como linea base reproducible (250 M parametros, licencia Apache 2.0) para comparar tecnicas de alineamiento de boca, fusion de decodificadores o adaptacion ligera.
- Despliegue en escritorio sin Python: Visema-Studio.exe incluye pesos, tokenizer, plantilla de landmarks, runtime de Python 3.11 y FFmpeg en un unico ejecutable de ~1,31 GB, lo que facilita su uso en entornos no tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 250,4 M de parametros, los pesos en safetensors ocupan aproximadamente 1 GB (el repositorio completo mide 1,0 GB), por lo que la inferencia en precision completa deberia caber holgadamente en una GPU consumer.
- GPU recomendadas: no disponible. El modelo se ha disenado para ejecutarse en CPU (device="cpu" en el ejemplo de la API Python) y en GPU.
- Cabe en GPU consumer: si, por el tamano de parametros (250,4 M) y el formato de pesos; no se especifican modelos concretos.
- Opciones de despliegue: paquete Python visema (Python 3.11, requirements-lock.txt), CLI visema, API Python Visema1, aplicacion de escritorio Visema-Studio.exe para Windows. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. La model card no incluye referencias a alternativas de VSR abiertas ni a resultados comparativos.

## Limitaciones y advertencias

- Solo soporta ingles (idioma declarado: en); no hay soporte multilingue.
- Disenado para un unico hablante por video; no se menciona soporte para multiples hablantes simultaneos.
- Depende de la calidad del alineamiento facial: requiere deteccion de landmarks con MediaPipe y puede degradarse con oclusiones, angulos extremos o poca iluminacion.
- Riesgo de alucinacion y errores de transcripcion propios de un modelo CTC/Transformer sobre senal visual; la model card no publica cifras de WER.
- La longitud de contexto en frames o segundos no esta documentada; no se indica el maximo de duracion de video procesable.
- No se han publicado benchmarks ni datos de entrenamiento, lo que dificulta evaluar su calidad frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con solo 28 descargas y 0 likes, sin evidencia de validacion externa.
- La aplicacion de escritorio Visema-Studio.exe solo esta disponible para Windows.
- El modelo no realiza ninguna funcion de ASR clasico ni de generacion de texto; su unica tarea es la transcripcion visual del habla.

## Enlaces

- Hugging Face: https://huggingface.co/harvadeeplabs/Visema-1
- Repositorio GitHub: https://github.com/harvatechs/Visema-1
- Releases (v1.0.0, incluye Visema-Studio.exe): https://github.com/harvatechs/Visema-1/releases/tag/v1.0.0
- Documentacion de arquitectura: docs/architecture.md (en el repositorio)
- Documentacion de assets de runtime: docs/assets.md (en el repositorio)
- Documentacion de fusion tardia: docs/fusion.md (en el repositorio)
- Documentacion de reproduccion y evaluacion: docs/reproducing.md (en el repositorio)
- Etica: ETHICS.md (en el repositorio)
- Licencia: LICENSE (Apache 2.0, en el repositorio)
