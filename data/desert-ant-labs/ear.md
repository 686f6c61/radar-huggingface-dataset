# desert-ant-labs/ear

## Resumen

Ear es un modelo de identificacion de idioma hablado (spoken language identification) desarrollado por Desert Ant Labs. Su funcion es determinar en que idioma se esta hablando a partir de un fragmento de audio de entre 5 y 30 segundos, cubriendo 102 idiomas, antes de pasar el audio a un sistema de transcripcion (ASR). De esta forma se puede enrutar la grabacion al reconocedor correcto en lugar de transcribir en el idioma equivocado.

El modelo esta disenado para ejecucion en el dispositivo (on-device): el SDK descarga aproximadamente 14 MB de pesos y construye un detector Core ML en plataformas Apple, con soporte adicional para Android, Linux, Windows, navegador y Node. Segun el autor, la inferencia tarda 7,6 ms en un MacBook Pro, lo que lo hace adecuado para moviles y entornos sin conexion.

Su relevancia actual radica en que resuelve un paso previo critico en pipelines multilingues de voz (enrutamiento de reconocedores) con un coste computacional minimo y sin depender de la nube. Ademas, devuelve una puntuacion de confianza por idioma y marca como no fiable la respuesta cuando los dos candidatos principales estan demasiado cerca, permitiendo al sistema preguntar al usuario o recurrir a un modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 a 30 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 102 |
| Licencia | desert-ant-labs-source-available (source-available, "other") |
| Formato de pesos | Core ML en Apple; paquete del SDK (14 MB); no se indica safetensors ni GGUF |
| Libreria | litert |
| Tamano del repositorio | 0,1 GB |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Tarea (pipeline) | audio-classification |
| Version de pesos | v0.2.1 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion) ni el proceso de entrenamiento: no se indica el numero de tokens, la composicion del dataset de entrenamiento ni si se empleo RLHF, DPO u otra tecnica de ajuste. Tampoco se especifica el esquema de cuantizacion ni el formato de pesos subyacente.

Lo que si se documenta es el modo de despliegue: el SDK descarga 14 MB de pesos y construye un detector Core ML en plataformas Apple, con ejecucion en WebAssembly (Ant Kernels) para el navegador y builds nativos para linux-x64, linux-arm64 y darwin-arm64 en Node. El modelo acepta muestras decodificadas a cualquier frecuencia de muestreo (por ejemplo, 44.100 Hz), lo que simplifica su integracion en pipelines de audio existentes. La inferencia se realiza fuera del hilo llamante y la instancia del SDK se crea sin descargar ni cargar nada hasta la primera llamada a `identify` o `download`.

## Capacidades

- Identificacion del idioma hablado en 102 idiomas a partir de 5 a 30 segundos de audio.
- Devuelve una puntuacion de confianza por idioma y una lista de candidatos (`candidates`), no solo la etiqueta ganadora.
- Indicador de fiabilidad (`isReliable`): cuando los dos idiomas principales estan demasiado cerca, marca la respuesta como no fiable.
- Enrutamiento de reconocedores (recognizer routing): selecciona el modelo de transcripcion adecuado antes de transcribir.
- Ejecucion totalmente en el dispositivo y sin conexion (offline), con latencia declarada de 7,6 ms en un MacBook Pro.
- Soporte multiplataforma mediante SDK: Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript/TypeScript (navegador y Node).
- Acepta audio desde URL o muestras decodificadas a cualquier frecuencia de muestreo.
- No es un modelo generativo: no hace transcripcion, traduccion ni generacion de texto; su salida es una clasificacion con probabilidades.

## Casos de uso

