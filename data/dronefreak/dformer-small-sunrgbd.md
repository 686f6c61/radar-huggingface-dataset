# dronefreak/dformer-small-sunrgbd

## Resumen

DFormer-S es un modelo de segmentacion semantica RGB-D desarrollado por el grupo VCIP de la Universidad de Nankai (Bowen Yin, Xuying Zhang, Zhong-Yu Li, Li Liu, Ming-Ming Cheng y Qibin Hou) y presentado en ICLR 2024. Resuelve la tarea de segmentacion semantica de escenas interiores combinando informacion de color (RGB) y de profundidad (depth) en un unico encoder. Con solo 18,8 millones de parametros, esta variante "Small" esta pensada para despliegue eficiente en entornos con recursos limitados.

El checkpoint alojado en `dronefreak/dformer-small-sunrgbd` es un espejo no oficial de los pesos originales, publicado bajo licencia MIT y entrenado sobre el dataset SUN RGB-D. Los pesos son identicos a los del repositorio oficial; el mirror anade una copia en `safetensors`, un `config.json` con metadatos y el encoder preentrenado en `pretrained/`. Reporta un mIoU de 50,0 en SUN RGB-D a escala unica.

La relevancia actual del modelo radica en su enfoque de "repensar" el aprendizaje de representaciones RGB-D: en lugar de tratar la profundidad como un canal adicional o una rama paralela, DFormer disena un encoder que extrae caracteristicas geometricas de la profundidad de forma nativa. Esto lo convierte en una referencia compacta para tareas de comprension de escenas interiores (robots domesticos, realidad aumentada, escaneo 3D).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFormer (encoder RGB-D con decodificador ligero) |
| Parametros totales | 18.752.229 (18,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32; cuantizacion no documentada) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | `.pth` (original), `.safetensors`, `.pth.tar` (encoder preentrenado) |

## Arquitectura y entrenamiento

DFormer es un transformer de vision especificamente disenado para segmentacion semantica RGB-D. A diferencia de aproximaciones previas que concatenan profundidad al RGB o usan dos ramas separadas, el encoder aprende representaciones geometricas directamente de la profundidad mediante bloques de atencion que modelan la estructura espacial. El modelo se compone de un encoder RGB-D preentrenado en ImageNet-1K (con profundidad) y un decodificador ligero para la prediccion densa por pixel.

El checkpoint de este repositorio se ha afinado sobre SUN RGB-D, un dataset de escenas interiores con anotaciones semanticas densas. La variante Small reduce el numero de bloques y dimensiones respecto a las versiones Base y Large, lo que explica sus 18,8 M de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de segmentacion). El encoder preentrenado se distribuye en `pretrained/DFormer_Small.pth.tar` y, segun la model card, debe cargarse con `weights_only=False` porque el archivo almacena argumentos de entrenamiento.

## Capacidades

- Segmentacion semantica densa de escenas interiores a partir de pares RGB + profundidad.
- Fusión nativa de informacion RGB y geometrica (depth) en un unico encoder.
- Prediccion por pixel con etiquetas de clase (pared, suelo, mueble, etc., segun el esquema de SUN RGB-D).
- Inferencia eficiente gracias a su tamano reducido (18,8 M de parametros).
- Uso como encoder preentrenado para tareas posteriores de vision (transferencia a otros datasets RGB-D).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni modo "thinking".
- No procesa audio ni texto; su entrada es exclusivamente visual (RGB + depth).

## Casos de uso

