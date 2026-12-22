# desert-ant-labs/voz

## Resumen

Voz es un modelo de reconocimiento automático del habla (ASR) desarrollado por Desert Ant Labs, diseñado para inferencia completamente local en dispositivos. Transcribe audio en 25 idiomas europeos con marcas de tiempo a nivel de palabra y una resolución de 80 ms, y se distribuye mediante SDK nativos para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript (navegador, vía WebAssembly) y Windows.

El modelo sigue un esquema codificador-decodificador (encoder-decoder) con cuantización int8, y en plataformas Apple puede ejecutar el codificador en el Neural Engine y el decodificador en la CPU. Según el autor, transcribe 10 minutos de audio en aproximadamente un segundo en Apple, con factores de tiempo real muy inferiores en Android y Windows, donde se apoya en los "Ant Kernels" propios del fabricante.

Su relevancia actual radica en el procesamiento en el dispositivo: el audio nunca sale del terminal, lo que elimina la dependencia de servicios en la nube en aplicaciones de transcripción, actas de reuniones o dictado, y permite funcionar sin conexión. El repositorio ocupa 4,8 GB y la licencia es de código fuente disponible (source-available), no abierta en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador (encoder-decoder) de reconocimiento del habla; codificador en int8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio no especificada) |
| Tipos de cuantizacion | int8 (codificador); no se detallan otras |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | desert-ant-labs-source-available (licencia "other", enlace a license.desertant.com) |
| Formato de pesos | No especificado en la model card; runtime propio de Desert Ant (Core ML en Apple, Ant Kernels en Android/Windows/WebAssembly); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

