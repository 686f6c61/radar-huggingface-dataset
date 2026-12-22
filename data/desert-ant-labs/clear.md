# desert-ant-labs/clear

## Resumen

Clear es un modelo de mejora de voz (speech enhancement) para ejecución en dispositivo, desarrollado por Desert-Ant-Labs. Resuelve tres tareas sobre audio de voz ruidoso: reducción de ruido, eliminación de reverberación (dereverberation) y normalización de sonoridad, con salida a 48 kHz. Su propuesta diferencial es ofrecer calidad de "estudio" sin depender de servicios en la nube, orientado a podcasters, creadores de vídeo y aplicaciones de voz.

Técnicamente se distribuye como pesos en formatos TFLite y ONNX, con ejecución nativa mediante Core ML en Apple (iOS, macOS, tvOS, visionOS) y mediante los "Ant Kernels" en Android, Linux, Windows y navegador (WebAssembly), además de Node. El repositorio ocupa 0,4 GB, lo que indica un modelo compacto pensado para inferencia local y en tiempo real. La información pública no detalla arquitectura interna, número de parámetros ni datos de entrenamiento.

Su relevancia actual radica en el despliegue móvil y en el procesado de audio en tiempo real sin coste de nube: la SDK descarga los pesos desde Hugging Face en el primer uso y los cachea, y expone métricas de calidad como LUFS medidos y pico real (true peak) en dBFS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesado de audio por ventanas; no se especifica tamaño) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (es un modelo de audio, independiente del idioma de la voz) |
| Licencia | desert-ant-labs-source-available ("other", enlace: https://license.desertant.com/) |
| Formato de pesos | TFLite, ONNX, Core ML (SDK con builds nativos para Linux x64, Linux arm64 y Darwin arm64) |
| Frecuencia de salida | 48 kHz |
| Canales | Mono por defecto; estéreo opcional (coste ~1,8x respecto a mono) |
| Versión de pesos | v0.4.1 |
| Tamaño del repositorio | 0,4 GB |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención o diseño de dominio temporal/frecuencial). Tampoco hay datos sobre el conjunto de entrenamiento, número de horas de audio, composición del dataset ni uso de técnicas de ajuste fino o preferencias.

Los elementos técnicos documentados son de despliegue y post-procesado más que de arquitectura: el modelo procesa un canal por pasada, la SDK aplica un máster conjunto de los canales con una única ganancia y una única envolvente de limitador, y ofrece presets de sonoridad (por ejemplo, `LoudnessPreset.SPOTIFY` y `targetLUFS: "spotify"`) junto con medición de pico real (`measuredTruePeakDBFS`). Existen dos variantes del modelo, de igual tamaño y velocidad, diferenciadas por su perfil sonoro; solo la SDK de Swift permite seleccionarlas (`Clear(variant: .clearNatural)`).

## Capacidades

- Reducción de ruido de fondo: HVAC, clics de teclado, ruido de ratón, golpes de micrófono, zumbido de sala, ventiladores de portátil y ambiente de cafetería.
- Eliminación de reverberación de espacios no tratados (habitaciones, oficinas, habitaciones de hotel), sin añadir reverberación propia.
- Normalización de sonoridad con presets configurables y medición de LUFS y true peak en dBFS.
- Realce tonal: refuerza los medios-graves para que la voz no suene fina ni distante.
- Preservación de textura vocal: respiraciones, plosivas y consonantes S, T y F sin picos duros.
- Salida a 48 kHz, mono por defecto y estéreo opcional con modo `preserve`.
- Procesado en tiempo real con métrica `realtimeFactor` y desglose de tiempos por fase (`phaseTimings.modelPredictSec`).
- Ejecución en dispositivo (Core ML en Apple, Ant Kernels en Android, Linux, Windows y WebAssembly en navegador).
- API en Swift, Kotlin y JavaScript/TypeScript, con variante nativa de Node para Linux x64, Linux arm64 y Darwin arm64.
- No dispone de generación de texto, tool calling, agentes, visión ni capacidades multilingües de lenguaje: es un modelo exclusivamente de audio-a-audio.

## Casos de uso

