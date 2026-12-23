# DSADKH/PISETH-SREYMOM-V2

## Resumen

PISETH-SREYMOM-V2 es un modelo de síntesis de voz (text-to-speech) en jemer (khmer) desarrollado por el usuario DSADKH, empaquetado como un modelo Coqui VITS con dos identidades de hablante: Piseth y Sreymom. Resuelve la necesidad de generar voz en jemer de forma totalmente offline, sin depender de servicios en la nube, y expone identificadores de voz compatibles con los de Edge TTS (`km-KH-PisethNeural` y `km-KH-SreymomNeural`) para facilitar su integración en aplicaciones existentes.

El paquete incluye los pesos (`model.pth`), la configuración (`config.json`), metadatos (`info.json`), un motor de integración en Python (`tts_local.py`), normalización de texto jemer (`khnorm.py`) y scripts de empaquetado y prueba. El modelo genera audio mono a 22.050 Hz y está etiquetado como bilingüe jemer-inglés, aunque el soporte real de inglés depende del checkpoint exportado. El repositorio ocupa 0,2 GB y no registra descargas ni valoraciones en el momento de la consulta.

Es relevante porque cubre un hueco poco atendido: TTS offline de calidad para jemer, un idioma con recursos limitados, con una interfaz pensada para sustituir motores en la nube en aplicaciones de doblaje y locución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS), modelo generativo condicionado por texto con dos speaker IDs |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por línea de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km) e ingles (en), segun vocabulario y datos del checkpoint exportado |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pth`), con `config.json` e `info.json` |
| Frecuencia de muestreo | 22.050 Hz, audio mono |
| Voces | `piseth` / `km-KH-PisethNeural` y `sreymom` / `km-KH-SreymomNeural` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS implementada en Coqui TTS: un generador condicionado por texto que produce formas de onda directamente, con un único checkpoint que soporta dos hablantes mediante identificadores de voz. El paquete de inferencia incluye `manifest.json`, que declara el paso de entrenamiento exportado, la frecuencia de muestreo y los idiomas soportados; un export bilingüe lista `km` y `en`, mientras que un export solo-jemer lista únicamente `km`.

No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. El proceso de exportación (`EXPORT.bat`) selecciona `best_model.pth` según la pérdida de validación cuando está disponible y, en caso contrario, recurre al último checkpoint; el empaquetador carga la carpeta ensamblada en CPU y sintetiza una prueba corta con ambas voces antes de confirmar el éxito. El modelo es de base grafémica, por lo que grafías inusuales, nombres propios y palabras raras pueden requerir transcripción fonética en jemer en la entrada.

## Capacidades

- Generación de voz offline en jemer con dos voces diferenciadas (Piseth y Sreymom).
- Soporte de inglés condicionado al checkpoint exportado; un export solo-jemer no sintetiza texto exclusivamente latino y lanza `NoSpeakableText` tras la normalización.
- Normalización de dígitos y símbolos numéricos jemer a palabras jemer; en exports bilingües se conservan texto y dígitos latinos.
- Interfaz asíncrona (`synth_async`) con cola de peticiones concurrentes y agrupación en lotes en GPU (hasta 8 por defecto, con reducción automática ante errores de memoria CUDA).
- Interfaz síncrona (`synth`) para código bloqueante.
- Control de velocidad (`rate`), tono (`pitch`) y volumen (`volume`), con valores en porcentaje o numéricos.
- Salida en WAV a la frecuencia nativa y en MP3 si se dispone de `ffmpeg`.
- Compatibilidad de identificadores de voz con Edge TTS para facilitar la conmutación en aplicaciones existentes.
- Gestión de líneas sin texto pronunciable mediante la excepción `NoSpeakableText`, que permite omitirlas o redirigirlas a otro motor.

## Casos de uso

- Doblaje de vídeo y audiolibros en jemer: el motor devuelve la ruta del archivo y la duración en segundos, lo que permite sincronizar líneas con una línea de tiempo de doblaje; la salida MP3 con control de velocidad y tono facilita ajustar cada frase a la duración del segmento original.
- Atención al cliente telefónica o por voz en jemer: al ejecutarse completamente offline y aceptar peticiones concurrentes en cola, puede integrarse en un sistema IVR local sin exponer datos de los usuarios a servicios externos.
- Aplicaciones móviles o de escritorio sin conectividad: el paquete de 0,2 GB y la inferencia en CPU permiten incluir voces jemer en aplicaciones que operan en entornos con conexión limitada.
- Accesibilidad y lectura de contenidos: conversión de noticias, documentos o mensajes a audio en jemer para usuarios con discapacidad visual, con normalización automática de cifras y símbolos numéricos.
- Sustitución de motores TTS en la nube en aplicaciones existentes: los identificadores `km-KH-PisethNeural` y `km-KH-SreymomNeural` coinciden con los de Edge TTS, de modo que una aplicación que ya selecciona voces por identificador solo necesita un adaptador que llame a `synth_async` cuando se elige el motor local.
- Generación de locuciones para vídeo corto y redes sociales: el control de tono y velocidad y la exportación a MP3 con `ffmpeg` permiten producir variantes de una misma línea con dos voces distintas sin salir del entorno local.
- Pruebas y desarrollo de pipelines de voz: la posibilidad de audicionar el último checkpoint durante el entrenamiento (`SPEAK.bat --latest --device cpu`) y de exportar el mejor modelo por pérdida de validación facilita iterar sobre datos y ajustes antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB y el modelo puede ejecutarse en CPU (`device="cpu"`) o en GPU NVIDIA mediante `device="auto"`.
- GPU recomendadas: no se especifican modelos concretos; la documentación menciona un caso de uso compartido con una RTX 2070 que también ejecuta Whisper y Demucs, con `max_batch=4` como configuración conservadora inicial y 8 como valor por defecto del motor si queda memoria libre.
- Cabe en GPU de consumo: sí, según el ejemplo de la RTX 2070; no se detallan otros modelos.
- Opciones de despliegue: motor propio `LocalTTS` incluido en el repositorio (`tts_local.py`), con soporte de PyTorch y torchaudio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS VITS.
- Latencia y throughput estimados: no disponibles. En CPU el lote por defecto es 1 y la inferencia es serial; en GPU las líneas que llegan juntas se agrupan hasta 8 y el lote se reduce automáticamente ante errores de memoria CUDA.
- Requisitos de software: Python 3.11 probado, `torch` y `torchaudio` compatibles con el host (sin versiones fijadas), `torchcodec` si se usa PyTorch 2.9 o superior, y `ffmpeg` para MP3 y cambios de tono o volumen.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PISETH-SREYMOM-V2 | VITS (Coqui), offline | km, en | 2 | no disponible | Hugging Face, 0,2 GB |
| Edge TTS (voces km-KH) | TTS en la nube | km | Piseth y Sreymom (mismos IDs) | servicio propietario | Servicio online de Microsoft |
| Otros TTS VITS multilingues de Coqui | VITS, offline | variable | variable | variable segun checkpoint | Repositorios Coqui y Hugging Face |

La comparación más directa es con Edge TTS: PISETH-SREYMOM-V2 reutiliza exactamente sus identificadores de voz jemer, lo que sugiere que se entrenó o nombró para sustituirlo en entornos offline. Frente a otros checkpoints VITS de Coqui, la diferencia principal es el enfoque específico en jemer con normalización de texto propia (`khnorm.py`) y un motor de integración con cola y lotes. No hay datos públicos de calidad comparada ni benchmarks que permitan ordenar estos modelos por rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- El soporte de inglés depende del checkpoint exportado; un export solo-jemer lanzará `NoSpeakableText` ante texto exclusivamente latino.
- Modelo de base grafémica: nombres propios, palabras raras y grafías inusuales pueden pronunciarse mal y requerir transcripción fonética manual en jemer.
- La calidad del audio depende de los datos y pasos de entrenamiento; el paquete exportado contiene solo el modelo de inferencia, sin clips de entrenamiento ni estado del optimizador.
- No se garantiza compatibilidad con todas las versiones de PyTorch del host; la documentación recomienda un entorno virtual separado y no reemplazar el build de PyTorch de una aplicación en funcionamiento.
- El valor de lote 8 es el valor por defecto del motor, no una garantía medida para cargas que comparten GPU; en GPU compartida se recomienda empezar con `max_batch=4`.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia pública de uso en producción.
- No se han publicado benchmarks objetivos de calidad (MOS, WER ni similares).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DSADKH/PISETH-SREYMOM-V2
- Coqui TTS (framework base de VITS): https://github.com/coqui-ai/TTS
- Documentación de Coqui TTS: https://docs.coqui.ai
- Edge TTS (referencia de los identificadores de voz): https://github.com/rany2/edge-tts
