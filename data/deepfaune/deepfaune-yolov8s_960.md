# DeepFaune/deepfaune-yolov8s_960

## Resumen

DeepFaune-yolov8s_960 es un modelo de deteccion de objetos basado en la arquitectura YOLOv8s (variante "small" de Ultralytics), entrenado por la iniciativa DeepFaune del CNRS para la identificacion automatica de fauna europea en imagenes de camaras trampa. El modelo resuelve el problema de clasificar y localizar especies animales en fotografias de campo, una tarea que tradicionalmente requiere revision manual de grandes volumenes de imagenes.

La relevancia del modelo radica en su aplicacion practica para investigacion ecologica y monitorizacion de biodiversidad: permite procesar lotes masivos de imagenes de camaras trampa de forma automatizada. El sufijo "960" hace referencia a la resolucion de entrada de 960 pixeles usada en inferencia, superior a la resolucion estandar de YOLOv8 (640), lo que mejora la deteccion de animales pequenos o lejanos en el encuadre.

El modelo se distribuye como pesos PyTorch (.pt) y se usa directamente mediante la libreria `ultralytics`. Esta entrenado especificamente sobre fauna europea, por lo que su dominio de aplicacion es acotado geografica y taxonomicamente. No es un modelo de lenguaje: es un detector de objetos de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (variante "small" de YOLOv8; el numero exacto no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en .pt; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; las clases detectadas son especies de fauna europea) |
| Licencia | CC BY-SA 4.0 para los pesos; el software DeepFaune usa CeCILL (compatible con GNU GPL) |
| Formato de pesos | PyTorch (.pt), cargable con `ultralytics` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8 en su variante "s" (small), un detector de objetos de una sola etapa que combina un backbone de extraccion de caracteristicas con un cuello de agregacion multiescala y una cabeza de deteccion sin anclas (anchor-free). La inferencia se realiza a una resolucion de 960 pixeles, superior a la resolucion por defecto de YOLOv8, lo que esta relacionado con la necesidad de detectar animales de tamano pequeno o parcialmente ocultos en imagenes de camaras trampa.

El entrenamiento fue realizado por la iniciativa DeepFaune del CNRS sobre un corpus de imagenes de camaras trampa de fauna europea, segun se describe en la publicacion asociada (Rigoudy et al., 2023, European Journal of Wildlife Research). La model card no detalla el numero de imagenes de entrenamiento, la composicion exacta del dataset, el numero de clases ni si se aplicaron tecnicas de aumento de datos o ajuste fino especificas. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.), al tratarse de un detector estandar de la familia YOLOv8.

## Capacidades

- Deteccion de objetos en imagenes: localiza animales mediante cajas delimitadoras (bounding boxes) con coordenadas xyxy.
- Identificacion de fauna europea: entrenado especificamente sobre especies de la fauna europea capturadas en camaras trampa.
- Umbral de confianza configurable: permite filtrar detecciones por confianza (ejemplo de la model card con `conf=0.6`).
- Resolucion de entrada ajustable a 960 pixeles (`imgsz=960`) para mejorar la deteccion de objetos pequenos.
- Integracion con la libreria `ultralytics`, que ofrece API para inferencia sobre imagenes locales, URLs y lotes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo "thinking" ni capacidades de audio o texto.

## Casos de uso

- Monitorizacion de biodiversidad: procesar lotes de imagenes de camaras trampa para cuantificar la presencia de especies en un area de estudio, sustituyendo la revision manual por deteccion automatizada.
- Estudios de ecologia de poblaciones: estimar frecuencias de avistamiento y patrones de actividad de fauna europea a partir de detecciones con cajas delimitadoras y umbral de confianza ajustable.
- Gestion cinegetica y de espacios protegidos: identificar especies en imagenes de campo para inventarios y seguimiento de poblaciones en reservas y parques naturales.
- Deteccion de fauna en infraestructuras: analizar imagenes de pasos de fauna o corredores ecologicos para evaluar su uso por parte de animales.
- Investigacion academica reproducible: usar los pesos publicos con la libreria `ultralytics` para replicar experimentos de deteccion de fauna europea citando la iniciativa DeepFaune.
- Preprocesado de datasets: filtrar y etiquetar automaticamente grandes volumenes de imagenes de camaras trampa antes de una revision humana, reduciendo el coste de anotacion.
- Educacion y divulgacion: demostraciones de vision por computador aplicada a conservacion usando el ejemplo de inferencia de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante YOLOv8s (small) con entrada de 960 pixeles, el consumo es moderado y cabe con holgura en GPUs de consumo, aunque la cifra exacta no se documenta.
- GPU recomendadas: no especificadas en la model card; por el tamano de la variante "s" y la resolucion 960, una GPU de consumo moderna (gama RTX) es suficiente para inferencia.
- Cabe en GPU de consumo: si, previsiblemente, dada la variante "small" y el formato .pt; no se detalla el modelo concreto.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) segun la model card; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (estas ultimas no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepFaune-yolov8s_960 | YOLOv8s | no disponible (variante small) | no aplica | CC BY-SA 4.0 (pesos) | Hugging Face, via `ultralytics` |
| YOLOv8s estandar (Ultralytics) | YOLOv8s | variante small | no aplica | AGPL-3.0 (software) | Ultralytics, ampliamente disponible |
| YOLOv8m / YOLOv8l (Ultralytics) | YOLOv8 medium/large | variantes medium/large | no aplica | AGPL-3.0 | Ultralytics |
| Megadetector | Detector de fauna (familia YOLO) | no disponible | no aplica | no disponible en esta informacion | Proyecto de conservacion, ampliamente usado |

La comparativa se limita a detectores de la familia YOLO y a Megadetector como referencia de deteccion de fauna en camaras trampa; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. La diferencia clave de DeepFaune-yolov8s_960 frente a YOLOv8 estandar es su entrenamiento especifico sobre fauna europea y la resolucion de entrada de 960 pixeles.

## Limitaciones y advertencias

- Dominio acotado: entrenado para fauna europea; su rendimiento fuera de ese ambito geografico o taxonomico no esta garantizado.
- Sesgos de dataset: al depender de imagenes de camaras trampa, puede verse afectado por sesgos de composicion (especies, habitats, condiciones de iluminacion) no documentados en la model card.
- Riesgo de falsos positivos y negativos: como todo detector, requiere ajuste del umbral de confianza (`conf`) segun el caso de uso.
- Sin datos de rendimiento publicados en la informacion disponible: no se pueden citar metricas (mAP, precision, recall) para evaluar su calidad.
- Licencia CC BY-SA 4.0 en los pesos: permite uso comercial con atribucion y compartir igual, pero obliga a citar y referenciar el nombre `DeepFaune`; el software usa CeCILL (compatible con GPL).
- Falta de documentacion tecnica: la model card no detalla numero de clases, tamano del dataset de entrenamiento ni proceso de anotacion.
- No es un modelo generativo ni de lenguaje: no debe evaluarse con criterios de LLM (contexto, benchmarks de texto, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/DeepFaune/deepfaune-yolov8s_960
- Iniciativa DeepFaune (CNRS): https://www.deepfaune.cnrs.fr/en/
- Publicacion asociada (Rigoudy et al., 2023): https://doi.org/10.1007/s10344-023-01742-7
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.en
- Licencia CeCILL: http://www.cecill.info
- Licencia GNU GPL: http://www.gnu.org/licenses/gpl-3.0.html
- Libreria Ultralytics (YOLO): no disponible en la informacion proporcionada
