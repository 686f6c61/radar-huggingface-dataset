# microsoft/moge-3-vitg

## Resumen

MoGe 3 (variante ViT-G) es un modelo de estimacion de profundidad monocular desarrollado por Microsoft Research. A partir de una unica imagen RGB predice un mapa de profundidad metrico, lo que lo situa en la categoria de modelos de vision por computador para reconstruccion 3D y percepcion espacial. La variante ViT-G utiliza un backbone Vision Transformer de gran tamano (familia ViT-G, del orden de mil millones de parametros segun la nomenclatura habitual de DINOv2) y se distribuye como pesos preentrenados en Hugging Face bajo el pipeline `depth-estimation`.

El modelo es relevante porque la estimacion de profundidad monocular es una pieza clave en pipelines de reconstruccion 3D, robotica, conduccion autonoma, realidad aumentada y generacion de contenido 3D a partir de imagen unica. MoGe se entrena sobre una mezcla de datasets publicos y sinteticos (Waymo Open Dataset, Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns, Mid-Air, SYNTHIA, ScanNet++, Synscapes), lo que le permite generalizar a escenas interiores, exteriores y de conduccion.

La licencia de los pesos es CC BY-NC-SA 4.0 (no comercial, atribucion y share-alike), mientras que el codigo fuente del repositorio oficial se publica bajo MIT (con modulos DINOv2 bajo Apache 2.0). Esta separacion entre licencia de codigo y licencia de pesos es un punto critico para cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (backbone ViT-G, familia DINOv2) con cabeza de estimacion de profundidad |
| Parametros totales | no disponible (variante ViT-G, del orden de 1.000 M segun nomenclatura DINOv2; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen, salida de mapa de profundidad) |
| Licencia | CC BY-NC-SA 4.0 para los pesos; MIT para el codigo fuente (DINOv2 bajo Apache 2.0) |
| Formato de pesos | no disponible en la informacion proporcionada (tamano del repo: 5,0 GB) |

## Arquitectura y entrenamiento

MoGe es un modelo de estimacion de profundidad monocular basado en un backbone Vision Transformer de la familia ViT-G (arquitectura tipo DINOv2). El backbone extrae caracteristicas visuales de la imagen de entrada y una cabeza de prediccion produce el mapa de profundidad. La variante ViT-G es la de mayor capacidad de la familia MoGe, lo que se traduce en un mayor coste computacional pero tambien en mejor calidad de prediccion en escenas complejas.

El entrenamiento se realizo sobre una mezcla de datasets publicos y sinteticos: Waymo Open Dataset, Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns, Mid-Air, SYNTHIA, ScanNet++ y Synscapes. Esta combinacion cubre escenas de conduccion (Waymo, Argoverse 2, SYNTHIA, Synscapes), interiores (ARKitScenes, ScanNet++, Structured3D) y escenas genericas (Taskonomy, 3D Ken Burns, Mid-Air). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens/imagenes de entrenamiento, el uso de RLHF/DPO (no aplica a un modelo de vision) ni innovaciones tecnicas especificas como decodificacion especulativa.

## Capacidades

- Estimacion de profundidad monocular a partir de una unica imagen RGB.
- Prediccion de mapas de profundidad metricos (segun la documentacion del proyecto MoGe).
- Generalizacion a escenas interiores, exteriores y de conduccion gracias a la diversidad de datasets de entrenamiento.
- Integracion en pipelines de reconstruccion 3D y percepcion espacial.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No se documentan capacidades de vision-lenguaje, audio ni modos de razonamiento explicito.

## Casos de uso

