# ilsvls/gigaam-v4-coreai

## Resumen

GigaAM-v4 Core AI FP16 es una conversión del modelo de reconocimiento automático del habla ai-sage/GigaAM-v4 al formato Core AI de Apple, optimizada para ejecutarse sobre Apple Silicon (incluida la especialización para el Neural Engine). La conversión la firma el usuario ilsvls de Hugging Face como proyecto independiente, sin reentrenamiento: se parte del checkpoint RNNT original y se transforma a FP16, adaptando el grafo de atención para el ANE. El paquete completo ocupa 0,50 GB e incluye encoder, cabezas RNNT raw y e2e, tokenizador, extracción de características y VAD.

El modelo resuelve el problema de ejecutar ASR de calidad en local sobre hardware Apple, sin depender de servicios en la nube ni de un runtime de Python. Está pensado para aplicaciones nativas macOS/iOS que necesitan transcripción con marcas de tiempo, y soporta ruso e inglés. Frente a la línea base histórica del autor basada en Whisper large-v3 turbo, la conversión de GigaAM-v4 reporta mejor WER en el corpus técnico local empleado para la prueba.

La relevancia actual radica en que permite integrar un ASR RNNT de tamaño contenido en el ecosistema Core AI con un único binario de 0,5 GB y requisitos de integración explícitos (FORMAT.md, release.json y sumas de verificación). No obstante, las cifras de calidad publicadas son una prueba de ingeniería local del autor, no un benchmark oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (encoder + cabezas raw/e2e), grafo adaptado para Apple Neural Engine |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (perfil de 1024 frames mel) |
| Tipos de cuantizacion | FP16 (conversion del checkpoint original; sin reentrenamiento) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | Core AI (Core ML/Core AI package para Apple Silicon); no safetensors ni GGUF |
| Tamano del repositorio | 0,50 GB |
| Modelo base | ai-sage/GigaAM-v4 (revision 9fe3ebf50c9e0cce5eed60d546938632238b6a96) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

Se trata de una conversión de un modelo RNNT (Recurrent Neural Network Transducer) previamente entrenado por el equipo GigaAM. La conversión no implica reentrenamiento: se transforma el checkpoint original a FP16 y se adapta el lowering del grafo de atención para la especialización del Apple Neural Engine. El paquete incluye encoder, cabezas RNNT raw y e2e, tokenizador, pipeline de features y VAD, lo que permite un uso autocontenido dentro de una app nativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, más allá de lo que declare la model card de ai-sage/GigaAM-v4. La innovación técnica destacable de esta conversión es la adaptación del grafo de atención al ANE y la inclusión de VAD y tokenizador en el mismo artefacto, con un manifiesto de checksums (SHA-256 b86aa8aacb987c25af4a56c4d845fc5dea49759fcfc257cdc6ec9ed513f7644d) para verificación de integridad.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Generación de marcas de tiempo: según el autor, todas las peticiones de prueba devolvieron timestamps válidos.
- Decodificación RNNT con cabezas raw y e2e incluidas en el paquete.
- Detección de actividad de voz (VAD) integrada.
- Tokenizador y extracción de características mel incluidos (perfil de 1024 frames mel).
- Ejecución nativa sobre Apple Silicon con especialización para el Neural Engine.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local en apps de dictado para macOS/iOS: el paquete de 0,5 GB puede embeberse en una app nativa y ejecutarse sobre el ANE, reduciendo la dependencia de la nube y la latencia de red.
- Subtitulado y actas de reuniones en ruso e inglés: el modelo devuelve marcas de tiempo válidas, lo que permite alinear texto y audio en herramientas de postproducción.
- Asistentes de voz offline: la inclusión de VAD permite segmentar el audio antes de la transcripción y activar el reconocimiento solo cuando hay habla.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones largas (el autor probó cinco grabaciones de unos 63 minutos en total) para generar índices de texto consultables.
- Accesibilidad: dictado y subtitulado en tiempo real en aplicaciones para usuarios con dificultades motoras o auditivas, aprovechando la ejecución local.
- Prototipado de pipelines ASR en investigación: al estar empaquetado con tokenizador y features, sirve como referencia reproducible para comparar RNNT frente a modelos encoder-decoder en hardware Apple.
- Transcripción de atención al cliente: procesamiento local de llamadas grabadas para cumplir requisitos de privacidad, sin enviar audio a terceros.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (prueba de ingeniería local, no benchmark oficial). Corpus técnico local: 272 clips cortos y cinco grabaciones completas (~63 min). Entorno: M3 Pro, macOS 27.2.1.

