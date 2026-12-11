# AI-KSK/ksk-video-186-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-186-comfyui-workflows` no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como companion del episodio 186 del canal AI-KSK. El contenido principal son ficheros JSON que orquestan nodos de ComfyUI para tareas de generacion y postprocesado de video, incluyendo un workflow de video guiado por esqueleto basado en la combinacion de los modelos VACE y SkyReels V3 R2V, y varios workflows auxiliares de segmentacion, traduccion y TTS multilingue (japones, coreano, portugues y espanol).

El repositorio no contiene pesos de ningun modelo: los workflows referencian modelos que deben existir previamente en el entorno del usuario. Por tanto, no hay arquitectura, numero de parametros, contexto ni licencia de modelo que reportar. El tamano del repo es de 0.0 GB y las descargas y likes registrados son 0, lo que es coherente con un paquete de ficheros de configuracion de un tutorial.

Su relevancia es practica y acotada: sirve como material reproducible para quienes siguen el tutorial del episodio, permitiendo reconstruir pipelines de generacion de video con consistencia de personaje y fondo, y pipelines de localizacion de audio/subtitulos. Cualquier evaluacion como modelo de lenguaje o vision debe descartarse: la ficha describe el artefacto tal como es.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; son workflows JSON de ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible como modelo; los workflows incluyen variantes para japones, coreano, portugues y espanol |
| Licencia | no disponible |
| Formato de pesos | no aplica; el repo contiene ficheros `.json` de workflows de ComfyUI |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-11-15 |
| Ultima actualizacion | 2026-12-10 |
| Autor | AI-KSK |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni pesos; contiene 21 ficheros JSON de workflows de ComfyUI, dos imagenes de portada y enlaces externos. El workflow principal, `VACE_Skyreels_V3_R2V_Merge骨骼引导视频.json`, describe un grafo de nodos que combina VACE (modelo de control y edicion de video) con SkyReels V3 R2V (reference-to-video) para generar video guiado por esqueleto. Los demas ficheros son utilidades de segmentacion (`merge_segments*.json`, `segment_manifest_*.json`, `source_segments_from_srt_sorted.json`), traduccion (`translated_segments*.json`) y cola de sintesis de voz (`tts_pending_*.json`).

No se dispone de informacion sobre los datos de entrenamiento, el proceso de alineacion ni innovaciones tecnicas de los modelos subyacentes, porque el autor no los documenta en este repositorio; solo se indica que son workflows de tutorial y no productos empaquetados.

## Capacidades

- Generacion de video guiado por esqueleto mediante la combinacion VACE + SkyReels V3 R2V, con enfasis declarado en consistencia de personaje, estabilidad de fondo y seguimiento de movimiento.
- Segmentacion de video y union de segmentos (`merge_segments.json` y variantes por idioma).
- Generacion de manifiestos de segmentos para japones, coreano, portugues y espanol.
- Extraccion y ordenacion de segmentos a partir de subtitulos SRT (`source_segments_from_srt_sorted.json`).
- Flujo de traduccion de segmentos con multiples ficheros `translated_segments*.json`.
- Preparacion de colas de sintesis de voz (TTS) por idioma (`tts_pending_*.json`).
- Reproducibilidad declarada al 100 % en RunningHub, segun la model card.
- No incluye tool calling, razonamiento multi-paso, vision ni capacidades de agente propias; esas dependen de los modelos que se carguen en ComfyUI.

## Casos de uso

- Reproduccion del tutorial del episodio 186: cargar los JSON en ComfyUI y ejecutar el pipeline de video guiado por esqueleto para verificar el resultado mostrado en el video de YouTube.
- Generacion de video con personaje consistente: usar `VACE_Skyreels_V3_R2V_Merge骨骼引导视频.json` para producir clips donde el sujeto mantiene identidad y el fondo permanece estable entre tomas.
- Localizacion de contenido audiovisual al espanol: emplear `merge_segments_spanish.json`, `segment_manifest_spanish.json` y `tts_pending_spanish.json` para segmentar, traducir y preparar el doblaje de un video.
- Doblaje multilingue (japones, coreano, portugues): reutilizar las variantes de segmentacion y TTS ya incluidas para producir versiones en esos idiomas a partir del mismo material fuente.
- Postproduccion basada en subtitulos: extraer segmentos desde un SRT con `source_segments_from_srt_sorted.json` y reconstruir el video sincronizado con `merge_segments.json`.
- Prototipado de pipelines de video en ComfyUI: usar los grafos como plantilla para experimentar con VACE y SkyReels V3 R2V antes de invertir en infraestructura propia.
- Docencia y formacion: emplear los workflows como ejemplo didactico de orquestacion de nodos en ComfyUI para generacion y localizacion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende enteramente de los modelos que se carguen en ComfyUI (VACE, SkyReels V3 R2V y los modelos de TTS/traduccion), no del repositorio en si.
- GPU recomendadas: no disponible en la informacion proporcionada. Para pipelines de video en ComfyUI suele requerirse GPU dedicada con VRAM suficiente para los modelos subyacentes; el autor no especifica minimos.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos sobre si los workflows caben en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: ComfyUI como entorno de ejecucion; RunningHub como plataforma en la nube con workflow replicado (enlace con codigo de invitacion del autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-186-comfyui-workflows | Workflows ComfyUI (no modelo) | no aplica | no aplica | no disponible | Hugging Face, ModelScope, Civitai |
| Repositorios oficiales de ComfyUI (ejemplos de workflows) | Workflows ComfyUI | no aplica | no aplica | segun ComfyUI | GitHub |
| Workflows de la comunidad en Civitai | Workflows ComfyUI | no aplica | no aplica | variable por autor | Civitai |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a la naturaleza del artefacto y su canal de distribucion.

## Limitaciones y advertencias

- No es un modelo: no puede evaluarse con MMLU, HumanEval, GSM8K ni metricas similares; los workflows dependen de modelos externos.
- Los JSON referencian modelos que deben existir en el entorno; sin ellos, los workflows no se ejecutan.
- El autor declara explicitamente que son workflows de tutorial, no productos empaquetados, y que no esta afiliado a los autores de los modelos ni a RunningHub.
- Los enlaces a RunningHub incluyen codigo de invitacion del autor; el uso puede beneficiarle economicamente.
- El README incluye un enlace de afiliado a 88API con divulgacion de comision.
- No hay licencia declarada en la informacion disponible, lo que impide confirmar condiciones de uso comercial o redistribucion.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma de los modelos subyacentes; esos riesgos deben evaluarse en los modelos que se carguen (VACE, SkyReels V3 R2V, TTS, traduccion).
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.
- Fechas de creacion y actualizacion (2026) posteriores a la fecha habitual de referencia; verificar vigencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-186-comfyui-workflows
- Tutorial en YouTube: https://youtu.be/sjANLBQP-G8
- Video en Bilibili: https://www.bilibili.com/video/BV1zTfABHEkr/
- RunningHub (workflow, con codigo de invitacion): https://www.runninghub.ai/post/2072999234833784832?inviteCode=rh-v1111
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-186-comfyui-workflows
- Mirror en Civitai: https://civitai.com/models/3066027
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