- Reconstruccion 3D a partir de imagen unica: el modelo genera un mapa de profundidad denso que puede convertirse en nube de puntos o malla 3D, util para escaneo de objetos y escenas con un solo disparo.
- Robotica y navegacion: integrado en el pipeline de percepcion de un robot movil para estimar distancias a obstaculos y planificar trayectorias en entornos interiores.
- Realidad aumentada y mixta: insercion de objetos virtuales coherentes con la geometria de la escena real, usando la profundidad estimada para oclusion y escala.
- Conduccion autonoma y ADAS (solo investigacion): estimacion de profundidad en imagenes de camara para percepcion monocular, aprovechando el entrenamiento sobre Waymo y Argoverse 2.
- Generacion de contenido 3D y efectos visuales: conversion de fotografias a mapas de profundidad para post-procesado, parallax 2.5D y composicion.
- Analisis de escenas de interior: modelado de habitaciones a partir de fotos para arquitectura, inmobiliaria o diseno, apoyandose en el entrenamiento con ARKitScenes y ScanNet++.
- Investigacion en vision por computador: uso como baseline o componente de modelos mayores de reconstruccion y generacion 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio de pesos ocupa 5,0 GB, lo que sugiere que la inferencia en precision completa requiere del orden de 5-8 GB de VRAM; con cuantizacion o precision reducida (fp16/bf16) podria reducirse, aunque no se documentan tipos de cuantizacion soportados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del backbone ViT-G, se espera que una GPU con al menos 8-12 GB de VRAM sea suficiente para inferencia en fp16; para entrenamiento o fine-tuning se requeririan GPUs de mayor capacidad (A100, H100).
- Cabe en GPU consumer: previsiblemente si en GPUs con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no disponible en la informacion proporcionada. El proyecto oficial (github.com/microsoft/MoGe) es la referencia para el codigo y las instrucciones de uso.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe 3 ViT-G (este modelo) | no disponible (ViT-G, ~1.000 M segun nomenclatura DINOv2) | no aplica | no disponible | CC BY-NC-SA 4.0 (pesos), MIT (codigo) | Hugging Face (microsoft/moge-3-vitg) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de estimacion de profundidad monocular (por ejemplo, variantes de Depth Anything, ZoeDepth o MiDaS) que permitan una comparativa cuantitativa fiable. Se recomienda consultar el repositorio oficial de MoGe para referencias y comparativas publicadas por el autor.

## Limitaciones y advertencias

- Licencia no comercial: los pesos se distribuyen bajo CC BY-NC-SA 4.0, que prohibe el uso comercial, exige atribucion y obliga a compartir bajo la misma licencia las obras derivadas. El codigo fuente es MIT, pero esa licencia no se extiende a los pesos.
- Restricciones de datasets upstream: el modelo se entreno con datasets que tienen terminos no comerciales o solo de investigacion (Waymo Open Dataset, entre otros). El usuario debe revisar y cumplir los terminos de cada dataset; la licencia de los pesos no otorga derechos sobre los datasets subyacentes.
- Atribucion obligatoria de Waymo: el modelo se construyo usando el Waymo Open Dataset bajo el Waymo Dataset License Agreement for Non-Commercial Use; el acceso y uso estan sujetos a esos terminos.
- Riesgo de alucinacion geometrica: como todo modelo de profundidad monocular, puede producir mapas de profundidad plausibles pero incorrectos en escenas fuera de la distribucion de entrenamiento, con superficies reflectantes, transparencias o geometrias ambiguas.
- Sesgos de dominio: el entrenamiento esta sesgado hacia escenas de conduccion e interiores; el rendimiento en dominios no representados (por ejemplo, microscopia o escenas aereas) no esta garantizado.
- Sin soporte de lenguaje ni de idiomas: no es un modelo de texto; no debe evaluarse con metricas de NLP.
- Caveat de produccion: la combinacion de licencia no comercial de pesos y restricciones de datasets upstream hace que este modelo no sea apto para productos comerciales sin un acuerdo de licencia adicional con Microsoft y los titulares de los datasets.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-3-vitg
- Repositorio oficial de codigo: https://github.com/microsoft/MoGe
- Licencia del codigo fuente (MIT): https://github.com/microsoft/MoGe/blob/main/LICENSE
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Terminos del Waymo Open Dataset: https://waymo.com/open/terms
