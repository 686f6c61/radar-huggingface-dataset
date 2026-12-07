# 22f3003138/dlp-w10-mosquito

## Resumen

El modelo `22f3003138/dlp-w10-mosquito` es un sistema de deteccion y clasificacion de mosquitos en dos etapas, publicado en Hugging Face por el usuario 22f3003138 en el marco de un proyecto formativo (DLP, semana 10). No se trata de un modelo de lenguaje, sino de un pipeline de vision por computador compuesto por un detector de objetos y un clasificador de imagenes. El repositorio ocupa 0,4 GB e incluye tres artefactos: `detector.pt`, `classifier.safetensors` y `pipeline_config.json`.

La primera etapa es un detector YOLO26 de Ultralytics entrenado para una unica clase (mosquito). La segunda etapa es un clasificador de especies basado en el backbone `eva02_base_patch14_448.mim_in22k_ft_in22k_in1k` de la libreria timm, con 6 clases de salida. El flujo de inferencia encadena ambas etapas: el detector localiza el mosquito, se recorta la caja superior con un margen del 0,15, se redimensiona a 448 pixeles y se clasifica con test-time augmentation por volteo horizontal.

El modelo es relevante por su caracter practico y reproducible: demuestra como combinar deteccion y clasificacion para tareas de entomologia aplicada (vigilancia de vectores, salud publica), con un pipeline documentado y parametrizado mediante un fichero de configuracion. La licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: detector YOLO26 (Ultralytics) + clasificador timm EVA-02 Base (ViT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en FP32/FP16 segun artefactos originales) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `detector.pt` (PyTorch/Ultralytics), `classifier.safetensors` (safetensors) |

## Arquitectura y entrenamiento

El sistema combina dos modelos independientes. El detector es un YOLO26 de Ultralytics configurado para una sola clase (mosquito), lo que simplifica la cabeza de deteccion y permite umbrales de confianza ajustados a un unico objeto de interes. El clasificador es un EVA-02 Base con patch size 14 y resolucion de entrada 448, preentrenado en ImageNet-22k y afinado posteriormente en ImageNet-1k (`mim_in22k_ft_in22k_in1k`), y reutilizado aqui como extractor de caracteristicas con una cabeza de 6 clases correspondientes a especies de mosquito.

No se dispone de informacion sobre el volumen del dataset de entrenamiento, la composicion de las clases, el numero de imagenes por especie, ni si se aplicaron tecnicas de aumento de datos mas alla del flip TTA en inferencia. El pipeline de inferencia esta documentado en `pipeline_config.json`: deteccion sobre la imagen con lado largo 1024 y `imgsz` 640, seleccion de la caja de mayor confianza, recorte cuadrado con margen 0,15 desde la imagen original, redimensionado a 448 y clasificacion con TTA por volteo.

## Capacidades

- Deteccion de mosquitos en imagenes con un detector YOLO26 de clase unica.
- Clasificacion de la especie del mosquito detectado entre 6 clases definidas en `pipeline_config.json`.
- Procesamiento de imagenes de entrada con resolucion de trabajo configurable (lado largo 1024, `imgsz` 640 en deteccion).
- Test-time augmentation por volteo horizontal en la etapa de clasificacion.
- Parametrizacion completa de preprocesado e inferencia mediante fichero JSON.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de procesamiento de audio.

## Casos de uso

- Vigilancia entomologica en salud publica: procesar trampas de luz o capturas fotograficas para identificar presencia y especie de mosquitos vectores (por ejemplo, *Aedes* o *Culex*) y priorizar intervenciones.
- Monitorizacion de especies invasoras: desplegar el pipeline en estaciones de captura para detectar la llegada de especies exoticas y activar alertas tempranas.
- Investigacion ecologica: automatizar el conteo y la clasificacion de muestras en estudios de biodiversidad, reduciendo el trabajo manual de identificacion taxonomica.
- Aplicaciones ciudadanas de ciencia participativa: permitir que usuarios envien fotografias y obtener una clasificacion preliminar de la especie observada.
- Control de plagas en entornos urbanos o agricolas: integrar el pipeline en sistemas de camaras para estimar la densidad de mosquitos por zona y ajustar tratamientos.
- Docencia y demostracion tecnica: servir como ejemplo reproducible de pipeline en dos etapas (deteccion + clasificacion) en cursos de vision por computador, dado que incluye configuracion y artefactos separados.
- Preprocesado para analisis posteriores: generar recortes etiquetados por especie que alimenten bases de datos o modelos de mayor resolucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; por el tamano del repositorio (0,4 GB) y la naturaleza de los modelos (YOLO26 pequeno/medio y EVA-02 Base a 448), se estima un consumo moderado, del orden de 2 a 6 GB en FP16, aunque no se confirma en la model card.
- GPU recomendadas: no especificadas por el autor; por arquitectura, una GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) seria suficiente para inferencia, y A100/H100 para lotes grandes.
- Cabe en GPU consumer: previsiblemente si, aunque el dato no esta confirmado.
- Opciones de despliegue: Ultralytics para la etapa de deteccion; timm/PyTorch para la etapa de clasificacion; el pipeline puede servirse con FastAPI, TorchServe o similar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `22f3003138/dlp-w10-mosquito` | Deteccion + clasificacion (YOLO26 + EVA-02 Base) | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| YOLOv8/v11 de Ultralytics (generico) | Deteccion de objetos | variable (n/s/m/l/x) | no aplica | AGPL-3.0 | Ultralytics / Hugging Face |
| DINOv2 (clasificacion/embedding) | Vision transformer | variable (ViT-S/B/L/g) | no aplica | Apache-2.0 (mayoria de variantes) | Hugging Face / Meta |
| EVA-02 original (`eva02_base_patch14_448`) | Clasificacion ImageNet | ~86 M | no aplica | MIT/Apache segun variante | Hugging Face / timm |

La comparativa es aproximada: no existen benchmarks publicados de este pipeline frente a alternativas, y los modelos citados cubren tareas parciales (solo deteccion o solo clasificacion) en lugar del flujo completo.

## Limitaciones y advertencias

- No se documenta el dataset de entrenamiento, por lo que se desconoce el sesgo hacia determinadas especies, condiciones de iluminacion, fondos o resoluciones.
- Riesgo de falsos positivos y negativos en la deteccion: al ser un detector de clase unica, cualquier objeto con morfologia similar puede activar la caja.
- La clasificacion depende de la calidad del recorte: si el detector falla, la etapa de clasificacion recibe una region incorrecta y la prediccion de especie no es fiable.
- Solo contempla 6 clases de especie; cualquier especie fuera de ese conjunto sera forzada a una de las clases conocidas.
- Sin informacion sobre metricas de validacion (mAP, accuracy por clase), no es posible evaluar su robustez en produccion.
- La licencia AGPL-3.0 obliga a liberar el codigo fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red; revisar implicaciones antes de uso comercial.
- Modelo sin capacidades de lenguaje: no debe confundirse con un LLM ni usarse para tareas de texto.
- Fecha de creacion en el repositorio (2026-12-07) y ausencia de descargas o likes: proyecto reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/22f3003138/dlp-w10-mosquito
- Ultralytics (framework de deteccion): https://github.com/ultralytics/ultralytics
- timm (libreria de modelos de vision): https://github.com/huggingface/pytorch-image-models
- Modelo base del clasificador en timm: `eva02_base_patch14_448.mim_in22k_ft_in22k_in1k`
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion disponible.
