# AI-KSK/ksk-video-157-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA en el sentido habitual (pesos, arquitectura y tokenizador), sino una coleccion de workflows de ComfyUI publicados por AI-KSK como material complementario del episodio 157 de su serie de tutoriales en video. Los ficheros JSON describen grafos de nodos para ComfyUI que orquestan modelos de terceros, principalmente Wan 2.1 FLF2V (first-last frame to video) y un LoRA de edicion de imagen para control de camara multiangulo, junto con utilidades de segmentacion, traduccion y TTS.

El problema que aborda es practico: encadenar segmentos cortos de video generado (33 fotogramas por segmento Wan 2.1 FLF2V) compartiendo la imagen final de un segmento como imagen inicial del siguiente, de modo que la union sea estable y sin saltos. Incluye ademas variantes de los scripts de fusion de segmentos para japones, coreano, portugues y espanol, y manifiestos de segmentos para pipelines de doblaje o subtitulado.

Es relevante unicamente como material didactico reproducible: no hay pesos, no hay model card tecnica del modelo subyacente y no se declaran licencia ni idiomas. Cualquier evaluacion de capacidades debe hacerse sobre Wan 2.1 y el LoRA referenciado, no sobre este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de workflows ComfyUI en JSON; no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (depende de los modelos referenciados en cada workflow) |
| Idiomas soportados | no disponible (los workflows incluyen variantes de scripts para japones, coreano, portugues y espanol) |
| Licencia | no disponible |
| Formato de pesos | no aplica; ficheros `.json` de workflow ComfyUI |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento propios. El repositorio es una coleccion de 22 ficheros JSON de workflow para ComfyUI, mas una imagen de portada. Los workflows se apoyan en modelos externos que deben existir en el entorno de ejecucion: Wan 2.1 FLF2V para generacion de video entre dos imagenes clave, y un LoRA de edicion de imagen etiquetado como "2511" para control de camara multiangulo mediante nodos deslizantes.

La innovacion tecnica descrita es de orquestacion, no de modelado: segmentos de 33 fotogramas con solapamiento de imagen final/inicial entre segmentos consecutivos, y un procedimiento de "scrub" de la silueta en cada union para verificar la continuidad. Los ficheros `merge_segments*.json` y `segment_manifest*.json` gestionan la concatenacion y la traduccion de segmentos de audio/texto por idioma, y `source_segments_from_srt.json` permite partir de subtitulos SRT como fuente.

## Capacidades

- Generacion de video corto encadenado mediante Wan 2.1 FLF2V (interpolacion entre imagen inicial y final).
- Control de camara multiangulo mediante sliders y LoRA de edicion de imagen (workflow "可视化多角度摄像头控制2511").
- Fusion de segmentos de video con continuidad entre uniones.
- Segmentacion a partir de subtitulos SRT o de texto fuente de traduccion.
- Generacion de manifiestos de segmentos y estados TTS pendientes para japones, coreano, portugues y espanol.
- Traduccion de segmentos (ficheros `translated_segments.json`).
- No incluye tool calling, agentes, vision propia ni modo de razonamiento: son capacidades de los modelos subyacentes, no de este repositorio.

## Casos de uso

- Produccion de clips multiangulo de un mismo sujeto: se usa el workflow de control de camara con sliders para generar vistas vecinas coherentes y se revisa la silueta en cada union antes de exportar.
- Videos largos a partir de segmentos cortos: se encadenan segmentos Wan 2.1 FLF2V de 33 fotogramas compartiendo la imagen final como inicial del siguiente, evitando cortes visibles en el montaje.
- Doblaje multilingue de un video: se parte de `source_segments_from_srt.json`, se generan `translated_segments.json` por idioma y se alimentan los `tts_pending_*.json` para sintesis de voz en japones, coreano, portugues o espanol.
- Reconstruccion de tutoriales de la serie AI-KSK: los workflows sirven como referencia reproducible para quienes siguen el episodio 157 en YouTube o Bilibili.
- Prototipado de pipelines de video generativo en ComfyUI: los JSON se pueden importar y adaptar como plantilla para experimentar con FLF2V y LoRA de camara.
- Verificacion de continuidad en postproduccion: el flujo de "scrub" de silueta en cada union permite detectar desalineaciones antes de renderizar el video final.
- Integracion en entornos con modelos preinstalados: util para equipos que ya tienen Wan 2.1 y el LoRA en su servidor ComfyUI y solo necesitan la topologia de nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (depende de Wan 2.1 FLF2V y del LoRA de edicion de imagen, no cuantificados en la informacion).
- GPU recomendadas: no disponible.
- Viabilidad en GPU consumer: no disponible.
- Opciones de despliegue: ComfyUI (entorno nativo de los workflows); el resto de runners no aplica porque no hay pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI-KSK/ksk-video-157-comfyui-workflows | Workflows ComfyUI | 22 JSON de video, fusion, traduccion y TTS | no disponible | Hugging Face, ModelScope, Civitai |
| Sunjian520/ksk-video-157-comfyui-workflows | Espejo de workflows | Mismo conjunto en ModelScope | no disponible | ModelScope |
| Civitai 3066016 / 3066018 | Espejo de workflows | Workflows Wan 2.1 FLF2V y control de camara | no disponible | Civitai |

No se dispone de modelos comparables en la misma categoria porque el repositorio no es un modelo entrenado.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni configuracion de inferencia; no se puede cargar con `transformers`, `vLLM` ni `llama.cpp`.
- Los workflows referencian modelos que deben existir en el entorno; si faltan Wan 2.1, el LoRA o los nodos personalizados, los grafos no se ejecutan.
- Licencia no declarada: no hay base explicita para uso comercial de los JSON ni de los modelos referenciados; hay que verificar las licencias de Wan 2.1 y del LoRA por separado.
- Contiene enlaces de afiliado (RunningHub, 88API) y promocion comercial; no son parte tecnica del workflow.
- El autor declara explicitamente que son "tutorial workflows, not packaged products" y que no esta afiliado a los autores de los modelos ni a RunningHub.
- Sin datos de sesgo, alucinacion o robustez porque no hay modelo propio que evaluar.
- Los scripts de fusion y manifiestos estan pensados para japones, coreano, portugues y espanol; no se declara cobertura de otros idiomas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-157-comfyui-workflows
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-157-comfyui-workflows
- Civitai (Wan2.1 flf2v): https://civitai.com/models/3066016
- Civitai (control de camara 2511): https://civitai.com/models/3066018
- Video original en YouTube: https://youtu.be/Qdr9GWVfows
- Video original en Bilibili: https://www.bilibili.com/video/BV1S4r5BxE4G/
- RunningHub (control de camara 2511): https://www.runninghub.ai/post/2072999294833303552?inviteCode=rh-v1111
- RunningHub (Wan2.1 flf2v): https://www.runninghub.ai/post/2072999294359347200?inviteCode=rh-v1111
- RunningHub (post 1): https://www.runninghub.cn/post/2010974579350577153/?inviteCode=rh-v1111
- RunningHub (post 2): https://www.runninghub.cn/post/2011044989047939074/?inviteCode=rh-v1111
- Recursos del video: https://pan.quark.cn/s/20c6f6f8d87b
- 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
