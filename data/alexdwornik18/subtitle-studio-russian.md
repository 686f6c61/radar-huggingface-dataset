# alexdwornik18/Subtitle-Studio-Russian

## Resumen

Subtitle Studio Russian es una aplicación de escritorio para Windows, distribuida como archivo ZIP en Hugging Face, que realiza reconocimiento automático de voz en ruso y genera subtítulos animados estilo karaoke de forma completamente local. No es un modelo de pesos en el sentido habitual: el repositorio contiene el instalador de la aplicación (tamaño de repo 0.0 GB) y el modelo de reconocimiento de voz que utiliza internamente es `bzikst/faster-whisper-large-v3`, una conversión a CTranslate2/Faster-Whisper de Whisper Large V3 optimizada para ruso.

La aplicación resuelve un problema concreto de creadores de contenido en ruso: transcribir audio y sincronizar subtítulos palabra por palabra sin subir archivos a la nube ni pagar suscripciones. Incluye editor de línea de tiempo, detección de BPM para cuentas atrás visuales, presets para formatos 9:16 (Shorts/Reels) y 16:9 (YouTube), y exportación a MP4 con subtítulos incrustados mediante FFmpeg, además de `.ass`, `.srt`, `.vtt`, `.txt` y `.zip`.

Su relevancia es limitada desde el punto de vista de investigación: es una herramienta de usuario final con licencia propietaria de tipo freeware, sin pesos propios publicados en el repositorio y sin datos de benchmarks. Resulta útil como referencia de empaquetado de Whisper Large V3 en una aplicación de escritorio offline con Faster-Whisper y CTranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large V3 (transformer encoder-decoder) ejecutado mediante Faster-Whisper y CTranslate2 |
| Parametros totales | no disponible (Whisper Large V3 tiene aproximadamente 1550 millones de parámetros, dato no indicado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, propia de Whisper; no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible (Faster-Whisper/CTranslate2 soporta cuantización int8 y float16, pero la aplicación no detalla la configuración usada) |
| Idiomas soportados | ruso (ru) |
| Licencia | other / freeware-commercial-output (software propietario gratuito para uso final; el contenido generado es del usuario y comercializable) |
| Formato de pesos | no disponible en este repositorio; el modelo se descarga desde `bzikst/faster-whisper-large-v3` en formato CTranslate2 |

## Arquitectura y entrenamiento

El componente de reconocimiento es Whisper Large V3 de OpenAI (licencia MIT), un transformer encoder-decoder entrenado para transcripción multilingüe, convertido a CTranslate2 por el autor `bzikst` para su uso con Faster-Whisper. La aplicación no entrena ni ajusta el modelo: lo descarga en el primer arranque (aproximadamente 3 GB) y lo ejecuta en CPU.

La capa de aplicación añade funcionalidad propia: alineación a nivel de palabra para generar etiquetas `\k` de karaoke en formato ASS, detección automática de BPM para pre-cuentas visuales, editor de línea de tiempo con previsualización en vivo y renderizado de subtítulos incrustados en MP4 mediante FFmpeg. No se documenta en la información disponible ningún proceso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Reconocimiento automático de voz en ruso, 100 % offline y en CPU.
- Sincronización de subtítulos a nivel de palabra con etiquetas `\k` para efecto karaoke y colores de resaltado configurables.
- Presets de estilo para formatos vertical (9:16, Shorts/Reels) y horizontal (16:9, YouTube).
- Editor de línea de tiempo integrado: edición de frases, ajuste de tiempos, inserción de pre-cuentas visuales con detección automática de BPM y previsualización en vivo.
- Exportación a MP4 con subtítulos incrustados mediante FFmpeg, y a `.ass`, `.srt`, `.vtt`, `.txt` y `.zip`.
- Interfaz local abierta en el navegador (Chrome o Edge) lanzada desde `VideoSRT.bat`.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada distinto a voz ni modo de razonamiento.

## Casos de uso

- Subtitulado de vídeos de YouTube en ruso: la aplicación transcribe el audio con Whisper Large V3 y genera `.srt`/`.vtt` listos para subir, sin depender de servicios en la nube.
- Creación de vídeos cortos para Shorts y Reels: los presets 9:16 y la sincronización palabra por palabra producen subtítulos animados con el estilo habitual de estas plataformas.
- Karaoke automático: las etiquetas `\k` de ASS y los colores de resaltado configurables permiten generar pistas de karaoke a partir de cualquier audio en ruso.
- Flujos de trabajo con privacidad estricta: al ejecutarse íntegramente en local, es adecuada para material confidencial (entrevistas, grabaciones internas) que no puede subirse a servicios externos.
- Edición y corrección de transcripciones: el editor de línea de tiempo permite ajustar frases y tiempos antes de exportar, útil para entrevistas o podcasts con varios hablantes.
- Producción para clientes con monetización: la licencia permite usar y monetizar libremente los vídeos y subtítulos generados, tanto en proyectos personales como comerciales.
- Integración en un pipeline de postproducción: la exportación a `.ass` y `.srt` permite llevar los subtítulos a editores externos o reutilizarlos en otras plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Procesador: al menos 8 núcleos de rendimiento (P-Cores) a 2,0 GHz o superior.
- Memoria: 16 GB de RAM o más.
- Uso de hardware: solo CPU y RAM; no requiere GPU.
- VRAM estimada: 0 GB (ejecución en CPU).
- GPU recomendadas: no aplica según la documentación del autor.
- Despliegue: aplicación de escritorio Windows empaquetada en ZIP, con Python embebido, Faster-Whisper, CTranslate2 y FFmpeg/FFprobe incluidos; se lanza con `VideoSRT.bat` y abre la interfaz en el navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / herramienta | Tipo | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Subtitle Studio Russian | Aplicación de escritorio + Whisper Large V3 (CTranslate2) | Ruso | Freeware propietario (contenido comercializable) | Offline, CPU, karaoke palabra por palabra, exportación MP4/ASS/SRT/VTT |
| Whisper Large V3 (OpenAI) | Modelo ASR | Multilingüe | MIT | Base del anterior; requiere integrar transcripción y subtitulado por separado |
| bzikst/faster-whisper-large-v3 | Modelo ASR convertido a CTranslate2 | Ruso | No indicada en la información disponible | Modelo que descarga la aplicación; sin interfaz ni editor |
| Faster-Whisper (SYSTRAN) | Librería de inferencia | Multilingüe | MIT | Motor de ejecución; no incluye generación de subtítulos karaoke ni editor |

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: solo el paquete de la aplicación. El modelo se descarga en el primer arranque desde `bzikst/faster-whisper-large-v3` (unos 3 GB), lo que exige conexión inicial.
- Solo soporta ruso; no hay capacidades multilingües documentadas en la aplicación.
- La licencia del software es propietaria: se prohíbe revender, redistribuir en plataformas de terceros o descompilar sin permiso escrito del autor. El contenido generado sí es libre para uso personal y comercial.
- Requiere Windows y un equipo con al menos 8 P-Cores y 16 GB de RAM; no hay soporte de GPU ni de otros sistemas operativos documentado.
- La ruta de instalación no debe contener caracteres cirílicos, espacios ni caracteres especiales.
- Riesgo de errores de transcripción propio de Whisper en audio con ruido, solapamiento de hablantes o vocabulario técnico; no se documentan mecanismos de corrección automática.
- No se publican benchmarks, métricas de precisión ni comparativas de calidad, por lo que la evaluación de rendimiento debe hacerse de forma empírica.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni comunidad que permita valorar su fiabilidad a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexdwornik18/Subtitle-Studio-Russian
- Descarga de la aplicación (ZIP): https://huggingface.co/alexdwornik18/Subtitle-Studio-Russian/resolve/main/Subtitle_Studio_Russian_By_Alex_Dwornik_v1.zip
- Licencia: https://huggingface.co/alexdwornik18/Subtitle-Studio-Russian/blob/main/LICENSE.txt
- Modelo base utilizado: https://huggingface.co/bzikst/faster-whisper-large-v3
- Apoyo al autor: https://buymeacoffee.com/alexdwornis
