# Imaginare/Metron-Models

## Resumen

Metron-Models es un repositorio agregador publicado por Imaginare que reúne copias sin modificar de modelos GGUF orientados a audio y música, concretamente los que descarga la estación de trabajo de audio Metron. No es un modelo entrenado por Imaginare: cada carpeta contiene la conversión GGUF de un modelo de terceros (generación musical, efectos de sonido, conversión de voz, separación de fuentes, alineación forzada y transcripción), y todos los créditos corresponden a sus autores originales.

El repositorio cubre diez carpetas con funciones distintas dentro de un pipeline de audio: `ACE-Music-V1-Flash-GGUF` para generación musical, `MOSS-SoundEffect-v2-GGUF` para efectos de sonido, `SeedVC-MLX-GGUF` para conversión de voz, `Apollo-GGUF` para restauración de audio, `MuScriptor-Small-GGUF` para transcripción musical, `Qwen3-ForcedAligner` para alineación temporal de texto y audio, `ZONOS3-Mini` y `Rumble-2-Flash` para tareas de audio y voz, y `htdemucs`, `htdemucs-6s` y `mel-band-roformer` para separación de pistas.

Su relevancia es práctica: permite ejecutar un conjunto completo de herramientas de audio en formato GGUF mediante la librería `audio.cpp`, sin depender de pesos en otros formatos. La licencia es mixta y se hereda carpeta por carpeta, con restricciones comerciales en varios de los modelos incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregador de modelos de audio de terceros) |
| Parametros totales | no disponible (varia por carpeta; no se publican cifras) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | mixta, definida por carpeta (`mixed-see-each-folder`): ACE Music v1 Flash Community License, Apache 2.0, GPL-3.0, CC BY-SA 4.0, CC BY-NC 4.0, MIT |
| Formato de pesos | GGUF, mas `mmproj` para ZONOS3-Mini |

## Arquitectura y entrenamiento

No aplica un entrenamiento propio: el repositorio es un espejo de conversiones GGUF producidas por terceros, principalmente `audio-cpp`, `cstr`, `AtomicChat` y `ggml-org`. Las arquitecturas subyacentes corresponden a cada modelo original y no se detallan en la model card: modelos de generación musical (ACE Music v1 Flash de TimeDomain), modelos de efectos de sonido (MOSS-SoundEffect v2.0 de OpenMOSS-Team), conversión de voz (seed-vc de Plachtaa, vía mlx-community), restauración de audio (Apollo de JusperLee), transcripción musical (muscriptor-small), alineación forzada (Qwen3-ForcedAligner-0.6B, con 0,6 mil millones de parámetros según su nombre), modelos de audio de Zyphra y Reson8, y separadores de fuentes (htdemucs de facebookresearch y mel-band-roformer de KimberleyJSN).

No se publican en la información disponible datos sobre tokens de entrenamiento, composición de datasets, procesos de RLHF/DPO ni innovaciones técnicas específicas. El único dato técnico relevante es el formato de empaquetado: pesos GGUF listos para `audio.cpp`, con ficheros `mmproj` adicionales en el caso de ZONOS3-Mini para el componente multimodal.

## Capacidades

