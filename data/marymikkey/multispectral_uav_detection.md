# marymikkey/multispectral_uav_detection

## Resumen

`multispectral_uav_detection` es una coleccion de checkpoints de deteccion de objetos basada en YOLO11s, orientada a la deteccion de drones (UAV) en escenarios multisensoriales que combinan imagen visible (RGB) e infrarroja (IR). El modelo lo desarrolla la usuaria de Hugging Face marymikkey y esta construido sobre el fork [YOLOv11-RGBT](https://github.com/wandahangFY/YOLOv11-RGBT) (commit `9cc2e208`), que anade soporte para entrada multimodal y fusion de caracteristicas a la arquitectura YOLO11 original de Ultralytics.

El repositorio no contiene un unico modelo, sino un conjunto de pesos organizados por fases de entrenamiento: preentrenamiento RGB e IR sobre datos no emparejados, entrenamiento desde cero sobre el dataset Anti-UAV-RGBT en variantes RGB-only, IR-only y RGBT con fusion intermedia en la etapa P3, y variantes de transferencia con backbones congelados. Ademas, incluye cinco modelos afinados sobre datos de campo a resolucion 1248x1248 y tres modelos entrenados sobre el dataset LLVIP (escenas nocturnas de personas).

La relevancia del proyecto reside en su enfoque practico hacia la deteccion anti-dron en condiciones de baja visibilidad, donde la combinacion de RGB e IR supera a cualquiera de las dos modalidades por separado. El tamano del repositorio es de 0,6 GB y la licencia es AGPL-3.0, lo que impone obligaciones de copyleft en el uso en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de una etapa) con fork YOLOv11-RGBT para entrada multimodal y fusion RGB/IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, checkpoints `best.pt`) |

## Arquitectura y entrenamiento

El modelo parte de YOLO11s, un detector de objetos de una etapa con backbone CSP y cabezas de deteccion multi-escala. Sobre el fork YOLOv11-RGBT se anade la capacidad de procesar dos flujos de entrada (visible e infrarrojo) y fusionarlos en la etapa P3 del neck mediante fusion intermedia (mid-fusion). El repositorio documenta variantes con backbones congelados y transferencia desde preentrenamientos RGB o IR, asi como variantes entrenadas desde cero.

El entrenamiento se organiza en tres fases: (1) preentrenamiento RGB e IR sobre datos no emparejados; (2) entrenamiento sobre el dataset Anti-UAV-RGBT en configuraciones RGB-only, IR-only y RGBT; y (3) afinado sobre datos de campo a resolucion 1248x1248. Los modelos RGB iniciales se entrenaron por defecto en modo escala de grises (el frame visible se lee como gris y los tres canales se rellenan con la imagen gris y dos copias desenfocadas); posteriormente se reentrenaron con entrada en color (`use_simotm="RGB"`) y se reinicializaron las variantes de transferencia RGBT desde ese preentrenamiento en color. Tambien se entrenaron modelos sobre LLVIP (personas en escenas nocturnas) con la misma configuracion. Cada `best.pt` almacena sus argumentos de entrenamiento y se proporcionan sumas de verificacion SHA256.

## Capacidades

- Deteccion de objetos en imagenes aereas y de vigilancia, especificamente drones (UAV) y personas.
- Entrada multimodal: RGB, infrarrojo (IR) y fusion RGBT con fusion intermedia en P3.
- Variantes RGB-only e IR-only para escenarios con una sola modalidad.
- Entrada en color o en escala de grises segun la variante.
- Afinado sobre datos de campo a 1248x1248 para mayor resolucion.
- Evaluacion y scripts de transferencia disponibles en el repositorio de codigo.
- No soporta tool calling, agentes ni capacidades de lenguaje; es un detector puro.

## Casos de uso

- Vigilancia anti-dron en entornos urbanos: la variante RGBT con fusion P3 permite detectar UAV en condiciones de baja iluminacion o camuflaje, donde el IR aporta informacion que el RGB no captura.
- Seguridad perimetral nocturna: los modelos entrenados sobre LLVIP (RGB, IR y RGBT) estan orientados a deteccion de personas en escenas nocturnas, utiles en sistemas de videovigilancia con camaras termicas.
- Inspeccion aerea con drones: la variante RGB-only en color puede integrarse en pipelines de deteccion a bordo para identificar objetos o personas desde plataformas UAV.
- Monitorizacion de infraestructuras criticas: la deteccion de intrusos aereos en aeropuertos, plantas industriales o instalaciones deportivas se beneficia de la robustez multimodal frente a condiciones meteorologicas adversas.
- Investigacion en fusion multimodal: los checkpoints de preentrenamiento RGB e IR y las variantes de transferencia con backbones congelados sirven como base para experimentos de fusion de caracteristicas en detectores de una etapa.
- Despliegue en sistemas de respuesta a emergencias: la deteccion de personas en escenas nocturnas con LLVIP puede apoyar operaciones de busqueda y rescate con camaras termicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los ficheros `README.md` del repositorio de codigo (`experiments/llvip/README.md` y el README principal) para resultados y comparativas, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de YOLO11s (modelo pequeno de la familia YOLO11), la huella es reducida y cabe en GPUs de consumo, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible; por el tamano del modelo, una RTX 3060 o superior seria suficiente en teoria, pero no se confirma en la documentacion.
- Cabe en GPU de consumo: probablemente si, dado que YOLO11s es la variante small de la familia, aunque no se especifica.
- Opciones de despliegue: los pesos son `.pt` de PyTorch y se cargan con el fork YOLOv11-RGBT; no se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multispectral_uav_detection (YOLO11s RGBT) | no disponible | no aplica | RGB + IR + RGBT | AGPL-3.0 | Hugging Face |
| YOLOv11-RGBT (fork base) | no disponible | no aplica | RGB + IR | no disponible | GitHub |
| YOLO11s (Ultralytics) | no disponible | no aplica | RGB | AGPL-3.0 | Ultralytics |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en red del modelo o de obras derivadas exige publicar el codigo fuente bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- Los modelos RGB iniciales se entrenaron en escala de grises por defecto; solo las variantes con sufijo `_color` usan entrada en color, lo que puede provocar confusion si se selecciona el checkpoint equivocado.
- La deteccion se limita a las clases y dominios de los datasets de entrenamiento (Anti-UAV-RGBT y LLVIP); el rendimiento en otros dominios no esta documentado.
- No se proporcionan cifras de benchmarks ni de latencia, lo que dificulta evaluar el rendimiento en produccion.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere poca validacion externa.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos inherente a cualquier detector.
- No se documentan sesgos demograficos ni geograficos de los datasets de entrenamiento.
- La fecha de creacion indicada (2026-10-15) es posterior a la actual, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/marymikkey/multispectral_uav_detection
- Repositorio de codigo: https://github.com/marymikkey/multispectral_uav_detection
- Fork base YOLOv11-RGBT: https://github.com/wandahangFY/YOLOv11-RGBT
