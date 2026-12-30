# Manish881/voicyos-tinyasr-indic

## Resumen

VoicyOS TinyASR Indic es un conjunto de cuatro paquetes de reconocimiento automático del habla (ASR) en int4 derivados del proyecto TinyASR, publicados por Manish881 bajo el repositorio `Manish881/voicyos-tinyasr-indic`. No se trata de un modelo entrenado desde cero por el autor: son pesos originales de terceros redistribuidos sin reentrenar ni recuantizar, empaquetados para su uso sin conexión en la aplicación VoicyOS en Android. La arquitectura es Zipformer, un encoder de tipo conformer con atención lineal y decodificacion eficiente, disenada para inferencia local en dispositivos con recursos limitados.

El interes practico del repositorio es que agrupa en cuatro archivos comprimidos (entre 31,8 MB y 38,7 MB cada uno) la cobertura de 12 idiomas indicos: hindi, maratí, urdu, bengalí, odia, guyaratí, panyabí, asamés, tamil, telugú, cannárida y malauiara. Cada paquete funciona de forma totalmente offline tras la descarga y se carga con el runtime nativo TinyASR, que requiere audio mono a 16 kHz y un detector de actividad de voz Silero.

Es relevante porque ofrece una alternativa Apache 2.0 y de tamano muy reducido para dictado y transcripcion en idiomas indicos en telefonos, sin depender de servicios en la nube. Sin embargo, la informacion publicada no incluye metricas de tasa de error de palabras (WER) verificadas por el publicador: solo una prueba de humo de compatibilidad en ARM64 con una muestra de FLEURS por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (familia conformer con atencion lineal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (pesos ya cuantizados en el paquete distribucion) |
| Idiomas soportados | 12: hindi (hi), maratí (mr), urdu (ur), bengalí (bn), odia (or), guyaratí (gu), panyabí (pa), asamés (as), tamil (ta), telugú (te), cannárida (kn), malauiara (ml); el paquete compartido incluye ademas sinhala |
| Licencia | Apache 2.0 |
| Formato de pesos | TZF (formato nativo de TinyASR), distribuido comprimido con gzip (`.tzf.gz`); se descomprime antes de cargarlo con el runtime nativo |

Detalle de los paquetes disponibles:

| Paquete | Idiomas | Tamano comprimido |
|---|---|---:|
| `hi-mr-ur.tzf.gz` | Hindi, maratí, urdu | 31,8 MB |
| `bn.tzf.gz` | Bengalí | 35,8 MB |
| `gu-bn-pa-si-or-as.tzf.gz` | Guyaraí, bengalí, panyabí, cingalés (si), odia, asamés | 38,3 MB |
| `ta-te-kn-ml.tzf.gz` | Tamil, telugú, cannárida, malauiara | 38,7 MB |

## Arquitectura y entrenamiento

El modelo subyacente es TinyASR, basado en Zipformer, una variante de conformer que sustituye parte de la autoatencion cuadratica por mecanismos de atencion lineal, lo que reduce la complejidad computacional y de memoria en decodificacion incremental. El repositorio no publica el numero de parametros ni la configuracion exacta de capas y dimensiones de cada pack; los ficheros descargados ocupan entre 31 y 39 MB comprimidos en int4, por lo que el modelo es lo suficientemente pequeno para ejecutarse integramente en CPU ARM64 de un telefono.

El entrenamiento no lo ha realizado el publicador: los datos proceden de TinyASR (repositorio `dkaraush/tinyasr`, commit `c2e03f26...`), cuyos autores identifican YODAS v3 (`espnet/yodas3`) como corpus principal de entrenamiento. No hay informacion sobre el numero total de horas de audio, la composicion exacta del dataset por idioma ni si se aplico ajuste fino con RLHF/DPO, algo poco habitual en ASR. La innovacion tecnica relevante es el empaquetado multilingue con enrutado por codigo de idioma y cuantizacion int4 para despliegue offline en Android.

## Capacidades

- Transcripcion automatica de voz en 12 idiomas indicos, con un codigo de idioma seleccionado por sesion.
- Funcionamiento 100 % offline: una vez descargado el paquete, no se necesita conexion a la red ni servidores externos.
- Inferencia en dispositivo (Android ARM64) mediante el runtime nativo TinyASR.
- Deteccion de actividad de voz (VAD) integrada mediante el modelo Silero VAD empaquetado aparte (`silero_vad.onnx.gz`), lo que permite filtrar silencios antes de transcribir.
- Soporta multiples idiomas en un mismo paquete (hasta seis en el paquete guyaraí/odia), pero el enrutado lo gestiona la aplicacion seleccionando un idioma por sesion.
- No se documentan capacidades de traduccion, generacion de texto, vision, tool calling ni agentes: es un modelo estrictamente ASR.
- No se documenta soporte de audio en streaming continuo ni de marcas de tiempo por palabra en la informacion disponible.

## Casos de uso

- Dictado en apps de notas en Android: VoicyOS carga el paquete `hi-mr-ur.tzf.gz` o `ta-te-kn-ml.tzf.gz` localmente y transcribe cuando se detiene la grabacion; la ventaja es que el usuario puede dictar sin conexion y sin enviar audio a servidores.
- Asistentes de voz preferentemente indicos en dispositivos economicos: los packs de 31-39 MB caben en cualquier telefono moderno y el runtime TinyASR esta optimizado para ARM64, lo que permite integrar transcripcion en asistentes locales para hindi, bengali o tamil.
- Subtitulado y transcripcion de reuniones con carga manual: el modelo acepta audio mono a 16 kHz, por lo que puede integrarse en un pipeline que decodifique un WAV y escriba el texto resultante; el uso del VAD Silero reduce el coste de procesar partes silenciosas.
- Aplicaciones offline para zonas con conectividad limitada: al no depender de red, encaja en escenarios rurales o de trabajo de campo donde se graban notas en maratí, asamés u odia y se transcriben al momento.
- Portales de atencion al ciudadano en entornos de kiosco: la licencia Apache 2.0 y el bajo consumo de memoria permiten desplegar el runtime en terminales fijas con ARM64/Linux o Android para recoger consultas habladas en bengali, tamil o telugú.
- Procesamiento de voz en privacidad sensible (salud, banca): el modelo procesa localmente sin enviar datos al exterior, lo que reduce exposicion de datos personales comparado con APIs en la nube.
- Investigacion de ASR de bajo coste en idiomas indicos: el paquete sirve como referencia reproducible para comparar con otros modelos Zipformer o Whisper en 12 idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que la prueba realizada en Android ARM64 consistio en abrir las 12 sesiones de idioma y obtener transcripciones sobre una muestra de FLEURS por idioma (hindi, bengalí, odia, tamil y telugú), y que esta prueba mide compatibilidad pero **no** establece una tasa de error de palabras. Para resultados upstream remite al README de TinyASR, sin cifras en la ficha del repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma desglosada; el repositorio indica que los paquetes completos ocupan entre 31,8 y 38,7 MB comprimidos y que se ejecutan en Android ARM64. La RAM adicional depende del runtime y del VAD (ONNX) y no se detalla.
- GPU recomendadas: no se indica ninguna; el destino principal es CPU ARM64 de telefono.
- Cabida en GPU de consumo: si, previsiblemente cabe en cualquier GPU consumer (incluso integradas), pero no hay datos especificos de requisitos minimos ni pruebas publicadas en GPU. En CPU ARM64 el checkpoint esta validado en telefono.
- Opciones de despliegue: la via soportada es la app VoicyOS (Ajustes → Dictado → Modelos de voz) y el runtime nativo TinyASR (`include/tinyasr.h`) compilado para la plataforma, acompanado de Silero VAD. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato TZF no es estandar de esos ecosistemas.
- Latencia y throughput estimados: no disponibles. Solo se confirma una prueba de humo que devolvio transcripciones sobre una muestra por idioma, sin medidas de tiempo.

## Comparativa con modelos similares

No hay datos metricos publicados en la informacion disponible para comparar rendimiento cuantitativamente. Comparativa por caracteristicas disponibles:

| Modelo | Tipo | Idiomas indicos | Tamano | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| TinyASR Indic (este repositorio) | Zipformer ASR, int4 | 12 (+ cingales en pack) | 31-39 MB por paquete comprimido | Apache 2.0 | TZF + runtime uber TinyASR, Android ARM64 |
| Whisper small / medium | Encoder-decoder Transformer | Cobertura parcial de idiomas indicos | Cientos de MB a varios GB | MIT | ggml/GGUF, PyTorch, ONNX |
| IndicWhisper | Whisper ajustado a idiomas indicos | Hindi y otros idiomas de India | Varios cientos de MB a GB | MIT (Whisper base) | PyTorch / transformers |
| MMS / Seamless (Meta) | Wav2Vec2/Seamless | Amplia cobertura indico | Enorme (millones de parametros) | CC-BY-NC 4.0 (uso no comercial en MMS) | PyTorch |

La comparativa detallada de WER entre estos y TinyASR no se puede establecer con los datos publicados: el repositorio remite al upstream para benchmarks, pero no los reproduce.

## Limitaciones y advertencias

- Sin metricas WER verificadas por el publicador: la unica prueba es una muestra de FLEURS y no evalua precision en condiciones reales.
- La precision puede variar con acento, ruido de fondo y cambios de idioma dentro de una misma grabacion; el modelo espera un idioma seleccionado por sesion.
- Solo se validado en Android ARM64 mediante el runtime nativo TinyASR; fuera de ese entorno, la disponibilidad del runtime y de las dependencias no esta garantizada.
- Requiere audio mono a 16 kHz; audio en otra frecuencia o con multiples canales necesitara remuestreo y conversion.
- No se documentan sesgos linguisticos ni cobertura dialectal dentro de cada idioma, aunque el uso de YODAS v3 como fuente principal puede implicar sesgos de dominio (videos web) no medidos.
- Inglés e Hinglish no estan cubiertos por estos paquetes: la app usa reconocedores separados para esos idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el publicador declara no haber reentrenado ni recuantizado; cualquier uso debe mantener la atribucion a los autores originales de TinyASR.
- Es un modelo solo de transcripcion sin puntuacion garantizada ni marcas de tiempo; no genera texto ni responde a instrucciones.
- El repositorio tiene 0 descargas y 1 like en el momento de la extraccion, y el tamanzo del repo es 0,1 GB: la adopcion y mantenimiento futuros no estan garantizados.
- Para usar los ficheros fuera de la app hay que descargar el runtime de TinyASR y el VAD Silero (descomprimiéndolo antes), y verificar integridad con `SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/Manish881/voicyos-tinyasr-indic
- TinyASR (repositorio original, commit referenciado): https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84
- Runtime TinyASR (cabecera nativa): https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/include/tinyasr.h
- VAD Silero empaquetado: https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/models/silero_vad.onnx.gz
- Pesos originales: https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/models
- README upstream y evaluacion: https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/README.md
- Corpus de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Integridad (SHA256SUMS): ./SHA256SUMS (relativo al repositorio de Hugging Face)
