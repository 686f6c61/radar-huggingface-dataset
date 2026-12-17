# mmdmarusu/motion-studio-models

## Resumen

Motion Studio Models es un paquete de pesos ONNX y checkpoints de terceros que el autor `mmdmarusu` redistribuye para alimentar Motion Studio, una herramienta que genera animaciones VMD (formato de MikuMikuDance) a partir de video. El repositorio no contiene un modelo entrenado por el autor, sino un conjunto de estimadores ya existentes organizados en la misma estructura de carpetas que espera la herramienta (`models/`), de modo que su script `library.bat` pueda descargarlos de una sola vez.

El paquete incluye tres componentes: SAM 3D Body con backbone DINOv3 (estimación 3D de cuerpo y manos, de Meta), el código de DINOv3 necesario para ejecutarlo (sin pesos propios) y un detector de personas YOLOX-m en ONNX entrenado sobre COCO. El repositorio ocupa 3,5 GB y su relevancia es práctica: simplifica el despliegue de un pipeline de captura de movimiento basado en video para la comunidad MMD, aunque no aporta innovación arquitectónica ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline heterogéneo: SAM 3D Body (estimación 3D de cuerpo y manos) con backbone DINOv3 + detector YOLOX-m (ONNX) |
| Parametros totales | No disponible (no se publican recuentos por componente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; YOLOX-m se distribuye en ONNX, SAM 3D Body como checkpoint `.ckpt` |
| Idiomas soportados | No aplica (entrada de video/imagen) |
| Licencia | Mixta: SAM License (SAM 3D Body), DINOv3 License (código DINOv3), Apache-2.0 (YOLOX-m) |
| Formato de pesos | `.ckpt` (SAM 3D Body), `.pt` (mhr_model.pt), `.onnx` (YOLOX-m) |

## Arquitectura y entrenamiento

El repositorio agrupa tres artefactos sin modificar respecto a sus distribuciones originales. `sam-3d-body-dinov3/` contiene el checkpoint `model.ckpt`, la configuración `model_config.yaml` y el modelo corporal `assets/mhr_model.pt` de SAM 3D Body, un estimador de pose 3D de cuerpo y manos publicado por Meta que utiliza DINOv3 como backbone visual. `torch_hub/facebookresearch_dinov3_main/` incluye únicamente el código de DINOv3 necesario para cargar ese backbone, sin pesos. `rtmlib/yolox_m.onnx` es el detector de personas YOLOX-m de Megvii, entrenado sobre COCO y distribuido en formato ONNX para inferencia.

No se proporciona información sobre el número de tokens, la composición del dataset ni el procedimiento de entrenamiento de ninguno de los componentes; todos son modelos preexistentes de terceros y el autor actúa como redistribuidor. La única innovación de ingeniería del paquete es la organización de los archivos para que la herramienta Motion Studio los descargue automáticamente mediante `library.bat` y el archivo `model_repo.txt`.

## Capacidades

- Detección de personas en imagen o fotograma de video mediante YOLOX-m (ONNX, entrenado en COCO).
- Estimación de pose 3D de cuerpo completo y manos mediante SAM 3D Body con backbone DINOv3.
- Generación de animaciones VMD para MikuMikuDance a partir de video, cuando los modelos se usan dentro de Motion Studio.
- Procesamiento de video fotograma a fotograma para captura de movimiento.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.
- No dispone de capacidades multilingües ni de modo de razonamiento explícito.

## Casos de uso

- Captura de movimiento para MMD: el pipeline detecta a la persona con YOLOX-m y estima su pose 3D con SAM 3D Body para exportar un archivo VMD utilizable en MikuMikuDance, lo que permite animar modelos 3D a partir de video sin sensores dedicados.
- Animación de avatares en proyectos de fans: creadores de contenido pueden grabar una coreografía y convertirla en movimiento VMD para personajes MMD, reduciendo el trabajo manual de keyframing.
- Prototipado de pipelines de pose estimation: desarrolladores pueden reutilizar los pesos ya empaquetados para probar detección de personas (YOLOX-m) y reconstrucción 3D (SAM 3D Body) sin gestionar descargas individuales.
- Investigación en visión por computador: el repositorio sirve como punto de partida reproducible para experimentos con SAM 3D Body y DINOv3, siempre que se respeten las licencias de Meta.
- Integración en herramientas de escritorio: Motion Studio descarga el paquete automáticamente mediante `library.bat`, lo que facilita la distribución de la herramienta a usuarios finales sin conocimientos técnicos.
- Análisis de movimiento en entornos controlados: con video de una sola persona y buena iluminación, el pipeline puede extraer poses 3D para estudios de ergonomía o deporte, aunque sin garantías de precisión publicadas.
- Generación de datasets de pose: el detector YOLOX-m y el estimador 3D pueden combinarse para etiquetar automáticamente fotogramas de video con poses 3D, como paso previo a entrenamientos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas propias ni comparativas; cualquier evaluación de precisión dependería de los benchmarks publicados por Meta para SAM 3D Body y DINOv3 y por Megvii para YOLOX-m, que no se recogen en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete ocupa 3,5 GB en disco, pero el consumo en inferencia depende de los componentes cargados simultáneamente (YOLOX-m es ligero; SAM 3D Body con DINOv3 es el componente dominante).
- GPU recomendadas: no disponibles en la información proporcionada. SAM 3D Body y DINOv3 están pensados para GPU con soporte CUDA; YOLOX-m en ONNX puede ejecutarse en CPU o GPU según el runtime.
- Cabe en GPU consumer: no disponible; no se especifican requisitos mínimos.
- Opciones de despliegue: la herramienta Motion Studio carga los modelos desde su carpeta `models/`; YOLOX-m en ONNX es compatible con runtimes ONNX (ONNX Runtime, entre otros). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Motion Studio Models (este repo) | Paquete de estimadores 3D y detección | No disponible | No aplica | Mixta (SAM, DINOv3, Apache-2.0) | Hugging Face, 3,5 GB |
| SAM 3D Body (Meta) | Estimación 3D de cuerpo y manos | No disponible | No aplica | SAM License | Hugging Face (`facebook/sam-3d-body-dinov3`) |
| YOLOX-m (Megvii) | Detección de objetos | No disponible | No aplica | Apache-2.0 | GitHub Releases de YOLOX |
| DINOv3 (Meta) | Backbone visual | No disponible | No aplica | DINOv3 License | GitHub (`facebookresearch/dinov3`) |

La comparativa relevante es que este repositorio no es un modelo nuevo, sino una agregación de los tres anteriores; frente a descargar cada componente por separado, ofrece una única descarga con la estructura de carpetas esperada por Motion Studio.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados por el autor; la calidad del resultado depende íntegramente de SAM 3D Body, DINOv3 y YOLOX-m.
- Licencia mixta con restricciones: la SAM License y la DINOv3 License prohíben usos militares o de armamento y exigen conservar los textos de licencia; su redistribución está permitida solo si se mantienen dichos avisos.
- La SAM License exige mencionar el uso de SAM en publicaciones científicas.
- Uso comercial: no está garantizado de forma uniforme; debe revisarse cada licencia por componente (Apache-2.0 para YOLOX-m es permisiva, pero SAM y DINOv3 imponen condiciones adicionales).
- No se documentan sesgos, tasas de alucinación ni límites de idioma porque no es un modelo de lenguaje; los riesgos se centran en errores de estimación de pose con oclusiones, múltiples personas o mala iluminación.
- No se especifican requisitos de hardware ni rendimiento, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento.
- La model card está en japonés y no incluye instrucciones de uso detalladas fuera del contexto de Motion Studio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmdmarusu/motion-studio-models
- SAM 3D Body (Meta): https://huggingface.co/facebook/sam-3d-body-dinov3
- DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
