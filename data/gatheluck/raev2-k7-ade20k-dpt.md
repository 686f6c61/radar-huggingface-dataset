# gatheluck/raev2-k7-ade20k-dpt

## Resumen

raev2-k7-ade20k-dpt es un modelo de segmentacion semantica de imagenes desarrollado por gatheluck, construido mediante fine-tuning del backbone facebook/dinov3-vitl16-pretrain-lvd1689m (DINOv3 ViT-L/16) con una cabeza de decodificacion DPT. El modelo esta especializado en el dataset ADE20K, un benchmark estandar de segmentacion semantica de escenas con 150 categorias, y se distribuye a traves del repositorio vision-model-baselines del autor, orientado a establecer lineas base reproducibles para tareas de vision.

El modelo forma parte de la familia raev2 y se publica como baseline de segmentacion. Su relevancia radica en que reutiliza los pesos preentrenados de DINOv3 ViT-L/16, un backbone de ultima generacion con representaciones densas de alta calidad, y lo adapta a una tarea downstream concreta mediante la arquitectura DPT, que combina caracteristicas multi-escala del transformer para producir mapas de segmentacion densos.

La informacion publica disponible es limitada: el repositorio ocupa 0,2 GB, no registra descargas ni likes en el momento de la consulta, y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face. No se han publicado detalles sobre hiperparametros de entrenamiento, composicion del dataset ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L/16 (backbone) + cabeza de decodificacion DPT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (licencia especifica de DINOv3, acceso restringido) |
| Formato de pesos | no disponible (repo de 0,2 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El modelo combina un backbone transformer de vision DINOv3 en configuracion ViT-L/16 (parche de 16x16, variante Large) con una cabeza DPT (Dense Prediction Transformer). DPT es una arquitectura disenada para tareas de prediccion densa que reassambla las representaciones de distintas capas del transformer en un mapa de resolucion completa mediante modulos de fusion multi-escala, lo que permite obtener segmentaciones con bordes bien definidos a partir de caracteristicas de patch.

El backbone DINOv3 ViT-L/16 fue preentrenado por Meta con el objetivo de auto-supervision LVD-1689M (un corpus de 1.689 millones de imagenes segun la nomenclatura del checkpoint). Sobre esa base, gatheluck ha realizado un fine-tuning supervisado en ADE20K para la tarea de segmentacion semantica. No se dispone de informacion sobre el numero de epocas, la estrategia de congelacion de capas, la resolucion de entrenamiento ni el uso de tecnicas como RLHF (no aplicable en vision) o data augmentation.

## Capacidades

- Segmentacion semantica de imagenes de escena: asigna una etiqueta de clase a cada pixel entre las 150 categorias de ADE20K (cielo, carretera, edificio, vegetacion, personas, mobiliario, etc.).
- Prediccion densa a nivel de pixel gracias a la cabeza DPT, que reconstruye resolucion espacial a partir de los tokens de patch del ViT.
- Transferencia de representaciones DINOv3: el backbone aporta caracteristicas robustas para objetos, texturas y estructura de escena.
- No soporta tool calling ni function calling (es un modelo puramente visual, no generativo de texto).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision-language, audio ni generacion de texto.

## Casos de uso

- Segmentacion de escenas urbanas para conduccion autonoma: el modelo etiqueta pixel a pixel elementos como carretera, acera, vehiculos y senalizacion, util para construir mapas semanticos de entorno a partir de camaras monoculares.
- Analisis de imagenes de interior para realidad aumentada: permite identificar suelos, paredes y mobiliario, facilitando la colocacion de objetos virtuales con oclusion correcta.
- Preprocesado en pipelines de vision por computador: generar mascaras semanticas que alimenten etapas posteriores de deteccion, tracking o reconstruccion 3D.
- Anotacion asistida de datasets: usar las predicciones del modelo como pre-etiquetado para acelerar el etiquetado humano en proyectos de segmentacion con categorias ADE20K.
- Monitorizacion ambiental y agricultura: segmentar vegetacion, suelo y estructuras en imagenes aereas o terrestres para estimar cobertura vegetal o detectar cambios.
- Investigacion en representaciones visuales: servir como baseline para estudiar la calidad de las caracteristicas de DINOv3 ViT-L/16 en tareas densas, comparando variantes de cabeza y estrategias de fine-tuning.
- Edicion de imagenes y composicion: generar mascaras por region para reemplazo de fondo, retoque selectivo o aplicacion de efectos localizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; un ViT-L/16 (aproximadamente 300 millones de parametros en el backbone) mas la cabeza DPT requiere del orden de 2-4 GB en FP16 para lotes pequenos, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del backbone, una GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) seria suficiente en teoria, pero no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, segun el tamano del backbone, aunque no verificado.
- Opciones de despliegue: no disponible. Al ser un modelo de vision con arquitectura transformer estandar, podria servirse con frameworks como PyTorch, TorchScript u ONNX, pero no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Dataset | Licencia | Acceso |
|---|---|---|---|---|---|
| raev2-k7-ade20k-dpt | DINOv3 ViT-L/16 + DPT | Segmentacion semantica | ADE20K | dinov3-license | Restringido (gated) |
| Segment Anything (SAM) | ViT-H / ViT-B | Segmentacion promptable | SA-1B | Apache 2.0 | Abierto |
| Mask2Former (ADE20K) | Swin-L / ResNet | Segmentacion semantica e instancias | ADE20K, COCO | Attribution-NonCommercial | Abierto |
| DINOv2 + linear head | ViT-L/14 | Segmentacion (lineal) | ADE20K | Apache 2.0 | Abierto |

La comparativa es orientativa: no se dispone de metricas de rendimiento del modelo raev2 en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas de mIoU frente a estas alternativas.

## Limitaciones y advertencias

- Acceso restringido: el modelo requiere aceptar condiciones en Hugging Face (gated), lo que limita su descarga y uso automatizado.
- Licencia dinov3-license: es una licencia especifica de DINOv3, no una licencia open source estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Dominio limitado a ADE20K: las 150 categorias del dataset condicionan las clases que el modelo puede predecir; objetos fuera de ese vocabulario no se segmentaran correctamente.
- Sin datos de rendimiento publicados: no hay metricas de mIoU ni comparaciones oficiales, lo que impide evaluar su calidad frente a alternativas.
- Riesgo de sesgo: el dataset ADE20K tiene una distribucion de escenas concreta (interiores y exteriores de estilo occidental), lo que puede degradar el rendimiento en dominios visuales distintos (imagenes medicas, satelitales, industriales).
- Sin capacidades de lenguaje: no procesa texto ni instrucciones; cualquier uso requiere integrarlo en un pipeline externo.
- Informacion de entrenamiento ausente: se desconocen hiperparametros, resolucion de entrada y estrategia de fine-tuning, lo que dificulta la reproducibilidad.
- Sin garantias de produccion: al no haber benchmarks ni documentacion tecnica detallada, no se recomienda su despliegue en entornos criticos sin una evaluacion previa propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-ade20k-dpt
- Modelo base (DINOv3 ViT-L/16): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Perfil del autor: https://huggingface.co/gatheluck
- Dataset ADE20K: https://ade20k.csail.mit.edu/
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