- Enrutamiento de ASR en aplicaciones multilingues: antes de transcribir, Ear identifica el idioma del clip y la aplicacion carga el reconocedor correspondiente, evitando transcripciones en el idioma equivocado en grabaciones de 5 a 30 segundos.
- Asistentes de voz en movil sin conexion: al ejecutarse en el dispositivo con 14 MB de pesos y 7,6 ms de latencia, permite seleccionar el idioma del usuario en moviles Android e iOS sin enviar audio a la nube.
- Atencion al cliente automatizada: en centralitas que reciben llamadas en varios idiomas, el modelo clasifica el audio entrante y dirige la llamada al agente o al modelo de transcripcion adecuado; si `isReliable` es falso, se pide confirmacion al usuario.
- Procesamiento por lotes de archivos de audio: en un pipeline de Linux o Node (builds nativos para linux-x64, linux-arm64 y darwin-arm64) se etiqueta el idioma de cada grabacion de 5 a 30 segundos antes de decidir el modelo de transcripcion o el almacenamiento.
- Aplicaciones web de transcripcion: la build de navegador sobre WebAssembly permite detectar el idioma en el cliente antes de subir el audio, reduciendo el trafico y evitando subidas innecesarias.
- Control de calidad de datasets de voz: para corpus multilingues, el modelo puede verificar que las etiquetas de idioma de los clips son coherentes, usando la confianza y la lista de candidatos para detectar posibles errores de etiquetado.
- Filtrado previo en sistemas de subtitulado: en plataformas de video, se detecta el idioma de cada segmento de 5 a 30 segundos para asignar el modelo de subtitulado correcto y marcar segmentos ambiguos para revision humana.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false` en el model-index). La metrica "recognizer routing accuracy" mide la precision al elegir el reconocedor correcto.

| Dataset | Idiomas | Clips (5-30 s) | Precision de identificacion | Precision de enrutamiento |
|---|---|---|---|---|
| Common Voice (test) | 15 | 7.500 | 0,980 | 0,990 |
| VoxPopuli (test) | 16 | 3.221 | 0,993 | 0,998 |
| Multilingual LibriSpeech (test) | 7 | 2.660 | 0,992 | 0,997 |
| NST, noruego y sueco (test) | 2 | 1.000 | 0,996 | 1,000 |
| Ingles en cuatro condiciones: LibriSpeech, AMI, CHiME-6, NOTSOFAR-1 (test) | 1 | 1.660 | 0,977 | 0,980 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de identificacion de idioma hablado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el SDK descarga 14 MB de pesos, por lo que el modelo cabe en memoria de moviles y equipos de escritorio sin GPU dedicada.
- GPU recomendadas: no se especifican; en Apple se ejecuta sobre Core ML (con soporte de Apple Neural Engine segun las etiquetas del modelo) y en el navegador sobre WebAssembly (Ant Kernels).
- Cabe en hardware de consumo: si, incluidos moviles iOS y Android, y equipos con Linux, Windows o macOS.
- Opciones de despliegue: SDK propio de Desert Ant Labs para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android) y JavaScript/TypeScript (navegador y Node con builds nativos para linux-x64, linux-arm64 y darwin-arm64). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: 7,6 ms por inferencia en un MacBook Pro segun el autor; no se proporcionan datos de throughput para el resto de plataformas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, clasificadores de idioma hablado como los de las familias Whisper o VoxLingua) que permitan una comparacion con cifras verificables. La siguiente tabla recoge unicamente los datos disponibles del propio modelo.

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ear (desert-ant-labs/ear) | no disponible (14 MB de pesos) | audio de 5 a 30 s | 102 | desert-ant-labs-source-available | Hugging Face y SDK multiplataforma |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; los benchmarks declarados se centran en datasets de lectura y conversacion (Common Voice, VoxPopuli, MLS, NST) y en ingles en cuatro condiciones acusticas, por lo que el rendimiento en otros dominios o acentos no esta cuantificado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea; el modelo lo mitiga con `isReliable` y la lista de candidatos, que el sistema debe comprobar antes de confiar en la deteccion.
- Limitaciones de contexto o idioma: la ventana de audio es de 5 a 30 segundos; clips mas cortos o mas largos pueden quedar fuera de las condiciones evaluadas. Aunque se declaran 102 idiomas, los benchmarks solo cubren subconjuntos (entre 2 y 16 idiomas por dataset), por lo que la precision en el resto no esta verificada.
- Restricciones de licencia: la licencia es "desert-ant-labs-source-available" (etiqueta `other`), no una licencia open source estandar; las condiciones de uso comercial deben consultarse en https://license.desertant.com/ antes de integrar el modelo en produccion.
- Caveat de produccion: los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); conviene validarlos con datos propios antes de desplegar. El modelo no transcribe ni traduce, solo clasifica el idioma.
- Dependencia del SDK: el uso documentado pasa por el SDK de Desert Ant Labs (version 7.0.1 en los ejemplos), lo que introduce una dependencia de terceros en el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/ear
- Pesos v0.2.1: https://huggingface.co/desert-ant-labs/ear/tree/v0.2.1
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del modelo en el repositorio: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/ear.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Paquete npm: https://www.npmjs.com/package/@desert-ant-labs/ear
