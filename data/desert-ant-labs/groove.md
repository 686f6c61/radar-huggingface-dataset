# desert-ant-labs/groove

## Resumen

Groove es un modelo de análisis musical en dispositivo (on-device) desarrollado por Desert Ant Labs. Su funcion es detectar pulsos (beats), compases (downbeats), tempo, golpes de bateria (bombo, caja, charles), secciones estructurales y energia por bandas de frecuencia en cualquier cancion. Se distribuye como parte del SDK multiplataforma desert-ant-core, con soporte para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript (navegador y Node), Linux y Windows.

El modelo no es un LLM ni un transformer generativo: es una red neuronal especializada en clasificacion de audio que opera sobre espectrogramas log-mel calculados por el SDK. El SDK decodifica el audio, lo mezcla a mono a 22.050 Hz, calcula el espectrograma y ejecuta la red sobre ventanas de 30 segundos con 6 segundos de solapamiento, uniendo las ventanas para construir la linea temporal completa. En Apple, el SDK construye el programa Core ML desde el archivo `ant/groove.antk` y lo ejecuta en el Apple Neural Engine.

Su relevancia radica en que resuelve tareas de analisis musical (beat tracking, downbeat tracking, transcripcion de bateria, deteccion de secciones) con precision competitiva en benchmarks estandar (mir_eval F-measure) y con un peso de solo 3,7 MB, lo que permite ejecucion en dispositivo sin conexion en moviles y navegadores. La licencia es source-available propietaria, no open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion de audio sobre espectrogramas log-mel (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventanas de 30 s con solapamiento de 6 s (audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de audio, independiente del idioma) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | `ant/groove.antk` (3,7 MB), `groove_meta.json` (3 KB), `mel_filters.f32` (263 KB) |

## Arquitectura y entrenamiento

La arquitectura interna no esta detallada en la model card. Se sabe que el SDK preprocesa el audio decodificandolo, mezclandolo a mono a 22.050 Hz y calculando un espectrograma log-mel con los filtros incluidos (`mel_filters.f32`). La red se ejecuta sobre ventanas de 30 s que se solapan 6 s y cuyos resultados se unen para producir la linea temporal. En Apple se compila a Core ML y se ejecuta en el Apple Neural Engine; en navegador corre sobre Ant Kernels en WebAssembly; en Node usa builds nativos para linux-x64, linux-arm64 y darwin-arm64.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de ajuste. Tampoco se detalla si la arquitectura es un transformer, una CNN o un modelo hibrido. Los benchmarks reportados (GTZAN, MDB Drums, ENST-Drums, Harmonix, SALAMI) sugieren entrenamiento supervisado sobre datasets de anotacion musical estandar.

## Capacidades

- Deteccion de beats y downbeats (inicio de compas) con tiempos en segundos.
- Estimacion de tempo en BPM (por ejemplo, 120,4) y numero de beats por compas (por ejemplo, 4).
- Transcripcion de golpes de bateria: bombo (kick), caja (snare) y charles (hi-hat), con intensidad.
- Deteccion de secciones estructurales con indice, grupo, fuerza de cambio (0 a 1) y energia; las secciones que suenan igual comparten grupo.
- Analisis de energia por bandas de frecuencia (banda baja, etc.) en rango 0 a 1.
- Funcion `position(at:)` que devuelve el beat en el que cae un instante y la fase (0 a 1) dentro de ese beat, util para animaciones, luces o haptica en tiempo real.
- Acepta audio por ruta de archivo, muestras decodificadas a cualquier frecuencia de muestreo, o bytes de archivo.
- Permite pasar tempo y compas conocidos como opciones para mejorar el analisis.
- Ejecucion en dispositivo (on-device) sin conexion: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- API uniforme entre SDKs: Swift, Kotlin y JavaScript devuelven los mismos campos con tiempos en segundos.
- No dispone de tool calling, generacion de texto ni capacidades de vision.

## Casos de uso

- Edicion de video con cortes al ritmo: el modelo devuelve beats y downbeats con tiempos en segundos; un editor puede alinear transiciones de escena a los inicios de compas y filtrar por `strength > 0,7` para seleccionar solo los cambios de seccion mas marcados.
- Shows de luces sincronizados: la funcion `position(at:)` devuelve la fase dentro del beat (0 a 1), lo que permite modular la intensidad de una luz en tiempo real sin recorrer la lista de beats en cada fotograma; la energia por banda baja amplifica las partes mas fuertes.
- Juegos de ritmo: los beats y compases detectados permiten generar patrones de juego ajustados a la estructura real de la cancion; el tempo estimado fija la velocidad de desplazamiento.
- Herramientas para DJ: el tempo estimado (BPM) y los downbeats permiten alinear dos pistas y sincronizar sus compases; la deteccion de secciones ayuda a localizar puntos de mezcla.
- Etiquetado automatico de bibliotecas musicales: el modelo etiqueta cada pista con BPM, compas, numero de secciones y energia media, sin necesidad de servidor, ejecutandose en el dispositivo del usuario.
- Analisis de bateria en produccion musical: la transcripcion de golpes de bombo, caja y charles con intensidad sirve para generar partituras de bateria o verificar grabaciones frente a una referencia.
- Aplicaciones de fitness o danza: la fase del beat y la energia permiten sincronizar instrucciones, vibraciones o animaciones con la musica en tiempo real.
- Deteccion de cambios estructurales en catalogos: la agrupacion de secciones por `group` permite identificar estrofas y estribillos repetidos para indexar o resumir canciones.

## Benchmarks y rendimiento

Todos los valores son F-measure de mir_eval en porcentaje, con tolerancia estandar: 70 ms para beats y compases, 50 ms para golpes de bateria.

Beats y compases en GTZAN (999 canciones; los compases se evaluan sobre los downbeats):

| Modelo | Beats | Compases |
|---|---:|---:|
| Groove, Core ML en Apple Neural Engine | 89,9 | 80,4 |

Golpes de bateria en grabaciones reales:

| Conjunto | Canciones | Bombo | Caja | Charles |
|---|---:|---:|---:|---:|
| MDB Drums | 23 | 85,4 | 82,5 | 76,3 |
| ENST-Drums | 64 | 86,4 | 78,6 | 80,4 |

Inicios de seccion frente a fronteras anotadas:

| Conjunto | Canciones | Dentro de 0,5 s | Dentro de 3 s |
|---|---:|---:|---:|
| Harmonix | 116 | 41,9 | 61,0 |
| SALAMI | 86 | no disponible (dato truncado en la model card) | no disponible |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 3,7 MB y esta disenado para ejecucion en dispositivo. No se especifica memoria RAM necesaria.
- GPU recomendadas: Apple Neural Engine (iOS, macOS, tvOS, visionOS); en el resto de plataformas la ejecucion es por CPU o WebAssembly (Ant Kernels), sin requisitos de GPU dedicada.
- Cabe en cualquier dispositivo consumer: moviles iOS y Android, navegadores, y ordenadores con Linux, Windows o macOS.
- Opciones de despliegue: SDK desert-ant-core 7.0.2 o superior via Swift Package Manager, Maven (`ai.desertant:groove`) y npm (`@desert-ant-labs/groove`, con subruta `/native` para Node). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El SDK procesa ventanas de 30 s con 6 s de solapamiento; no se publican tiempos de inferencia por ventana ni en dispositivo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia de categoria, existirian herramientas de beat tracking y transcripcion de bateria como madmom, essentia o modelos especificos de MIR, pero no se dispone de datos de rendimiento de esas alternativas en la informacion proporcionada para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Groove (desert-ant-labs) | no disponible | Ventanas de 30 s | Beats 89,9 / Compases 80,4 (GTZAN) | Source-available propietaria | SDK multiplataforma |
| Alternativas MIR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia source-available propietaria (`desert-ant-labs-source-available`): no es open source; el uso comercial y la redistribucion estan sujetos a los terminos de https://license.desertant.com/, que deben revisarse antes de integrar el modelo en produccion.
- La deteccion de secciones tiene precision limitada: solo el 41,9 % de los inicios de seccion en Harmonix caen dentro de 0,5 s de la frontera anotada, y el 61,0 % dentro de 3 s. No es adecuada para tareas que exijan delimitacion exacta de secciones.
- El dato de SALAMI aparece truncado en la model card, por lo que no se puede evaluar el rendimiento en ese conjunto.
- No se documenta el sesgo del modelo respecto a generos musicales, culturas o tipos de grabacion; los benchmarks se limitan a los conjuntos citados (GTZAN, MDB Drums, ENST-Drums, Harmonix, SALAMI), mayoritariamente musica occidental.
- El analisis se realiza sobre audio mono a 22.050 Hz, lo que descarta informacion estereo y frecuencias por encima de ~11 kHz; puede afectar a la deteccion de charles y percusiones agudas.
- La deteccion de golpes de bateria se limita a bombo, caja y charles; no transcribe toms, platillos ni percusiones adicionales.
- El modelo no genera texto ni interpreta contenido semantico de la musica (genero, estado de animo, letra); solo produce marcas temporales y medidas de energia.
- La primera llamada a `analyze` o `download(progress:)` descarga el modelo; en entornos sin conexion es necesario predescargarlo.
- No se publican datos de latencia ni de consumo energetico en dispositivo, lo que dificulta estimar el impacto en bateria en aplicaciones moviles en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/groove
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/groove/tree/v1.1.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/groove.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
