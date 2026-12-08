# fparodi/macaca3d-face-weights

## Resumen

Macaca3D es un conjunto de pesos publicado en Hugging Face por el usuario fparodi que implementa un modelo morfable 3D (3D morphable model, 3DMM) de la cara de macacos, junto con un regresor monocular de reconstruccion 3D en tiempo real. No es un modelo de lenguaje: es un paquete de vision por computador orientado a la reconstruccion facial de primates, pensado para investigacion en neurociencia y analisis de comportamiento animal. El paquete incluye el modelo morfable articulado, una matriz de upsampling a malla densa, una red regresora de imagen unica, un detector facial y un estimador de landmarks.

El repositorio ocupa 1,0 GB y contiene cinco artefactos: el modelo morfable base (`macaca3dmm_v1.npz`, 51 MB) con una malla base de 6.195 vertices, un rig de 6 articulaciones y 49 expresiones; una matriz de upsampling dispersa hacia la topologia densa de 24.679 vertices derivada de TC; la red `Macaca3D-Net v3` (351 MB) basada en DINOv2-Base con un puente de expresion acotado y una mascara de 5 clases; el detector `PrimateFace v2.1 RF-DETR-Medium` en ONNX (115 MB); y el estimador de landmarks `PrimateFace v2.1 RTMPose-M` en TorchScript (60 MB) con 68 puntos y compuerta de visibilidad facial.

Su relevancia radica en que cubre un nicho poco atendido: la mayoria de modelos morfables faciales 3D estan entrenados sobre caras humanas, y adaptarlos a primates requiere topologias y expresiones especificas. Macaca3D ofrece una alternativa abierta (licencia MIT) para reconstruccion monocular en tiempo real, con pesos ya empaquetados y una demo interactiva en Spaces. El repositorio no incluye informacion sobre datos de entrenamiento, benchmarks ni idiomas, y la model card es muy escueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo morfable 3D articulado (malla base + rig de 6 articulaciones + 49 expresiones) y red regresora DINOv2-Base con puente de expresion acotado |
| Parametros totales | no disponible (el repo pesa 1,0 GB; el regresor ocupa 351 MB en disco) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en npz, pt, onnx y ts sin cuantizar) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | npz (modelo morfable y matriz de upsampling), pt (regresor), onnx (detector), ts TorchScript (landmarks) |

## Arquitectura y entrenamiento

El paquete combina un modelo morfable estadistico con un pipeline de regresion neuronal. El modelo morfable `macaca3dmm_v1.npz` define una malla base de 6.195 vertices con un rig de 6 articulaciones y 49 expresiones faciales; la matriz `S_up_coarse_to_fine.npz` permite pasar de esa malla base a una topologia densa de 24.679 vertices obtenida a partir de TC, con topologia quad/UV. La red `Macaca3D-Net v3` es un regresor de imagen unica construido sobre DINOv2-Base, con un puente de expresion acotado y una cabeza de mascara de 5 clases. El detector de caras es RF-DETR-Medium en ONNX y el estimador de landmarks es RTMPose-M en TorchScript, con 68 puntos y una compuerta de visibilidad facial.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detalla el esquema de entrenamiento del regresor ni el proceso de construccion del modelo morfable a partir de las TC. La innovacion principal es la combinacion de un modelo morfable especifico de primate con un regresor monocular en tiempo real y un detector/landmarker especializados en caras de macaco, todo empaquetado con licencia permisiva.

## Capacidades

- Reconstruccion 3D monocular de caras de macaco a partir de una sola imagen.
- Modelado morfable articulado con 6 articulaciones y 49 expresiones faciales.
- Malla densa de 24.679 vertices mediante matriz de upsampling desde la malla base de 6.195 vertices.
- Deteccion de caras de primate con RF-DETR-Medium (ONNX).
- Estimacion de 68 landmarks faciales con compuerta de visibilidad (RTMPose-M, TorchScript).
- Clasificacion de mascara facial en 5 clases por parte de la red regresora.
- Seguimiento monocular en tiempo real (la model card menciona un tracker en tiempo real y una demo en video).
- Reconstruccion en ejemplares silvestres (la model card incluye una imagen de reconstrucciones de macacos en libertad).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Neurociencia del comportamiento: analisis de expresiones faciales de macacos en experimentos de laboratorio, usando las 49 expresiones del modelo morfable para cuantificar estados faciales de forma objetiva.
- Etologia de campo: reconstruccion 3D de caras de macacos silvestres a partir de video monoculo, gracias al detector y al landmarker especializados que funcionan sobre imagenes en libertad.
- Seguimiento en tiempo real: integracion del tracker monocular en pipelines de captura en vivo para registrar la pose y la expresion facial cuadro a cuadro.
- Interfaz animal-computador: uso de la malla densa y de los landmarks para mapear movimientos faciales a senales de control en estudios de comunicacion primate.
- Docencia y divulgacion: la demo interactiva en Spaces permite explorar el modelo morfable y visualizar reconstrucciones sin infraestructura propia.
- Investigacion comparada: al ser un modelo morfable abierto y especifico de primate, sirve como linea base para comparar con modelos morfables humanos y estudiar diferencias morfologicas.
- Anotacion asistida: el detector y el landmarker pueden preanotar caras de macaco en grandes conjuntos de imagenes antes de la revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el regresor pesa 351 MB en disco, el detector 115 MB y el landmarker 60 MB, por lo que el pipeline completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por el tamano de los componentes (DINOv2-Base, RF-DETR-Medium, RTMPose-M) es razonable esperar que funcione en RTX 3060/4060 o superiores, aunque no hay confirmacion oficial.
- Cabe en GPU de consumo: si, segun los tamanos de los artefactos; no se detalla el modelo concreto.
- Opciones de despliegue: ONNX Runtime para el detector, TorchScript para el landmarker y PyTorch para el regresor; la demo esta publicada como Space en Hugging Face.
- Latencia y throughput: no disponibles; la model card afirma seguimiento en tiempo real pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Macaca3D | 3DMM de primate + regresor monocular | no disponible | no aplica | MIT | Hugging Face |
| Modelos 3DMM humanos (p. ej. FLAME, DECA) | 3DMM de cara humana | no disponible | no aplica | varian (a menudo no comercial) | Repos academicos |
| PrimateFace (detector/landmarker incluidos) | Deteccion y landmarks de primate | no disponible | no aplica | MIT (segun este repo) | Incluido en este paquete |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos, composicion del dataset ni protocolo de evaluacion; no hay garantia de generalizacion a especies de macaco distintas de las usadas en el entrenamiento.
- Riesgo de reconstruccion incorrecta ante oclusiones, poses extremas o iluminacion adversa; no se aportan metricas de error.
- El modelo esta especializado en caras de macaco: no debe usarse para caras humanas ni para otras especies sin validacion.
- No hay informacion sobre el origen de las imagenes de entrenamiento ni sobre consentimiento o permisos eticos, aspecto relevante en investigacion con animales.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion sobre el dataset subyacente puede plantear dudas sobre la procedencia de los datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es minima; conviene validar el pipeline antes de usarlo en produccion.
- No se especifican requisitos de hardware ni latencias, por lo que el rendimiento en tiempo real debe medirse en el entorno de destino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fparodi/macaca3d-face-weights
- Demo interactiva (3D Studio): https://huggingface.co/spaces/fparodi/macaca3d
