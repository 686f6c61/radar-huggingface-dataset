# LaSID-UFSCar/CenterPoint-Voxel-3Dh_BG-GT-Filter

## Resumen

CenterPoint-Voxel-3Dh_BG-GT-Filter es un checkpoint de deteccion de objetos 3D sobre nubes de puntos LiDAR publicado por el laboratorio LaSID de la Universidad Federal de Sao Carlos (UFSCar). Se trata de una variante de CenterPoint en configuracion Voxel, entrenada sobre el dataset nuScenes y asociada a un metodo de filtrado de ground truth denominado BG-GT-Filter, descrito en el paper arXiv 2612.45651 y en el repositorio GitHub del grupo.

El modelo resuelve la tarea de deteccion 3D de objetos (vehiculos, peatones, ciclistas y clases propias de nuScenes) a partir de nubes de puntos LiDAR, un componente central en percepcion para conduccion autonoma y robotica movil. Es relevante para investigadores que quieran reproducir o comparar tecnicas de filtrado de etiquetas en el pipeline de entrenamiento, ya que el checkpoint se distribuye bajo licencia MIT con pesos listos para evaluacion.

El repositorio de Hugging Face ocupa 0,3 GB e incluye los pesos del modelo. La model card remite explicitamente al repositorio GitHub para las instrucciones de uso y no documenta parametros, contexto ni idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterPoint (detector 3D basado en voxelizacion de nubes de puntos LiDAR); detalles de backbone no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de percepcion 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrada multimodal geometrica: nube de puntos LiDAR) |
| Licencia | MIT |
| Formato de pesos | pesos de checkpoint (no se especifica safetensors ni GGUF; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la familia CenterPoint en su variante Voxel: la nube de puntos LiDAR se voxeliza en una rejilla regular, se procesa con un backbone 3D y un neck de tipo FPN para producir mapas de caracteristicas Bird's-Eye-View (BEV), y sobre esa representacion se aplican cabezas de deteccion anchor-free que predicen centros de objetos y propiedades geometricas en dos etapas. El sufijo BG-GT-Filter indica que el entrenamiento incorpora un procedimiento de filtrado de ground truth (background/ground-truth filtering) orientado a reducir etiquetas anomalas durante la supervision.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o iteraciones, composicion del dataset de entrenamiento (se evalua sobre nuScenes), ni sobre el uso de tecnicas de refuerzo o preferencia (no aplicables en un detector 3D). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal, ajenas a esta familia de modelos.

## Capacidades

- Deteccion de objetos 3D en nubes de puntos LiDAR, con prediccion de cajas 3D (centro, dimensiones y orientacion) por clase.
- Prediccion anchor-free basada en centros (CenterPoint) con refinamiento en dos etapas.
- Operacion en representacion BEV tras voxelizacion, adecuada para fusion y planificacion en stacks de conduccion autonoma.
- Evaluacion estandarizada sobre nuScenes con las metricas mAP y NDS.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta vision en imagen RGB, audio ni modos de pensamiento (etiquetas think).

## Casos de uso

- Percepcion en vehiculos autonomos: el modelo toma la nube LiDAR del vehiculo y devuelve cajas 3D de obstaculos; es adecuado porque CenterPoint ofrece deteccion anchor-free con buen equilibrio entre precision y latencia en BEV, y el checkpoint esta entrenado sobre nuScenes, el benchmark de referencia del dominio.
- Evaluacion reproducible de investigacion: investigadores que quieran comparar el efecto de tecnicas de filtrado de ground truth (BG-GT-Filter) pueden cargar estos pesos y evaluar mAP/NDS sobre nuScenes con el pipeline del repositorio GitHub.
- Robotica movil con LiDAR: robots de almacen o vehiculos de servicio que perciben su entorno con LiDAR pueden integrar el detector para identificar obstaculos en 3D y alimentar un planificador de trayectorias.
- Sistemas ADAS de deteccion de obstaculos: en un stack de asistencia a la conduccion, el modelo proporciona ubicaciones 3D de vehiculos y peatones para funciones de frenado de emergencia o aviso de colision.
- Generacion de datasets y etiquetado asistido: el detector puede pre-etiquetar nubes de puntos de nuevos datasets y reducir el coste de anotacion manual, revisando despues los resultados con herramientas de etiquetado 3D.
- Investigacion en fusion multisensor: al operar en representacion BEV y voxel, las salidas del modelo pueden concatenarse o fusionarse con ramas de camara en arquitecturas tipo BEVFusion para percepcion multimodal.
- Simulacion y gemelos digitales: integrado en simuladores de trafico, el modelo permite percibir escenas LiDAR sinteticas y validar el comportamiento de un stack antes de pruebas en pista.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), evaluados sobre nuScenes en la tarea de deteccion de objetos 3D. Todos los valores tienen `verified: false`.

