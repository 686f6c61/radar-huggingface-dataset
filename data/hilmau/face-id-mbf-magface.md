# hilmau/face-id-mbf-magface

## Resumen

Face-id MBF-MagFace es un modelo de verificación y reconocimiento facial basado en la arquitectura MobileFaceNet, una red convolucional ligera disenada especificamente para la extraccion de embeddings faciales en entornos con recursos limitados. Lo desarrolla el autor hilmau (usuario hilmau en Hugging Face) como trabajo practico final del proyecto face-id, y se publica bajo el identificador hilmau/face-id-mbf-magface. Resuelve el problema de comparar dos rostros para determinar si pertenecen a la misma identidad, generando vectores de 512 dimensiones que se comparan mediante similitud coseno tras normalizacion L2.

El modelo se entrena con la funcion de perdida MagFace sobre el conjunto CASIA-WebFace, con semilla 0, y se selecciona por el menor EER (Equal Error Rate) en la particion de validacion por identidad. La relevancia actual es limitada: se trata de un artefacto academico con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados en la informacion disponible. No obstante, su interes tecnico reside en que combina una arquitectura eficiente (MobileFaceNet) con una perdida de margen adaptativo (MagFace), lo que permite obtener embeddings faciales utiles en hardware modesto.

La informacion disponible es escasa: el repositorio ocupa 0.0 GB, no se declara licencia, no se indican idiomas y no hay pipeline definido. Los pesos se distribuyen como un unico archivo `best.pt` en formato PyTorch, y el autor remite al repositorio de GitHub del proyecto para el codigo de carga y el preprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (red convolucional ligera) con perdida MagFace |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |
| Dimension del embedding | 512 |
| Entrada | caras RGB alineadas a 5 puntos, recortes de 112 x 112, pixeles normalizados a [-1, 1] |
| Dataset de entrenamiento | CASIA-WebFace |
| Dataset de evaluacion | LFW (reportado como conjunto de prueba) |
| SHA-256 del artefacto | a3db57cfe33a8f484507ecf39047c0c3fc46bf322a59a5af0b141cb44c4e3bc7 |

## Arquitectura y entrenamiento

MobileFaceNet es una variante compacta de red convolucional profunda pensada para reconocimiento facial en dispositivos con recursos limitados. Frente a backbones mas pesados como ResNet-100 o IResNet, reduce el numero de parametros y operaciones manteniendo una capacidad de discriminacion razonable para tareas de verificacion 1:1 y de identificacion 1:N en entornos controlados. El modelo produce un embedding de 512 dimensiones por rostro, que se normaliza en L2 y se compara mediante similitud coseno.

El entrenamiento utiliza la perdida MagFace, una variante de las perdidas de margen angular (ArcFace, CosFace) que asigna un margen adaptativo en funcion de la calidad del rostro: los rostros de alta calidad reciben un margen mayor y los de baja calidad un margen menor. Esto mejora la separabilidad de las identidades y aporta cierta robustez frente a muestras degradadas. El conjunto de entrenamiento y validacion es CASIA-WebFace, con semilla 0, y la seleccion del checkpoint se realiza por el menor EER en la particion de validacion por identidad. LFW se emplea como conjunto de prueba en las evaluaciones reportadas. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o refinamiento adicional.

El preprocesado es un requisito operativo estricto: las caras deben estar alineadas a cinco puntos y recortadas a 112 x 112 pixeles, con normalizacion a [-1, 1]. El autor indica que para esta arquitectura debe configurarse la variable `FR_ARCFACE_TORCH` segun el README del proyecto, y que la carga se realiza mediante `faceid.train.models.load_backbone`.

## Capacidades

- Verificacion facial 1:1: determina si dos imagenes de rostro corresponden a la misma identidad comparando embeddings de 512 dimensiones con similitud coseno.
- Identificacion facial 1:N: permite buscar la identidad mas probable de un rostro dentro de una galeria previamente indexada.
- Extraccion de embeddings faciales: genera representaciones vectoriales normalizadas en L2 aptas para indexacion y busqueda por similitud.
- Reconocimiento en hardware modesto: al derivar de MobileFaceNet, esta pensado para entornos con recursos computacionales limitados.
- Robustez parcial ante rostros de baja calidad: la perdida MagFace modula el margen segun la calidad de la muestra.
- No soporta tool calling ni function calling: es un modelo de vision, no un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni otras modalidades fuera del rostro.

## Casos de uso

