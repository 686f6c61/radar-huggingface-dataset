# LaSID-UFSCar/BEVFusion-LiDAR-3Dh

## Resumen

BEVFusion-LiDAR-3Dh es un modelo de deteccion de objetos en 3D sobre nubes de puntos LiDAR, desarrollado por LaSID-UFSCar (Universidade Federal de Sao Carlos) y publicado en Hugging Face con licencia MIT. El modelo emplea un enfoque de fusion en espacio Bird's Eye View (BEV), procesando directamente nubes de puntos LiDAR para detectar objetos tridimensionales en entornos de conduccion autonoma. El sufijo "3Dh" y el repositorio asociado (`bg_gt_filter`) sugieren una variante experimental que integra un filtrado de ground truth o de fondo en el pipeline.

La relevancia del modelo radica en que la deteccion 3D basada unicamente en LiDAR reduce costes y dependencias de camaras calibradas, manteniendo un rendimiento competitivo en el benchmark nuScenes, con 0.639 mAP y 0.691 NDS declarados por el autor. El repositorio ocupa 0.2 GB, un tamano manejable para despliegue en entornos de investigacion y prototipado.

El modelo esta acompanado de un paper (arXiv:2612.45651) y una implementacion en GitHub. No obstante, la model card es muy escueta: no detalla arquitectura interna, datos de entrenamiento ni instrucciones de uso en la propia pagina, remitiendo al repositorio externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEVFusion (fusion en espacio BEV), variante LiDAR-3Dh; detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de 0.2 GB; formato no especificado) |
| Tamano del repositorio | 0.2 GB |
| Tarea principal | Deteccion de objetos 3D sobre nubes de puntos LiDAR |

## Arquitectura y entrenamiento

El modelo sigue la familia BEVFusion, que proyecta y fusiona informacion de sensores en un espacio Bird's Eye View unificado antes de aplicar un cabezal de deteccion 3D. En esta variante, la entrada se restringe a nubes de puntos LiDAR, lo que simplifica el pipeline al eliminar la rama de camara y sus dependencias de calibracion. El sufijo "3Dh" y el repositorio `bg_gt_filter` indican una modificacion sobre la variante estandar, presumiblemente relacionada con el filtrado de ground truth o de puntos de fondo, aunque la model card no describe la innovacion de forma explicita.

No se dispone de informacion sobre el numero de tokens o puntos de entrenamiento, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de post-entrenamiento como RLHF o DPO (no aplicables en deteccion 3D). Tampoco se documentan mecanismos de decodificacion especulativa ni atencion lineal. El unico dato de entrenamiento implicito es el uso del benchmark nuScenes para la evaluacion.

## Capacidades

- Deteccion de objetos 3D (clases propias de nuScenes) a partir de nubes de puntos LiDAR.
- Procesamiento de datos tipo Point Cloud sin requerir imagenes de camara.
- Operacion en espacio Bird's Eye View (BEV), util para planificacion de trayectorias y mapas de ocupacion.
- Evaluacion estandarizada sobre nuScenes con metricas mAP y NDS.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo ni matemeticas: es un modelo puramente perceptual.
- No se documenta soporte multilingue, tool calling ni comportamiento agentico.

## Casos de uso

- Percepcion 3D en vehiculos autonomos: el modelo detecta vehiculos, peatones y obstaculos a partir de LiDAR en un unico paso BEV, integrable en el stack de percepcion de un prototipo de conduccion autonomia.
- Investigacion en BEV perception: sirve como linea base reproducible (MIT, nuScenes mAP/NDS publicados) para comparar variantes de fusion o estrategias de filtrado de fondo.
- Robotica movil en exteriores: deteccion de obstaculos 3D en robots con LiDAR rotativo para navegacion segura en entornos con trafico.
- Anotacion asistida de datasets: generar cajas 3D candidatas sobre nuevas capturas LiDAR y filtrarlas manualmente, reduciendo el coste de etiquetado.
- Monitorizacion de infraestructura viaria: despliegue sobre LiDAR fijo (p.ej. pasos elevados o intersecciones) para contar y clasificar trafico en 3D.
- Benchmarking interno de pipelines de deteccion: evaluar el impacto de tecnicas de filtrado de ground truth (`bg_gt_filter`) frente a la variante base de BEVFusion.
- Simulacion y gemelos digitales: alimentar entornos simulados con detecciones 3D para validar algoritmos de planificacion antes de pruebas reales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| BEVFusion-LiDAR | nuScenes | mAP | 0.639 |
| BEVFusion-LiDAR | nuScenes | NDS | 0.691 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0.2 GB, lo que sugiere pesos ligeros y una huella de inferencia potencialmente inferior a 4 GB en precision reducida, pero es una estimacion no confirmada.
- GPU recomendadas: no disponibles; para inferencia de BEVFusion se suelen emplear GPUs de datacenter (A100, V100) o consumer de gama alta (RTX 3090/4090) por el coste de procesar nubes de puntos.
- Compatibilidad con GPU consumer: probable en GPUs con >= 8 GB, aunque no hay confirmacion del autor.
- Opciones de despliegue: no documentadas; el repositorio de GitHub (`UFSCar-LaSID/bg_gt_filter`) es la referencia de ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento nuScenes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVFusion-LiDAR-3Dh | No disponible | Nube LiDAR | mAP 0.639 / NDS 0.691 | MIT | Hugging Face + GitHub |
| BEVFusion (MIT, multimodal) | No disponible | LiDAR + camara | No disponible en esta ficha | MIT | GitHub oficial |
| CenterPoint (LiDAR) | No disponible | Nube LiDAR | No disponible en esta ficha | MIT (tipicamente) | GitHub oficial |
| TransFusion-L (LiDAR) | No disponible | Nube LiDAR | No disponible en esta ficha | MIT (tipicamente) | GitHub oficial |

Comparativa limitada: solo se dispone de los datos publicados en la model card para este modelo; las cifras de los alternativos no estan en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no describe la arquitectura interna ni los datos de entrenamiento; cualquier uso en produccion requiere revisar el paper y el repositorio antes de confiar en el modelo.
- Los resultados de nuScenes (0.639 mAP / 0.691 NDS) estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- Al depender unicamente de LiDAR, el modelo puede degradarse en condiciones de poca densidad de puntos o con sensores de menor resolucion que los usados en nuScenes.
- No se documentan sesgos conocidos, pero como cualquier detector entrenado en nuScenes hereda la distribucion de clases y escenarios de ese dataset (urbano, geografia especifica).
- Riesgo de alucinacion de detecciones: no se reportan metricas de falsos positivos ni calibracion de confianza.
- La licencia MIT permite uso comercial y modificacion, pero exige mantener el aviso de copyright; revisar el repositorio para conocer dependencias de terceros (posibles licencias de codigo base BEVFusion).
- El modelo es experimental (sufijo "3Dh", repositorio de filtrado de ground truth); no hay evidencia de validacion en produccion.
- No se indican idiomas ni capacidades textuales: no debe utilizarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaSID-UFSCar/BEVFusion-LiDAR-3Dh
- Paper: https://huggingface.co/papers/2612.45651 (arXiv:2612.45651)
- Repositorio GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
- Organizacion en Hugging Face: https://huggingface.co/LaSID-UFSCar
