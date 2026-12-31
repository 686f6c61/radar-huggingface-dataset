# aeraint/kairo-3d

## Resumen

Kairo 3D es una pipeline de generacion 3D desarrollada por Aera Intelligence (organizacion `aeraint` en Hugging Face) que convierte una unica imagen, o un prompt de texto, en una malla 3D descargable en formato GLB u OBJ. El repositorio no contiene pesos entrenados, sino el codigo del paquete `kairo3d` que orquesta modelos de terceros en tiempo de ejecucion: FLUX.1-schnell para texto a imagen, BiRefNet v1 para recorte de fondo, TripoSG 1.5B para geometria de calidad y TripoSR para mallas rapidas con color.

Su relevancia radica en el enfoque de licencias: incorpora una "license gate" que solo habilita por defecto modelos upstream con licencias permisivas (Apache-2.0 y MIT), bloqueando alternativas como Hunyuan3D, ActionMesh, BRIA RMBG, FLUX.1-dev o Stable Fast 3D. Esto permite usar la pipeline en productos comerciales sin depender de pesos con restricciones territoriales o de uso no comercial.

La arquitectura es una composicion de etapas (texto a imagen, segmentacion, reconstruccion 3D, limpieza de malla, proyeccion de colores por vertice y exportacion), no un modelo unico. El codigo propio esta bajo Apache-2.0 y el pipeline_tag declarado es `image-to-3d`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-etapa: FLUX.1-schnell (texto a imagen) + BiRefNet v1 (segmentacion) + TripoSG 1.5B / TripoSR (imagen a 3D) + modulos propios de malla y exportacion |
| Parametros totales | No disponible como modelo unico; TripoSG declara 1.5B en su etapa de geometria (parametros de TripoSR y FLUX.1-schnell no disponibles en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) para los prompts de texto |
| Licencia | Apache-2.0 para el codigo de Kairo 3D; modelos upstream con licencias propias (FLUX.1-schnell Apache-2.0, BiRefNet MIT, TripoSG MIT, TripoSR MIT) |
| Formato de pesos | No disponible (el repositorio contiene codigo, no pesos); salidas en GLB y OBJ |

## Arquitectura y entrenamiento

Kairo 3D no es un modelo entrenado por Aera Intelligence, sino una pipeline orquestada. El flujo para texto a 3D parte de FLUX.1-schnell, que genera una imagen conceptual a partir del prompt; a continuacion BiRefNet v1 (o el canal alfa de la imagen de entrada) elimina el fondo; despues TripoSG 1.5B reconstruye la geometria de alta calidad o TripoSR produce una malla rapida con color. Los modulos propios se encargan de la limpieza de malla, el ajuste del numero de caras objetivo, la proyeccion de colores por vertice y la exportacion a GLB/OBJ.

El paquete se organiza en modulos especificos: `backends.py` (registro de backends y disponibilidad), `pipeline.py` (orquestacion), `imageprep.py` (preparacion de imagen y recorte de fondo), `mesh.py` (limpieza y conteo de caras), `colorize.py` (proyeccion de color por vertice), `glb.py` (exportacion), `silhouette.py` (backend de previsualizacion por silueta en CPU, etiquetado explicitamente como no IA) y `licenses.py` (control de licencias). No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, ya que el autor no entrena pesos propios.

## Capacidades

- Generacion de malla 3D a partir de una sola imagen (image-to-3D) con colores por vertice.
- Generacion de malla 3D a partir de un prompt de texto (text-to-3D) mediante una etapa intermedia de texto a imagen con FLUX.1-schnell.
- Multiples backends seleccionables: geometria de calidad (TripoSG), malla rapida con color (TripoSR) y previsualizacion por silueta en CPU (etiquetada como no IA).
- Limpieza de malla y ajuste del numero de caras objetivo.
- Proyeccion de color por vertice.
- Exportacion a GLB y OBJ compatible con Blender, Unity, Godot y otras herramientas 3D.
- Recorte automatico de fondo con BiRefNet v1 o uso del canal alfa de la imagen de entrada.
- Filtro de licencias que restringe los backends habilitados a modelos permisivos.
- Informe de generacion con backend, ajustes de calidad y licencias usadas por cada fichero.
- Soporte de prompts en ingles unicamente.

## Casos de uso

