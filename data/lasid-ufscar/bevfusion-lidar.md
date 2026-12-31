# LaSID-UFSCar/BEVFusion-LiDAR

## Resumen

BEVFusion-LiDAR es un modelo de deteccion 3D de objetos sobre nubes de puntos LiDAR, publicado por el grupo LaSID de la Universidad Federal de Sao Carlos (UFSCar) en el repositorio Hugging Face `LaSID-UFSCar/BEVFusion-LiDAR`. Pertenece a la familia de arquitecturas BEVFusion, que proyectan las representaciones de la nube de puntos a un espacio Bird's-Eye View (BEV) comun para realizar la deteccion en ese plano.

El modelo declara resultados en el conjunto de datos nuScenes de 0,643 de mAP y 0,691 de NDS (metricas no verificadas, reportadas por el autor). La ficha no proporciona informacion sobre el numero de parametros, la longitud de contexto ni los datos de entrenamiento, y el repositorio de Hugging Face tiene un tamano de 0,0 GB, por lo que los pesos no parecen estar alojados alli.

Es relevante para desarrolladores e investigadores que trabajan en percepcion 3D para conduccion autonoma y robotica, ya que la deteccion en espacio BEV es el estandar actual para fusionar informacion LiDAR en pipelines de deteccion de obstaculos. La licencia MIT facilita su uso, siempre que se obtengan los pesos y el codigo desde el repositorio de GitHub asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEVFusion (proyeccion a espacio BEV para deteccion 3D); detalles del backbone y del cabezal no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de vision y nube de puntos, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo de Hugging Face tiene 0,0 GB; no se declara safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de su nombre y de las etiquetas, que lo identifican como un modelo de deteccion 3D sobre nubes de puntos LiDAR. Por el nombre y la categoria, se corresponde con un enfoque BEVFusion: transformacion de la nube de puntos a una representacion Bird's-Eye View y deteccion de objetos en ese espacio. No se dispone de informacion sobre el backbone concreto, el numero de capas, el resolucion del grid BEV ni las dimensiones de los voxeles.

Tampoco se documentan los datos de entrenamiento (numero de tokens o frames, composicion del dataset, aumento de datos) ni si se emplearon tecnicas de ajuste como RLHF o DPO, que en un modelo de deteccion 3D no serian de aplicacion. El unico dato de evaluacion es el reportado en nuScenes. Para reproducir el entrenamiento o la inferencia, la model card remite al repositorio de GitHub `UFSCar-LaSID/bg_gt_filter` y al paper asociado (arXiv 2612.45651).

## Capacidades

- Deteccion 3D de objetos en nubes de puntos LiDAR.
- Prediccion de cajas 3D (posicion, dimensiones y orientacion) en el espacio Bird's-Eye View.
- Evaluacion sobre el benchmark nuScenes, con mAP y NDS reportados por el autor.
- Procesamiento de datos de tipo Point Cloud / LiDAR, segun las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues, de vision RGB, audio ni modo de pensamiento ("thinking mode").
- No se documenta ninguna capacidad especial adicional mas alla de la deteccion 3D.

## Casos de uso

- Percepcion de obstaculos en conduccion autonoma: el modelo detecta objetos 3D en nubes LiDAR y puede integrarse en el pipeline de percepcion de un vehiculo para alimentar al planificador de trayectorias con cajas 3D en espacio BEV.
- Robotica movil en interiores y exteriores: uso del detector para localizar personas, mobiliario u obstaculos a partir de un LiDAR 3D montado en el robot, con la salida BEV como entrada para la planificacion de navegacion.
- Analisis de trafico y conteo de vehiculos: procesamiento offline de capturas LiDAR de infraestructura vial para detectar y contar vehiculos y peatones en 3D, aprovechando la evaluacion en nuScenes como referencia de calidad.
- Vehiculos de reparto autonomos de baja velocidad: deteccion de obstaculos cercanos y peatones en entornos urbanos, donde la representacion BEV simplifica la fusion con mapas de ocupacion.
- Sistemas de vigilancia perimetral con LiDAR: deteccion de intrusiones en zonas delimitadas mediante nubes de puntos, con salida de cajas 3D para seguimiento posterior.
- Investigacion en fusion multimodal: uso del componente LiDAR como base para experimentos de fusion con camaras en arquitecturas BEVFusion, comparando el rendimiento con la variante solo LiDAR.
- Benchmarking de pipelines de deteccion 3D: evaluacion de modelos propios frente a los 0,643 mAP y 0,691 NDS declarados en nuScenes como linea base.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion 3D de objetos | nuScenes | mAP | 0,643 |
| Deteccion 3D de objetos | nuScenes | NDS | 0,691 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, por clase, por rango de distancia o en otros datasets) en la informacion disponible. No hay tabla comparativa con otros modelos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el numero de parametros ni el formato de pesos).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la model card remite al repositorio de GitHub `UFSCar-LaSID/bg_gt_filter` para el procedimiento de uso.
- Latencia y throughput: no disponibles.
- Nota: el repositorio de Hugging Face ocupa 0,0 GB, por lo que los pesos deben obtenerse desde la fuente indicada en el repositorio de GitHub o el paper.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP nuScenes | NDS nuScenes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BEVFusion-LiDAR (LaSID-UFSCar) | no disponible | no disponible | 0,643 (no verificado) | 0,691 (no verificado) | MIT | Hugging Face (repo vacio, 0,0 GB) y GitHub |
| Alternativas de deteccion 3D LiDAR en BEV | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Los resultados de mAP y NDS estan marcados como no verificados en la model card; deben tratarse como declaraciones del autor hasta su reproduccion independiente.
- No hay informacion sobre sesgos, dominios de entrenamiento ni condiciones de captura (clima, iluminacion, densidad de puntos) en las que el modelo pueda degradarse.
- No se documentan limitaciones de rango, oclusiones o clases detectadas; la evaluacion se limita a nuScenes.
- El repositorio de Hugging Face tiene 0,0 GB y no contiene pesos; es necesario acudir al GitHub o al paper para obtener el modelo y el codigo de inferencia.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre el dataset nuScenes, cuyos terminos de uso son independientes.
- No se proporcionan requisitos de hardware ni instrucciones de despliegue, lo que dificulta la planificacion de recursos en produccion.
- Al ser un modelo de deteccion 3D sin modulo de lenguaje, no es adecuado para tareas de generacion de texto, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/LaSID-UFSCar/BEVFusion-LiDAR
- Paper: https://huggingface.co/papers/2612.45651
- Repositorio GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
