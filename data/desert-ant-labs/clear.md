# desert-ant-labs/clear

## Resumen

Clear es un modelo de mejora de voz (speech enhancement) orientado a la inferencia en dispositivo desarrollado por Desert Ant Labs. Su pipeline es `audio-to-audio` y su objetivo es convertir grabaciones de voz ruidosas —por ejemplo, hechas en una cafetería, con un micrófono de móvil o con un micrófono Bluetooth— en audio con calidad de estudio. El modelo realiza tres tareas combinadas: reducción de ruido, eliminación de reverberación (dereverberación) y normalización de sonoridad, entregando audio de salida a 48 kHz.

El modelo se distribuye en formatos específicos para despliegue local: TFLite y ONNX, además de artefactos para Core ML en plataformas Apple, y kernels propios ("Ant Kernels") para Android, Linux, Windows y navegador vía WebAssembly. El repositorio ocupa 0,4 GB y cuenta con 11.941 descargas y 61 likes en Hugging Face en el momento de la consulta.

Su relevancia actual radica en que cubre un caso de uso muy demandado —limpieza de audio para podcasters, creadores de vídeo y aplicaciones de voz— sin depender de la nube. La licencia es source-available (`desert-ant-labs-source-available`), lo que condiciona el uso comercial y debe revisarse antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (independiente del idioma; procesa señal de voz) |
| Licencia | desert-ant-labs-source-available (`license: other`) |
| Formato de pesos | TFLite, ONNX, Core ML y kernels propios (Ant Kernels); tamaño de repo 0,4 GB |
| Frecuencia de salida | 48 kHz |
| Canales | Mono por defecto; estéreo opcional (`channelMode: preserve`) |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |

## Arquitectura y entrenamiento

La model card no publica detalles sobre la arquitectura interna del modelo (tipo de red, número de parámetros, capas o diseño del encoder/decoder). Tampoco se especifican datos de entrenamiento, número de tokens o muestras, composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, que en cualquier caso no son habituales en modelos de mejora de audio.

Los detalles técnicos disponibles se centran en el comportamiento de inferencia y la integración: el modelo procesa un canal cada vez, de modo que mantener estéreo cuesta una pasada de inferencia adicional por canal (el autor reporta 1,8× el tiempo de una pasada mono). El SDK aplica mastering conjunto a los canales con una única ganancia y una única envolvente de limitador, preservando la imagen estéreo. Se ofrecen presets de sonoridad (por ejemplo, `LoudnessPreset.SPOTIFY` / `targetLUFS: "spotify"`) y medición de true peak en dBFS. Existen dos variantes del modelo (`Clear` y `ClearNatural`), del mismo tamaño y velocidad, que se diferencian únicamente por el carácter sonoro; solo el SDK de Swift permite seleccionar variante.

## Capacidades

- Reducción de ruido de fondo: HVAC, teclas, roces de ratón, golpes de micrófono, zumbido de sala, ventiladores de portátil y ruido ambiente de cafetería, sin degradar consonantes.
- Dereverberación: elimina la reverberación de habitaciones sin tratar (dormitorios, oficinas, hoteles) sin añadir reverberación propia.
- Normalización de sonoridad: mastering con presets de loudness y medición de true peak.
- Realce tonal: refuerza medios-graves para que la voz no suene fina ni lejana.
- Preservación de textura vocal: mantiene respiraciones, plosivas y textura, sin artefactos de bombeo ni de "ruido musical".
- Procesamiento mono y estéreo (estéreo opcional con mastering conjunto).
- Ejecución en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node.
- SDKs oficiales en Swift, Kotlin y JavaScript/TypeScript, con descarga y caché de pesos desde Hugging Face.
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Producción de pódcast: grabar en una cafetería o en una habitación sin tratar y obtener audio con calidad de estudio; el modelo elimina ruido y reverberación y normaliza a 48 kHz, lo que reduce el trabajo de postproducción manual.
- Edición de vídeo para creadores: limpiar la pista de voz de grabaciones con micrófono de móvil o Bluetooth antes de mezclarla, con refuerzo de medios-graves para que la voz encaje en la mezcla.
- Aplicaciones de voz en móvil: integrar el SDK de Kotlin (Android) o Swift (iOS) para limpiar audio de entrada en llamadas, notas de voz o asistentes, sin enviar datos a la nube.
- Reuniones y grabadoras: mejorar audio capturado por grabadoras de reunión o micrófonos integrados, reduciendo ruido de sala y reverberación antes de transcribir o archivar.
- Procesamiento por lotes en servidor: usar el build nativo de Node (`@desert-ant-labs/clear/native`, con binarios para linux-x64, linux-arm64 y darwin-arm64) para limpiar catálogos de audio en pipelines automatizados.
- Aplicaciones web de edición de audio: ejecutar el modelo en el navegador vía WebAssembly para ofrecer limpieza de voz sin backend, útil en herramientas de edición rápida o demos.
- Mastering para plataformas de streaming: aplicar presets de loudness (por ejemplo, Spotify) y medir true peak para cumplir objetivos de sonoridad antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta métricas operativas: coste de estéreo de 1,8× respecto a mono y salida a 48 kHz. No hay datos de PESQ, STOI, DNSMOS ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM: no disponible. El repositorio pesa 0,4 GB, por lo que el modelo cabe holgadamente en memoria de cualquier dispositivo moderno; no se especifica el consumo exacto.
- GPU recomendadas: no disponible. El diseño está orientado a ejecución en dispositivo (CPU/NPU/GPU integradas) mediante Core ML y Ant Kernels, no a GPU de datacenter.
- GPU de consumo: no aplica como requisito; el modelo está pensado para ejecutarse en móviles, portátiles y navegadores.
- Opciones de despliegue: SDKs oficiales de Swift (Core ML en Apple), Kotlin (Android), JavaScript (WebAssembly en navegador y build nativo en Node para linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta un factor de tiempo real (`realtimeFactor`) medible en la API y un coste relativo de 1,8× para estéreo frente a mono.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de mejora de voz (como DeepFilterNet, RNNoise o Demucs), ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia source-available (`desert-ant-labs-source-available`): no es una licencia open source estándar; es imprescindible revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial.
- Arquitectura y datos de entrenamiento no publicados: dificulta la auditoría técnica y la reproducibilidad.
- Sin benchmarks objetivos publicados: las afirmaciones de calidad son descriptivas ("sonido de pódcast", "sin artefactos"), no cuantitativas.
- Procesa un canal cada vez: el estéreo duplica el coste de inferencia (1,8× reportado).
- Salida mono por defecto: si se necesita estéreo hay que activarlo explícitamente con `channelMode: preserve`.
- Selección de variante limitada: solo el SDK de Swift permite elegir entre `Clear` y `ClearNatural`.
- Riesgo de artefactos en condiciones extremas no documentado; la model card no detalla límites de relación señal-ruido ni de nivel de reverberación soportados.
- Dependencia de descarga de pesos desde Hugging Face en el primer uso (con caché posterior): conviene prever el aprovisionamiento en entornos sin red.
- No apta para tareas de texto, razonamiento ni generación: es exclusivamente un modelo de audio a audio.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/clear
- Pesos v0.4.1: https://huggingface.co/desert-ant-labs/clear/tree/v0.4.1
- Demo: https://desertant.com/models/clear/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descarga y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
