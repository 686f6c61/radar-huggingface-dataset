# AI-KSK/moss-image-wash-flux-4k-325

## Resumen

AI-KSK/moss-image-wash-flux-4k-325 no es un modelo de IA en sentido estricto, sino un repositorio de workflows de ComfyUI publicado por el usuario AI-KSK dentro de su serie de episodios "AI-KSK Video". Concretamente, el episodio 325 empaqueta un grafo de 35 nodos para una tarea de "image wash" (limpieza y restauracion de imagenes) combinando un modelo MOSS-Image con FLUX 3 Image Klein y una etapa de reescalado 4K.

El repositorio no redistribuye pesos: los grafos referencian por nombre exacto de fichero modelos de terceros como `moss_image_sft_int8_convrot.safetensors`, `flux3_image_klein_sd_int8_convrot.safetensors`, `flux2-vae.safetensors`, `RealESRGAN_x4plus.pth`, `qwen3.5_9b_bf16.safetensors` y `qwen3vl_4b_int8_convrot.safetensors`. El tamano del repo es de 0,0 GB, lo que confirma que solo contiene el JSON del workflow y una imagen de portada.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline image-to-image concreto (limpieza de imagen, upscale y restauracion) para usuarios de ComfyUI, pero no aporta arquitectura, entrenamiento ni benchmarks propios. La licencia del repositorio se declara Apache-2.0 en la model card, aunque el campo de licencia de Hugging Face figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de workflow ComfyUI (grafo de 35 nodos) sobre modelos FLUX y MOSS-Image de terceros |
| Parametros totales | No disponible (no se redistribuyen pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los grafos referencian variantes `int8_convrot` y `bf16` de los modelos de terceros |
| Idiomas soportados | Ingles (`en` en los tags) |
| Licencia | Apache-2.0 para los contenidos del repositorio (grafos y notas); los modelos referenciados se rigen por sus propias licencias |
| Formato de pesos | No se incluyen pesos; el workflow es un JSON de ComfyUI y los modelos referenciados son `.safetensors` y `.pth` |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento propios que describir: el autor declara explicitamente que no ha entrenado los modelos, no redistribuye sus pesos y no reclama autoria sobre ellos. Lo que aporta el repositorio es el cableado del grafo, los ajustes y el registro de lo que fallo.

El grafo parseado contiene 35 nodos, con la siguiente composicion: `CLIPTextEncode` x3, `UNETLoader` x2, `VAELoader` x2, `PreviewImage` x2, `KSampler` x2 y `VAEDecode` x2. La estructura corresponde a un pipeline image-to-image con dos etapas de muestreo (dos `KSampler` y dos `UNETLoader`), dos decodificaciones VAE y una etapa dedicada de upscale/restauracion apoyada en `RealESRGAN_x4plus.pth`. Los modelos auxiliares `qwen3.5_9b_bf16.safetensors` y `qwen3vl_4b_int8_convrot.safetensors` aparecen referenciados por nombre, presumiblemente como encoders de texto o vision-lenguaje dentro del grafo.

El unico fichero de workflow es `洗图最终 (4).json` (nombre en chino que se traduce aproximadamente como "lavado de imagen final"), con 35 nodos. Se conserva tal cual se exporto, sin reconstruccion ni limpieza del layout original.

## Capacidades

- Generacion de imagen image-to-image a partir de una o mas imagenes fijas y prompts de texto.
- Limpieza y restauracion de imagen ("image wash") mediante el modelo MOSS-Image referenciado.
- Etapa de upscale/restauracion 4K apoyada en RealESRGAN x4plus.
- Salida en PNG.
- Nodos de previsualizacion intermedios (`PreviewImage` x2) para inspeccionar resultados antes de lanzar renders largos.
- Ejecucion por etapas encadenadas, de modo que se puede relanzar solo la etapa que falla.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni video.

## Casos de uso

- Limpieza de imagenes generadas o escaneadas: el grafo aplica una pasada de MOSS-Image para eliminar artefactos y ruido antes de la etapa de upscale, lo que resulta util en flujos de post-procesado de imagenes sinteticas.
- Restauracion y reescalado a 4K: la combinacion de FLUX 3 Image Klein con RealESRGAN x4plus permite llevar imagenes de baja resolucion a 4K manteniendo detalle, un caso tipico para material de archivo o fotografia antigua.
- Reproduccion de un pipeline concreto en ComfyUI: al incluir el JSON exportado con 35 nodos y los nombres exactos de los pesos, sirve como plantilla reproducible para equipos que quieran replicar la misma configuracion.
- Base para experimentacion con modelos FLUX y MOSS-Image: los usuarios pueden sustituir los loaders por sus propias variantes cuantizadas (por ejemplo, cambiar `int8_convrot` por `bf16`) y comparar resultados manteniendo el resto del grafo.
- Integracion en flujos de produccion de contenido visual: al ser un workflow de ComfyUI, puede automatizarse mediante la API de ComfyUI para procesar lotes de imagenes en un pipeline de publicacion.
- Depuracion de fallos en cadenas de nodos: la estructura encadenada con previews intermedios facilita aislar que etapa (carga de pesos, muestreo o decodificacion VAE) esta provocando el fallo.
- Referencia de configuracion para la comunidad: el autor deja constancia de los ajustes "incómodos" que realmente se ejecutaron, lo que ayuda a otros a evitar configuraciones que no funcionan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se publica ningun benchmark de tiempo de reloj ("wall-clock") y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, por lo que cualquier cifra sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos de terceros referenciados (FLUX 3 Image Klein, MOSS-Image, Qwen 3.5 9B, Qwen3-VL 4B) y de la resolucion de salida 4K; no se proporcionan cifras.
- GPU recomendadas: no disponible. La model card solo indica que el rendimiento depende de la GPU, la resolucion, el numero de pasos y el offload.
- Cabe en GPU de consumo: no disponible. Los modelos referenciados en variantes `int8_convrot` y `bf16` sugieren requisitos de VRAM elevados, pero no se confirma.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-Easy-Use y rgthree-comfy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Se trata de un repositorio de workflow, no de un modelo, y no se han publicado comparativas con otros workflows o pipelines equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros locales se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo del grafo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no incluye los pesos de los modelos referenciados; el usuario debe obtenerlos por su cuenta y respetar sus licencias individuales.
- La licencia Apache-2.0 declarada en la model card cubre solo los grafos y notas del repositorio, no los modelos de terceros.
- No hay benchmarks ni metricas de calidad publicadas, por lo que no se puede evaluar objetivamente el rendimiento del pipeline.
- El idioma de los tags es ingles, pero el nombre del workflow esta en chino y la documentacion de soporte (tutoriales en Bilibili, bundle en Quark) tambien esta en chino, lo que puede dificultar el uso a hispanohablantes.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision, lo que conviene tener en cuenta al valorar la neutralidad de las recomendaciones.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto porque no aplica a un workflow de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/moss-image-wash-flux-4k-325
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV16WHM6LE5V/
- Tutorial en YouTube: https://www.youtube.com/watch?v=UGZQmF2GuJM
- Bundle en Quark drive: https://pan.quark.cn/s/20e19307e8ef
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/moss-image-wash-flux-4k-325
- Workflow en Civitai (MOSS Image: image cleaning workflow, ComfyUI): https://civitai.com/models/3060748
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