- Robotica domestica: el modelo permite a un robot movil segmentar el suelo, paredes y muebles en tiempo real para navegacion y manipulacion, aprovechando la entrada de profundidad que ya proporcionan sensores como RealSense o Kinect.
- Realidad aumentada: segmentacion de superficies y objetos en interiores para anclar contenido virtual sobre geometria real; la fusion RGB-D mejora la precision en superficies planas y bordes.
- Reconstruccion 3D y escaneo de interiores: etiquetado semantico de nubes de puntos proyectadas a imagen para generar mapas semanticos de habitaciones.
- Asistencia a personas con discapacidad visual: descripcion de escenas interiores a partir de la segmentacion (deteccion de obstaculos, puertas, escaleras) en dispositivos de bajo consumo.
- Preprocesado para modelos generativos: mascaras semanticas que alimentan pipelines de edicion de imagen o sintesis de interiores condicionada por geometria.
- Investigacion en vision RGB-D: linea base compacta para comparar tecnicas de fusion multimodal y para ablaciones con bajo coste computacional.
- Automatizacion de inventario en retail: segmentacion de estanterias y productos en entornos interiores con camaras de profundidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mIoU (SUN RGB-D, escala unica) | 50,0 |

Este es el unico resultado reportado en la informacion disponible. La model card remite al repositorio oficial para tablas completas y detalles de evaluacion. No se han publicado en la informacion disponible resultados de otros benchmarks (NYUv2, Cityscapes, etc.) para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (18,8 M de parametros, ~75 MB de pesos); el consumo real depende del tamano de la imagen de entrada y del batch.
- GPU recomendadas: cualquier GPU moderna sirve; para produccion con lotes grandes se recomienda RTX 3090/4090, A100 o H100. Para inferencia en tiempo real en robotica, una Jetson Orin o una RTX 4060 son suficientes.
- Cabe holgadamente en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: el modelo se carga con el codigo oficial de DFormer (PyTorch). No hay integracion documentada con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision). Es posible exportarlo a ONNX o TensorRT para optimizacion, aunque no esta documentado en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por su tamano, se espera inferencia en milisegundos por imagen en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | mIoU SUN RGB-D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFormer-S (este) | 18,8 M | RGB + depth | 50,0 | MIT | Hugging Face (mirror) |
| DFormer-B | no disponible en la informacion | RGB + depth | no disponible en la informacion | MIT | Repo oficial |
| DFormer-L | no disponible en la informacion | RGB + depth | no disponible en la informacion | MIT | Repo oficial |

No se dispone en la informacion proporcionada de datos de modelos alternativos (por ejemplo, CMX, Gemini o TokenFusion) para establecer una comparativa cuantitativa rigurosa. Se recomienda consultar las tablas del paper original para comparaciones con el estado del arte.

## Limitaciones y advertencias

- Es un mirror no oficial: los autores originales no han validado este repositorio; cualquier problema de integridad debe contrastarse con el repositorio oficial.
- Entrenado exclusivamente en SUN RGB-D (escenas interiores); el rendimiento en exteriores o en dominios distintos puede degradarse notablemente.
- Requiere entrada de profundidad alineada con el RGB; sin sensor depth o con depth sintetica de baja calidad, la precision cae.
- Riesgo de confusion entre clases visualmente similares (por ejemplo, distintos tipos de muebles) y de errores en bordes y objetos pequenos, comun en segmentacion densa.
- Sesgos derivados del dataset: sobrerrepresentacion de ciertos tipos de habitaciones y estilos de interior; posible sesgo geografico y cultural en las escenas de SUN RGB-D.
- No es un modelo generativo: no produce texto ni razonamiento; no debe usarse para tareas de lenguaje.
- Licencia MIT permite uso comercial, pero se recomienda citar el trabajo original y revisar los terminos del dataset SUN RGB-D si se redistribuyen datos.
- La carga del encoder en `.pth.tar` requiere `weights_only=False`, lo que implica riesgos de seguridad al deserializar archivos pickle de origen no verificado.
- No hay garantias de soporte ni mantenimiento del mirror; la fecha de actualizacion es reciente pero el autor es un particular.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dformer-small-sunrgbd
- Paper (arXiv): https://arxiv.org/abs/2309.09668
- Repositorio oficial: https://github.com/VCIP-RGBD/DFormer
- Dataset mirror: https://huggingface.co/datasets/dronefreak/SUN-RGBD
