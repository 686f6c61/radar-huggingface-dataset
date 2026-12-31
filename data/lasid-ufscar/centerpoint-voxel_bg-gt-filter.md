# LaSID-UFSCar/CenterPoint-Voxel_BG-GT-Filter

## Resumen

CenterPoint-Voxel_BG-GT-Filter es un modelo de deteccion de objetos 3D sobre nubes de puntos LiDAR desarrollado por LaSID-UFSCar (Laboratorio de Sistemas Inteligentes y Diseno de la Universidad Federal de Sao Carlos). Parte del detector CenterPoint en su variante basada en voxeles y anade un mecanismo de filtrado de ground truth en segundo plano (BG-GT-Filter) que, segun la nomenclatura del repositorio, aborda el problema de las etiquetas falsas negativas durante el entrenamiento en entornos con objetos no anotados.

El modelo esta orientado a conduccion autonoma y percepcion 3D, y publica resultados sobre el conjunto de datos nuScenes: mAP de 0,612 y NDS de 0,669, declarados por el autor y no verificados de forma independiente. El repositorio, de 0,3 GB de tamano, se distribuye con licencia MIT, lo que permite uso comercial y modificacion sin restricciones relevantes.

Su relevancia actual reside en que propone una modificacion concreta del pipeline de entrenamiento de CenterPoint para mitigar el ruido de etiquetado en nuScenes, un cuello de botella habitual cuando se trasladan detectores 3D a flotas o datasets propios con anotacion parcial. No obstante, la informacion publica disponible es muy limitada: no se detallan parametros, arquitectura interna, datos de entrenamiento ni requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterPoint en variante Voxel (detector 3D sobre nubes de puntos LiDAR); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de nube de puntos LiDAR, no disponible el rango maximo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de percepcion 3D, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio de Hugging Face ocupa 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura se corresponde con CenterPoint en su variante basada en voxeles: una nube de puntos LiDAR se cuantiza en una rejilla 3D, se procesa con un backbone convolucional 3D y se detecta mediante cabezas de prediccion de mapas de calor de centroides que devuelven cajas 3D (posicion, dimensiones y orientacion). El sufijo BG-GT-Filter indica una modificacion del tratamiento de las etiquetas de ground truth en segundo plano, presumiblemente para filtrar o reclasificar puntos de fondo mal etiquetados durante el entrenamiento.

No se dispone de informacion sobre el numero de parametros, el volumen de tokens o muestras empleados, la composicion del dataset de entrenamiento, el uso de tecnicas como RLHF/DPO (no aplicables a este tipo de modelo) ni innovaciones tecnicas adicionales mas alla del filtrado de ground truth. El unico dato de entrenamiento implicito es el uso de nuScenes como conjunto de evaluacion.

## Capacidades

- Deteccion de objetos 3D en nubes de puntos LiDAR: prediccion de cajas 3D con posicion, dimensiones y orientacion.
- Deteccion multiclase sobre nuScenes (las clases concretas no se detallan en la informacion disponible).
- Procesamiento de datos LiDAR como entrada principal; no se confirma soporte de nubes de puntos RGB-D ni de fusion multimodal con camaras.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por tratarse de un modelo de percepcion 3D.
- No se documenta ningun modo especial (thinking mode, vision, audio).

## Casos de uso

