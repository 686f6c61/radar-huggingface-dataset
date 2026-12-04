# desert-ant-labs/clear

## Resumen

Clear es un modelo de mejora de voz (speech enhancement) diseñado para ejecutarse íntegramente en el dispositivo, desarrollado por Desert Ant Labs. Resuelve un problema concreto: tomar audio grabado en condiciones acústicas pobres (una cafetería, una habitación sin tratar, un micrófono Bluetooth o el micrófono integrado de un portátil) y devolver una señal con calidad de estudio. Para ello combina tres operaciones en una sola pasada: reducción de ruido, eliminación de reverberación (dereverberation) y normalización de sonoridad, con salida a 48 kHz.

El modelo se distribuye como artefactos optimizados para inferencia local en múltiples plataformas: Core ML para el Apple Neural Engine (iOS, macOS, tvOS, visionOS), LiteRT/TFLite para Android, Linux, Windows y navegador, y ONNX. No es un modelo de lenguaje ni un transformer generativo de texto: es un modelo audio-a-audio orientado a producción de audio, con un pipeline declarado `audio-to-audio` y un tamaño de repositorio de 0,3 GB, lo que da una idea del orden de magnitud de los pesos.

Su relevancia actual radica en que evita el coste y la latencia de procesar audio en la nube: el SDK descarga los pesos desde Hugging Face en el primer uso, los cachea y ejecuta la inferencia en el hardware del usuario. Está pensado para podcasters, creadores de vídeo y aplicaciones de voz que necesitan limpiar grabaciones sin depender de servicios externos. La información pública no detalla la arquitectura interna ni el número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo audio-a-audio optimizado para Core ML, LiteRT/TFLite y ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas; no se especifica el tamaño) |
| Tipos de cuantizacion | no disponible (se distribuyen artefactos por runtime: Core ML, LiteRT/TFLite, ONNX) |
| Idiomas soportados | no disponible (procesamiento de voz independiente del idioma; no se declaran idiomas) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML, LiteRT/TFLite, ONNX (repositorio de 0,3 GB; variante v0.3.0) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo (no se especifica si es un transformer, una red convolucional, un modelo generativo de audio o una arquitectura híbrida). Lo que sí se detalla es la estrategia de despliegue: los pesos se exportan a formatos específicos por plataforma (Core ML para el Apple Neural Engine, LiteRT para Android/Linux/Windows/navegador y ONNX), lo que implica que el modelo original se ha convertido y optimizado para inferencia en hardware de consumo.

El modelo realiza tres tareas conjuntamente: supresión de ruido (HVAC, teclado, ratón, golpes de micrófono, zumbido de sala, ventiladores, ruido de fondo de cafetería), eliminación de reverberación de espacios no tratados y normalización de sonoridad con medición de LUFS y true peak. Procesa un canal por pasada; mantener estéreo cuesta aproximadamente 1,8 veces una ejecución mono según las mediciones del autor. El mastering se aplica de forma conjunta a todos los canales con una única ganancia y envolvente de limitador. No se han publicado datos sobre volumen de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Mejora de voz extremo a extremo: reducción de ruido, eliminación de reverberación y normalización de sonoridad en una sola pasada.
- Salida a 48 kHz, con audio mono por defecto y modo estéreo opcional (`channelMode: preserve`).
- Mastering con medición de LUFS y true peak, con presets de sonoridad (por ejemplo, Spotify) y control de balance entre canales (`balanceChannelsLUFS`).
- Procesamiento en memoria (sin sistema de ficheros) devolviendo bytes WAV, además del procesamiento por fichero.
- Ejecución totalmente on-device: Apple Neural Engine vía Core ML y LiteRT en Android, Linux, Windows y navegador.
- Dos variantes con el mismo tamaño y velocidad: `clear-studio` (por defecto, carácter de estudio) y `clear-natural` (seleccionable solo desde el SDK Swift).
- SDKs oficiales en Swift, Kotlin y JavaScript/TypeScript (navegador y Node nativo).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de texto; es un modelo exclusivamente de audio.

## Casos de uso

- Limpieza de podcasts grabados en entornos domésticos: el modelo elimina reverberación de habitaciones sin tratar y ruido de fondo, acercando el resultado a una sala tratada, sin añadir reverberación propia.
- Producción de vídeo para creadores: normalización de sonoridad con presets (por ejemplo, Spotify) y control de true peak para cumplir especificaciones de plataformas de distribución.
- Aplicaciones de voz en móvil: integración vía SDK Kotlin o Swift para limpiar el micrófono integrado o un micrófono Bluetooth antes de enviar el audio a un motor de reconocimiento o a una llamada.
- Grabación de reuniones: reducción de ruido de teclado, ratón y ventiladores del portátil en grabaciones de reuniones sin hardware dedicado.
- Procesamiento en navegador: uso del paquete JavaScript con LiteRT para limpiar audio de usuario directamente en el cliente, sin subir la grabación a un servidor.
- Edición por lotes en servidor: uso del SDK de Node con núcleo nativo para procesar colas de ficheros de audio en pipelines de publicación.
- Aplicaciones de accesibilidad o notas de voz: mejora de grabaciones tomadas con el móvil en la calle antes de transcripción o archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta una métrica operativa: el modo estéreo cuesta aproximadamente 1,8 veces una ejecución mono, y el SDK expone `realtimeFactor` y desgloses de tiempos (`phaseTimings.modelPredictSec`) para medir el rendimiento en cada dispositivo. No se proporcionan cifras de latencia ni de throughput absolutas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio de pesos ocupa 0,3 GB, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no se indican GPU de escritorio; el modelo está orientado a aceleradores integrados (Apple Neural Engine vía Core ML) y a LiteRT en Android, Linux, Windows y navegador.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el enfoque declarado es la ejecución en dispositivo (móvil, portátil, navegador), no en GPU dedicadas.
- Opciones de despliegue: SDKs oficiales Swift (Core ML), Kotlin (LiteRT) y JavaScript/TypeScript (LiteRT en navegador, núcleo nativo en Node); artefactos también en ONNX.
- Latencia y throughput: no se publican cifras absolutas; el SDK expone `realtimeFactor` para medirlas por dispositivo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de mejora de voz.

## Limitaciones y advertencias

- La licencia es `desert-ant-labs-source-available`, no open source; es necesario revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial.
- No se declaran idiomas soportados; aunque el procesamiento de voz suele ser independiente del idioma, no hay confirmación explícita.
- No se detalla la arquitectura ni el número de parámetros, lo que dificulta evaluar su comportamiento fuera de los escenarios descritos por el autor.
- El estéreo requiere una pasada de inferencia por canal (aproximadamente 1,8 veces el coste mono), lo que afecta al rendimiento en tiempo real.
- La salida es mono por defecto; conservar el par estéreo es una opción explícita y no el comportamiento predeterminado.
- Solo el SDK Swift permite seleccionar entre las variantes `clear-studio` y `clear-natural`; en el resto de plataformas se usa la variante por defecto.
- Los pesos se descargan desde Hugging Face en el primer uso y se cachean; en entornos sin red o con políticas estrictas de dependencias hay que prever ese paso.
- No hay datos publicados sobre sesgos, tasas de alucinación (no aplica a un modelo de audio) ni degradación en condiciones acústicas extremas más allá de las descritas cualitativamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/clear
- Pesos v0.3.0: https://huggingface.co/desert-ant-labs/clear/tree/v0.3.0
- Demo: https://desertant.com/models/clear/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Documentación del SDK (requisitos Swift): https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentación del SDK (Android): https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentación del SDK (JavaScript y TypeScript): https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
