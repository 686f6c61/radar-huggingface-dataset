# desert-ant-labs/groove

## Resumen

Groove es un modelo de análisis musical en dispositivo (on-device) desarrollado por Desert Ant Labs. Detecta pulsos (beats), compases (downbeats), tempo, golpes de batería (kick, snare, hi-hat), secciones estructurales y niveles de energía a partir de audio en bruto. Se distribuye como SDK multiplataforma (Swift, Kotlin y JavaScript) con un peso principal de 3,7 MB en formato `antk`, lo que permite ejecutarlo en iOS, macOS, Android, Linux, Windows, navegador y Node sin conexión.

El modelo resuelve un problema clásico de la industria del audio: obtener una línea temporal rítmica fiable y de baja latencia sobre cualquier canción, algo necesario para editores de vídeo que cortan al ritmo, espectáculos de luces, juegos de ritmo o herramientas de DJ. Su relevancia actual radica en que ejecuta inferencia en el Apple Neural Engine o en núcleos propios (Ant Kernels) en WebAssembly, con ventanas de 30 segundos solapadas 6 segundos y un muestreo interno a 22.050 Hz monocanal.

La información pública disponible no detalla la arquitectura interna de la red, el número de parámetros ni el proceso de entrenamiento, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para clasificación de audio; inferencia vía Core ML / Ant Kernels) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica; procesa ventanas de audio de 30 s con solapamiento de 6 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo opera sobre audio, no sobre texto) |
| Licencia | desert-ant-labs-source-available (licencia source-available propia) |
| Formato de pesos | `ant/groove.antk` (3,7 MB), `groove_meta.json` (3 KB), `mel_filters.f32` (263 KB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la red neuronal, el número de parámetros ni el conjunto de datos de entrenamiento. La model card únicamente describe el pipeline de inferencia: el SDK decodifica el audio, lo mezcla a mono a 22.050 Hz, calcula el espectrograma log-mel con los filtros incluidos (`mel_filters.f32`) y ejecuta la red sobre ventanas de 30 segundos que se solapan 6 segundos, uniendo después las ventanas para construir la línea temporal.

En Apple, el SDK compila el programa Core ML a partir de `ant/groove.antk` y lo ejecuta en el Apple Neural Engine. En navegador utiliza Ant Kernels sobre WebAssembly; en Node se distribuye compilado de forma nativa para linux-x64, linux-arm64 y darwin-arm64. No consta información sobre RLHF, DPO, composición del dataset ni innovaciones de atención o decodificación.

## Capacidades

- Detección de pulsos (beats) y de inicios de compás (downbeats), con indicación de `beatsPerBar`.
- Estimación de tempo (BPM), con opción de proporcionar el tempo y el compás conocidos como entrada.
- Transcripción de golpes de batería: kick, snare y hi-hat, con intensidad.
- Segmentación estructural en secciones, cada una con índice, grupo (para agrupar secciones que suenan igual), fuerza del cambio y energía.
- Cálculo de energía por banda (por ejemplo, `.low`) en un rango de 0 a 1.
- Posición rítmica en tiempo real: `position(at:)` devuelve compás, pulso y fase dentro del pulso (0 a 1), útil para animaciones, luces o háptica.
- Entrada flexible: ruta de archivo, bytes o muestras decodificadas a cualquier frecuencia de muestreo.
- Ejecución en dispositivo y sin conexión en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- No dispone de capacidades de generación de texto, visión, tool calling ni agentes.

## Casos de uso

- Edición de vídeo al ritmo: el editor usa `song.beats` y `position(at:)` para cortar planos exactamente en el pulso o en el downbeat, con `phase` para sincronizar transiciones.
- Espectáculos de luz: la energía por banda (`.low`) y los golpes de kick permiten modular brillo e intensidad de la iluminación en sincronía con la canción.
- Juegos de ritmo: los pulsos, compases y la fase dentro del pulso permiten programar notas y patrones alineados con los compases detectados.
- Herramientas de DJ: la estimación de tempo y los downbeats facilitan la alineación y mezcla entre dos pistas.
- Catalogación de bibliotecas musicales: etiquetado automático de tempo, compás y cambios de sección para organizar grandes colecciones sin subir audio a la nube.
- Detección de momentos clave en vídeo: filtrar secciones por `strength > 0.7` para identificar los cambios más marcados y disparar escenas o transiciones.
- Análisis de grabaciones de batería: extracción de golpes de kick, snare y hi-hat con intensidad para transcripción o control de instrumentos virtuales.
- Aplicaciones de háptica: usar la fase del pulso para generar vibraciones sincronizadas en móviles.

## Benchmarks y rendimiento

Los resultados publicados son medidas F-measure de `mir_eval` en porcentaje, con tolerancias estándar de 70 ms para pulsos y compases y 50 ms para golpes de batería.

Pulsos y compases en GTZAN (999 canciones; los compases se evalúan sobre downbeats):

| Modelo | Beats | Bars |
|---|---:|---:|
| Groove (Core ML en Apple Neural Engine) | 89,9 | 80,4 |

Golpes de batería en grabaciones reales:

| Conjunto | Canciones | Kick | Snare | Hi-hat |
|---|---:|---:|---:|---:|
| MDB Drums | 23 | 85,4 | 82,5 | 76,3 |
| ENST-Drums | 64 | 86,4 | 78,6 | 80,4 |

Inicios de sección frente a fronteras anotadas:

| Conjunto | Canciones | Dentro de 0,5 s | Dentro de 3 s |
|---|---:|---:|---:|
| Harmonix | 116 | 41,9 | 61,0 |
| SALAMI | 86 | 3 | truncado |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no disponible. El peso principal ocupa 3,7 MB y la documentación no indica requisitos de memoria más allá del proceso de inferencia en el dispositivo.
- Apple: ejecución en Apple Neural Engine vía Core ML, disponible en iOS, macOS, tvOS y visionOS.
- Android: SDK Kotlin con dependencia `ai.desertant:groove`.
- Escritorio y servidor: compilaciones nativas para Linux (x64 y arm64) y darwin-arm64 mediante el subpaquete `/native` de Node.
- Navegador: build WebAssembly mediante Ant Kernels.
- No se especifican GPU concretas (A100, H100, RTX 4090) porque el modelo está orientado a ejecución en dispositivo.
- Opciones de despliegue: SDK oficial para Swift, Kotlin y JavaScript; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El procesamiento se realiza por ventanas de 30 segundos con solapamiento de 6 segundos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. No obstante, el posicionamiento del modelo (análisis musical en dispositivo con peso de 3,7 MB y licencia source-available) lo sitúa en una categoría distinta de los modelos de beat tracking basados en servidor, habitualmente de mayor tamaño.

| Criterio | Groove | Alternativas |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto / ventana | 30 s con 6 s de solapamiento | no disponible |
| Rendimiento | F-measure 89,9 beats / 80,4 bars en GTZAN | no disponible |
| Licencia | source-available | no disponible |
| Disponibilidad | SDK iOS, Android, JS, Node | no disponible |

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos del modelo ni sobre su comportamiento en géneros musicales distintos de los conjuntos de evaluación (GTZAN, MDB Drums, ENST-Drums, Harmonix, SALAMI).
- La detección de inicios de sección tiene un rendimiento moderado: 41,9 % dentro de 0,5 s en Harmonix y valores muy bajos en SALAMI (dato truncado en la información disponible), por lo que no es fiable para segmentación estructural precisa.
- La ventana de análisis de 30 segundos obliga a procesar el audio por tramos; el comportamiento en piezas muy largas o con cambios de tempo no está documentado.
- La licencia es source-available (`desert-ant-labs-source-available`) con enlace a https://license.desertant.com/; no se detallan aquí las restricciones de uso comercial, por lo que deben revisarse antes de integrarlo en producción.
- Los idiomas no están disponibles porque el modelo procesa audio y no texto.
- No se indican tipos de cuantización ni opciones de compresión alternativas.
- El SDK descarga el modelo en el primer uso (`download(progress:)`), lo que introduce una dependencia de red inicial en aplicaciones cliente.
- El modelo no genera texto ni mantiene conversación; cualquier aplicación que requiera descripciones verbales debe combinar Groove con otro componente.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/groove
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/groove/tree/v1.1.0
- Licencia: https://license.desertant.com/
- Repositorio core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
