# desert-ant-labs/voz

## Resumen

Voz es un modelo de reconocimiento automático del habla (ASR) desarrollado por Desert Ant Labs, diseñado para transcripción en dispositivo (on-device) con marcas de tiempo a nivel de palabra y soporte para 25 idiomas europeos. A diferencia de los modelos ASR basados en servidor, Voz está empaquetado para ejecutarse localmente en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador, de modo que el audio nunca sale del dispositivo del usuario.

El modelo se distribuye a través de la librería `litert` y del SDK propietario `desert-ant-core` (versión 7.0.1), con pesos en el repositorio de Hugging Face (4,8 GB). En plataformas Apple, el codificador se ejecuta en el Neural Engine y el decodificador en la CPU, alcanzando una velocidad de aproximadamente 10 minutos de audio en 1 segundo (factor de tiempo real muy bajo). En Android, Linux, Windows y WebAssembly se ejecuta mediante los "Ant Kernels" propios, con rendimiento inferior al Neural Engine.

Su relevancia actual radica en la combinación de privacidad (procesamiento local), marcas de tiempo por palabra con resolución de 80 ms, y cobertura de 25 idiomas, lo que lo posiciona como alternativa a Whisper en escenarios móviles y de borde donde no se puede depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador (encoder-decoder) para ASR; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio no especificada) |
| Tipos de cuantizacion | int8 (codificador int8 mencionado en Ant Kernels); no se detallan otras |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | desert-ant-labs-source-available (licencia de código disponible, no open source estándar) |
| Formato de pesos | Core ML (Apple), Ant Kernels (Android/Linux/Windows/WebAssembly); tamaño de runtime Ant Kernels: 399 MB |

## Arquitectura y entrenamiento

Voz sigue una arquitectura de tipo encoder-decoder típica de los sistemas ASR modernos (similar a Whisper), aunque la model card no detalla el número de capas, dimensiones ocultas ni el mecanismo de atención. En Apple, el codificador se compila a Core ML y se ejecuta en el Neural Engine, mientras que el decodificador corre en CPU. En el resto de plataformas se ejecuta sobre los Ant Kernels propios, que incluyen implementaciones del espectrograma mel, el codificador int8 y el decodificador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO o ajuste fino supervisado. La model card menciona una función de vocabulario personalizado (`vocabulary`) que sesga el decodificador hacia grafías concretas (nombres propios, jerga) sin añadir palabras no pronunciadas, lo que sugiere un mecanismo de sesgo léxico en la decodificación. También se menciona la integración con "Ear", un modelo separado de detección de idioma, lo que implica que Voz no realiza identificación automática de idioma.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos.
- Marcas de tiempo a nivel de palabra con resolución de 80 ms (`result.words.first?.start`).
- Procesamiento on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador (WebAssembly).
- Factor de tiempo real (RTF) muy bajo en Apple: ~10 minutos de audio en ~1 segundo.
- Vocabulario personalizado para nombres y jerga (`vocabulary`), con sesgo léxico sin inserción de palabras no pronunciadas.
- Cancelación de transcripciones en curso (corrutinas en Kotlin, cancelación en Swift).
- Gestión de errores tipificada: `VozModelFolderException`, `VozAudioException`, `VozModelUnavailableException`, `VozDownloadException`.
- Descarga y caché anticipada del modelo (`Voz.download()`, `isDownloaded()`).
- No incluye detección de idioma; requiere usar "Ear" u otro detector previo.
- No se mencionan capacidades de traducción, diarización de hablantes ni puntuación automática.

## Casos de uso

- **Transcripción de reuniones en dispositivo**: el modelo genera transcripciones con marcas de tiempo por palabra (80 ms), lo que permite alinear notas, actas y búsquedas dentro de la grabación sin enviar audio a la nube. Adecuado por su privacidad y su RTF bajo en Apple.
- **Subtitulado de vídeo en móvil**: las marcas de tiempo por palabra permiten generar subtítulos sincronizados en apps de edición o reproducción en iOS/macOS, con la ventaja de que el procesamiento ocurre localmente y no requiere conexión.
- **Dictado y notas de voz en apps de productividad**: integración vía SDK Swift/Kotlin/JavaScript para convertir voz en texto en aplicaciones de notas, correo o mensajería, con vocabulario personalizado para nombres de contactos o términos técnicos.
- **Transcripción en navegador (WebAssembly)**: para herramientas web de accesibilidad o edición de audio que quieran ofrecer transcripción sin subir archivos a un servidor, usando los Ant Kernels en WASM.
- **Procesamiento de audio en dispositivos Android/Linux/Windows**: aplicaciones de campo o entornos sin conectividad que necesiten transcribir grabaciones localmente, aceptando un rendimiento inferior al del Neural Engine.
- **Análisis de contenido audiovisual con vocabulario específico**: por ejemplo, transcripción de podcasts o vídeos técnicos pasando una lista de términos (marcas, nombres de productos) para mejorar la grafía de nombres propios sin alterar el contenido hablado.
- **Accesibilidad en tiempo real (sesiones en vivo)**: la model card menciona `LiveConfiguration.vocabulary` para sesiones en vivo, lo que permite transcripción continua con vocabulario adaptado, útil en apps de accesibilidad para personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento proporcionada es el factor de tiempo real: en Apple, aproximadamente 10 minutos de audio en 1 segundo (encoder en Neural Engine, decoder en CPU). En Android se indica que el RTF es "muy inferior" al del Neural Engine, sin cifras concretas. En Windows se ejecuta en GPU Intel Arc 140V o AMD Radeon 820M, o en CPU en el resto de máquinas, sin datos de latencia.

