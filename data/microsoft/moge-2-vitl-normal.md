# microsoft/moge-2-vitl-normal

## Resumen

MoGe-2 (ViT-L, variante "normal") es un modelo de estimacion de profundidad y geometria 3D a partir de una unica imagen, desarrollado por Microsoft Research y publicado en el repositorio oficial `microsoft/MoGe`. Se trata de un modelo de vision por computador especializado en *monocular depth estimation*, construido sobre el backbone `facebook/dinov2-large` (ViT-Large) y afinado para predecir mapas de profundidad metricos y campos de puntos 3D.

La relevancia de MoGe radica en su capacidad para recuperar geometria 3D densa desde una sola imagen RGB sin requerir calibracion de camara ni multiples vistas, lo que lo hace util en pipelines de reconstruccion 3D, robotica, realidad aumentada y generacion de contenido. El modelo se distribuye como pesos preentrenados en Hugging Face bajo la etiqueta de pipeline `depth-estimation`, con un tamano de repositorio de aproximadamente 1,3 GB.

La informacion disponible en la model card es escasa en cuanto a detalles de arquitectura, entrenamiento y benchmarks; el repositorio remite al codigo fuente en GitHub para documentacion y uso. No se dispone de datos publicados de parametros totales, longitud de contexto (no aplica, es un modelo de vision) ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large) basado en `facebook/dinov2-large`, con cabecera de estimacion de profundidad/geometria 3D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | CC BY-NC-SA 4.0 (pesos); codigo fuente MIT (modulos DINOv2 bajo Apache 2.0) |
| Formato de pesos | no disponible (repositorio de 1,3 GB; formato concreto no especificado) |

## Arquitectura y entrenamiento

MoGe-2 utiliza como backbone el Vision Transformer `facebook/dinov2-large` de Meta, sobre el que Microsoft anade una cabecera de prediccion de profundidad y geometria 3D. El modelo pertenece a la familia MoGe (Monocular Geometry Estimation) y esta disenado para estimar mapas de profundidad y campos de puntos 3D a partir de una unica imagen. La variante "normal" hace referencia a la configuracion de normalizacion/escala de la prediccion de profundidad, aunque los detalles tecnicos concretos de esta variante no estan documentados en la informacion disponible.

Segun la model card, los pesos fueron entrenados sobre una mezcla de datasets publicos: Waymo Open Dataset, Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns, Mid-Air, SYNTHIA, ScanNet++ y Synscapes. Varios de estos datasets tienen terminos no comerciales o solo de investigacion, lo que condiciona el uso de los pesos. No se especifica el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a un modelo de vision de este tipo). No se documentan innovaciones tecnicas especificas como decodificacion especulativa o attention linear en la informacion proporcionada.

## Capacidades

- Estimacion de profundidad monocular a partir de una unica imagen RGB.
- Prediccion de geometria 3D densa (campos de puntos / mapas de profundidad metricos).
- Procesamiento de imagenes de escenas interiores y exteriores (gracias a los datasets de entrenamiento que cubren ambos dominios).
- No soporta generacion de texto, codigo, matematicas ni razonamiento linguistico (es un modelo puramente de vision).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo "thinking", vision multimodal generativa, audio ni otras capacidades especiales mas alla de la estimacion de profundidad/geometria.

## Casos de uso

- Reconstruccion 3D a partir de una sola imagen: el modelo predice un mapa de profundidad denso que puede convertirse en una nube de puntos 3D, util para generar modelos 3D de escenas a partir de fotografias unicas.
- Robotica y navegacion autonomica: integracion en pipelines de percepcion para estimar la distancia a obstaculos desde una camara monocular, reduciendo la dependencia de sensores LiDAR o camaras estereo.
- Realidad aumentada y mixta: insercion de objetos virtuales con oclusion correcta mediante la estimacion de profundidad de la escena capturada por la camara del dispositivo.
- Generacion de contenido y efectos visuales: creacion de mapas de profundidad para post-procesado (desenfoque de fondo, parallax, conversion a estereoscopico) en produccion audiovisual.
- Analisis de escenas en conduccion autonoma: los datasets de entrenamiento incluyen Waymo y Argoverse, lo que hace al modelo adecuado para estimar profundidad en entornos de trafico.
- Digitalizacion de interiores: gracias a ARKitScenes, Structured3D y ScanNet++, el modelo puede emplearse en aplicaciones de escaneo de espacios interiores y planificacion de interiores.
- Investigacion en vision por computador: como modelo base para experimentos de geometria monocular, comparacion de arquitecturas o generacion de pseudo-etiquetas de profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un ViT-Large (aproximadamente 300M de parametros en el backbone) con cabecera de profundidad suele requerir entre 2 y 6 GB de VRAM en funcion de la resolucion de entrada y la precision (FP32/FP16), pero este dato no esta confirmado por la documentacion del modelo.
- GPU recomendadas: no disponible. Por el tamano del modelo (repositorio de 1,3 GB), deberia ejecutarse en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 o superiores) y en GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Compatibilidad con GPU consumer: probable pero no confirmada en la informacion disponible.
- Opciones de despliegue: el repositorio oficial `microsoft/MoGe` en GitHub contiene el codigo de inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como alternativas de la misma categoria (estimacion de profundidad monocular) podrian considerarse modelos como Depth Anything, MiDaS o ZoeDepth, pero no se dispone de datos verificados en esta busqueda para establecer una comparacion numerica rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe-2 ViT-L normal | no disponible | no aplica | no disponible | CC BY-NC-SA 4.0 | Hugging Face / GitHub |
| Alternativas (Depth Anything, MiDaS, ZoeDepth) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia de pesos CC BY-NC-SA 4.0: prohibido el uso comercial de los pesos sin autorizacion; incluye requisitos de atribucion y share-alike.
- Los datasets de entrenamiento (Waymo Open Dataset, Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns, Mid-Air, SYNTHIA, ScanNet++, Synscapes) tienen terminos no comerciales o solo de investigacion; el usuario debe revisar y cumplir las condiciones de cada dataset upstream.
- El modelo esta construido sobre `facebook/dinov2-large`, cuyos modulos estan sujetos a Apache License 2.0; el codigo fuente de MoGe es MIT, pero la licencia MIT no se aplica a los pesos.
- Riesgo de alucinacion geometrica: como todo modelo de profundidad monocular, puede producir estimaciones incorrectas en escenas ambiguas, objetos reflectantes, superficies transparentes o condiciones de iluminacion extremas.
- No apto para tareas de lenguaje, generacion de texto, codigo ni razonamiento; su uso esta limitado a vision por computador.
- No se documentan sesgos especificos, pero al entrenarse con datasets de conduccion y escenas interiores, el rendimiento puede degradarse en dominios no representados.
- No se dispone de informacion sobre cuantizacion, lo que limita las opciones de despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-2-vitl-normal
- Repositorio oficial en GitHub: https://github.com/microsoft/MoGe
- Licencia del codigo fuente (MIT): https://github.com/microsoft/MoGe/blob/main/LICENSE
- Licencia de los pesos (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
- Terminos del Waymo Open Dataset: https://waymo.com/open/terms
