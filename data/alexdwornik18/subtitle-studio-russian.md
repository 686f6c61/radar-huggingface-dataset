# alexdwornik18/Subtitle-Studio-Russian

## Resumen

Subtitle Studio Russian es una aplicación de escritorio para Windows, 100 % offline, desarrollada por alexdwornik18, que genera subtítulos animados de estilo karaoke a partir de audio o vídeo en ruso. No es un modelo de lenguaje en sentido estricto, sino una distribución empaquetada alrededor del modelo de reconocimiento de voz Whisper Large V3, concretamente la variante ajustada al ruso `bzikst/faster-whisper-large-v3-russian` en formato CTranslate2, ejecutada sobre CPU.

La aplicación resuelve el problema de la transcripción y subtitulado de vídeo en ruso sin depender de servicios en la nube, cuotas ni suscripciones: todo el procesamiento ocurre localmente. Incluye sincronización palabra a palabra con etiquetas de karaoke, un editor de línea de tiempo integrado, detección de BPM para precuentas visuales y exportación a MP4 con subtítulos incrustados mediante FFmpeg, además de formatos `.ass`, `.srt`, `.vtt`, `.txt` y `.zip`.

Es relevante ahora porque el repositorio (creado el 20 de diciembre de 2026, con 1,2 GB de tamaño y sin descargas registradas en el momento de la consulta) ofrece un flujo completo de subtitulado en ruso para creadores de contenido en formato vertical (Shorts, Reels) y horizontal (YouTube), con una licencia permisiva para el contenido generado pero restrictiva para el software en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (Transformer encoder-decoder) empaquetado como aplicación de escritorio; inferencia con Faster-Whisper sobre CTranslate2 |
| Parametros totales | no disponible (el modelo subyacente es Whisper Large V3, ~1.550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato CTranslate2, precisión no especificada) |
| Idiomas soportados | ruso (ru) |
| Licencia | `freeware-commercial-output` (licencia "other": software propietario gratuito para uso final; el contenido generado es libre para uso personal y comercial) |
| Formato de pesos | no disponible (repo de 1,2 GB; el modelo se descarga como CTranslate2 y se coloca en `models/large-v3-russian`) |

## Arquitectura y entrenamiento

El componente de reconocimiento de voz es Whisper Large V3 de OpenAI, un transformer encoder-decoder entrenado por OpenAI para transcripción multilingüe. La variante incluida, `bzikst/faster-whisper-large-v3-russian`, es un ajuste fino orientado al ruso convertido a CTranslate2 con licencia Apache 2.0, ejecutado mediante Faster-Whisper (SYSTRAN). La aplicación añade una capa propia de sincronización a nivel de palabra (`\k` en formato ASS), gestión de línea de tiempo, detección de BPM y renderizado de subtítulos con FFmpeg.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento o ajuste del modelo base, el número de tokens, ni sobre técnicas de alineación forzada o refinement posterior. Tampoco se documenta si el ajuste al ruso se realizó con datos de dominio específico o con datos generales de conversación. El modelo se ejecuta únicamente en CPU: el requisito declarado son al menos 8 núcleos de rendimiento (P-Cores) a 2,0 GHz, 16 GB de RAM y no requiere GPU.

## Capacidades

- Reconocimiento automático de voz en ruso a partir de audio o vídeo.
- Generación de subtítulos con tiempos a nivel de palabra (formato karaoke `\k`) y colores de resaltado configurables.
- Exportación a `.ass`, `.srt`, `.vtt` y `.txt`, además de paquetes `.zip`.
- Incrustación de subtítulos fijos en MP4 mediante FFmpeg.
- Presets de estilo para formatos vertical (9:16, Shorts/Reels) y horizontal (16:9, YouTube).
- Editor de línea de tiempo integrado con previsualización en vivo, edición de frases, ajuste de tiempos y precuentas visuales con detección automática de BPM.
- Funcionamiento 100 % local y sin conexión, sin subida de archivos a la nube.
- Interfaz en navegador local lanzada desde `VideoSRT.bat` (Chrome/Edge).
- No declarado: tool calling, agentes, razonamiento multi-paso, visión, modo thinking, audio de entrada en tiempo real, multilingüismo fuera del ruso.

## Casos de uso

