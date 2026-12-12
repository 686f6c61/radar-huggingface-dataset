# coflar-ai/viet-asr

## Resumen

VietASR es un sistema de reconocimiento automático del habla (ASR) especializado exclusivamente en vietnamita, publicado por el usuario coflar-ai en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de tipo transducer con encoder Zipformer, exportado a formato ONNX y pensado para su ejecución mediante el runtime sherpa-onnx del ecosistema k2-fsa. Con 86 millones de parámetros y un peso de 78 MB en cuantización int8, está diseñado para inferencia eficiente en CPU y despliegue en dispositivos de borde.

La propuesta diferencial del modelo, según su model card, es la producción directa de texto "listo para publicar": el sistema genera mayúsculas, puntuación y números en forma escrita sin necesidad de un paso posterior de normalización inversa de texto (ITN) ni de un modelo separado de puntuación y capitalización (PnC). Esto reduce la cadena de procesamiento a una sola pasada del modelo.

El modelo declara velocidades de 28 veces tiempo real sobre un único núcleo de CPU, soporte de streaming con parciales y marcas de tiempo a nivel de palabra, y bindings para múltiples lenguajes y plataformas (Python, Node.js, Go, Rust, Java/Kotlin, C#, Swift, C/C++, WASM). El repositorio de Hugging Face tiene un tamaño de 0,1 GB y, en el momento de la consulta, registra cero descargas y cero likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transducer con encoder Zipformer |
| Parámetros totales | 86 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (78 MB); no se detallan otras variantes |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compatible con sherpa-onnx) |

## Arquitectura y entrenamiento

La arquitectura es un transducer (RNN-T) con encoder de tipo Zipformer, una variante eficiente del transformer concebida para ASR en streaming que reduce el coste computacional mediante atención con ventanas y estructuras de downsampling jerárquico. El modelo se distribuye como grafo ONNX, lo que permite ejecutarlo con ONNX Runtime y con el runtime sherpa-onnx del proyecto k2-fsa, sin dependencia de PyTorch en producción.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron etapas de ajuste fino supervisado o técnicas de alineación. Tampoco se especifican innovaciones de decodificación más allá de la propia arquitectura transducer. La model card sí destaca como característica de diseño la integración de puntuación, capitalización y normalización numérica directamente en la salida del modelo, lo que constituye su principal particularidad técnica frente a pipelines ASR convencionales que encadenan modelos auxiliares.

## Capacidades

- Reconocimiento de voz en vietnamita con salida de texto formateado: mayúsculas, puntuación y números en forma escrita en una sola pasada.
- Transcripción por lotes de ficheros de audio.
- Streaming en vivo con subtítulos segmentados por VAD y resultados parciales.
- Marcas de tiempo a nivel de palabra.
- Aceptación de audio a cualquier frecuencia de muestreo.
- Funcionamiento completamente offline tras la descarga inicial del modelo, sin claves de API ni servicios en la nube.
- Bindings multiplataforma: Python, Node.js, Go, Rust, Java/Kotlin, C#, Swift, C/C++, Android, iOS y navegador vía WASM.
- Servidor Docker incluido.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio más allá del reconocimiento.

## Casos de uso

- Subtitulado automático de vídeo y directos: el modo streaming con segmentación VAD y parciales permite generar subtítulos en tiempo real para contenido en vietnamita, con marcas de tiempo por palabra para sincronización fina.
- Transcripción de reuniones y llamadas: la salida con puntuación y mayúsculas integradas evita un postprocesado posterior, de modo que las actas quedan listas para revisión sin cadena adicional de limpieza.
- Atención al cliente y análisis de calidad: el procesamiento por lotes sobre grabaciones permite transcribir conversaciones completas en local, sin enviar audio a servicios externos, lo que facilita el cumplimiento de requisitos de privacidad.
- Aplicaciones móviles de dictado: con 78 MB en int8 y bindings para Android e iOS que embeben el modelo, es viable integrar dictado offline en aplicaciones sin conexión.
- Procesamiento en el navegador: la variante WASM con onnxruntime-web permite transcribir audio en el cliente sin backend, útil para herramientas web de accesibilidad o edición de audio.
- Digitalización de archivos orales: transcripción por lotes de entrevistas, registros históricos o material periodístico en vietnamita sobre CPU, gracias al rendimiento declarado de 28× tiempo real por núcleo.
- Integración en pipelines de datos: los bindings en Go, Rust y Java permiten incorporar la transcripción como etapa dentro de servicios backend existentes sin introducir dependencias de Python.

## Benchmarks y rendimiento

La model card menciona la publicación de resultados de WER sobre conjuntos de prueba públicos en vietnamita y remite a una sección de benchmark, pero los valores concretos no están incluidos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

| Benchmark | Resultado |
|---|---|
| WER en conjuntos públicos vietnamitas | no disponible (referenciado en la model card, sin cifras) |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está orientado a CPU y su tamaño int8 de 78 MB permite inferencia en memoria muy reducida.
- GPU recomendadas: no se especifican; el diseño prioriza ejecución en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles; no requiere GPU dedicada.
- Opciones de despliegue: sherpa-onnx, ONNX Runtime, servidor Docker oficial, bindings nativos por lenguaje y variante WASM en navegador.
- Latencia y throughput: 28× tiempo real declarado sobre un único núcleo de CPU, de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VietASR (coflar-ai) | 86 M | no disponible | vi | Apache 2.0 | ONNX |
| Whisper (OpenAI) | 39 M – 1,55 B según variante | 30 s de audio por ventana | multilingüe | MIT | safetensors, GGUF, ONNX |
| Wav2Vec2 / XLS-R (Meta) | 95 M – 2 B según variante | no aplica (audio) | multilingüe | MIT / Apache 2.0 | safetensors, ONNX |

La comparación cuantitativa de WER frente a estas alternativas no está disponible en la información proporcionada. La diferencia principal de VietASR es su especialización monolingüe en vietnamita con formateo integrado y su despliegue ligero vía sherpa-onnx.

## Limitaciones y advertencias

- Especializado exclusivamente en vietnamita; no soporta otros idiomas.
- No se documentan sesgos conocidos ni la composición del corpus de entrenamiento, lo que impide evaluar su representatividad (dialectos regionales, acentos, ruido).
- Riesgo de alucinación inherente a los modelos transducer en audio con ruido o silencios largos; no se documentan mecanismos de mitigación.
- La calidad del formateo automático (puntuación, mayúsculas, números) puede degradarse en dominios especializados (términos técnicos, nombres propios, cifras ambiguas).
- No se especifican límites de longitud de audio ni de contexto; el comportamiento en grabaciones muy largas depende del pipeline de segmentación por VAD.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros (sherpa-onnx, k2-fsa, ONNX Runtime) en la distribución elegida.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, y la model card referencia principalmente el proyecto `dangvansam/viet-asr`, por lo que conviene confirmar la correspondencia exacta entre esta publicación y la versión mantenida del modelo antes de usarla en producción.

## Enlaces

- Hugging Face: https://huggingface.co/coflar-ai/viet-asr
- Repositorio del proyecto: https://github.com/dangvansam/viet-asr
- Releases: https://github.com/dangvansam/viet-asr/releases/latest
- PyPI: https://pypi.org/project/viet-asr/
- Docker Hub: https://hub.docker.com/r/dangvansam/viet-asr
- Modelo de referencia en Hugging Face: https://huggingface.co/dangvansam/viet-asr
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