| Metrica | Valor | Dataset | Tarea | Verificado |
|---|---|---|---|---|
| mAP | 0,605 | nuScenes | 3D Object detection | no |
| NDS | 0,664 | nuScenes | 3D Object detection | no |

El model-index nombra la entrada como "BEVFusion-LiDAR", mientras que el ID del repositorio corresponde a CenterPoint-Voxel-3Dh_BG-GT-Filter; no se dispone de aclaracion del autor sobre esta discrepancia. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,3 GB, por lo que los pesos caben holgadamente en GPU consumer, aunque la memoria de activacion durante la voxelizacion y el backbone 3D puede elevar el consumo total.
- GPU recomendadas: no documentadas por el autor; por la naturaleza de los detectores CenterPoint sobre nuScenes, son habituales GPU de centro de datos (A100, H100) para entrenamiento y GPUs consumer de gama alta (RTX 3090, RTX 4090) para inferencia.
- Cabe en GPU consumer: si, segun el tamano de los pesos (0,3 GB), aunque no se especifica el modelo minimo.
- Opciones de despliegue: las instrucciones estan en el repositorio GitHub https://github.com/UFSCar-LaSID/bg_gt_filter; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de lenguaje, no aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia / tarea | Parametros | Contexto | mAP (nuScenes) | NDS (nuScenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| CenterPoint-Voxel-3Dh_BG-GT-Filter | Deteccion 3D LiDAR (CenterPoint, voxel) | no disponible | no aplica | 0,605 (declarado, no verificado) | 0,664 (declarado, no verificado) | MIT | Hugging Face + GitHub |
| CenterPoint (configuracion voxel original, Megvii) | Deteccion 3D LiDAR | no disponible en esta informacion | no aplica | no disponible en esta informacion | no disponible en esta informacion | MIT (repositorio oficial) | GitHub oficial |
| BEVFusion-LiDAR | Deteccion 3D LiDAR en BEV | no disponible en esta informacion | no aplica | no disponible en esta informacion | no disponible en esta informacion | MIT (repositorio oficial) | GitHub oficial |

No se dispone de resultados verificados de los modelos comparables en la informacion proporcionada; la comparacion se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- El model-index etiqueta la entrada como "BEVFusion-LiDAR" mientras que el nombre del repositorio indica CenterPoint-Voxel: conviene verificar a que arquitectura exacta corresponden los pesos antes de citarlos.
- Las metricas mAP (0,605) y NDS (0,664) estan marcadas como no verificadas (`verified: false`); deben tratarse como datos declarados por el autor.
- No se documentan sesgos conocidos, pero como cualquier detector entrenado sobre nuScenes hereda la distribucion geografica y climatica del dataset (ciudades concretas, condiciones de grabacion limitadas).
- Riesgo de falsos negativos y falsos positivos en clases poco representadas o a distancias largas, comun en detectores LiDAR; no se proporcionan curvas por clase.
- La model card no detalla el procedimiento de preprocesado ni los hiperparametros de inferencia; es obligatorio seguir el repositorio GitHub para reproducir resultados.
- Licencia MIT: permite uso comercial, pero el dataset nuScenes tiene su propia licencia y condiciones de uso que deben respetarse al emplear el modelo con esos datos.
- No se documentan limitaciones de idioma porque el modelo no procesa texto; su entrada es geometrica (nubes de puntos).
- No se han publicado requisitos de hardware ni latencias; en produccion sera necesario medir el rendimiento en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/LaSID-UFSCar/CenterPoint-Voxel-3Dh_BG-GT-Filter
- Repositorio GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
- Paper (arXiv 2612.45651): https://huggingface.co/papers/2612.45651
