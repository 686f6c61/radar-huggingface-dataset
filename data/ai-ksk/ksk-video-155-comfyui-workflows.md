# AI-KSK/ksk-video-155-comfyui-workflows

## Resumen

AI-KSK/ksk-video-155-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) de ComfyUI exportados en formato JSON, publicados como material complementario del episodio 155 del canal AI-KSK. Los ficheros orquestan modelos de generación de vídeo de la familia LTX-2 (texto a vídeo e imagen a vídeo) con control de cámara, junto con utilidades de segmentación, traducción y TTS para el doblaje de los vídeos generados. El repositorio no contiene pesos de modelo: el tamaño del repo es de 0,0 GB y no se declaran parámetros, arquitectura ni contexto.

El interés del material es práctico: proporciona grafos listos para importar en ComfyUI que cubren tanto la ruta estándar (FP8) como la ruta NVFP4 de LTX-2, además de variantes para composición de primer y último fotograma con dos o tres imágenes. También incluye manifiestos de segmentos y flujos de fusión (`merge_segments`) para japonés, coreano, portugués y español, lo que permite construir un pipeline de localización de vídeo sobre las generaciones.

Dado que se trata de un artefacto de tutorial y no de un modelo empaquetado, esta ficha documenta el repositorio como lo que es: un conjunto de plantillas de ComfyUI que dependen de que los modelos referenciados (LTX-2 y sus LoRA de control de cámara) estén instalados en el entorno del usuario. No hay información sobre licencia del contenido ni sobre los modelos subyacentes en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows ComfyUI en JSON; no contiene modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y NVFP4 (referenciados en los nombres de los workflows para los modelos LTX-2 subyacentes) |
| Idiomas soportados | no disponible para el repositorio; los workflows de segmentación y TTS cubren japones, coreano, portugues y espanol |
| Licencia | no disponible |
| Formato de pesos | no aplica; los ficheros son JSON de ComfyUI (no hay safetensors ni GGUF en el repo) |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento que describir: el repositorio contiene 26 ficheros JSON de grafos de ComfyUI y tres imágenes de portada. Los grafos orquestan modelos LTX-2 (texto a vídeo e imagen a vídeo) con adaptadores LoRA de control de cámara, en variantes FP8 y NVFP4, y en versiones destiladas y no destiladas. La model card menciona siete LoRA de control de cámara del ecosistema LTX-2, aunque no se detallan sus características técnicas.

La parte de postproducción incluye flujos de segmentación a partir de subtítulos SRT (`source_segments_from_srt.json`) o de texto fuente de traducción, manifiestos de segmentos por idioma, ficheros de segmentos traducidos y colas de TTS pendientes. No se especifica qué motor de TTS ni qué modelo de traducción se usan en esos grafos.

## Capacidades

- Generación de vídeo a partir de texto (T2V) mediante LTX-2 con control de cámara, en variante FP8 y NVFP4.
- Generación de vídeo a partir de imagen (I2V) con control de cámara, en variante FP8 y NVFP4.
- Composición de primer y último fotograma con dos o tres imágenes de entrada.
- Segmentación de guiones a partir de subtítulos SRT o de texto fuente de traducción.
- Fusión de segmentos de vídeo (`merge_segments`) con variantes por idioma.
- Generación de colas de TTS pendientes para japonés, coreano, portugués y español.
- No incluye tool calling, razonamiento multi-paso ni capacidades de agente: es un conjunto de grafos de inferencia de difusión de vídeo.

## Casos de uso