- Control de acceso en edificios: el modelo puede verificar la identidad de un empleado comparando una captura en vivo con su embedding almacenado, gracias a su bajo coste computacional y a la entrada estandarizada de 112 x 112.
- Autenticacion en aplicaciones moviles: al derivar de MobileFaceNet, es adecuado para ejecucion en dispositivos con recursos limitados, generando un embedding de 512 dimensiones y comparandolo con el registro del usuario.
- Deduplicacion de registros fotograficos: indexar embeddings de una base de imagenes y agrupar los que superen un umbral de similitud coseno para detectar la misma persona en multiples registros.
- Investigacion academica en reconocimiento facial: sirve como linea base reproducible para comparar perdidas de margen (MagFace frente a ArcFace o CosFace) sobre CASIA-WebFace.
- Verificacion en puntos de atencion presencial: comparar la imagen del documento de identidad con una captura en el momento de la atencion, siempre que se respeten los requisitos de alineacion a cinco puntos.
- Prototipado de sistemas de identificacion en entornos controlados: permite montar rapidamente un pipeline de embeddings y busqueda por similitud sin depender de backbones pesados.
- Docencia y experimentacion: su publicacion como artefacto academico con SHA-256 verificable facilita la reproduccion de resultados en cursos de vision por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que LFW se uso en las evaluaciones reportadas y que el checkpoint se selecciono por el menor EER en la particion de validacion por identidad de CASIA-WebFace, pero no se incluyen cifras concretas de EER, accuracy ni de otros conjuntos de evaluacion en la model card consultada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al derivar de MobileFaceNet, el consumo esperado es bajo, pero no se aportan cifras.
- GPU recomendadas: no disponible. Por la naturaleza ligera de la arquitectura, una GPU consumer moderna seria suficiente, aunque no se confirma en la documentacion.
- Compatibilidad con GPU consumer: probablemente si, dado el diseno de MobileFaceNet, pero no se confirma en la informacion disponible.
- Opciones de despliegue: el autor indica que los pesos se cargan con `faceid.train.models.load_backbone` del repositorio del proyecto. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia, que en cualquier caso no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales y no a metricas.

| Modelo | Arquitectura | Embedding | Dataset de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| face-id MBF-MagFace (este modelo) | MobileFaceNet + MagFace | 512 | CASIA-WebFace | no disponible | Hugging Face (0 descargas) |
| InsightFace (paquete) | ArcFace, varios backbones (ResNet, MobileFaceNet) | 512 | MS1M, Glint360K, etc. | MIT (codigo) | GitHub, PyPI |
| Facenet-PyTorch | InceptionResnetV1, MTCNN | 512 | VGGFace2, CASIA-WebFace | MIT | GitHub, PyPI |
| Dlib face recognition | ResNet de 29 capas | 128 | no disponible publicamente | Boost | dlib.net |

La comparativa con metricas (EER en LFW u otros) no esta disponible para este modelo, por lo que no es posible establecer una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible. Los modelos entrenados con CASIA-WebFace pueden presentar sesgos demograficos derivados de la composicion del dataset, pero no se aportan datos al respecto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la verificacion, cuyo umbral debe calibrarse segun el caso de uso.
- Limitaciones de contexto o idioma: no aplica idioma, pero el modelo exige caras alineadas a cinco puntos y recortes exactos de 112 x 112 con normalizacion a [-1, 1]; desviarse de este preprocesado degrada el rendimiento.
- Restricciones de licencia: la licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido. El autor indica que los pesos se comparten para demostracion academica e investigacion.
- Caveat para produccion: el modelo tiene cero descargas y cero likes, sin benchmarks publicados en la informacion consultada, por lo que no hay evidencia externa de su robustez en dominios distintos de CASIA-WebFace y LFW.
- Dependencia del codigo del proyecto: la carga requiere `faceid.train.models.load_backbone` y la configuracion de `FR_ARCFACE_TORCH`, lo que ata el uso a un repositorio concreto.
- Consideraciones legales y eticas: el reconocimiento facial esta sujeto a regulacion estricta en muchas jurisdicciones (por ejemplo, el RGPD en la Union Europea); debe evaluarse el consentimiento y la base legal antes de cualquier despliegue.
- Procedencia: el artefacto se corresponde con el artefacto de W&B `watch-wizards/face-recognition/mbf-magface-afin-s0:v0`, con SHA-256 verificable, lo que facilita la trazabilidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/hilmau/face-id-mbf-magface)
- [Codigo y preprocesado del proyecto en GitHub](https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d)
- [Resultados del proyecto (docs/resultados_perdidas.md)](https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md)
- [Artefacto de W&B](https://wandb.ai/watch-wizards/face-recognition/artifacts/model/mbf-magface-afin-s0/v0)
- [Dataset CASIA-WebFace en Hugging Face](https://huggingface.co/datasets/SaffalPoosh/casia_web_face)