- Subtitulado de vídeos de YouTube en ruso: la aplicación transcribe el audio en local y exporta un `.srt` o incrusta los subtítulos en el MP4, evitando subir material privado a servicios externos.
- Creación de clips para Shorts y Reels: los presets 9:16 y las etiquetas de karaoke `\k` permiten obtener subtítulos animados palabra a palabra listos para publicar.
- Edición en línea de tiempo para corrección de transcripciones: el editor integrado permite revisar frases, ajustar marcas de tiempo y previsualizar antes de exportar, sin necesidad de un editor de vídeo externo.
- Generación de paquetes de subtítulos para archivo o distribución: la exportación a `.ass`, `.srt`, `.vtt`, `.txt` y `.zip` facilita el intercambio de transcripciones con terceros.
- Localización de contenido: un flujo de trabajo en el que el texto exportado en `.txt` o `.srt` se traduce posteriormente a otros idiomas conservando las marcas de tiempo.
- Uso en entornos con restricciones de privacidad o conectividad: al ejecutarse íntegramente en CPU y sin red, encaja en máquinas aisladas o configuración con políticas que prohíben subir audio a la nube.
- Prec• composición de vídeos musicales o con ritmo: la detección automática de BPM y las precuentas visuales añaden sincronía con la música sin herramientas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de WER, CER, velocidad de transcripción ni comparaciones con otros modelos en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- Ejecución en CPU únicamente: al menos 8 núcleos de rendimiento (P-Cores) a 2,0 GHz; 16 GB de RAM (requisito declarado por el autor).
- GPU: no se usa GPU en ninguna fase; no hay requisitos ni recomendaciones de A100, H100, RTX 4090 u otras.
- Huella de almacenamiento: repositorio de 1,2 GB; la primera ejecución descarga el modelo `bzikst/faster-whisper-large-v3-russian` (~3 GB), o bien se copia manualmente en `models/large-v3-russian`.
- Opciones de despliegue: aplicación de escritorio Windows empaquetada en ZIP; se lanza con `VideoSRT.bat` y abre interfaz web local en Chrome o Edge. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni despliegue servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / herramienta | Tipo | Tamano / peso | Idiomas | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| Subtitle Studio Russian (este repo) | App de escritorio con Whisper Large V3 ajustado al ruso | Repo 1,2 GB; descarga ~3 GB del modelo | ru | no disponible | Software propietario gratuito; contenido generado libre | CPU, Windows, offline |
| Whisper Large V3 (OpenAI) | Modelo ASR | ~1.550 M | Multilingüe (~99 idiomas) | no disponible | MIT | CPU/GPU, múltiples frameworks |
| `bzikst/faster-whisper-large-v3-russian` | Modelo ASR ajustado | Whisper Large V3 en CTranslate2 | ru | no disponible | Apache 2.0 | CPU/GPU vía Faster-Whisper |
| Faster-Whisper / CTranslate2 (SYSTRAN) | Runtime de inferencia | N/A | depende del modelo | no disponible | MIT | CPU/GPU |

La diferencia principal frente a los modelos subyacentes es la capa de producto: Subtitle Studio añade entorno gráfico, edición de línea de tiempo, karaoke y exportación, mientras que los repositorios originales exponen únicamente pesos o runtime.

## Limitaciones y advertencias

- Es un software propietario gratuito para uso final: la licencia prohíbe revender, redistribuir en plataformas de terceros o descompilar sin permiso escrito del autor. La libertad de uso comercial aplica únicamente al contenido generado, no al software.
- Solo funciona en Windows y solo procesa ruso; no se documenta soporte multilingüe.
- Depende de CPU y RAM: sin GPU, la transcripción puede ser lenta en equipos por debajo de los requisitos declarados.
- Requiere descargar el modelo (~3 GB) en la primera ejecución o copiarlo manualmente; la ruta de extracción no debe contener caracteres cirílicos, espacios ni caracteres especiales.
- Riesgo de errores de transcripción: no hay benchmarks publicados (WER, CER) que permitan valorar la fiabilidad del ajuste al ruso.
- Sin datos de cuantización ni de tamaño de ventana de audio/contexto, lo que limita las estimaciones de rendimiento y de calidad en producción.
- La aplicación incluye componentes GPLv3 (FFmpeg/FFprobe) y otros con licencias PSF-2.0, MIT, BSD, Apache 2.0, ISC y LGPL; conviene revisar el cumplimiento de esas obligaciones en caso de empaquetado o distribución.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: poca evidencia externa de mantenimiento o calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexdwornik18/Subtitle-Studio-Russian
- Descarga del ZIP de Windows: https://huggingface.co/alexdwornik18/Subtitle-Studio-Russian/resolve/main/Subtitle_Studio_Russian_By_Alex_Dwornik_v1.zip
- Licencia: https://huggingface.co/alexdwornik18/Subtitle-Studio-Russian/blob/main/LICENSE.txt
- Modelo subyacente ajustado al ruso: https://huggingface.co/bzikst/faster-whisper-large-v3-russian
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/alexdwornis