- Prototipado de vídeo generativo con control de cámara: importar los grafos `非蒸馏高质量LXT2镜头控制文生视频.json` o `NVFP4非蒸馏高质量LXT2镜头控制文生视频.json` en ComfyUI para producir clips con movimientos de cámara definidos por los LoRA de LTX-2, útil para equipos que quieren evaluar la calidad del control de cámara sin escribir el grafo desde cero.
- Animación de imágenes fijas con transición controlada: usar los grafos de primer y último fotograma (`LTX 2图_3图首尾帧.json`) para interpolar entre dos imágenes clave, por ejemplo en storyboards o animáticas publicitarias.
- Doblaje automatizado de vídeo generado: encadenar `source_segments_from_srt.json`, los manifiestos por idioma y `tts_pending_*.json` para producir pistas de voz en japonés, coreano, portugués o español a partir de los subtítulos del vídeo original.
- Localización de contenido a cuatro idiomas: los flujos `merge_segments_<idioma>.json` permiten recomponer el vídeo con los segmentos traducidos y las pistas TTS correspondientes, lo que sirve como base para pipelines de distribución multilingüe.
- Comparativa de precisión FP8 frente a NVFP4: los pares de grafos equivalentes en ambas rutas permiten medir en el mismo entorno la diferencia de calidad y de velocidad entre las dos cuantizaciones sobre hardware Blackwell.
- Formación y documentación interna: los JSON sirven como referencia reproducible para enseñar a un equipo cómo se estructura un pipeline de vídeo generativo con segmentación, traducción y TTS en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica al repositorio en sí (0,0 GB, solo JSON); los requisitos dependen de los modelos LTX-2 que se carguen en ComfyUI.
- La ruta NVFP4 requiere hardware con soporte para FP4 (GPU Blackwell, por ejemplo serie RTX 50 o B200); la ruta FP8 es la opción para GPU Ada y Hopper (RTX 4090, L40S, H100).
- VRAM concreta para inferencia de LTX-2: no disponible en la información proporcionada.
- Despliegue: ComfyUI como entorno de ejecución de los grafos; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y la información proporcionada no incluye datos de otros conjuntos de workflows comparables.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni código de inferencia; sin los modelos LTX-2 y los LoRA de control de cámara instalados en el entorno, los grafos no se ejecutan.
- Licencia no declarada: no hay información sobre condiciones de uso comercial del repositorio ni de los modelos a los que hace referencia.
- Los enlaces a RunningHub incluyen códigos de referido del autor y el propio autor declara que puede recibir una compensación; conviene tenerlo en cuenta antes de usarlos.
- La model card incluye enlaces de afiliado a 88API y avisos de monetización que no forman parte del contenido técnico.
- Los ficheros `translated_segments.json` aparecen repetidos cinco veces en la tabla de workflows con el mismo nombre, lo que sugiere versiones por idioma no diferenciadas en el listado; puede requerir revisión manual al importarlos.
- El repositorio se declara como tutorial y no como producto empaquetado; no hay garantías de mantenimiento ni de compatibilidad con versiones futuras de ComfyUI o de los nodos personalizados que referencian.
- No se especifican sesgos, tasas de alucinación ni limitaciones idiomáticas del contenido generado, porque dependen de los modelos LTX-2 subyacentes, no documentados aquí.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-155-comfyui-workflows
- Vídeo en YouTube: https://youtu.be/DJRhC6IdZVM
- Vídeo en Bilibili: https://www.bilibili.com/video/BV1vfrNBkEHc/
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-155-comfyui-workflows
- Civitai, workflow LTX-2 de primer y último fotograma con 2 o 3 imágenes: https://civitai.com/models/3064827
- Civitai, workflow LTX-2 de control de cámara I2V (FP8): https://civitai.com/models/3064829
- Civitai, workflow LTX-2 de control de cámara T2V (FP8): https://civitai.com/models/3064830
- Civitai, workflow LTX-2 de control de cámara I2V (NVFP4): https://civitai.com/models/3064831
- RunningHub, T2V con control de cámara LXT2 no destilado: https://www.runninghub.ai/post/2072999305289703424?inviteCode=rh-v1111
- RunningHub, I2V con control de cámara LXT2 no destilado: https://www.runninghub.ai/post/2072999302605348864?inviteCode=rh-v1111
- RunningHub, LTX-2 primer y último fotograma con 2 o 3 imágenes: https://www.runninghub.ai/post/2072999305893683200?inviteCode=rh-v1111
- RunningHub, T2V con control de cámara LXT2 NVFP4: https://www.runninghub.ai/post/2072999304773804032?inviteCode=rh-v1111
- RunningHub, I2V con control de cámara LXT2 NVFP4: https://www.runninghub.ai/post/2072999304224350208?inviteCode=rh-v1111
- RunningHub, LTX-2 primer y último fotograma NVFP4: https://www.runninghub.ai/post/2072999303528095744?inviteCode=rh-v1111
