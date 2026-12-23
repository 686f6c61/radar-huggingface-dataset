# desert-ant-labs/groove

## Resumen

Groove es un modelo de análisis musical en dispositivo (on-device) desarrollado por Desert Ant Labs. Detecta pulsos (beats), compases (downbeats/bars), tempo, golpes de batería (bombo, caja, hi-hat), secciones estructurales y energía por bandas de frecuencia de cualquier canción. Está pensado para ejecutarse localmente en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.js, sin enviar audio a servidores externos.

El modelo se distribuye como un paquete de 3,7 MB (`ant/groove.antk`) junto con metadatos y filtros mel, y se integra mediante SDKs oficiales en Swift, Kotlin y JavaScript. En Apple construye un programa Core ML que se ejecuta en la Apple Neural Engine; en navegador usa kernels WebAssembly (Ant Kernels) y en Node dispone de builds nativos para linux-x64, linux-arm64 y darwin-arm64.

Su relevancia radica en ofrecer análisis rítmico y estructural de calidad utilizable en producción (89,9 % de F-measure en beats sobre GTZAN) con un coste de almacenamiento mínimo y ejecución local, lo que lo hace apto para editores de vídeo, juegos rítmicos, herramientas de DJ y bibliotecas musicales que necesitan etiquetar tempo o sincronizar animaciones sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para análisis de audio; la model card no detalla la topología interna (no disponible) |
| Parametros totales | No disponible (el artefacto pesa 3,7 MB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; procesa ventanas de audio de 30 s con solapamiento de 6 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | desert-ant-labs-source-available (licencia propia de código disponible, enlace en la model card) |
| Formato de pesos | `ant/groove.antk` (formato propietario Desert Ant; en Apple se compila a Core ML), más `groove_meta.json` y `mel_filters.f32` |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo de entrada | 22.050 Hz mono (el SDK remuestrea y mezcla) |
| Ventana de análisis | 30 s con solapamiento de 6 s |
| Tamaño del repositorio | 0,0 GB (artefacto principal de 3,7 MB) |
| Versión de pesos | v1.1.0 |
| SDKs oficiales | Swift, Kotlin, JavaScript/TypeScript |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, tipo de bloques, mecanismos de atención o convoluciones). Lo que sí se detalla es el pipeline de inferencia: el SDK decodifica el audio, lo mezcla a mono a 22.050 Hz y calcula el espectrograma log-mel usando `mel_filters.f32` (263 KB). Después ejecuta la red sobre ventanas de 30 s con 6 s de solapamiento, une las ventanas y construye la línea temporal de beats, compases, golpes de batería, secciones y energía.

En Apple, el SDK compila el archivo `ant/groove.antk` a un programa Core ML que se ejecuta en la Apple Neural Engine. En navegador se ejecuta sobre Ant Kernels en WebAssembly, y en Node hay builds nativos precompilados para linux-x64, linux-arm64 y darwin-arm64. No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens o ejemplos, uso de RLHF/DPO ni innovaciones de entrenamiento. Tampoco se documenta decodificación especulativa ni atención lineal.

## Capacidades

- Detección de beats con marca de downbeat (inicio de compás).
- Estimación de tempo (BPM) y de compás (`beatsPerBar`), con opción de pasar tempo y compás conocidos como entrada.
- Transcripción de golpes de batería: bombo (kick), caja (snare) y hi-hat, con intensidad.
- Segmentación estructural de la canción en secciones, con índice, grupo (las secciones que suenan igual comparten grupo), fuerza del cambio (0 a 1) y energía.
- Cálculo de energía por bandas de frecuencia (por ejemplo, banda baja) en un instante dado, en rango 0 a 1.
- Consulta de posición rítmica: `position(at:)` devuelve compás, beat y fase dentro del beat (0 a 1), útil para animaciones, luces o háptica sincronizadas sin recorrer la lista de beats.
- Entrada flexible: ruta de archivo, bytes del archivo o muestras decodificadas a cualquier frecuencia de muestreo.
- Ejecución local en múltiples plataformas (Apple, Android, Linux, Windows, navegador, Node) con la misma API de campos y tiempos en segundos.
- No es un modelo de generación de texto ni de lenguaje: no tiene tool calling, agentes ni capacidades multilingües en el sentido de LLM.

## Casos de uso

