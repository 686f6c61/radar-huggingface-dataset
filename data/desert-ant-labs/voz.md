# desert-ant-labs/voz

## Resumen

Voz es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Desert-Ant Labs, disenado para transcripcion en dispositivo (on-device) con marcas temporales a nivel de palabra en 25 idiomas europeos. El modelo resuelve el problema de transcribir audio sin enviar datos a la nube, lo que resulta relevante para aplicaciones con requisitos de privacidad, latencia baja o funcionamiento sin conexion. Segun la model card, en plataformas Apple es capaz de transcribir 10 minutos de audio en aproximadamente un segundo, ejecutando el encoder en el Apple Neural Engine y el decoder en la CPU.

El modelo se distribuye a traves de SDKs nativos para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript (navegador, via WebAssembly) y Swift en Windows (GPU Intel Arc 140V o AMD Radeon 820M, o CPU). El repositorio en Hugging Face ocupa 4,8 GB y la version de pesos etiquetada es v0.7.0. La licencia es propietaria de tipo source-available (desert-ant-labs-source-available), no open source estandar.

No se dispone de informacion publica sobre el numero exacto de parametros, la arquitectura interna (mas alla de la separacion encoder/decoder) ni la longitud de contexto en segundos o tokens, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card cita transcripcion de 10 minutos de audio en ~2 segundos en Apple) |
| Tipos de cuantizacion | int8 en el encoder segun la model card (Ant Kernels); no se detallan otras cuantizaciones |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML (Apple), Ant Kernels (399 MB para el runtime en Windows/otros); formato exacto del repo no detallado |

## Arquitectura y entrenamiento

La model card describe un esquema encoder-decoder: en Apple, el encoder se ejecuta en el Neural Engine y el decoder en la CPU. En el resto de plataformas (Android, Windows, navegador) el modelo corre sobre los Ant Kernels, kernels propios de Desert-Ant Labs para el espectrograma mel, el encoder en int8 y el decoder. No se publican detalles sobre el numero de capas, dimensiones, mecanismo de atencion ni si se emplea atencion lineal o decodificacion especulativa.