- Percepcion para conduccion autonoma: el modelo puede integrarse en el pipeline de percepcion de un vehiculo para detectar y localizar objetos 3D a partir de escaneos LiDAR, usando la salida de cajas 3D como entrada del modulo de planificacion de trayectoria.
- Generacion de datos pseudoetiquetados: el detector puede aplicarse a grabaciones LiDAR sin anotar para generar etiquetas automaticas que despues se revisan y se incorporan a un dataset propio de entrenamiento.
- Entrenamiento de detectores con anotacion parcial: el mecanismo BG-GT-Filter esta disenado precisamente para escenarios con ground truth incompleto, util cuando se dispone de datasets propios con objetos no anotados que no deben penalizarse como falsos positivos durante el entrenamiento.
- Investigacion en percepcion 3D: el modelo sirve como linea base reproducible sobre nuScenes para comparar tecnicas de filtrado de ground truth frente a otras aproximaciones (por ejemplo, ignorar regiones no anotadas mediante mascaras).
- Simulacion y gemelos digitales urbanos: la deteccion 3D sobre nubes LiDAR permite inventariar objetos en escenarios simulados de trafico y validar percepcion en entornos controlados antes de llevar el sistema a vehiculo real.
- Sistemas de robots moviles en interiores o exteriores: un detector basado en LiDAR puede usarse en robots de logistica o limpieza para localizar obstaculos y objetos relevantes en el entorno, aunque el modelo esta entrenado sobre nuScenes y requeriria adaptacion al dominio de despliegue.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| nuScenes | mAP | 0,612 |
| nuScenes | NDS | 0,669 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, desglose por clase, evaluacion en validacion frente a test, latencia o ablaciones del filtrado BG-GT) en la informacion disponible. No se incluyen comparativas numericas con otros modelos porque el autor no las proporciona.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica el numero de parametros ni el consumo de memoria; el repositorio de pesos ocupa 0,3 GB, cifra que corresponde al almacenamiento en disco y no permite derivar con fiabilidad la VRAM necesaria.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; dado que el ratio de un modelo CenterPoint tipico suele ser moderado, es plausible que quepa en GPU consumer, pero no hay datos publicados que lo confirmen para este checkpoint.
- Opciones de despliegue: no se documentan en la model card; el autor remite al repositorio de GitHub https://github.com/UFSCar-LaSID/bg_gt_filter para las instrucciones de uso. No hay confirmacion de soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a modelos de vision 3D, aunque podrian requerir runtimes como TensorRT o PyTorch).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entorno | Licencia | Disponibilidad | Rendimiento nuScenes |
|---|---|---|---|---|---|---|
| CenterPoint-Voxel_BG-GT-Filter (este modelo) | CenterPoint voxel con filtrado BG-GT | no disponible | no aplica (LiDAR 3D) | MIT | Hugging Face + GitHub | mAP 0,612 / NDS 0,669 (declarados, no verificados) |
| CenterPoint original (variante voxel) | CenterPoint voxel | no disponible | no aplica | MIT (segun el proyecto original) | GitHub original | no disponible en esta ficha |
| Otros detectores LiDAR 3D sobre nuScenes (por ejemplo, PointPillars, SECOND, VoxelNet) | distintos backbones 3D | no disponible | no aplica | variable | variable | no disponible en esta ficha |

No se dispone de datos publicados en la informacion proporcionada para construir una comparativa numerica con alternativas concretas; la tabla anterior es meramente cualitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre sesgos geograficos, climaticos, de densidad de puntos o de distribucion de clases en nuScenes.
- Riesgo de alucinacion: como detector 3D puede producir detecciones con alta confianza sobre regiones ruidosas de la nube de puntos o en condiciones de oclusion; no hay datos publicados de evaluacion de falsos positivos por condicion.
- Limitaciones de contexto o idioma: el modelo no procesa texto, por lo que no hay consideraciones de idioma; en cambio, no se documentan limitaciones de rango (maximo alcance del LiDAR), densidad minima de puntos ni sensibilidad a calibracion.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones adicionales relevantes, si bien el dataset nuScenes tiene su propia licencia independiente para el entrenamiento y la evaluacion.
- Caveats de produccion: los resultados de mAP y NDS son declarados por el autor y estan marcados como no verificados en el model-index; no se especifica el split empleado de nuScenes ni si hubo ajuste fino sobre validacion. La model card remite al repositorio de GitHub para las instrucciones de uso, lo que sugiere que el despliegue depende del codigo del proyecto y no de un pipeline estandar. El repositorio de Hugging Face tiene 0 descargas y 0 likes, lo que refleja una adopcion nula publicada. No se detallan pesos en formato GGUF ni versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaSID-UFSCar/CenterPoint-Voxel_BG-GT-Filter
- Repositorio GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
- Paper: https://huggingface.co/papers/2612.45651
