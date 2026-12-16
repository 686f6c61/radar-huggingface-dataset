# mobilint/YOLOv5n_0_5-face

## Resumen

YOLOv5n_0_5_face es un modelo de deteccion de rostros derivado de YOLOv5n, publicado por Mobilint en formato MXQv7 para su despliegue en aceleradores de la familia ARIES-RB. Se trata de una variante especializada de la arquitectura YOLOv5-face (origen en deepcam-cn/yolov5-face) con un factor de escala 0,5, lo que reduce el coste computacional a cambio de una capacidad de deteccion menor. El modelo se distribuye como artefacto compilado para inferencia, no como pesos entrenables en formato estandar.

La relevancia de esta publicacion radica en que incluye una verificacion de release reproducible con metricas declaradas sobre el conjunto WIDER FACE (3226 muestras, hard_ap 0,73857), junto con el hash SHA-256 del artefacto MXQ y la identificacion exacta del toolchain empleado. Esto permite auditar la integridad del binario y comparar el rendimiento antes y despues de la compilacion (retention_percent de 99,24 % en hard_ap).

El modelo no es un modelo de lenguaje ni un modelo multimodal generativo: es un detector de objetos de una sola etapa orientado exclusivamente a la localizacion de rostros. Su utilidad practica esta ligada al hardware de Mobilint y al pipeline de compilacion MXQ, no a un uso generico en GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5n (detector de una etapa, backbone CSP), variante face con escala 0,5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no aplica (deteccion de rostros, independiente del idioma) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB); el repositorio tambien incluye tag `onnx` |
| Tamano del artefacto | 2.420.945 bytes (aprox. 2,3 MB) |
| Modos de nucleo soportados | single, multi, global4, global8 |
| Variante | bias-correction |
| SHA-256 | 01139d561fb079e816606ca6377c34442c61ed3e49178bfe781a9db59339966b |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv5n-face, una red de deteccion de objetos de una sola etapa basada en el backbone CSP (Cross Stage Partial) de YOLOv5 en su variante nano. El sufijo `0_5` indica un factor de escala reducido respecto a la configuracion nano completa, lo que disminuye el numero de canales y, por tanto, el coste de inferencia. La cabeza de deteccion incorpora las modificaciones propias de YOLOv5-face para predecir cajas y puntos clave faciales (landmarks), aunque la evaluacion publicada solo reporta AP de deteccion de caja.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, la composicion del corpus ni sobre el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a un detector). La model card indica que el modelo proviene de deepcam-cn/yolov5-face y que el artefacto se genera mediante el pipeline de compilacion de Mobilint con variante `bias-correction`, un ajuste tipico para compensar el sesgo introducido por la cuantizacion en aceleradores de inferencia. La verificacion de release reporta una retencion del 99,24 % en hard_ap respecto al modelo de referencia, lo que sugiere que la perdida por compilacion y cuantizacion es marginal en esa metrica.

## Capacidades

- Deteccion de rostros en imagenes: localizacion de caras mediante cajas delimitadoras, con evaluacion oficial sobre WIDER FACE (protocolo hard_ap@1).
- Deteccion en escenas con rostros pequenos y oclusiones parciales, dado que la metrica reportada corresponde al subconjunto `hard` de WIDER FACE.
- Inferencia compilada para aceleradores ARIES-RB en cuatro modos de nucleo: single, multi, global4 y global8, lo que permite ajustar el reparto de computo entre nucleos.
- Ejecucion sobre artefacto MXQv7 con hash verificable, orientada a despliegue en produccion con control de integridad.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modo de pensamiento: es un detector puramente visual.
- No se declara soporte de vision generativa ni descripcion de imagenes; la salida es exclusivamente de deteccion.

## Casos de uso

