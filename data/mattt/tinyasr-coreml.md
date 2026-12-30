# mattt/tinyasr-coreml

## Resumen
TinyASR para Core ML es una colección de conversiones al formato Core ML del modelo de reconocimiento automático del habla TinyASR, desarrollado originalmente por TelegramMessenger. El repositorio, publicado por el autor mattt, empaqueta el modelo en 38 paquetes de idioma independientes que cubren un total de 75 lenguas, con tamaños individuales de entre 40,5 y 55,8 MB.

El problema que resuelve es la transcripción de voz en dispositivos Apple con la misma API que el `SpeechTranscriber` del sistema: la librería AnySpeechRecognizer, también de mattt, permite cargar estos paquetes en Apple silicon y obtener transcripciones con marcas temporales por palabra. Al empaquetar cada idioma por separado, una aplicación descarga solo el paquete de la lengua que necesita, lo que reduce el tamaño de la descarga y el gasto en almacenamiento.

El interés actual radica en que se trata de una alternativa ligera y con licencia Apache 2.0 para ASR multilingüe en proyectos nativos de Apple, sin depender de servicios en la nube ni de frameworks de descarga en Python. La conversión se fijó sobre la revisión `72d3693c9cebc8e41cdcf687e4d3c7f7dab0c92e` del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (es una conversión en Core ML del modelo TinyASR; la arquitectura del modelo base no aparece en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 75 lenguas distribuidas en 38 paquetes: af, am, ar (con 12 variantes regionales), as, az, ba, be, bg, bn, bs, ckb, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja (con kana), ka, kk, km, kmr/ku, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh (simplificado y tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (librería `coreml`); tamaño total del repositorio: 1,6 GB |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura interna del modelo TinyASR en los datos proporcionados. El repositorio es exclusivamente una conversión a Core ML de los paquetes de idioma del modelo base `TelegramMessenger/TinyASR`, en la revisión `72d3693c9cebc8e41cdcf687e4d3c7f7dab0c92e`.

Del diseño de la conversión sí se conoce que cada paquete es una carpeta independiente y autocontenida, de entre 40,5 y 55,8 MB, y que el motor AnySpeechRecognizer emplea una API compatible con `SpeechTranscriber` de Apple, con opciones como `attributeOptions: [.audioTimeRange]` para obtener marcas temporales por palabra. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de ajuste como RLHF o DPO y posibles innovaciones técnicas del modelo base no se han publicado en la información disponible.

## Capacidades
- Transcripción automática de voz (ASR) a texto con marcas temporales por palabra (`word-timestamps`).
- Soporte multilingüe para 75 lenguas, con identificadores regionales selector por variante de árabe (`ar-SA`, `ar-SY`, `ar-EG`, `ar-MA`, etc.) y por escritura (por ejemplo, serbio en cirílico y en latín, chino simplificado y tradicional, japonés con hiragana y katakana, uzbeko en cirílico y latino).
- Ejecución en Apple silicon mediante Core ML y la librería AnySpeechRecognizer, con una API equivalente a Apple `SpeechTranscriber`.
- Carga selectiva por idioma: la aplicación descarga únicamente el paquete de la lengua objetivo.
- Verificación e integración de los paquetes remotos mediante `AssetInventory` en la versión de AnySpeechRecognizer que fija esta revisión.
- Carga desde una copia local del directorio del paquete mediante `assets: .directory(url)`.
- No hay detección automática de idioma: el llamante debe especificar la lengua.
- No se ofrecen valores de confianza ni alternativas de transcripción.

## Casos de uso
- Aplicaciones nativas de notas de voz en iOS y macOS: integrar la transcripción en la app con la API de `SpeechTranscriber` y descargar solo el paquete del idioma del usuario (40-56 MB por idioma), sin enviar audio a servidores externos.
- Subtitulado y transcripción con sincronización temporal: el modelo proporciona marcas temporales por palabra, útiles para generar subtítulos alineados con el audio en reproductores o herramientas de edición.
- Búsqueda en grabaciones y archivos de audio: transcribir el audio y aplicar búsqueda de texto sobre las transcripciones, con la ventaja de que el procesamiento es totalmente local.
- Dictado multilingüe en editores y herramientas de productividad: seleccionar el paquete del idioma activo y alternar en función del idioma configurado, cubriendo desde español y portugués (`en-es-it-pt`) hasta bengalí (`bn`) o tailandés y lao (`th-lo`).
- Aplicaciones de accesibilidad para personas sordas o con dificultad auditiva: mostrar transcripciones en tiempo real con detección del idioma deseado, con un consumo de almacenamiento bajo por paquete.
- Procesamiento de audio de archivos en aplicaciones de escritorio en Apple silicon: cargar el modelo local desde un directorio con `assets: .directory(url)` y transcribir lotes de grabaciones sin conexión de red.
- Asistentes de voz con control por voz: usar el texto reconocido como entrada para comandos, siempre que el llamante fije el idioma y tenga en cuenta que no hay puntuaciones de confianza.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de evaluación presentes en la model card son resultados de verificación de la conversión, no benchmarks de precisión:
- `tt-ba`: en uno de 16 clips de prueba, dos puntuaciones son casi iguales y el redondeo puede cambiar una o dos palabras.
- `yue`: con el encoder en CPU, la salida de uno de 8 clips de prueba difiere del original hasta un 8,9 %, por encima del 5 % permitido por las comprobaciones; los tokens reconocidos coinciden en la ventana usada por AnySpeechRecognizer y el paquete pasa en GPU (predeterminado).

## Requisitos de hardware
- Tamaño por paquete: entre 40,5 MB (`en-fa`, `en-km`) y 55,8 MB (`zh`); el repositorio completo ocupa 1,6 GB.
- Plataforma: requiere Apple silicon; el modelo está en formato Core ML y se ejecuta mediante AnySpeechRecognizer con la API de `SpeechTranscriber`.
- Unidades de cómputo: la configuración `.cpuAndNeuralEngine` produce salida incorrecta en el encoder (detectado con el paquete `bn`), por lo que AnySpeechRecognizer no la utiliza para ningún paquete. El paquete `yue` falla la comprobación del 5 % con el encoder en CPU, pero pasa en GPU, que es el valor predeterminado.
- VRAM estimada: no disponible. Al tratarse de paquetes de menos de 60 MB, caben en equipos de consumo Apple (portátiles y móviles con Neural Engine o GPU integrada), aunque no se publican requisitos oficiales.
- GPU recomendadas: no disponibles; por defecto se ejecuta en GPU en Apple silicon.
- Opciones de despliegue: Core ML y AnySpeechRecognizer (Swift). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Formato | Idiomas | Tamaño | Licencia | Observaciones |
|---|---|---|---|---|---|
| TinyASR Core ML (este) | Core ML | 75 lenguas en 38 paquetes | 40,5-55,8 MB por paquete; 1,6 GB total | Apache 2.0 | Integración nativa con Apple silicon vía AnySpeechRecognizer; requiere idioma explícito |
| TelegramMessenger/TinyASR (modelo base) | No disponible | No disponible | No disponible | No disponible | Modelo original del que procede la conversión; la card no detalla sus specs |
| Apple SpeechTranscriber y Speech framework del sistema | Nativo | No disponible | Integrado en el sistema | Propietario | Misma API que replica AnySpeechRecognizer; límites de disponibilidad por sistema |

No se dispone de datos para comparar parámetros, contexto ni rendimiento con otros modelos de ASR.

## Limitaciones y advertencias
- El modelo no detecta el idioma: el llamante debe especificarlo con el identificador adecuado.
- No devuelve valores de confianza ni transcripciones alternativas, lo que dificulta la detección de errores en producción.
- El encoder da resultados incorrectos en la unidad de cómputo `.cpuAndNeuralEngine`, detectado con el paquete `bn`; AnySpeechRecognizer evita esa configuración.
- El paquete `yue` difiere hasta un 8,9 % con el encoder en CPU, por encima del 5 % permitido; usa la GPU por defecto.
- El paquete `tt-ba` puede alterar una o dos palabras por redondeo en uno de 16 clips de prueba donde dos puntuaciones son casi iguales.
- AnySpeechRecognizer no puede seleccionar `hi-Deva`, `mr-Deva` ni `uz-Latin-Russian`.
- Algunos idiomas aparecen en varios paquetes: la librería descarga `bn` para bengalí, `en-es-it-pt` para inglés y `fa` para persa, y usa los demás paquetes para estas lenguas solo desde copia local.
- La conversión se fijó a una revisión concreta del modelo base (`72d3693c9cebc8e41cdcf687e4d3c7f7dab0c92e`); actualizaciones del origen no se reflejan automáticamente.
- Si la app incluye o distribuye los archivos de un paquete, debe adjuntar los ficheros `LICENSE` y `NOTICE` de ese paquete.
- La licencia Apache 2.0 permite uso comercial con condiciones de atribución; no se indican restricciones adicionales de uso comercial.
- La model card queda truncada en el punto "These conversions were" y no se describen más limitaciones.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mattt/tinyasr-coreml
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- AnySpeechRecognizer (librería Swift para ejecutar los paquetes en Apple silicon): https://github.com/mattt/AnySpeechRecognizer