## Requisitos de hardware

- **VRAM/tamaño en disco**: el repositorio ocupa 4,8 GB; el runtime de Ant Kernels para Android/Linux/Windows/WebAssembly son 399 MB. No se detalla el tamaño de los pesos Core ML por plataforma.
- **GPU recomendadas**: en Apple, Neural Engine (iPhone, iPad, Mac); en Windows, GPU Intel Arc 140V o AMD Radeon 820M (con fallback a CPU); en Android/Linux/WebAssembly, CPU mediante Ant Kernels.
- **Consumer GPU**: no aplica en el sentido habitual (no es un modelo para GPU NVIDIA/AMD de escritorio con vLLM); está orientado a dispositivos móviles y equipos de consumo con Neural Engine o CPU.
- **Opciones de despliegue**: SDK Swift (`desert-ant-core` 7.0.1), SDK Kotlin (`ai.desertant:voz`), paquete npm `@desert-ant-labs/voz` (WebAssembly). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ~10 min de audio en ~1 s en Apple (RTF ≈ 0,0017); en Android, RTF "muy inferior" sin cifra; se recomienda ejecutar fuera del hilo principal y reutilizar la instancia del reconocedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Voz (Desert Ant Labs) | no disponible | no disponible | 25 | source-available (propietaria) | on-device (Core ML, Ant Kernels, WASM) |
| Whisper (OpenAI) | 39M–1,55B según variante | 30 s por ventana | ~99 | MIT | CPU/GPU, llama.cpp, faster-whisper, etc. |
| Whisper large-v3-turbo | 809M | 30 s por ventana | ~99 | MIT | CPU/GPU |
| Parakeet / NeMo (NVIDIA) | no disponible en esta ficha | no disponible | inglés principalmente | Apache 2.0 / CC-BY | GPU NVIDIA |

Voz se diferencia de Whisper por su enfoque on-device (Neural Engine, Ant Kernels, WebAssembly) y por las marcas de tiempo por palabra con resolución de 80 ms, mientras que Whisper ofrece más idiomas y licencia MIT. Frente a Parakeet, Voz cubre 25 idiomas europeos y no depende de GPU NVIDIA. No se dispone de datos de benchmarks para comparar precisión.

## Limitaciones y advertencias

- **Licencia**: `desert-ant-labs-source-available` no es una licencia open source estándar; el uso comercial y la redistribución están sujetos a los términos de https://license.desertant.com/, que deben revisarse antes de producción.
- **Sin detección de idioma**: Voz no identifica el idioma del audio; es necesario usar "Ear" u otro detector y gestionar el fallback si el idioma no está soportado.
- **Rendimiento dependiente de plataforma**: en Android, Linux, Windows y WebAssembly el rendimiento es muy inferior al del Neural Engine; en Android no hay fallback si los Ant Kernels no cargan (se reporta como no soportado).
- **Primera ejecución lenta en Apple**: Core ML puede tardar decenas de segundos en preparar el encoder para el Neural Engine; se recomienda descargar y cargar durante el onboarding.
- **Vocabulario personalizado**: listas largas o genéricas empeoran las transcripciones; no está disponible en JavaScript.
- **Riesgo de alucinación**: no se documenta explícitamente, pero como todo modelo ASR puede insertar o sustituir palabras en audio ruidoso; la model card afirma que el vocabulario "nunca añade palabras que no se pronunciaron", pero no hay garantía general.
- **Idiomas**: solo 25 idiomas europeos; no cubre asiáticos, árabes ni africanos.
- **Formato de pesos cerrado**: los pesos se distribuyen para Core ML y Ant Kernels, no en safetensors/GGUF estándar, lo que limita la inspección y el reentrenamiento.
- **Datos de entrenamiento no públicos**: no se conoce la composición del dataset, lo que dificulta evaluar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/voz
- Pesos v0.7.0: https://huggingface.co/desert-ant-labs/voz/tree/v0.7.0
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Documentación de Ear (detección de idioma): https://desertant.com/docs/ear/