Tampoco se especifican los datos de entrenamiento (numero de tokens, horas de audio, composicion del dataset) ni si hubo etapas de RLHF, DPO o ajuste fino supervisado. La model card menciona una funcionalidad de vocabulario personalizado (`vocabulary`) que sesga el decoder hacia grafias concretas de nombres y jerga sin anadir palabras no pronunciadas, lo que sugiere un mecanismo de sesgo en decodificacion, aunque no se detalla tecnicamente.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas europeos.
- Marcas temporales a nivel de palabra con resolucion de 80 ms (`result.words.first?.start` en Swift, equivalente en Kotlin).
- Ejecucion completamente en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador (WebAssembly).
- Vocabulario personalizado para nombres propios y jerga (`vocabulary` en Swift y Kotlin; no disponible en JavaScript).
- Metricas de velocidad expuestas por el SDK (`realtimeFactor`).
- Cancelacion de transcripciones en curso y gestion de errores tipificados (`VozException` y subclases).
- Descarga y cacheo anticipado del modelo (`Voz.download()`, `voz.isDownloaded()`).
- No incluye deteccion de idioma: la model card recomienda usar el modelo Ear de Desert-Ant Labs para identificacion previa.
- No se mencionan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones en dispositivos Apple: el modelo procesa audio localmente con marcas temporales de 80 ms, lo que permite generar actas con atribucion por palabra sin enviar audio a servidores externos y con un factor de tiempo real muy alto segun la model card.
- Subtitulado de video en movil: las marcas temporales a nivel de palabra permiten alinear subtitulos automaticamente en apps de edicion o reproduccion en iOS y Android, manteniendo el audio en el dispositivo.
- Notas de voz en apps de productividad: integracion via Swift Package o Kotlin BOM para transcribir grabaciones en segundo plano con `Voz.download()` durante el onboarding y evitar latencias de primera ejecucion.
- Dictado con vocabulario tecnico: el parametro `vocabulary` permite sesgar la transcripcion hacia nombres de participantes, marcas o terminologia de un dominio concreto (por ejemplo, "SoFi" frente a "Sophie"), util en informes medicos o legales.
- Transcripcion en navegador sin backend: la version JavaScript sobre WebAssembly permite ofrecer transcripcion local en aplicaciones web, aunque sin soporte de vocabulario personalizado todavia.
- Procesamiento por lotes en Windows con GPU integrada: en equipos con Intel Arc 140V o AMD Radeon 820M, el SDK de Swift ejecuta los Ant Kernels en GPU, adecuado para digitalizacion de archivos de audio en entornos de escritorio.
- Pipelines de accesibilidad: transcripcion en tiempo real de audio del sistema en Android mediante corrutinas cancelables, con manejo de errores especifico (`VozAudioException`, `VozModelUnavailableException`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento mencionada en la model card es que en plataformas Apple se transcriben 10 minutos de audio en aproximadamente un segundo (encoder en Neural Engine, decoder en CPU), y que en Android el factor de tiempo real es "muy inferior" al del Neural Engine sin cifras concretas.

## Requisitos de hardware

- Apple: ejecucion con encoder en Apple Neural Engine y decoder en CPU; no se especifican modelos de chip minimos.
- Windows: GPU Intel Arc 140V o AMD Radeon 820M para aceleracion; en cualquier otra maquina se ejecuta en CPU.
- Android: ejecucion en CPU mediante los Ant Kernels, con rendimiento inferior al Neural Engine segun la model card.
- Navegador: WebAssembly sobre los Ant Kernels; no se detallan requisitos de memoria.
- Tamano del runtime Ant Kernels: 399 MB descargados en el dispositivo.
- Tamano del repositorio en Hugging Face: 4,8 GB.
- VRAM estimada: no disponible.
- Opciones de despliegue: SDKs oficiales de Desert-Ant Labs (Swift Package, Kotlin BOM `ai.desertant:bom:7.1.1`, npm `@desert-ant-labs/voz`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo la referencia de 10 minutos en ~1-2 segundos en Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz (Desert-Ant Labs) | No disponible | No disponible; 10 min en ~1-2 s en Apple | 25 europeos | Source-available propietaria | Hugging Face + SDKs nativos |
| Whisper (OpenAI) | No disponible en esta ficha | No disponible | Multilingue | Open source (MIT/Apache segun variante, no verificado aqui) | Amplia |
| Otros modelos ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados en la informacion proporcionada para construir una comparativa numerica con alternativas concretas; la tabla anterior solo refleja lo que consta en la model card de Voz.

## Limitaciones y advertencias

- No detecta el idioma del audio: requiere seleccion previa del idioma o usar un detector externo como Ear; transcripciones en idioma no soportado o con deteccion poco fiable pueden fallar.
- En Android y navegador el rendimiento cae significativamente frente al Neural Engine ("real-time factors far below").
- El vocabulario personalizado puede degradar la transcripcion si la lista es larga o generica; la model card recomienda listas relevantes a la grabacion.
- No esta disponible la funcionalidad de vocabulario en JavaScript.
- La primera transcripcion en Apple puede tardar decenas de segundos adicionales mientras Core ML prepara el encoder; se recomienda descargar y cargar durante el onboarding.
- Si el runtime Ant Kernels no carga o no puede ejecutarse en el dispositivo, el modelo se reporta como no soportado en lugar de recurrir a otro runtime.
- La licencia es source-available (desert-ant-labs-source-available), no open source; es necesario revisar los terminos en https://license.desertant.com/ antes de uso comercial.
- No se publican datos sobre sesgos, tasas de alucinacion ni evaluaciones por idioma.
- No existen cifras publicas de parametros, arquitectura interna ni contexto maximo de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/voz
- Pesos v0.7.0: https://huggingface.co/desert-ant-labs/voz/tree/v0.7.0
- Licencia: https://license.desertant.com/
- Repositorio SDK desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del modelo Ear (deteccion de idioma): https://desertant.com/docs/ear/
- Paquete npm: `@desert-ant-labs/voz`
- BOM Kotlin: `ai.desertant:bom:7.1.1`