| Metrica | GigaAM-v4 Core AI FP16 | Linea base Turbo Core AI (Whisper large-v3 turbo) |
|---|---|---|
| WER en clips cortos | 9,45 % | 17,60 % (una peticion fallida contada como error) |
| WER en grabaciones largas | 17,43 % | 15,61 % |
| Timestamps validos | Todos | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta sobre memoria unificada de Apple Silicon. El repositorio ocupa 0,50 GB, por lo que la huella en memoria es del orden de ese tamaño más los buffers de inferencia.
- GPU recomendadas: Apple Silicon con Neural Engine; el autor validó en M3 Pro. No se documentan pruebas en M1, M2, M4 ni en GPUs NVIDIA o AMD.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no está pensado para GPUs de escritorio convencionales.
- Opciones de despliegue: runtime nativo GigaAM compatible con Core AI (ver FORMAT.md y release.json); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles. El autor solo reporta que las peticiones devolvieron timestamps válidos y que una petición de la línea base falló.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ilsvls/gigaam-v4-coreai | no disponible | no disponible (1024 frames mel) | ru, en | MIT | Core AI FP16 | Conversion para Apple Silicon con VAD y tokenizador |
| ai-sage/GigaAM-v4 (original) | no disponible | no disponible | ru, en | MIT | no disponible | Modelo base del que deriva esta conversion |
| ilsvls/whisper-large-v3-turbo-coreai-pal8-ane | no disponible | no disponible | multilingue | MIT (Whisper) | Core AI | Linea base del autor: 17,60 % WER corto y 15,61 % largo en su corpus |
| ilsvls/gigaam-multilingual-v2-coreai | no disponible | no disponible | multilingue | MIT | Core AI | Otra conversion del mismo autor, variante multilingue v2 |

La comparación se limita a las conversiones del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks estandar para situarlo frente a alternativas ASR de otros ecosistemas.

## Limitaciones y advertencias

- Los resultados de WER son una prueba de ingeniería local del autor sobre un corpus técnico propio, no un benchmark oficial; no deben extrapolarse a otros dominios ni acentos.
- Solo se declaran ruso e inglés; no hay evidencia de cobertura multilingüe amplia.
- Requiere un runtime nativo GigaAM compatible; no es un paquete plug-and-play en frameworks genéricos como PyTorch o ONNX.
- Dependencia del ecosistema Apple: no se documenta funcionamiento fuera de Apple Silicon ni en el Neural Engine de otras plataformas.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o vocabulario técnico; no se publican métricas de robustez.
- No se documentan sesgos demográficos o acústicos del modelo base ni de la conversión.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base ai-sage/GigaAM-v4 y citar al equipo original.
- Descargar en una revisión fijada y verificar el manifiesto SHA-256 indicado; el autor advierte explícitamente sobre ello.
- No se dispone de información sobre latencia, throughput ni consumo energético en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilsvls/gigaam-v4-coreai
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Conversión multilingüe v2 Core ML: https://huggingface.co/ilsvls/gigaam-multilingual-v2-coreml
- Conversión multilingüe v2 Core AI: https://huggingface.co/ilsvls/gigaam-multilingual-v2-coreai
- Conversión v4 Core ML: https://huggingface.co/ilsvls/gigaam-v4-coreml
- Línea base Turbo Core AI: https://huggingface.co/ilsvls/whisper-large-v3-turbo-coreai-pal8-ane
- Interfaz del modelo y checksums: FORMAT.md y release.json dentro del repositorio de Hugging Face
