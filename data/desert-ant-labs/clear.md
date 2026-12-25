# desert-ant-labs/clear

## Resumen

Clear es un modelo de mejora de voz (speech enhancement) orientado a la inferencia en el dispositivo, desarrollado por Desert Ant Labs. Su función es tomar audio de voz grabado en condiciones acústicas deficientes (ruido ambiental, reverberación de salas sin tratar) y devolver una señal con calidad de estudio: elimina ruido, aplica dereverberación y normaliza la sonoridad, con salida a 48 kHz.

El modelo se distribuye a través del SDK propio de la compañía (Desert Ant Core, versión 7.1.1 o superior) con bindings nativos para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android) y JavaScript/TypeScript (navegador mediante WebAssembly y Node con builds nativos para linux-x64, linux-arm64 y darwin-arm64). El repositorio de pesos ocupa aproximadamente 0,4 GB y el paquete incluye formatos TFLite, ONNX y Core ML.

Su relevancia actual radica en que cubre un caso de uso muy concreto —podcast, grabación de voz en movilidad, aplicaciones de voz— sin depender de servicios en la nube ni de GPUs: el modelo se ejecuta en CPU y aceleradores móviles, y la propia documentación reporta un coste de 1,8x en una pasada mono cuando se preserva estéreo. Cuenta con 15.522 descargas y 73 likes en Hugging Face, con pesos etiquetados como v0.4.1 y actualización del repositorio el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-to-audio; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no aplica (modelo de audio; no se especifica ventana de procesamiento) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos TFLite, ONNX y Core ML) |
| Idiomas soportados | no disponible (procesa voz; no se lista cobertura por idioma) |
| Licencia | desert-ant-labs-source-available (source-available, enlace a license.desertant.com) |
| Formato de pesos | TFLite, ONNX, Core ML (repo de 0,4 GB) |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura interna en la información disponible. La model card no documenta el tipo de red (transformer, SSM, U-Net espectral, etc.), el número de parámetros ni la composición del dataset de entrenamiento. Sí se explicita que el modelo procesa un canal a la vez (una pasada de inferencia por canal), lo que motiva el coste de 1,8x medido al preservar estéreo frente al modo mono.

Sí están documentadas las características funcionales del procesado: reducción de ruido (HVAC, teclado, clics, hum de sala, ventiladores de portátil), dereverberación sin añadir reverberación sintética, realce de medios-graves para dar cuerpo a la voz y masterización conjunta de canales con una única ganancia y una única envolvente de limitador, de modo que la imagen estéreo grabada se mantiene. La salida se masteriza a 48 kHz y se reportan métricas de True Peak (dBFS) y de sonoridad medida en LUFS. No se mencionan RLHF/DPO ni etapas de ajuste con preferencias, algo esperable en un modelo de señal.

## Capacidades

- Mejora de voz audio-to-audio: reducción de ruido ambiental y supresión de ruido de fondo.
- Dereverberación: elimina el eco de habitaciones sin tratar (dormitorios, oficinas, habitaciones de hotel).
- Normalización de sonoridad: presets de mastering dirigidos, incluido `spotify`, con medición de LUFS y True Peak en dBFS.
- Salida a 48 kHz independientemente de la frecuencia de entrada.
- Modo mono por defecto y modo estéreo opcional (`channelMode: preserve`) con masterización conjunta de canales y opción de balanceado por canal (`balanceChannelsLUFS`).
- Ejecución en el dispositivo: Core ML en Apple, Ant Kernels/WebAssembly en navegador, builds nativos en Android, Linux y Windows.
- Procesado por fichero (ruta de entrada/salida) y en memoria (devuelve bytes WAV en Swift; arrays Float32 en JS/Kotlin).
- Informes de diagnóstico por llamada: factor de tiempo real (`realtimeFactor`), `phaseTimings.modelPredictSec`, picos medidos.

## Casos de uso

