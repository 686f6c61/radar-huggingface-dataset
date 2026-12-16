# desert-ant-labs/groove

## Resumen

Groove es un modelo de análisis musical en dispositivo desarrollado por Desert Ant Labs, orientado a la detección de beats, compases (downbeats), tempo, golpes de batería (kick, snare, hi-hat), secciones estructurales y energía por banda en canciones. Se distribuye como un paquete de pesos de 3,7 MB en formato propio `.antk` (Ant Kernels) para su ejecución en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, con compilación a Core ML en plataformas Apple para aprovechar el Apple Neural Engine.

El modelo resuelve el problema de obtener una línea temporal musical precisa (posición de beat, fase dentro del beat, inicio de compás, cambios de sección) sin depender de la nube, lo que lo hace adecuado para aplicaciones de tiempo real como editores de vídeo que cortan al ritmo, juegos rítmicos, herramientas de DJ o iluminación sincronizada. Su relevancia actual radica en que ofrece un pipeline completo de MIR (Music Information Retrieval) ejecutable localmente con un peso mínimo, algo poco común frente a modelos más pesados basados en transformers de audio.

La información disponible no detalla la arquitectura interna del modelo ni el número de parámetros; el SDK procesa audio mono a 22.050 Hz en ventanas de 30 s con 6 s de solapamiento y calcula un espectrograma log-mel antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal propietaria; pesos en formato Ant Kernels `.antk`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa ventanas de 30 s con 6 s de solapamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | `.antk` (Ant Kernels), con `groove_meta.json` y `mel_filters.f32` |
| Tamano del paquete | 3,7 MB (`.antk`), 3 KB (`groove_meta.json`), 263 KB (`mel_filters.f32`) |
| Frecuencia de muestreo | 22.050 Hz, mono |
| Pipeline | audio-classification |
| Libreria | litert |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |

## Arquitectura y entrenamiento

La model card no publica detalles sobre la arquitectura interna (tipo de red, número de capas, parámetros o si emplea atención o convoluciones). Lo que sí se documenta es el pipeline de inferencia: el SDK decodifica el audio, lo mezcla a mono a 22.050 Hz, calcula un espectrograma log-mel con los filtros `mel_filters.f32` y ejecuta la red sobre ventanas de 30 s con 6 s de solapamiento, uniendo después las ventanas para construir la línea temporal. En Apple, el SDK compila el programa Core ML a partir de `ant/groove.antk` y lo ejecuta en el Apple Neural Engine; en navegador se ejecuta sobre Ant Kernels en WebAssembly, y en Node mediante binarios nativos para linux-x64, linux-arm64 y darwin-arm64.