La model card describe un sistema de dos componentes: un codificador cuantizado a int8 y un decodificador que produce transcripciones con marcas de tiempo a nivel de palabra. En Apple, el codificador se ejecuta en el Neural Engine y el decodificador en la CPU; en Android, Windows y navegador se ejecutan los Ant Kernels, kernels propios del fabricante para el espectrograma mel, el codificador int8 y el decodificador. En Windows, los Ant Kernels aprovechan la GPU de Intel Arc 140V y AMD Radeon 820M, y recurren a la CPU en el resto de equipos. En el navegador se ejecutan en WebAssembly.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documenta la arquitectura interna del codificador y decodificador más allá de la descripción funcional. Una innovación destacable es el soporte de vocabulario personalizado (nombres propios y jerga) que sesga la decodificación hacia las grafías indicadas sin añadir palabras no pronunciadas, y la integración con un modelo complementario, Ear, para detección de idioma previa, ya que Voz no detecta el idioma automáticamente.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos, con marcas de tiempo a nivel de palabra y resolución de 80 ms.
- Inferencia completamente local: el audio no abandona el dispositivo.
- Ejecución en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador.
- Procesamiento por lotes sobre ficheros o muestras crudas (mono a la frecuencia de muestreo del modelo).
- Vocabulario personalizado para nombres propios y jerga (no disponible en JavaScript).
- Cancelación de transcripciones en curso con manejo de excepciones tipificadas (VozModelFolderException, VozAudioException, VozModelUnavailableException, VozDownloadException).
- Descarga y caché anticipada del modelo y de los programas Core ML.
- No incluye detección de idioma: se recomienda usar Ear para identificarlo antes.
- No se documentan capacidades de traducción, hablante (diarización), emoción, ni tool calling; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado y notas de voz en aplicaciones móviles: el modelo transcribe en local con marcas de tiempo por palabra, permitiendo resaltar la palabra activa durante la reproducción sin enviar audio a servidores.
- Actas de reuniones en Mac o iPad: con 10 minutos de audio procesados en aproximadamente un segundo en Apple, se pueden transcribir grabaciones largas y generar resúmenes con marcas de tiempo para navegar por la conversación.
- Subtitulado de vídeo en el navegador: mediante el SDK de JavaScript y WebAssembly, se puede generar subtítulos con sincronización por palabra directamente en el cliente, sin backend.
- Aplicaciones de accesibilidad en Android: transcripción de voz a texto en el dispositivo con los Ant Kernels, útil para usuarios con discapacidad auditiva o en entornos sin conectividad.
- Procesamiento de audio confidencial (sanitario, legal, periodístico): al no salir el audio del dispositivo, cumple requisitos de privacidad y residencia de datos sin necesidad de infraestructura en la nube.
- Búsqueda y análisis de archivos de audio en escritorio Windows/Linux: transcripción por lotes con marcas de tiempo para indexar grabaciones y localizar fragmentos por palabra clave.
- Integración en pipelines de reconocimiento con vocabulario específico: en dominios como moda, tecnología o medicina, el vocabulario personalizado mejora la grafía de nombres propios sin introducir palabras inexistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de rendimiento operativo: aproximadamente 10 minutos de audio transcritos en torno a un segundo en plataformas Apple (codificador en Neural Engine, decodificador en CPU), con factores de tiempo real "muy por debajo" de los del Neural Engine en Android. No se proporcionan cifras de WER por idioma ni comparativas con otros sistemas ASR.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita. El repositorio ocupa 4,8 GB; el runtime de Ant Kernels descargado en Windows es de 399 MB.
- Apple: ejecución en Neural Engine (codificador) y CPU (decodificador) en iPhone, iPad, Mac, Apple TV y Apple Vision Pro; la primera transcripción puede tardar decenas de segundos adicionales mientras Core ML prepara el codificador.
- Windows: GPU Intel Arc 140V o AMD Radeon 820M para los Ant Kernels; en el resto de equipos, CPU.
- Android: ejecución en CPU mediante los Ant Kernels; el factor de tiempo real es notablemente inferior al de Apple. Se recomienda transcribir fuera del hilo principal y reutilizar la instancia del reconocedor.
- Navegador: WebAssembly sobre los Ant Kernels.
- Opciones de despliegue: SDK oficiales de Desert Ant (Swift Package Manager, Maven/BOM de Kotlin, npm para JavaScript). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo ni distribuirse en GGUF.
- Latencia y throughput: en Apple, 10 minutos de audio en aproximadamente un segundo; en Android y Windows no se dan cifras concretas, solo la advertencia de factores de tiempo real muy inferiores.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia cualitativa de la categoría ASR en dispositivo, los modelos comparables habituales serían Whisper (OpenAI, varios tamaños, licencia MIT) y sus variantes optimizadas para local (whisper.cpp, faster-whisper), pero no se dispone de datos de rendimiento de Voz frente a ellos en la información proporcionada.

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voz (Desert Ant Labs) | no disponible | no disponible | source-available | SDK nativos iOS/macOS/Android/Windows/Web |
| Whisper (referencia de categoría) | 39M–1.55B según variante | 30 s por ventana | MIT | Pesos abiertos, múltiples runtimes |

## Limitaciones y advertencias

- No detecta el idioma automáticamente: es obligatorio indicarlo o usar un detector externo (Ear) antes de transcribir.
- Cobertura limitada a 25 idiomas europeos; no incluye idiomas asiáticos, árabes ni africanos.
- Licencia source-available con términos propios (license.desertant.com): no es una licencia de código abierto estándar y puede restringir el uso comercial; conviene revisar el enlace antes de integrarlo en producción.
- Dependencia de runtimes propietarios (Ant Kernels, Core ML): si los kernels no cargan o no son compatibles con el dispositivo, el SDK informa de "no soportado" en lugar de ofrecer una alternativa.
- Rendimiento muy desigual entre plataformas: Apple es mucho más rápido que Android y Windows.
- El vocabulario personalizado no está disponible en JavaScript; una lista genérica larga empeora las transcripciones.
- Riesgo de errores de transcripción en nombres propios, acrónimos y jerga fuera del vocabulario indicado; no se han publicado tasas de error (WER) por idioma.
- No se documentan sesgos por idioma, acento o género, ni mecanismos de mitigación.
- La primera transcripción en Apple puede añadir decenas de segundos de preparación de Core ML; se recomienda precargar durante el onboarding.
- No hay información sobre parámetros totales, contexto de audio máximo ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en casos límite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/voz
- Pesos v0.7.0: https://huggingface.co/desert-ant-labs/voz/tree/v0.7.0
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación del modelo (fuente): https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/voz.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Documentación de Ear (detección de idioma): https://desertant.com/docs/ear/