- Editor de vídeo que corta al ritmo: usar `song.beats` y `song.sections.filter { $0.strength > 0.7 }` para colocar cortes en downbeats o en cambios de sección relevantes, con la ventaja de que el análisis se hace localmente y sin coste de servidor.
- Juego rítmico: `song.position(at:)` devuelve compás, beat y fase, lo que permite sincronizar la mecánica del juego con la música en tiempo real sin buscar en la lista de beats en cada fotograma.
- Espectáculo de luces o instalación reactiva: usar `song.energy.value(at:band:)` y la fase del beat para modular intensidad y color; la banda baja permite reaccionar al bombo.
- Herramienta de DJ: alinear dos pistas usando tempo y downbeats detectados; la opción de pasar tempo y compás conocidos permite afinar cuando el usuario ya los conoce.
- Biblioteca musical con etiquetado automático: analizar en lote archivos para etiquetar tempo, compás y estructura; el modelo pesa 3,7 MB y corre en dispositivo, lo que facilita el procesado masivo sin subir audio.
- Transcripción de batería para producción musical: extraer golpes de kick, snare y hi-hat con intensidad para generar MIDI o pistas de referencia en un DAW.
- Aplicaciones móviles de fitness o danza: detectar el tempo y los acentos para guiar al usuario; la ejecución en Apple Neural Engine y en Android permite funcionar sin conexión.
- Análisis de catálogos en servidor Node: usar el build nativo (`@desert-ant-labs/groove/native`) para procesar lotes en linux-x64, linux-arm64 o darwin-arm64.

## Benchmarks y rendimiento

Todos los números son F-measure de `mir_eval` en porcentaje, con las tolerancias estándar: 70 ms para beats y compases, 50 ms para golpes de batería.

Beats y compases en GTZAN (999 canciones; los compases se puntúan sobre downbeats):

| Modelo | Beats | Bars |
|---|---:|---:|
| Groove, Core ML en Apple Neural Engine | 89,9 | 80,4 |

Golpes de batería en grabaciones reales:

| Conjunto | Canciones | Kick | Snare | Hi-hat |
|---|---:|---:|---:|---:|
| MDB Drums | 23 | 85,4 | 82,5 | 76,3 |
| ENST-Drums | 64 | 86,4 | 78,6 | 80,4 |

Inicios de sección frente a fronteras anotadas:

| Conjunto | Canciones | Dentro de 0,5 s | Dentro de 3 s |
|---|---:|---:|---:|
| Harmonix | 116 | 41,9 | 61,0 |
| SALAMI | 86 | 3 (dato truncado en la información disponible) | no disponible |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de beat tracking o transcripción de batería.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU de escritorio; el artefacto pesa 3,7 MB y el SDK declara ejecución en dispositivo, incluida la Apple Neural Engine.
- GPU recomendadas: no se especifican. En Apple se usa Core ML sobre la Apple Neural Engine; en el resto de plataformas se ejecuta mediante los kernels del SDK (Ant Kernels en WebAssembly en navegador y builds nativos en Node).
- Cabe en cualquier dispositivo consumer compatible con los SDKs (iPhone, iPad, Mac, Apple TV, Apple Vision Pro, Android, PC con Linux o Windows, navegador).
- Opciones de despliegue: SDKs oficiales de Desert Ant para Swift (Swift Package Manager, versión 7.0.3 o superior), Kotlin (BOM `ai.desertant:bom:7.0.3`) y JavaScript (`@desert-ant-labs/groove`, con subruta `/native` para Node). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que la carga del modelo ocurre en la primera llamada a `analyze` o `download(progress:)`, fuera del hilo llamante, y que la instancia debe crearse una vez y reutilizarse.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, existirían herramientas de beat tracking y transcripción de batería (por ejemplo, librerías MIR clásicas o modelos específicos de downbeat tracking), pero no se dispone de cifras de parámetros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa con Groove.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Groove (Desert Ant Labs) | no disponible (artefacto 3,7 MB) | ventanas de 30 s con 6 s de solapamiento | Beats 89,9 / Bars 80,4 en GTZAN | source-available propia | SDKs Swift, Kotlin, JS |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos ni el dominio de entrenamiento; el rendimiento en géneros poco representados (música sin percusión clara, compases irregulares, grabaciones de baja calidad) no está cuantificado.
- La detección de secciones tiene una precisión modesta: 41,9 % dentro de 0,5 s y 61,0 % dentro de 3 s en Harmonix, y solo un 3 % (dato truncado) dentro de 0,5 s en SALAMI. No es fiable para segmentación estructural fina sin revisión.
- El hi-hat obtiene el F-measure más bajo en MDB Drums (76,3), por debajo de kick y snare.
- La licencia es `desert-ant-labs-source-available`, una licencia propia con enlace a https://license.desertant.com/. No es una licencia open source estándar; hay que revisar sus términos antes de uso comercial o redistribución.
- El formato de pesos `ant/groove.antk` es propietario y requiere los SDKs de Desert Ant; no se indica conversión a GGUF, ONNX u otros formatos.
- No se especifican requisitos de versión mínima de sistema operativo ni de hardware más allá de las plataformas listadas.
- El modelo no genera texto ni mantiene conversación; no debe evaluarse con criterios de LLM (alucinación textual, tool calling, multilingüismo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/groove
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/groove/tree/v1.1.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core (archivo `docs/models/groove.md`)
