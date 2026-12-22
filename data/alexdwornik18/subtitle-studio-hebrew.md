# alexdwornik18/Subtitle-Studio-Hebrew

## Resumen

Subtitle Studio Hebrew es una aplicación de escritorio para Windows, distribuida como paquete ZIP, que realiza reconocimiento automático de voz en hebreo y genera subtítulos animados estilo karaoke de forma completamente local. El autor es alexdwornik18 y el paquete se publica en Hugging Face como repositorio de distribución, no como un modelo entrenado por el autor: el motor de reconocimiento es el modelo de terceros `ivrit-ai/whisper-large-v3-turbo-ct2`, una versión convertida a CTranslate2 del Whisper Large V3 Turbo de OpenAI ajustada al hebreo por ivrit.ai.

El problema que resuelve es la generación de subtítulos en hebreo sin subir audio o vídeo a la nube, con sincronización a nivel de palabra, editor de línea de tiempo integrado y exportación a formatos de subtítulo o vídeo con subtítulos incrustados mediante FFmpeg. Es relevante porque combina un modelo ASR optimizado para hebreo con un flujo de producción completo (detección de BPM, precontadores visuales, presets 9:16 y 16:9) en una herramienta sin suscripción ni límites de uso.

El repositorio ocupa 0,6 GB y la aplicación descarga en el primer arranque el modelo `ivrit-ai/whisper-large-v3-turbo-ct2` (aproximadamente 1,62 GB). La inferencia se ejecuta solo en CPU y RAM, sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large V3 Turbo (encoder-decoder transformer) convertido a CTranslate2; empaquetado en aplicación de escritorio |
| Parametros totales | no disponible (el modelo base Whisper Large V3 Turbo tiene 809 M parametros; el dato no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (formato CTranslate2; el paquete indica ~1,62 GB para el modelo) |
| Idiomas soportados | hebreo (he) |
| Licencia | freeware-commercial-output (software propietario gratuito para uso final; la salida generada es libre para uso personal y comercial) |
| Formato de pesos | CTranslate2 (modelo `ivrit-ai/whisper-large-v3-turbo-ct2`); el repositorio distribuye un ZIP con la aplicación y componentes embebidos |

## Arquitectura y entrenamiento

El motor de reconocimiento es Whisper Large V3 Turbo, un transformer encoder-decoder de OpenAI diseñado para transcripción y traducción de voz, en su variante Turbo (destilada para reducir capas del decoder y acelerar la inferencia). Sobre esa base, ivrit.ai publica `ivrit-ai/whisper-large-v3-turbo-ct2`, un ajuste orientado a hebreo convertido a CTranslate2 para ejecución eficiente con Faster-Whisper.

La información proporcionada no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base de ivrit.ai y no se incluyen en esta ficha. La innovación destacable del paquete es de ingeniería de producto: integración de Faster-Whisper en un runtime Python embebido, generación de etiquetas de karaoke a nivel de palabra, detección automática de BPM para precontadores y renderizado de subtítulos con FFmpeg.

## Capacidades

- Reconocimiento automático de voz en hebreo con transcripción a nivel de palabra.
- Generación de subtítulos sincronizados palabra por palabra (etiquetas de karaoke `\k` en formato ASS).
- Exportación a `.ass`, `.srt`, `.vtt`, `.txt` y paquetes `.zip`.
- Incrustación de subtítulos en vídeo MP4 mediante FFmpeg.
- Editor de línea de tiempo integrado: edición de frases, ajuste de tiempos y previsualización en directo.
- Presets de estilo para formatos vertical (9:16, Shorts/Reels) y horizontal (16:9, YouTube).
- Detección automática de BPM de la pista para insertar precontadores visuales.
- Funcionamiento 100 % local y sin conexión tras la descarga inicial del modelo.
- Interfaz web local lanzada desde un script `.bat` y abierta en el navegador del sistema.
- No dispone de tool calling, modo de razonamiento, visión ni capacidades de agente: es una herramienta de transcripción y subtitulado.

## Casos de uso

- Subtitulado de vídeos de YouTube en hebreo: la aplicación transcribe el audio con Whisper Large V3 Turbo ajustado a hebreo y exporta `.srt` o `.ass` listos para subir, con sincronización a nivel de palabra.
- Creación de Shorts y Reels con subtítulos animados: los presets 9:16 aplican estilos de karaoke con colores de resaltado configurables sin edición manual.
- Localización de contenido para creadores de habla hispana que publican en hebreo: el flujo offline evita subir material a servicios en la nube y permite trabajar con material confidencial.
- Producción de vídeos musicales con letra sincronizada: la detección de BPM y los precontadores visuales permiten alinear la aparición de frases con el ritmo de la pista.
- Documentación de reuniones o entrevistas en hebreo: la transcripción a `.txt` y `.vtt` sirve como acta o como subtítulos para archivo interno.
- Flujos de postproducción con FFmpeg: la incrustación directa de subtítulos en MP4 permite entregar copias finales sin abrir un editor de vídeo.
- Trabajo en entornos sin GPU: al ejecutarse solo en CPU y RAM, es adecuado para equipos de oficina con 16 GB de RAM y 8 núcleos de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- CPU: al menos 8 núcleos de rendimiento (P-Cores) a 2,0 GHz o superior.
- RAM: 16 GB o más.
- GPU: no requerida; la aplicación usa exclusivamente CPU y RAM.
- VRAM estimada: no aplica (inferencia en CPU). El modelo ocupa aproximadamente 1,62 GB en disco tras la descarga inicial.
- Almacenamiento: el ZIP del repositorio ocupa 0,6 GB; el modelo añade ~1,62 GB en el primer arranque.
- Sistemas operativos: Windows (la distribución es un ZIP con script `.bat`).
- Despliegue: aplicación de escritorio con runtime Python embebido; no se documentan opciones de servidor como vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Subtitle Studio Hebrew (este paquete) | Aplicación de escritorio + Whisper Large V3 Turbo CT2 | no disponible (base 809 M) | no disponible | freeware-commercial-output (software); salida libre | Hugging Face, ZIP para Windows |
| ivrit-ai/whisper-large-v3-turbo-ct2 | Modelo ASR en CTranslate2 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper Large V3 Turbo (OpenAI) | Modelo ASR | 809 M | ventana de audio de 30 s | MIT | Hugging Face, OpenAI |
| Faster-Whisper | Runtime de inferencia | no aplica | no aplica | MIT | GitHub, PyPI |

La comparativa se limita a los componentes citados en la información proporcionada; no se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- El modelo está ajustado únicamente para hebreo; no se garantiza calidad en otros idiomas.
- Es una aplicación para Windows; no se documentan versiones para macOS o Linux.
- La licencia del software es propietaria y gratuita para uso final: prohíbe revender, redistribuir en plataformas de terceros o descompilar sin permiso escrito del autor. La salida generada (vídeos y subtítulos) sí puede monetizarse.
- El paquete incluye FFmpeg bajo GPLv3 y otros componentes con licencias propias; su redistribución está sujeta a esas licencias.
- La ruta de extracción no debe contener caracteres hebreos, espacios ni caracteres especiales; el autor recomienda rutas como `C:\SubtitleStudioHe`.
- El primer arranque requiere conexión a internet para descargar el modelo (~1,62 GB), salvo que se coloque manualmente en `models/ivrit-ai-whisper-large-v3-turbo`.
- No se han publicado métricas de precisión (WER) ni benchmarks en la información disponible, por lo que la calidad real en hebreo no puede verificarse con datos de esta ficha.
- Al ser un modelo de reconocimiento de voz, puede producir errores en nombres propios, términos técnicos y audio con ruido o solapamiento de voces; no se documenta ningún mecanismo de corrección automática.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexdwornik18/Subtitle-Studio-Hebrew
- Descarga del ZIP para Windows: https://huggingface.co/alexdwornik18/Subtitle-Studio-Hebrew/resolve/main/Subtitle_Studio_Hebrew_By_Alex_Dwornik_v1.zip
- Licencia del software: https://huggingface.co/alexdwornik18/Subtitle-Studio-Hebrew/blob/main/LICENSE.txt
- Modelo base de reconocimiento: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ct2
- Apoyo al autor: https://buymeacoffee.com/alexdwornis
