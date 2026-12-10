# AuWhale/auwhale-gigaam-v4-rnnt-coreml

## Resumen

AuWhale GigaAM v4 RNN-T Core ML es una conversion al formato Core ML del modelo de reconocimiento automatico del habla GigaAM v4 RNN-T, desarrollado originalmente por SaluteDevices y empaquetado por AuWhale para su uso local en macOS sobre Apple Silicon. El modelo emplea una arquitectura Zapformer de extremo a extremo con decodificador RNN-T (transducer) y esta especializado en transcripcion de audio en ruso e ingles.

La relevancia de esta version radica en su orientacion al hardware de Apple: el encoder se compila como `mlmodelc` para ejecutarse en la Neural Engine (ANE), lo que permite inferencia local de baja latencia sin depender de servicios en la nube. El paquete incluye tambien la cabeza RNN-T en formato binario y el vocabulario en JSON, de modo que la aplicacion AuWhale puede realizar la decodificacion completa en el dispositivo.

El repositorio es de reducido tamano (0,2 GB) y se distribuye bajo licencia MIT. No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto de audio ni los datos de entrenamiento en la informacion proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer end-to-end con decodificador RNN-T (transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (pesos compilados para Core ML/ANE; no se documentan variantes GGUF ni int8/int4) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Core ML (`mlmodelc` compilado para ANE), cabeza RNN-T binaria (`rnnt_head.bin`), vocabulario JSON (`tokens.json`), empaquetado en ZIP |

## Arquitectura y entrenamiento

El modelo original GigaAM v4 RNN-T de SaluteDevices utiliza una arquitectura Zapformer de extremo a extremo, es decir, un encoder basado en transformer con mejoras de eficiencia (atencion lineal y mecanismos tipo conformer) acoplado a un decodificador RNN-T. El decodificador RNN-T permite alineamiento monotono entre frames de audio y tokens de salida, lo que resulta adecuado para transcripcion en streaming y para manejar secuencias de audio de duracion variable sin segmentacion previa.

La conversion a Core ML separa el modelo en dos artefactos: un encoder compilado (`GigaAMv4RNNTEncoder.mlmodelc`) optimizado para la Neural Engine de Apple Silicon, y una cabeza de prediccion/joint en formato binario (`rnnt_head.bin`) que se ejecuta fuera del grafo Core ML. El vocabulario se entrega como `tokens.json`. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, ni sobre si se aplicaron tecnicas de RLHF o ajuste supervisado adicional en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ruso e ingles con salida de texto.
- Decodificacion RNN-T end-to-end, adecuada para audio continuo y potencialmente para streaming por su alineamiento monotono.
- Ejecucion local en Apple Silicon aprovechando la Neural Engine mediante Core ML, sin conexion a red.
- Integracion en la aplicacion AuWhale para macOS como motor de transcripcion.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica, marcas de tiempo ni deteccion de idioma en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes; es un modelo puramente de ASR.

## Casos de uso

- Transcripcion de reuniones en macOS: la aplicacion puede cargar el encoder Core ML y procesar el audio de la reunion en local, manteniendo los datos en el dispositivo y evitando enviar grabaciones a servicios externos.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse en la Neural Engine, el modelo permite dictado de baja latencia en Macs con Apple Silicon sin consumir la GPU de forma intensiva.
- Subtitulado de contenido en ruso e ingles: el modelo puede transcribir audio de video para generar subtitulos en ambos idiomas soportados, integrado en un pipeline de postproduccion local.
- Asistentes de voz offline: al no requerir red, encaja en flujos de asistente personal que deben funcionar sin conexion y con requisitos de privacidad estrictos.
- Investigacion en ASR sobre hardware Apple: sirve como referencia para evaluar el rendimiento de modelos Zapformer/RNN-T compilados para ANE frente a ejecuciones en CPU o GPU.
- Prototipado de aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones para personas con dificultades auditivas, aprovechando la inferencia local y la licencia MIT para modificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en Core ML sobre ANE, el consumo se reparte entre memoria unificada y la Neural Engine, y no se documenta una cifra concreta.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta optimizado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Neural Engine.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no esta pensado para GPUs NVIDIA o AMD.
- Opciones de despliegue: Core ML en macOS mediante la aplicacion AuWhale; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AuWhale GigaAM v4 RNN-T Core ML | no disponible | no disponible | ru, en | MIT | Core ML |
| GigaAM v4 RNN-T (SaluteDevices, original) | no disponible | no disponible | ru, en | no disponible en la informacion | no disponible |
| Whisper (OpenAI) | variable segun variante | 30 s por ventana | multilingue | MIT | PyTorch, GGUF, Core ML (conversiones de terceros) |
| Vosk | variable | no disponible | multilingue | Apache 2.0 | Kaldi |

La comparativa se limita a categorias y licencias, ya que no se dispone de datos de rendimiento ni de parametros del modelo en la informacion proporcionada. Whisper y Vosk se incluyen como alternativas de ASR local, pero sus cifras concretas no se detallan aqui por falta de datos verificados en esta ficha.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no se documenta cobertura de otros idiomas.
- No se dispone de informacion sobre sesgos acusticos, dialectos o calidad en audio con ruido.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio de baja calidad o con solapamiento de hablantes.
- La licencia MIT permite uso comercial, pero la atribucion a SaluteDevices y el cumplimiento de las condiciones del modelo original deben verificarse antes de redistribuir.
- El formato Core ML limita el despliegue a macOS y Apple Silicon; no es portable a Linux, Windows ni GPUs NVIDIA sin reconversion.
- No se documentan requisitos de version minima de macOS ni de Core ML.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AuWhale/auwhale-gigaam-v4-rnnt-coreml
- Aplicacion AuWhale: https://auwhale.app
- Modelo original GigaAM v4 RNN-T de SaluteDevices: no disponible en la informacion proporcionada.