- Generación de música a partir de texto o condicionamiento (ACE-Music-V1-Flash-GGUF).
- Generación de efectos de sonido (MOSS-SoundEffect-v2-GGUF).
- Conversión de voz, es decir, transformación de una voz a otra preservando el contenido (SeedVC-MLX-GGUF).
- Restauración o mejora de audio (Apollo-GGUF).
- Transcripción musical, orientada a convertir audio musical en partitura o representación simbólica (MuScriptor-Small-GGUF).
- Alineación forzada de texto y audio con marcas temporales (Qwen3-ForcedAligner, 0,6 mil millones de parámetros).
- Separación de fuentes en pistas, incluyendo voces, batería y bajo (htdemucs, htdemucs-6s, mel-band-roformer).
- Modelos de audio y voz adicionales de Zyphra (ZONOS3-Mini) y Reson8 (Rumble-2-Flash), con capacidades concretas no detalladas en la información disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Producción musical asistida: usar `ACE-Music-V1-Flash-GGUF` para generar borradores musicales a partir de indicaciones textuales dentro de un flujo de trabajo de estación de audio, revisando después la licencia comunitaria y su política de uso aceptable antes de publicar.
- Diseño de sonido para videojuegos y audiovisual: `MOSS-SoundEffect-v2-GGUF` permite sintetizar efectos de sonido bajo licencia Apache 2.0, lo que facilita su integración comercial en motores y pipelines de postproducción.
- Doblaje y anonimización de voz: `SeedVC-MLX-GGUF` convierte la voz de una grabación a otra voz manteniendo el contenido, útil para prototipos de doblaje o para ocultar la identidad del hablante; hay que tener en cuenta su licencia GPL-3.0.
- Restauración de archivos históricos: `Apollo-GGUF` sirve para limpiar grabaciones degradadas o con ruido antes de su archivo o publicación, con la condición de compartir igual bajo CC BY-SA 4.0.
- Transcripción musical y musicología: `MuScriptor-Small-GGUF` convierte grabaciones en notación simbólica para análisis o edición posterior; su licencia CC BY-NC 4.0 restringe el uso a ámbitos no comerciales.
- Subtitulado y sincronización: `Qwen3-ForcedAligner` (0,6B) alinea transcripciones con el audio para generar subtítulos con marcas temporales precisas, bajo licencia Apache 2.0.
- Separación de pistas para remezclas y karaoke: `htdemucs`, `htdemucs-6s` y `mel-band-roformer` permiten aislar voces e instrumentos con licencia MIT, aptos para uso comercial.
- Integración en aplicaciones de escritorio: al estar en GGUF y pensados para `audio.cpp`, los modelos se pueden empaquetar en aplicaciones locales sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de cada carpeta; el único tamaño explícito es el de `Qwen3-ForcedAligner`, con 0,6 mil millones de parámetros, que en GGUF cuantizado debería ocupar del orden de cientos de megabytes, aunque no se confirma en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; los modelos pequeños como el alineador de 0,6B son candidatos razonables, pero no hay datos confirmados.
- Opciones de despliegue: `audio.cpp` (librería declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio agrupa modelos de categorías distintas (generación musical, separación de fuentes, conversión de voz, alineación) y la información proporcionada no incluye métricas ni alternativas comparables.

## Limitaciones y advertencias

- Licencias heterogéneas: cada carpeta mantiene la licencia de su modelo original. `MuScriptor-Small-GGUF` es CC BY-NC 4.0 (no comercial), `SeedVC-MLX-GGUF` es GPL-3.0, `Apollo-GGUF` es CC BY-SA 4.0 y `ACE-Music-V1-Flash-GGUF` se rige por la ACE Music v1 Flash Community License, que incluye política de uso aceptable y términos comerciales propios.
- Antes de usar ACE Music hay que leer su `LICENSE` y su Acceptable Use Policy; algunos modelos del repositorio no permiten uso comercial.
- El repositorio no es un modelo único: no tiene pipeline, idiomas ni parámetros globales definidos, y las descargas y likes registrados son cero en el momento de la consulta.
- No hay información sobre sesgos, riesgo de alucinación, límites de contexto ni calidad de las conversiones GGUF.
- Al tratarse de copias sin modificar de conversiones de terceros, la reproducibilidad y el soporte dependen de los repositorios originales (`audio-cpp`, `cstr`, `AtomicChat`, `ggml-org`).
- Fecha de creación registrada: 2026-12-18; el repositorio es muy reciente y no hay historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Imaginare/Metron-Models
- Licencia y README del repositorio: https://huggingface.co/Imaginare/Metron-Models/blob/main/README.md
- ACE-Music-V1-Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- ACE Music (TimeDomain): https://acemusic.ai
- MOSS-SoundEffect-v2.0: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- seed-vc: https://github.com/Plachtaa/seed-vc
- SeedVC-MLX: https://huggingface.co/mlx-community/SeedVC-MLX
- Apollo: https://huggingface.co/JusperLee/Apollo
- muscriptor-small: https://huggingface.co/MuScriptor/muscriptor-small
- Qwen3-ForcedAligner-0.6B: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- ZONOS3-Mini: https://huggingface.co/Zyphra/ZONOS3-Mini
- Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- demucs: https://github.com/facebookresearch/demucs
- melbandroformer: https://huggingface.co/KimberleyJSN/melbandroformer
- Conversiones GGUF de audio-cpp: https://huggingface.co/audio-cpp/audio.cpp-gguf
- Conversión GGUF de ACE-Music-V1-Flash: https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF
- Conversión GGUF de htdemucs: https://huggingface.co/cstr/htdemucs-GGUF
- Conversión GGUF de mel-band-roformer: https://huggingface.co/cstr/mel-band-roformer-vocals-GGUF
- Conversión GGUF de ZONOS3-Mini (AtomicChat): https://huggingface.co/AtomicChat/ZONOS3-Mini-GGUF
- Conversión GGUF de ZONOS3-Mini (ggml-org): https://huggingface.co/ggml-org/ZONOS3-Mini-GGUF
- Conversión GGUF de Rumble-2-Flash: https://huggingface.co/AtomicChat/Rumble-2-Flash-GGUF
- audio.cpp: https://github.com/0xShug0/audio.cpp
