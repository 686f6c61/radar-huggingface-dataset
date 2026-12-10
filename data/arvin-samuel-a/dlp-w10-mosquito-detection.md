# arvin-samuel-a/dlp-w10-mosquito-detection

## Resumen

El modelo `dlp-w10-mosquito-detection`, publicado por el usuario arvin-samuel-a, es un sistema en dos etapas pensado para la deteccion y clasificacion de especies de mosquito en imagenes, desarrollado para la tarea de la semana 10 del programa IITM DLP (26T3) alojada en Kaggle. No se trata de un modelo de lenguaje, sino de un pipeline de vision por computador que combina un detector de objetos y un clasificador de imagen para resolver un problema de clasificacion fina con seis especies objetivo: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus.

La primera etapa es un detector Ultralytics YOLO11 de una sola clase, entrenado con imagenes redimensionadas a un lado maximo de 1536 pixeles e inferencia a `imgsz` 1024. La segunda etapa son uno o varios clasificadores basados en `timm` que operan sobre recortes cuadrados centrados en la caja superior detectada, con un lado igual a 1,2 veces el maximo entre ancho y alto de la caja, aplicando test-time augmentation de cuatro volteos y promediando las probabilidades.

El modelo es relevante como ejemplo de pipeline compuesto detector-clasificador aplicado a entomologia y salud publica, y como referencia practica de integracion de YOLO11 con clasificadores `timm` en un flujo reproducible configurado mediante `config.json`. El repositorio ocupa 0,6 GB y se distribuye bajo licencia AGPL-3.0. No hay informacion publicada sobre el numero de parametros, el volumen de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: detector Ultralytics YOLO11 (una clase) + clasificador(es) timm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos del detector en `.pt`, clasificador en `.safetensors`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `detector.pt` (Ultralytics) y `classifier_*.safetensors` (timm) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline en cascada de dos etapas. La etapa de deteccion emplea un YOLO11 de Ultralytics configurado como detector de una sola clase, con imagenes de entrada redimensionadas a un lado maximo de 1536 pixeles y ejecucion a `imgsz` 1024. La etapa de clasificacion toma la caja de mayor confianza, genera un recorte cuadrado de lado 1,2 veces el maximo entre ancho y alto de la caja, lo redimensiona al tamano de entrada del clasificador y aplica test-time augmentation con cuatro volteos, promediando las probabilidades resultantes.

El clasificador o clasificadores se basan en la libreria `timm`, aunque la model card no especifica la familia concreta (ResNet, EfficientNet, ViT u otra), el numero de parametros ni la resolucion de entrada. La salida por imagen es la caja superior, la clase argmax y una puntuacion compuesta igual a la confianza del detector multiplicada por la probabilidad de la clase.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, el numero de epocas, las funciones de perdida ni si se aplicaron tecnicas de aumento mas alla del redimensionado. Tampoco se documenta el uso de RLHF, DPO u otras optimizaciones, algo esperable al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de objetos: localiza un unico mosquito por imagen mediante un YOLO11 de una clase.
- Clasificacion de especie: asigna una de seis clases (aegypti, albopictus, anopheles, culex, culiseta, japonicus/koreicus) a partir del recorte de la caja detectada.
- Puntuacion compuesta: combina confianza del detector y probabilidad de clase en un unico score.
- Test-time augmentation: promediado de probabilidades sobre cuatro volteos para estabilizar la prediccion.
- Configuracion externa: todos los hiperparametros y rutas se declaran en `config.json`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision general, audio ni modo de razonamiento extendido.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Monitorizacion entomologica en salud publica: el pipeline permite procesar trampas de captura con imagenes de un mosquito por muestra y clasificar la especie para alimentar sistemas de vigilancia de vectores como Aedes aegypti o Anopheles.
- Investigacion en ecologia de vectores: sirve como base para automatizar el conteo y la identificacion de especies en estudios de campo, reduciendo el trabajo manual de taxonomia.
- Pre-filtrado en laboratorio: integrado en un flujo de captura de imagenes de laboratorio, el detector recorta el especimen y el clasificador propone la especie, dejando la validacion final al entomologo.
- Educacion y divulgacion: el repositorio incluye un `inference.ipynb` que permite reproducir el pipeline completo y usarlo como material didactico sobre vision por computador aplicada.
- Prototipado de sistemas de alerta temprana: la puntuacion compuesta (confianza del detector por probabilidad de clase) puede usarse como umbral para derivar muestras ambiguas a revision humana.
- Benchmark interno de pipelines detector-clasificador: sirve como referencia para comparar estrategias de recorte, TTA y umbrales en tareas de clasificacion fina con seis clases.
- Integracion en aplicaciones moviles o de borde: al combinar YOLO11 y clasificadores `timm`, es viable exportar a ONNX o formatos de Ultralytics para despliegue en dispositivos con recursos limitados, aunque no se documenta el rendimiento en ese escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, lo que sugiere que el conjunto de pesos cabe holgadamente en GPUs de consumo, pero no se detalla el reparto entre detector y clasificador.
- GPU recomendadas: no disponibles. Por el tamano del repositorio y el uso de YOLO11 con `imgsz` 1024, es razonable esperar ejecucion en GPUs de consumo tipo RTX 3060 o superiores, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente si, segun el tamano del repositorio, sin confirmacion oficial.
- Opciones de despliegue: Ultralytics para el detector (incluye exportacion a ONNX, TensorRT y otros formatos) y `timm` para el clasificador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un modelo especifico de una competicion academica, sin benchmarks publicados ni familia de referencia declarada, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Alcance restringido: el modelo esta disenado para imagenes con un unico mosquito y seis especies concretas; no generaliza a otras tareas de deteccion o clasificacion.
- Sin datos de entrenamiento publicados: se desconoce el volumen, la procedencia y la composicion del dataset, lo que impide evaluar sesgos de dominio o de clase.
- Riesgo de falsos positivos y confusion entre especies: la puntuacion compuesta puede enmascarar errores cuando el detector tiene alta confianza pero el clasificador es ambiguo.
- Dependencia de la caja superior: si el detector falla o hay varios objetos, el pipeline solo procesa la caja de mayor confianza.
- Licencia AGPL-3.0: el uso comercial requiere cumplir las obligaciones de copyleft de la AGPL, incluida la publicacion del codigo fuente modificado en determinados escenarios de servicio en red.
- Sin garantias de produccion: no hay documentacion sobre robustez ante cambios de iluminacion, fondo, resolucion o calidad de imagen.
- Idiomas: no aplica, pero la documentacion esta unicamente en ingles.
- Sin benchmarks ni validacion externa: no es posible comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvin-samuel-a/dlp-w10-mosquito-detection
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Libreria timm: https://github.com/huggingface/pytorch-image-models
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios adicionales ni demos.