- Control de acceso y presencia en dispositivos edge: el modelo se despliega en un acelerador ARIES-RB para detectar rostros en tiempo real en camaras de entrada, aprovechando el reducido tamano del artefacto (2,3 MB) y los modos de nucleo configurables para ajustar latencia y consumo.
- Anonimizacion automatica de imagenes: integrado en un pipeline de preprocesado, el detector localiza rostros antes de aplicar desenfoque o pixelado, lo que resulta util en publicacion de material audiovisual con requisitos de privacidad.
- Analisis de aforo y conteo de personas: en escenarios de vision artificial con camaras fijas, la deteccion de rostros permite estimar ocupacion en espacios controlados sin necesidad de identificar individuos.
- Automatizacion de recorte y encuadre en fotografia: el detector alimenta un paso posterior de cropping centrado en el rostro para generacion de avatares o miniaturas en aplicaciones de gestion de imagenes.
- Verificacion de calidad en pipelines de captura: en sistemas de registro documental o videollamada, el modelo comprueba la presencia y posicion del rostro antes de continuar el flujo, con la ventaja de ejecutarse en hardware de bajo consumo.
- Evaluacion comparativa de compilacion: el artefacto incluye metricas de retencion (99,24 % en hard_ap) y hash SHA-256, lo que lo convierte en una referencia util para validar que un pipeline de compilacion MXQ no degrada la precision del modelo original.
- Deteccion en entornos con recursos limitados: al tratarse de una variante 0,5 de YOLOv5n, es adecuado para placas embebidas donde un detector de mayor escala no cumpliria los requisitos de latencia o memoria.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles provienen de la verificacion de release del propio autor:

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| hard_ap | 0,73857 | WIDER FACE val (3226 muestras) | widerface/widerface-hard-ap@1 |
| Retencion hard_ap | 99,2395 % | WIDER FACE val | respecto al modelo de referencia |
| Release check | 1.5.1 | run 20261205T091459Z-db692336 | toolchain 2ce0bc8a4676 |

No se han publicado resultados de benchmarks adicionales (easy, medium, mAP en otros conjuntos) en la informacion disponible. Tampoco se reportan metricas de latencia o throughput en el artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 esta pensado para aceleradores ARIES-RB de Mobilint, no para GPU convencionales; el tamano de 2,3 MB sugiere un consumo de memoria muy reducido, pero no se publica la cifra.
- GPU recomendadas: no aplica en el formato distribuido. El modelo esta compilado para el acelerador ARIES-RB; para su uso en GPU seria necesario recompilar desde el modelo ONNX/YOLOv5-face original.
- Cabe en GPU consumer: no disponible en el formato MXQ. En su forma original (YOLOv5n-face escala 0,5), por tamano seria viable en cualquier GPU consumer, pero no se aportan datos de VRAM ni de rendimiento en ese escenario.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB con soporte de los modos single, multi, global4 y global8. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5n_0_5_face (este) | no disponible (escala 0,5 de YOLOv5n) | imagen; WIDER FACE hard_ap 0,73857 | hard_ap 0,73857 en WIDER FACE val | GPL-3.0 | Hugging Face (artefacto MXQ) y GitHub de Mobilint |
| YOLOv5n-face (deepcam-cn) | no disponible en la informacion | imagen | no disponible en la informacion | no disponible en la informacion | GitHub deepcam-cn/yolov5-face |
| YOLOv5-face escala completa | no disponible en la informacion | imagen | no disponible en la informacion | no disponible en la informacion | GitHub deepcam-cn/yolov5-face |

No se dispone de datos suficientes para comparar con alternativas como RetinaFace, SCRFD o BlazeFace, ya que la informacion proporcionada no incluye sus metricas ni sus artefactos. La comparativa se limita a la relacion con el proyecto de origen.

## Limitaciones y advertencias

- El artefacto distribuido es un binario MXQv7 compilado para ARIES-RB; no es portable a GPU o CPU sin recompilacion desde el modelo original. Esto limita su uso fuera del ecosistema Mobilint.
- La licencia GPL-3.0 es copyleft: cualquier distribucion de software que integre el modelo debe cumplir las obligaciones de la GPL, lo que puede ser incompatible con productos propietarios cerrados.
- Solo se publica la metrica hard_ap en WIDER FACE; no hay datos de easy o medium, ni de falsos positivos en escenas sin rostros, lo que dificulta estimar el comportamiento en produccion.
- No se documenta el dataset de entrenamiento ni la composicion demografica, por lo que no es posible evaluar sesgos por genero, edad o etnia en la deteccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos propios de un detector de una etapa con escala reducida, especialmente en rostros muy pequenos u ocluidos.
- La variante `bias-correction` y la cuantizacion asociada al pipeline MXQ pueden introducir diferencias de comportamiento respecto al modelo original; la retencion reportada (99,24 %) solo cubre hard_ap, no otras metricas.
- No hay informacion sobre latencia, throughput ni consumo energetico, datos criticos para validar el despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5n_0_5_face
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv5n_0_5_face
- Proyecto de origen YOLOv5-face: https://github.com/deepcam-cn/yolov5-face