- Producción de pódcast en movilidad: grabar en una cafetería o habitación sin tratar y obtener una señal limpia con sonoridad normalizada a 48 kHz, sin subir el audio a un servicio en la nube.
- Edición de vídeo para creadores: limpiar pistas de voz captadas con micrófonos Bluetooth o micrófonos integrados de portátil antes de mezclarlas, aprovechando el realce de medios-graves para que la voz encaje en la mezcla.
- Aplicaciones de voz en iOS y Android: integrar la SDK (Swift o Kotlin) para preprocesar la entrada del micrófono en llamadas, notas de voz o asistentes, con inferencia local y sin coste por minuto.
- Grabadoras de reuniones: eliminar ruido de sala y reverberación en audio captado con micrófonos de teléfono, manteniendo respiraciones y plosivas para que la transcripción posterior sea más fiable.
- Procesado por lotes en servidor: usar el subpath nativo de Node (`@desert-ant-labs/clear/native`) para limpiar archivos subidos por usuarios en un backend Linux, con pesos cacheados tras la primera descarga.
- Limpieza en el navegador: emplear el build WebAssembly para ofrecer mejora de voz en una aplicación web sin enviar el audio al servidor, útil por privacidad y latencia.
- Normalización por plataforma de distribución: aplicar presets de sonoridad (por ejemplo, Spotify) para publicar episodios con niveles consistentes y control del true peak.
- Restauración de material de archivo con reverberación: aplicar dereverberation a grabaciones realizadas en habitaciones de hotel u oficinas para acercarlas a un sonido de estudio tratado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas operativas cualitativas (el modo estéreo cuesta aproximadamente 1,8 veces una pasada mono) y métricas de salida medibles en tiempo de ejecución (LUFS y true peak en dBFS), sin valores numéricos de referencia ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 0,4 GB, por lo que el peso en memoria de los pesos es del orden de cientos de megabytes, pero no se especifica el consumo exacto por runtime.
- GPU recomendadas: no disponible. El despliegue documentado es en dispositivo (Core ML en Apple, Ant Kernels en Android, Linux, Windows y WebAssembly), no en GPU de servidor.
- Cabe en hardware de consumo: sí, por diseño; se ejecuta en iPhone, Android, portátiles y navegador. No se enumeran modelos concretos de GPU.
- Opciones de despliegue: SDK de Desert-Ant-Labs para Swift (Core ML), Kotlin (Android), JavaScript/TypeScript (navegador vía WebAssembly y Node nativo para linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras absolutas. La SDK expone `realtimeFactor` y `phaseTimings.modelPredictSec` para medirlos en cada dispositivo; el estéreo se mide en 1,8 veces el coste de una pasada mono.
- Descarga de pesos: la SDK descarga los pesos desde Hugging Face en el primer uso y los cachea localmente.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de categoría, Clear se posiciona frente a otros sistemas de mejora de voz en dispositivo, pero la documentación proporcionada no incluye parámetros, contexto, rendimiento ni licencia de alternativas, por lo que no es posible establecer una tabla comparativa con datos verificables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clear (desert-ant-labs) | no disponible | no disponible | sin benchmarks publicados | desert-ant-labs-source-available | Hugging Face, SDK Swift/Kotlin/JS |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia source-available con términos propios (https://license.desertant.com/): no es una licencia open source estándar; hay que revisar las condiciones antes de uso comercial o redistribución.
- No se documentan sesgos, pero al ser un modelo de mejora de voz puede degradar voces atípicas, acentos poco representados en el entrenamiento o audio con ruido no visto; no hay datos para cuantificarlo.
- Riesgo de artefactos: la model card afirma que no introduce pumping, ruido musical ni picos duros en consonantes, pero son afirmaciones del autor sin benchmarks públicos que las respalden.
- El procesado es por canal: el modo estéreo duplica aproximadamente el coste de inferencia (1,8x) y el máster conjunto puede alterar la imagen estéreo si los canales se grabaron a niveles muy distintos, salvo que se use `Mastering.balanceChannelsLUFS`.
- Solo la SDK de Swift permite elegir variante del modelo; en Kotlin y JavaScript se usa la variante por defecto.
- No hay información sobre longitud máxima de audio procesable, tamaño de ventana ni comportamiento en streaming continuo más allá de la métrica `realtimeFactor`.
- No se especifican requisitos mínimos de versión de sistema operativo ni de hardware; hay que consultar la documentación de la SDK.
- Los pesos se descargan en el primer uso desde Hugging Face, lo que implica una dependencia de red y de caché local en el arranque de la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/clear
- Pesos v0.4.1: https://huggingface.co/desert-ant-labs/clear/tree/v0.4.1
- Demo: https://desertant.com/models/clear/
- Licencia: https://license.desertant.com/
- Repositorio de la SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descarga y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core (ruta docs/models/clear.md)
