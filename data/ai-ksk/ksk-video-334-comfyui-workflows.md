# AI-KSK/ksk-video-334-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA en sentido estricto, sino un flujo de trabajo de ComfyUI (un grafo de 272 nodos) publicado por AI-KSK como parte de su serie "Episode 334". El grafo implementa un pipeline de generacion de video de baile de larga duracion construido sobre MiniMax H3, un modelo de referencia-a-video de terceros. El repositorio documenta una ejecucion concreta: la topologia de nodos, los archivos de pesos referenciados y las notas de lo que fallo durante la ejecucion.

La relevancia practica del repositorio es que sirve como plantilla reproducible para quien quiera montar un pipeline de video de baile con coreografia, con una etapa dedicada de upscale y restauracion, y con las conexiones de nodos tal como se ejecutaron, sin limpiar ni reestructurar. No redistribuye pesos de terceros: los grafos los resuelven por nombre de archivo exacto, por lo que el usuario debe disponer de ellos por su cuenta.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes registrados, y su licencia es "other" (los contenidos propios del repositorio se declaran Apache-2.0, mientras que los modelos referenciados quedan bajo sus propias condiciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no define un modelo; es un grafo de ComfyUI sobre MiniMax H3) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos int8, fp16 y fp32, pero no se especifican opciones de cuantizacion del modelo) |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Other (contenidos del repositorio: Apache-2.0; modelos referenciados: condiciones de terceros) |
| Formato de pesos | Safetensors (referenciados, no redistribuidos) |

## Arquitectura y entrenamiento

El repositorio no entrena ni define un modelo. Lo que contiene es un grafo de ComfyUI de 272 nodos que orquesta MiniMax H3 (referencia-a-video) junto con varios modelos auxiliares. La composicion de nodos del grafo parseado es: `ComfyMathExpression` x53, `ComfySwitchNode` x45, `GetImageRangeFromBatch` x28, `TrimAudioDuration` x27, `PrimitiveFloat` x10 y `LoadImage` x9. Esta composicion sugiere un pipeline con abundante logica condicional y de control de rangos (probablemente para trocear video y audio en segmentos y encadenarlos).

Los archivos de pesos referenciados por nombre exacto dentro de los grafos son: `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_hybrid_fl2va_ref2va_b25-49-int8.safetensors`, `minimax_h3_latent_upscaler_3d_fp16_V2.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`. La presencia de un VAE de audio, un VAE de video, un upscaler latente 3D y un codificador de texto Qwen3-VL de 32B en int8 indica un pipeline multimodal completo (texto/imagen/video/audio) para generacion de video con audio sincronizado. No se proporcionan datos sobre el entrenamiento de MiniMax H3 en este repositorio.

## Capacidades

- Generacion de video de baile y coreografia a partir de imagenes fijas, video fuente y pista de audio.
- Encadenamiento de segmentos para video de larga duracion (el nombre del flujo indica "long-video").
- Etapa dedicada de upscale y restauracion mediante un upscaler latente 3D.
- Condicionamiento por referencia (reference-to-video) y por audio (el grafo incluye nodos de recorte de duracion de audio).
- Control condicional complejo mediante nodos de conmutacion (`ComfySwitchNode`) y expresiones matematicas (`ComfyMathExpression`), lo que permite rutas alternativas dentro del grafo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Prototipado de videos de baile con coreografia: el grafo encadena segmentos de video y audio para producir clips largos coherentes, usando imagenes fijas como referencia y una pista de audio como guia temporal.
- Restauracion y upscale de video generado: la etapa de upscaler latente 3D permite reescalar resultados de baja resolucion sin regenerar desde cero.
- Reproduccion de una ejecucion concreta: el repositorio conserva el grafo tal como se ejecuto, con los ajustes "incómodos" incluidos, lo que permite reproducir exactamente el resultado registrado fijando la semilla.
- Depuracion por etapas de pipelines de video: al estar el grafo encadenado, se puede re-ejecutar solo la etapa que falla en lugar de re-renderizar todo el flujo.
- Base para flujos derivados: los 272 nodos y la logica de conmutacion sirven como punto de partida para adaptar el pipeline a otras tareas de video con audio (por ejemplo, sincronizacion labial o transiciones).
- Ejecucion en la nube sin instalacion local: el autor enlaza una copia ejecutable en RunningHub con el mismo grafo, util para probar el flujo sin montar ComfyUI ni descargar los pesos.
- Documentacion de fallos: las notas del repositorio registran que fallo, lo que resulta util para anticipar problemas de compatibilidad entre versiones de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que no publica ningun benchmark de tiempo de ejecucion porque depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, y que cualquier cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica cifras; depende de la GPU, resolucion, pasos y offload.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos ComfyUI-VideoHelperSuite y ComfyMath / JSON extract. El autor enlaza una copia ejecutable en RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros modelos de la misma categoria, sino un grafo de ComfyUI sobre MiniMax H3; no se proporcionan datos de modelos alternativos ni metricas para comparar.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo del grafo.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye los pesos de MiniMax H3 ni de los modelos auxiliares; el usuario debe obtenerlos por su cuenta y respetar sus condiciones de licencia.
- La licencia del repositorio es "other": los contenidos propios se declaran Apache-2.0, pero los modelos referenciados quedan bajo terminos de terceros, lo que condiciona el uso comercial.
- El idioma declarado es solo ingles.
- No hay benchmarks ni cifras de rendimiento publicadas.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad registrada.
- El contenido incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-334-comfyui-workflows
- ModelScope (espejo del flujo): https://modelscope.cn/models/Sunjian520/ksk-video-334-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1TNytzSEAa/
- Tutorial en YouTube: https://www.youtube.com/watch?v=uOYYy2Ccze4
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2123835804018630658?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Plataforma de API 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