- Edición de podcast en movilidad: el creador graba con un micrófono Bluetooth o el micrófono del portátil y pasa el audio por Clear para obtener un sonido cercano, sin sala y con la voz presente en la mezcla.
- Aplicaciones de grabación en Android/iOS: integrar el SDK Kotlin o Swift para aplicar la mejora al cerrar la grabación, sin subir el audio a un servidor; la salida a 48 kHz se puede usar directamente como máster.
- Atención al cliente con voz en tiempo real: limpiar la señal de entrada del usuario (auriculares, altavoz) antes de enviarla a un sistema de ASR, lo que reduce errores de transcripción en entornos ruidosos.
- Vídeo y content creators: limpiar el audio de grabaciones con la cámara del móvil (viento, tráfico, reverberación de habitación) y normalizar la sonoridad al preset de la plataforma antes de publicar.
- Producción de audio en automoción o entornos industriales: aplicar la limpieza en dispositivos embebidos con Linux o Android sin uso de GPU, aprovechando la ejecución por CPU con los Ant Kernels.
- Herramientas de accesibilidad: mejorar la inteligibilidad de grabaciones de voz en aplicaciones para personas con dificultades auditivas, usando la dereverberación y la normalización de volumen.
- Procesado de pipelines en Node.js: usar el subpath nativo `@desert-ant-labs/clear/native` para limpiar lotes de audios en un backend sin GPU (linux-x64, linux-arm64, darwin-arm64).
- Demos y pruebas en navegador: ejecución en WebAssembly para validar la calidad de un fichero antes de integrar el SDK en producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas objetivas (PESQ, STOI, DNSMOS, ni latencias en milisegundos); solo se cita un coste relativo de 1,8x al procesar estéreo frente a mono, que es un dato de ingeniería, no un benchmark de calidad.

## Requisitos de hardware

- VRAM: no aplica en la inferencia documentada; el modelo está orientado a CPU y aceleradores móviles (Core ML en Apple, Ant Kernels en el resto).
- GPU recomendadas: no se especifican; el modelo no requiere GPU.
- Consumer GPU / móvil: ejecución en iPhone, iPad, Mac, Apple TV, Android, Linux, Windows y navegador. No se detalla modelo mínimo de dispositivo.
- Opciones de despliegue: SDK Desert Ant Core 7.1.1+ (Swift Package Manager, Maven con BOM `ai.desertant:bom:7.1.1`, npm `@desert-ant-labs/clear`), ejecución en WebAssembly y builds nativos para linux-x64, linux-arm64 y darwin-arm64. Pesos TFLite y ONNX disponibles en el repositorio.
- Latencia y throughput: no se publican cifras absolutas; el SDK expone `realtimeFactor` y `phaseTimings.modelPredictSec` para medirlas en cada ejecución. El coste estéreo se mide en 1,8x respecto a la pasada mono.
- Los pesos se descargan de Hugging Face en el primer uso y quedan en caché local.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Ejecución | Notas |
|---|---|---|---|---|---|
| Clear (desert-ant-labs) | Mejora de voz audio-to-audio | No disponible | Source-available (desert-ant-labs) | On-device: Core ML, ONNX, TFLite, JS/WASM, Kotlin, Swift | 0,4 GB de repo, salida 48 kHz, dereverberación y normalización de sonoridad |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se han proporcionado alternativas en la información disponible |

## Limitaciones y advertencias

- Licencia source-available (`desert-ant-labs-source-available`), no open source estricta: hay que revisar el texto de license.desertant.com antes de usar en producción comercial o de redistribuir los pesos.
- La model card está truncada en la información disponible (corta en la sección "Two models"), por lo que pueden existir restricciones o matices adicionales de la licencia y de las dos variantes (`clear-studio` y `clear-natural`) que no se han podido verificar aquí.
- No se documenta arquitectura, número de parámetros ni datos de entrenamiento: la evaluación técnica queda limitada a pruebas empíricas propias.
- No se especifica cobertura de idiomas; el modelo procesa señal de voz, pero no hay garantía publicada de comportamiento sobre idiomas concretos ni sobre voces no presentes en el set de entrenamiento.
- Riesgo de artefactos en casos límite (señales muy degradadas, ruido no estacionario o voz superpuesta) no cuantificado: la card afirma que no introduce artefactos de "musical noise" ni pumping, pero no hay métricas públicas que lo respalden.
- Procesado por canal: el modo estéreo duplica el coste (1,8x); en dispositivos con presupuesto de cómputo ajustado conviene planificar el modo mono.
- Puede eliminar componentes deseables de la señal (respiración, textura) según los ajustes de masterización, y la normalización automática de sonoridad puede no coincidir con el target de una plataforma concreta si no se ajusta el preset.
- No se han publicado benchmarks objetivos de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/clear
- Pesos v0.4.1: https://huggingface.co/desert-ant-labs/clear/tree/v0.4.1
- Demo: https://desertant.com/models/clear/
- Licencia: https://license.desertant.com/
- Repositorio SDK (Desert Ant Core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
- Paquete npm: https://www.npmjs.com/package/@desert-ant-labs/clear (referenciado en la model card como `@desert-ant-labs/clear`)
