# dronefreak/emsanet-r34-nbt1d-sunrgbd-hypersim

## Resumen

EMSANet (ResNet34-NBt1D) es una red neuronal convolucional multi-tarea disenada para el analisis de escenas interiores a partir de imagenes RGB-D. La desarrolla el grupo de Neuroinformatics and Cognitive Robotics Lab de la TU Ilmenau (Daniel Seichter, Sohnke Fischedick, Mona Kohler y Horst-Michael Gross), y se publico en el paper "Efficient Multi-Task RGB-D Scene Analysis for Indoor Environments" presentado en IJCNN 2022. El modelo resuelve simultaneamente segmentacion semantica, segmentacion de instancias, panoptica, orientacion de instancias y clasificacion de escena, todo ello con una unica red y un coste computacional contenido.

Este checkpoint concreto es un espejo no oficial (community mirror) de los pesos publicados originalmente en Google Drive por los autores. El repositorio anade una copia en `model.safetensors` y un `config.json`, pero los pesos son identicos a los originales. La variante aqui descrita ha sido preentrenada en ImageNet, despues en Hypersim y finalmente ajustada en SUN RGB-D con 37 clases semanticas.

Con 64,3 millones de parametros, el modelo es lo suficientemente ligero para ejecutarse en GPUs de consumo, lo que lo hace relevante para robotica movil, sistemas embebidos y aplicaciones de percepcion en tiempo real donde no es viable desplegar modelos de vision de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMSANet con dos codificadores ResNet34-NBt1D (RGB y profundidad) y fusion basada en atencion |
| Parametros totales | 64.305.658 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en FP32; el repo no publica variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth` (checkpoint original) y `.safetensors` (copia bit-exacta) |

## Arquitectura y entrenamiento

EMSANet emplea una arquitectura de dos ramas: un codificador ResNet34-NBt1D para la imagen RGB y otro identico para el mapa de profundidad. Las caracteristicas de ambas ramas se combinan mediante un modulo de fusion basado en atencion, y sobre esa representacion fusionada se montan cabezas especificas para cada tarea (semantica, instancias, panoptica, orientacion y clasificacion de escena). La eleccion de ResNet34 con normalizacion por lotes y convoluciones 1D (NBt1D) busca un equilibrio entre precision y eficiencia computacional.

El entrenamiento sigue una cadena de preentrenamiento en tres etapas: primero ImageNet sobre el codificador, despues Hypersim sobre el modelo completo y finalmente un ajuste fino supervisado en SUN RGB-D con 37 clases semanticas. El paper original describe el uso de aprendizaje multi-tarea conjunto, donde todas las cabezas se optimizan de forma simultanea compartiendo el tronco comun, lo que reduce el coste frente a entrenar un modelo independiente por tarea.

## Capacidades

- Segmentacion semantica densa de escenas interiores con 37 clases (muebles, superficies, objetos de oficina y hogar).
- Segmentacion de instancias y segmentacion panoptica (combinacion de semantica e instancias).
- Estimacion de orientacion de instancias (prediccion del angulo de rotacion de objetos).
- Clasificacion de escena global a partir de la imagen RGB-D.
- Procesamiento conjunto de modalidades RGB y profundidad con fusion por atencion.
- Inferencia multi-tarea en una sola pasada de red.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo puramente visual.

## Casos de uso

- Robotica movil de interior: el modelo puede alimentar el modulo de percepcion de un robot domestico o de servicio para identificar obstaculos, muebles y superficies navegables a partir de la camara RGB-D, con latencia baja gracias a sus 64,3M de parametros.
- Asistencia a personas con discapacidad visual: descripcion semantica del entorno (que objetos hay, donde estan y como estan orientados) integrada en un dispositivo vestible con camara de profundidad.
- Digitalizacion y modelado 3D de interiores: la segmentacion panoptica y la orientacion de instancias permiten reconstruir inventarios de mobiliario y planos semanticos a partir de capturas RGB-D.
- Automatizacion de inventario en retail y almacenes: deteccion y clasificacion de productos y estanterias en escenas interiores con camaras de profundidad fijas o moviles.
- Sistemas de realidad aumentada: anclar objetos virtuales sobre superficies reales requiere segmentacion semantica y estimacion de orientacion, ambas tareas cubiertas por el modelo.
- Investigacion en percepcion 3D: linea base reproducible para comparar metodos de segmentacion RGB-D sobre SUN RGB-D, con pesos verificables y licencia permisiva.
- Prototipado rapido en GPUs de consumo: al caber en tarjetas de gama media, sirve para iterar sobre pipelines de vision antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados reportados por los autores para este checkpoint en SUN RGB-D:

| Metrica | Valor |
|---|---|
| mIoU (semantica) | 48,47 |
| PQ (panoptica) | 52,84 |
| RQ | 60,67 |
| SQ | 86,01 |
| MAAE de orientacion | 14,10 |
| bAcc de escena | 57,22 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros modelos, ni datos de latencia o throughput medidos de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 260 MB solo para los pesos (64,3M de parametros x 4 bytes), mas activaciones; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. Tambien es viable en GPUs integradas de portatiles recientes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas de los ultimos anos.
- Opciones de despliegue: el modelo esta pensado para ejecutarse con el codigo oficial de TUI-NICR/EMSANet (PyTorch). No se distribuyen variantes GGUF ni ONNX en el repositorio; para despliegue en produccion habria que exportarlo manualmente.
- Latencia y throughput: no disponibles en la informacion proporcionada; el README oficial remite a las tablas del repositorio de GitHub para velocidades de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMSANet R34-NBt1D (este) | 64,3M | Segmentacion RGB-D multi-tarea | Imagen RGB + profundidad | Apache-2.0 | Hugging Face (espejo) y GitHub oficial |
| EMSANet variantes R18/R50 | no disponible en esta ficha | Segmentacion RGB-D multi-tarea | Imagen RGB + profundidad | Apache-2.0 | GitHub oficial TUI-NICR |
| Modelos de segmentacion 2D genericos (p. ej. Mask2Former, SegFormer) | no disponible | Segmentacion semantica/instancias RGB | Imagen RGB | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; para una comparativa rigurosa conviene consultar las tablas del paper original y del repositorio oficial.

## Limitaciones y advertencias

- Es un espejo no oficial: los autores originales no mantienen este repositorio y podrian solicitar su retirada.
- Entrenado exclusivamente en SUN RGB-D (escenas interiores); el rendimiento fuera de ese dominio (exteriores, industria, escenas muy distintas) no esta garantizado.
- Solo 37 clases semanticas; objetos no contemplados se asignaran a clases genericas o desconocidas.
- Requiere imagen RGB y mapa de profundidad alineados; no funciona con RGB unicamente.
- Riesgo de confusion en escenas con oclusiones severas, iluminacion atipica o sensores de profundidad ruidosos.
- Sin capacidades linguisticas ni de razonamiento: no debe presentarse como un modelo multimodal de proposito general.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda citar el paper original y verificar los terminos del repositorio oficial.
- No se han publicado analisis de sesgo demografico ni de robustez ante dominios adversos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/emsanet-r34-nbt1d-sunrgbd-hypersim
- Repositorio oficial: https://github.com/TUI-NICR/EMSANet
- Paper (arXiv): https://arxiv.org/abs/2207.04526
- DOI del paper: https://doi.org/10.1109/IJCNN55064.2022.9892852
- Dataset SUN RGB-D (espejo): https://huggingface.co/datasets/dronefreak/SUN-RGBD