No se especifican datos de entrenamiento (número de horas, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas más allá de la propia infraestructura Ant Kernels y el soporte multiplataforma. El modelo permite pasar opcionalmente el tempo o el compás (`beatsPerBar`) como entrada cuando se conocen de antemano.

## Capacidades

- Detección de beats y downbeats (inicio de compás) con marcas `isDownbeat`.
- Estimación de tempo (BPM) y de compases por barra (`beatsPerBar`).
- Transcripción de golpes de batería: kick, snare y hi-hat con intensidad asociada.
- Segmentación estructural: secciones con índice, grupo (secciones similares comparten grupo), fuerza del cambio (`strength` 0-1) y energía.
- Cálculo de energía por banda (`energy.value(at:band:)`, rango 0-1).
- Consulta de posición musical en un instante (`position(at:)` devuelve bar, beat y fase 0-1 dentro del beat), pensada para animaciones y sincronización en tiempo real.
- Funciona sobre ficheros (path o bytes) o sobre muestras decodificadas a cualquier frecuencia de muestreo.
- Ejecución en dispositivo en múltiples plataformas (Apple, Android, Linux, Windows, navegador, Node).
- No dispone de generación de texto, visión, tool calling ni capacidades de agentes: es un modelo especializado de análisis musical.

## Casos de uso

- Edición de vídeo con cortes al ritmo: el modelo devuelve la lista de beats con `isDownbeat` y la fase dentro del beat, de modo que un editor puede alinear cortes de plano o transiciones con los inicios de compás y filtrar por `strength` para seleccionar solo los cambios de sección más marcados.
- Juegos rítmicos: la posición (`bar`, `beat`, `phase`) y el tempo permiten generar notas sincronizadas con la música en tiempo de ejecución, sin preprocesado en servidor, aprovechando la ventana de 30 s y la ejecución local en iOS o Android.
- Herramientas para DJ: la detección de tempo y de downbeats facilita alinear dos pistas (beatmatching) y marcar puntos de mezcla en los inicios de compás; el modelo se ejecuta en dispositivo, por lo que funciona sin conexión.
- Iluminación y espectáculos sincronizados: la energía por banda y la fase del beat permiten modular la intensidad de luces o hápticas en función del kick o del hi-hat, con actualizaciones por fotograma mediante `position(at:)`.
- Bibliotecas musicales con etiquetado automático: extracción de BPM, compás, secciones y energía para clasificar y buscar canciones por tempo o estructura en apps de gestión musical.
- Transcripción rítmica para producción musical: los golpes de kick, snare y hi-hat con intensidad sirven como borrador de partitura de batería o para extraer patrones rítmicos en herramientas de DAW.
- Análisis en navegador o servidor Node: la build WebAssembly y el subpath `/native` permiten integrar el análisis en aplicaciones web o pipelines de servidor sin depender de SDKs nativos.

## Benchmarks y rendimiento

Los resultados publicados son F-measure de `mir_eval` en porcentaje, con tolerancia de 70 ms para beats y compases y 50 ms para golpes de batería.

### Beats y compases en GTZAN (999 canciones; compases evaluados sobre downbeats)

| Modelo | Beats | Compases |
|---|---:|---:|
| Groove, Core ML en Apple Neural Engine | 89,9 | 80,4 |

### Golpes de batería en grabaciones reales

| Conjunto | Canciones | Kick | Snare | Hi-hat |
|---|---:|---:|---:|---:|
| MDB Drums | 23 | 85,4 | 82,5 | 76,3 |
| ENST-Drums | 64 | 86,4 | 78,6 | 80,4 |

### Inicios de sección frente a anotaciones

| Conjunto | Canciones | Dentro de 0,5 s | Dentro de 3 s |
|---|---:|---:|---:|
| Harmonix | 116 | 41,9 | 61,0 |
| SALAMI | 86 | 37,0 | 44,0 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete de pesos ocupa 3,7 MB, por lo que el consumo de memoria es reducido, pero no se detalla la memoria en tiempo de ejecución.
- GPU recomendadas: Apple Neural Engine en dispositivos Apple (iOS, macOS, tvOS, visionOS); en Android, Linux, Windows y navegador se ejecuta mediante Ant Kernels (WebAssembly o binarios nativos).
- Cabe en hardware de consumo: sí, por el tamaño del paquete (3,7 MB) y la orientación explícita a ejecución en dispositivo (móvil, escritorio y navegador).
- Opciones de despliegue: SDK Swift (`desert-ant-core` desde 7.0.0), SDK Kotlin (`ai.desertant:groove`), paquete npm `@desert-ant-labs/groove` (navegador) y `@desert-ant-labs/groove/native` (Node con binarios para linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El procesado se realiza en ventanas de 30 s con 6 s de solapamiento, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de categoría, los sistemas de beat tracking y transcripción de batería suelen ser modelos especializados (por ejemplo, redes convolucionales o transformers de audio como los usados en madmom o en la suite de MIR de Essentia), pero no se dispone de datos de esos modelos en la información proporcionada para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Groove | no disponible | ventanas de 30 s | Beats 89,9 / Compases 80,4 en GTZAN | source-available | Hugging Face + SDKs |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es `desert-ant-labs-source-available` (source-available, no open source); es necesario revisar los términos en https://license.desertant.com/ antes de usar el modelo en productos comerciales, ya que puede haber restricciones.
- No se publican detalles de arquitectura, parámetros ni datos de entrenamiento, lo que dificulta auditar el modelo o reproducir los resultados.
- La segmentación estructural tiene un rendimiento moderado: solo el 41,9 % de los inicios de sección en Harmonix y el 37,0 % en SALAMI caen dentro de 0,5 s de la anotación, y el 61,0 % y el 44,0 % dentro de 3 s, respectivamente.
- El rendimiento en hi-hat (76,3 en MDB Drums) es inferior al de kick y snare, por lo que la transcripción de batería puede ser menos fiable en ese componente.
- El modelo está orientado a audio musical; no se documenta su comportamiento en otros tipos de audio (voz, efectos, ruido) ni sesgos asociados a géneros musicales concretos.
- El pipeline asume audio mono a 22.050 Hz y ventanas de 30 s con 6 s de solapamiento; canciones muy largas requieren unir múltiples ventanas, lo que puede introducir errores en las transiciones.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.
- Al ser un modelo de análisis y no generativo, no presenta riesgo de alucinación en el sentido habitual, pero sí puede producir detecciones falsas o desplazamientos temporales en pasajes ambiguos (rubato, cambios de tempo, silencios).

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/groove
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/groove/tree/v1.1.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación del modelo en el repositorio: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/groove.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
