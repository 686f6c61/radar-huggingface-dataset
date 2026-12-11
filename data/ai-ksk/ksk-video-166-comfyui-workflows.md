# AI-KSK/ksk-video-166-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-166-comfyui-workflows` no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados por el canal AI-KSK como material complementario del episodio 166 de su serie de tutoriales. Los archivos JSON incluidos orquestan dos modelos distintos: Qwen3-TTS, para síntesis de voz con clonación de timbre y diálogo multiparlante, y LTX-2, para animación con sincronización labial (lip-sync) sobre una imagen fija de personaje.

El repositorio tiene un tamaño de 0,0 GB, sin descargas ni likes registrados en el momento de la consulta, y no declara licencia, idiomas ni pipeline. Su valor es exclusivamente práctico: sirve como plantilla reproducible para quien quiera montar un pipeline de generación de vídeo con voz sintética en ComfyUI, no como artefacto de pesos entrenados.

Es relevante ahora porque documenta un flujo de trabajo completo de TTS a vídeo con modelos abiertos recientes (Qwen3-TTS y LTX-2) y porque incluye variantes de segmentación y fusión de audio para japonés, coreano, portugués y español, lo que facilita su adaptación a producciones multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows JSON, no contiene pesos) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible en el repo; los workflows incluyen variantes para japonés, coreano, portugués y español |
| Licencia | no disponible |
| Formato de pesos | no aplica; los archivos son JSON de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no contiene ningún modelo entrenado ni pesos. Se compone de 23 archivos JSON que describen grafos de nodos de ComfyUI. Los flujos principales son cuatro: diseño de voz con timbres predefinidos y personalizados, clonación de timbre con Qwen3-TTS, diálogo multiparlante con Qwen3-TTS y sincronización labial con LTX-2. El resto de archivos son utilidades de segmentación y fusión de audio (`merge_segments`, `segment_manifest`, `tts_pending`) con variantes por idioma.

Según la model card, el flujo de Qwen3-TTS en modo normal generó 2 minutos y 47 segundos de audio en 2 minutos y 25 segundos de cómputo, es decir, una velocidad superior a tiempo real. El flujo de LTX-2 toma el audio final y una imagen fija del personaje para verificar pausas y cierre de labios. No se documentan detalles de entrenamiento, datasets ni técnicas de alineación, porque el repositorio no entrena nada: solo encadena modelos de terceros.

## Capacidades

- Síntesis de voz (TTS) mediante Qwen3-TTS con timbres predefinidos y diseño de voz personalizado.
- Clonación de timbre a partir de una referencia de audio de aproximadamente 3 segundos, según el título del episodio.
- Diálogo multiparlante: asignación de líneas de guion a distintos hablantes antes de ejecutar la síntesis.
- Sincronización labial sobre imagen fija mediante LTX-2, con comprobación de pausas y cierre de boca.
- Segmentación y fusión de audio multilingüe: pipelines específicos para japonés, coreano, portugués y español, además del flujo base.
- Conversión de subtítulos SRT a segmentos ordenados (`source_segments_from_srt_sorted`).
- Generación de vídeo de una sola toma a partir de audio y personaje, orientada a producción de contenido narrado.

## Casos de uso

- Producción de vídeos narrados con personaje animado: el flujo encadena TTS y LTX-2 para obtener un clip con voz y lip-sync a partir de un guion y una imagen, sin salir de ComfyUI.
- Doblaje multilingüe de contenido existente: los workflows `merge_segments_spanish`, `_japanese`, `_korean` y `_portuguese` permiten segmentar un SRT, sintetizar cada segmento en el idioma destino y volver a fusionar el audio.
- Creación de locuciones con voz clonada: el flujo de clonación de Qwen3-TTS permite generar narración con un timbre de referencia de pocos segundos, útil para series con voz de marca consistente.
- Podcasts y audiolibros multiparlante: el flujo de diálogo asigna líneas a hablantes distintos y genera una pista única con turnos de voz diferenciados.
- Prototipado rápido de escenas para animación: el flujo de LTX-2 sirve para validar timing de diálogo y sincronía labial antes de una producción más costosa.
- Automatización de contenido para redes: al superar el tiempo real (2:47 de audio en 2:25), el pipeline es viable para generar lotes de clips cortos en una sola GPU de consumo.
- Docencia y divulgación técnica: los JSON sirven como plantilla editable para enseñar composición de pipelines multimodales en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el de la model card: 2 minutos y 47 segundos de audio generados en 2 minutos y 25 segundos con Qwen3-TTS en modo normal, sin especificar el hardware empleado.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos que carguen los nodos (Qwen3-TTS y LTX-2), no del repositorio en sí.
- GPU recomendadas: no disponible. La model card no indica el hardware usado en la demostración.
- GPU de consumo: no confirmado; el hecho de que el flujo se ejecute en ComfyUI sugiere viabilidad en GPUs de consumo con VRAM suficiente para LTX-2, pero no hay dato oficial.
- Despliegue: ComfyUI es el único entorno soportado; los workflows requieren que los modelos referenciados existan en el entorno local.
- Latencia y throughput: superior a tiempo real en TTS (ratio aproximado de 1,15x según el dato de la model card); sin datos para LTX-2.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, por lo que no procede compararlo con modelos de la misma categoría. Como referencia de los componentes que orquesta, la model card menciona Qwen3-TTS e IndexTTS2 como alternativas de TTS abierto, y LTX-2 como modelo de vídeo, pero no se aportan datos comparativos de parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni configuración de inferencia; es un conjunto de workflows de tutorial.
- Los JSON referencian modelos que deben existir previamente en el entorno de ComfyUI; sin ellos los flujos no se ejecutan.
- Sin licencia declarada: no se puede asumir permiso de uso comercial sobre los archivos del repositorio.
- Los enlaces a RunningHub y 88API incluyen códigos de referido del autor; el propio autor declara que puede recibir una compensación.
- El repositorio no está afiliado a los autores de Qwen3-TTS ni de LTX-2, según sus propias notas.
- Calidad y sesgos del TTS y del lip-sync dependen de los modelos subyacentes, no de este repositorio; no se documentan evaluaciones de fidelidad de clonación ni de sincronía.
- Fecha de creación futura (2026-11-15) en los metadatos de Hugging Face, lo que conviene verificar antes de citar el recurso.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-166-comfyui-workflows
- Vídeo en YouTube: https://youtu.be/iHM2VOtUAZ0
- Vídeo en Bilibili: https://www.bilibili.com/video/BV132zxBsEAX/
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-166-comfyui-workflows
- Civitai, Qwen3-TTS Voice Reference and Synthesis: https://civitai.com/models/3068285
- Civitai, Qwen3-TTS Multi-Speaker Dialogue: https://civitai.com/models/3068288
- RunningHub, clonación de voz Qwen3-TTS: https://www.runninghub.ai/post/2072999281348616192?inviteCode=rh-v1111
- RunningHub, diálogo multiparlante Qwen3-TTS: https://www.runninghub.ai/post/2072999281814183936?inviteCode=rh-v1111
- RunningHub, timbres predefinidos y diseño de voz: https://www.runninghub.ai/post/2072999280904019968?inviteCode=rh-v1111
- RunningHub, lip-sync con LTX-2: https://www.runninghub.ai/post/2072999289884024832?inviteCode=rh-v1111
