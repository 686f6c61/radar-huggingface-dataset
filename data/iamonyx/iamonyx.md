# iamonyx/iamonyx

## Resumen

`iamonyx/iamonyx` es un repositorio de Hugging Face asociado a "Onyx", un personaje virtual (peluche digital) creado en Montreal por el usuario `iamonyx`. No se trata de un modelo de lenguaje en el sentido convencional: la model card describe una cadena de produccion local de imagen, video y 3D para generar el personaje, no un checkpoint de IA entrenado y publicado.

El repositorio no contiene pesos descargables: el tamano del repo es de 0.0 GB, no se declara pipeline, no hay descargas ni likes, y la licencia no esta especificada. La unica etiqueta de idioma es `fr`. La model card enumera las herramientas y modelos de terceros utilizados en el flujo de trabajo (Qwen-Image-Edit-2511, LTX-2.3, Qwen-Image-Layered, BiRefNet, SAM 3, DINOv2, SeedVR2, RelayVSR, entre otros) y el hardware empleado (RTX 5070 de 12 GB y 64 GB de RAM), pero no aporta arquitectura, parametros, contexto ni datos de entrenamiento propios.

Por tanto, esta ficha documenta un proyecto de personaje/arte generativo mas que un modelo evaluable para tareas de NLP. La relevancia tecnica se limita a mostrar un pipeline de produccion de contenido audiovisual ejecutado integramente en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se publica checkpoint de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB, sin pesos) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal propia ni un proceso de entrenamiento del modelo. La model card detalla exclusivamente una cadena de produccion de contenidos para el personaje, ejecutada en local, que combina modelos de terceros para edicion de imagen (Qwen-Image-Edit-2511), animacion de video en dos etapas hasta 1080x1920 (LTX-2.3), descomposicion en capas para Live2D (Qwen-Image-Layered), generacion de borradores 3D (Pixal3D), segmentacion y recorte (SAM 3, BiRefNet), upscaling de imagen y video (SeedVR2, RelayVSR) y una puerta de fidelidad basada en DINOv2 para medir parecido y coherencia cromatica.

Las herramientas de soporte citadas incluyen ComfyUI 0.46.0, Blender 5.2.4, Live2D Cubism 5.3.05, OBS Studio 33.0.2, ffmpeg 9.1 y Python 3.12.10 con PyTorch 2.8.0 (CUDA 12.8), sobre una unica maquina con RTX 5070 (12 GB) y 64 GB de RAM. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion y edicion de imagenes del personaje a partir de referencias oficiales.
- Animacion de video en dos etapas hasta resolucion 1080x1920.
- Descomposicion en capas para animacion 2D tipo Live2D.
- Modelado 3D en Blender a partir de una hoja de modelo.
- Recorte, segmentacion y upscaling de imagen y video.
- Control de fidelidad del personaje mediante metrica de similitud (DINOv2) y comparacion de color.
- No se documentan capacidades de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Produccion de contenido para redes sociales: el pipeline permite editar poses y expresiones del personaje y animar clips verticales hasta 1080x1920, adecuado para publicar en Instagram, YouTube y TikTok de forma recurrente.
- Creacion de un avatar 2D animado: la descomposicion en capas con Qwen-Image-Layered y el mallado en Live2D Cubism permiten obtener un modelo Live2D listo para animar.
- Generacion de un modelo 3D del personaje: a partir de la hoja de modelo oficial se esculpe una version 3D en Blender, util para renders, merchandising o escenas adicionales.
- Control de calidad automatizado de marca: la puerta de fidelidad con DINOv2 y la comparacion con la carta de color descartan imagenes que no se parezcan al personaje, reduciendo deriva visual en produccion.
- Flujo de trabajo 100% local: todo el pipeline corre en una sola maquina con RTX 5070 de 12 GB, lo que sirve como referencia para creadores que quieren evitar servicios en la nube.
- Postproduccion de video: el uso de BiRefNet, SAM 3, SeedVR2 y RelayVSR cubre recorte, segmentacion y reescalado, aplicable a material audiovisual del personaje antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware declarado por el autor: una RTX 5070 con 12 GB de VRAM y 64 GB de RAM, en una unica maquina.
- VRAM estimada para inferencia: no disponible (depende de cada modelo de terceros del pipeline).
- GPU recomendadas: no disponible; el autor solo reporta la RTX 5070.
- Cabe en GPU consumer: si, segun el autor, en una RTX 5070 de 12 GB.
- Opciones de despliegue: ComfyUI 0.46.0 para generacion de imagen y video; Blender 5.2.4 para 3D; Live2D Cubism 5.3.05 para mallado 2D; ffmpeg 9.1 para montaje; Python 3.12.10 y PyTorch 2.8.0 (CUDA 12.8).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo propio comparable con otros checkpoints; las piezas del pipeline pertenecen a modelos de terceros (Qwen-Image-Edit-2511, LTX-2.3, SAM 3, DINOv2, etc.) cuyas comparativas corresponden a sus respectivas fichas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos descargables (0.0 GB), por lo que no es un modelo utilizable directamente.
- No se especifica licencia; no puede asumirse uso comercial sin consultar al autor.
- La unica etiqueta de idioma es `fr`; no hay informacion sobre otros idiomas.
- El contenido de la model card es descriptivo del personaje y su pipeline, no una especificacion tecnica de un modelo de IA.
- Los modelos de terceros citados tienen sus propias licencias y restricciones, que deben verificarse por separado antes de un uso en produccion.
- El personaje y los contenidos se declaran creados con IA; pueden existir consideraciones de derechos de imagen y marca.
- No hay datos de sesgos, alucinacion ni evaluaciones de calidad publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/iamonyx/iamonyx
- Sitio web: https://onyx-atelier.pages.dev/
- GitHub: https://github.com/onyx-assistant
- Instagram: @\_\_\_iamonyx\_\_\_
- YouTube: @IamOnyx-k9k
- TikTok: @user8107054610984
- Correo publico: iamonyx@muse.ai
