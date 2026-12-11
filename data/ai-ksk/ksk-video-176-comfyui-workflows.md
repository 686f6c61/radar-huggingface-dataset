# AI-KSK/ksk-video-176-comfyui-workflows

## Resumen

El repositorio AI-KSK/ksk-video-176-comfyui-workflows no contiene un modelo de IA en sentido estricto, sino un tutorial y una tabla de parametros asociada a una cadena de posproduccion de video implementada en ComfyUI. El autor, AI-KSK, documenta como eliminar la marca de agua de clips generados con Seedance 2.0 y como reescalarlos e interpolar sus fotogramas mediante dos grafos separados: uno basado en un removedor MiniMax construido sobre Wan 2.1 y otro que combina interpolacion GIMM y upscaling FlashVSR.

El proposito del repositorio es practico: ofrecer una receta reproducible para limpiar y aumentar la tasa de fotogramas de material generado por IA antes de su edicion final. El autor indica que el resultado reescalado alcanza aproximadamente 2K tras aplicar una restriccion de 960 pixeles, y que la marca de agua queda "casi eliminada" cuando se proporciona una mascara adecuada.

Es relevante para desarrolladores y creadores que trabajan con pipelines de video generativo y necesitan automatizar tareas de posproduccion en ComfyUI. Conviene subrayar que el repositorio no incluye pesos, JSON de los grafos ni checkpoints: solo el README con el tutorial y la tabla de parametros, mientras que los grafos se distribuyen a traves de la pagina de RunningHub y del lanzamiento del episodio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de tutorial y flujos ComfyUI, no un modelo entrenado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio no incluye pesos ni JSON de los grafos) |

## Arquitectura y entrenamiento

No se trata de un modelo con arquitectura propia ni de un proceso de entrenamiento documentado. El repositorio describe dos grafos de ComfyUI. El primero, denominado "minimax remover 视频去水印", consta de 26 nodos e incluye componentes como `MaskToImage`, `WanVideoEncode`, `WanVideoMiniMaxRemoverEmbeds`, `LoadWanVideoT5TextEncoder`, `GrowMaskWithBlur` y `WanVideoVAELoader`; no contiene una cadena de muestreo UNET/CLIP/VAE al uso, sino que actua como grafo de procesamiento compuesto. El segundo grafo, "视频补帧+放大", consta de 7 nodos e integra `GIMMVFI_interpolate`, `DownloadAndLoadGIMMVFIModel`, `FlashVSRNode`, `LayerUtility: ImageScaleByAspectRatio V2`, `VHS_LoadVideo`, `PreviewImage` y `VHS_VideoCombine`.

El autor senala que el removedor se apoya en una version temprana de MiniMax/Wan 2.1 y no en un modelo especificamente entrenado para eliminar marcas de agua en 2026. No se aportan datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, porque el repositorio no entrena ningun modelo: orquesta modelos de terceros dentro de ComfyUI.

## Capacidades

- Eliminacion de marcas de agua mediante mascara pintada manualmente y prompt sobre la region enmascarada.
- Interpolacion de fotogramas 2x para pasar de una fuente de 16 fps a 32 o 60 fps.
- Upscaling 3x tras aplicar una restriccion de 960 pixeles, con resultado aproximado de 2K.
- Encadenamiento de dos grafos independientes: la salida limpia del primero alimenta el segundo.
- Procesamiento por lotes reproducible a traves de ComfyUI, en lugar de correcciones manuales puntuales.
- Congelado del primer fotograma cuando el clip lo requiere antes de aplicar la mascara.
- No incluye deteccion automatica de marcas de agua, tool calling, agentes ni capacidades multilingues mas alla del ingles del tutorial.

## Casos de uso

- Limpieza de clips generados con Seedance 2.0: se carga el clip, se pinta la mascara sobre la marca de agua de la esquina y se ejecuta el grafo MiniMax para obtener una version sin el distintivo antes del montaje.
- Aumento de tasa de fotogramas para entrega a 32 o 60 fps: partiendo de una fuente de 16 fps, el nodo `GIMMVFI_interpolate` duplica los fotogramas y permite cumplir los requisitos de plataformas de video.
- Reescale de material de baja resolucion: tras la restriccion de 960 pixeles, el nodo `FlashVSRNode` aplica un factor 3x y lleva el resultado a aproximadamente 2K para su publicacion.
- Estandarizacion de pipelines de posproduccion: los dos grafos separados permiten reutilizar la misma cadena en distintos clips y evitar arreglos manuales repetidos.
- Preparacion de material para edicion: el clip limpio y con mayor tasa de fotogramas se incorpora al editor sin artefactos visibles de marca de agua.
- Prototipado de flujos ComfyUI: la tabla de nodos y parametros sirve como referencia para reconstruir los grafos o adaptarlos a otras fuentes de video.
- Verificacion de calidad tras interpolacion: el nodo `PreviewImage` y `VHS_VideoCombine` permiten inspeccionar y exportar el resultado antes de integrarlo en el montaje final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no publica requisitos ni pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos VideoHelperSuite (`VHS_LoadVideo`, `VHS_VideoCombine`), GIMM VFI, FlashVSR y los componentes WanVideo; los grafos se obtienen a traves de RunningHub o del lanzamiento del episodio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros modelos de lenguaje o vision, sino una receta de posproduccion sobre modelos de terceros (Wan 2.1 en su version temprana, GIMM y FlashVSR), y no se aportan datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El removedor exige una mascara manual: no detecta marcas de agua de forma automatica ni ciega.
- El modelo subyacente es una version temprana de MiniMax/Wan 2.1, no un removedor entrenado especificamente para 2026.
- La interpolacion no inventa detalle: el movimiento muy rapido u ocluido produce estelas y artefactos.
- La cuota gratuita de Xiaoyunque (un clip al dia, 15 s) y la ausencia de referencia facial limitan el material de origen disponible.
- La eliminacion de marcas de agua solo es apropiada sobre material propio o con licencia para procesarlo; la herramienta no incorpora un modelo de derechos.
- La licencia es "other" y no se detallan condiciones de uso comercial; conviene revisar los terminos del autor antes de un uso en produccion.
- El repositorio no incluye pesos ni JSON de los grafos, por lo que la reproducibilidad depende de RunningHub y del lanzamiento del episodio.
- Los enlaces de RunningHub incluyen codigo de invitacion del autor y el README contiene enlaces de afiliado (88API) que pueden generar comisiones.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-176-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=yp0dcysS4XY
- Video original en Bilibili: https://www.bilibili.com/video/BV1REcbzdEdn
- RunningHub - 视频补帧+放大: https://www.runninghub.ai/post/2072999252441473024?inviteCode=rh-v1111
- RunningHub - minimax remover 视频去水印: https://www.runninghub.ai/post/2072999251992682496?inviteCode=rh-v1111
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-176-comfyui-workflows
- Coleccion de modelos del autor en Quark: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