- Prototipado rapido de assets 3D para videojuegos: a partir de una ilustracion o un prompt en ingles se obtiene una malla GLB/OBJ que se importa directamente en Godot, Unity o Blender, gracias a la exportacion integrada y a la limpieza de malla con ajuste de numero de caras.
- Catalogos de producto en comercio electronico: convertir fotos de producto sobre fondo plano en modelos 3D navegables; BiRefNet elimina el fondo y TripoSG reconstruye la geometria con colores por vertice.
- Generacion de contenido para realidad aumentada: las mallas GLB generadas son aptas para visores web y motores AR, y la licencia permisiva del codigo y de los backends por defecto permite uso comercial.
- Automatizacion de pipelines creativos: el paquete Python expone `image_to_3d` y `text_to_3d`, lo que permite integrar la generacion en scripts de produccion o en un backend de servicio sin instalar modelos manualmente.
- Pruebas y desarrollo de flujos 3D sin GPU: el backend `preview` genera una extrusion de silueta en CPU, etiquetada como no IA, util para validar la pipeline de extremo a extremo antes de invertir en inferencia GPU.
- Generacion de conceptos para impresion 3D o visualizacion temprana: el flujo texto a malla permite explorar ideas a partir de descripciones textuales antes de modelar a mano.
- Cumplimiento de licencias en entornos corporativos: el registro `licenses.py` audita que solo se usen modelos permisivos y deja constancia en el informe de generacion, lo que simplifica la revision legal de assets producidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU recomendada para los backends TripoSG y TripoSR; el autor indica que una GPU es recomendable pero no especifica VRAM minima.
- VRAM estimada: no disponible en la informacion proporcionada (depende de la etapa: TripoSG declara 1.5B de parametros; FLUX.1-schnell y TripoSR no detallan requisitos).
- GPU concretas recomendadas: no disponible (no se citan A100, H100, RTX 4090 ni otros modelos).
- Ejecucion en CPU: posible solo con el backend `preview` (extrusion de silueta etiquetada como no IA), pensado para probar la pipeline.
- Opciones de despliegue: paquete Python `kairo3d` instalado desde el repositorio (`git clone`), o uso directo del Space en Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una pipeline de generacion 3D.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairo 3D (pipeline) | Orquestador image-to-3D / text-to-3D | No aplica (usa TripoSG 1.5B, TripoSR, FLUX.1-schnell) | No disponible | Apache-2.0 (codigo); backends MIT/Apache-2.0 | Hugging Face (repo + Space) |
| TripoSG | Modelo imagen a 3D | 1.5B (segun la model card de Kairo 3D) | No disponible | MIT | Usado como backend upstream |
| TripoSR | Modelo imagen a 3D rapido | No disponible | No disponible | MIT | Usado como backend upstream |
| Hunyuan3D | Modelo imagen a 3D | No disponible | No disponible | Restringida (excluye EU/UK/Corea, tope de MAU) | Bloqueado por la license gate de Kairo 3D |

## Limitaciones y advertencias

- El repositorio contiene codigo, no pesos; los modelos upstream se descargan en tiempo de ejecucion y conservan sus propias licencias, que deben revisarse antes de usar comercialmente los assets generados.
- La reconstruccion 3D a partir de una sola imagen es una estimacion: las caras ocluidas se alucinan y no se miden.
- Rendimiento inferior en escenas con varios objetos, estructuras finas, transparencia y texto; el caso ideal es un unico objeto sobre fondo plano y completamente dentro del encuadre.
- Los prompts de texto solo se admiten en ingles.
- El backend `preview` en CPU no es IA: produce una extrusion de silueta y no debe presentarse como reconstruccion real.
- El backend principal de geometria (TripoSG) depende de GPU; la ejecucion sin GPU queda limitada a la previsualizacion.
- TRELLIS.2 se mantiene fuera de la pipeline por defecto porque sus condiciones (DINOv3 y renderizador de NVIDIA) requieren revision legal.
- La etiqueta del repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aeraint/kairo-3d
- Demo Space: https://huggingface.co/spaces/aeramuse90/kairo-3d
- Organizacion Aera Intelligence: https://huggingface.co/aeraint
- Modelo upstream FLUX.1-schnell (licencia Apache-2.0): no se proporciona enlace en la informacion disponible
- Modelo upstream BiRefNet v1 (licencia MIT): no se proporciona enlace en la informacion disponible
- Modelo upstream TripoSG (licencia MIT): no se proporciona enlace en la informacion disponible
- Modelo upstream TripoSR (licencia MIT): no se proporciona enlace en la informacion disponible
