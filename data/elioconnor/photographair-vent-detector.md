# elioconnor/photographair-vent-detector

## Resumen

PhotographAir Vent Detector es un modelo de deteccion de objetos especializado en localizar rejillas y difusores de ventilacion en fotografias de interiores. Lo desarrolla el laboratorio de la Universidad de Wisconsin-Madison dentro del proyecto PhotographAir, una aplicacion de investigacion para iPad orientada a documentar espacios de cara a la toma de muestras de calidad del aire interior. El modelo parte de RF-DETR Nano de Roboflow y se ha afinado para una unica clase (`vent`), cubriendo difusores de techo, rejillas de retorno, rejillas de ranura larga y registros de pared.

La relevancia practica del modelo esta en su formato: se distribuye como paquete Core ML en float16 de unos 52 MB, lo que le permite ejecutarse en el propio dispositivo (iPad) a unos 30 ms por fotografia, sin conexion a servidor. Esto lo hace util para escaneos en vivo de habitaciones, donde el usuario mueve el dispositivo y el modelo debe responder en tiempo real.

Se trata de un modelo muy pequeno y de nicho, con 15 descargas y 1 like en el momento de la consulta, publicado bajo licencia Apache 2.0. No es un modelo de lenguaje: es un detector de objetos puro, por lo que las secciones de generacion de texto, tool calling o capacidades multilingues no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector de objetos transformer, DETR con backbone ligero) afinado a una clase |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 384x384) |
| Tipos de cuantizacion | float16 (pesos del paquete Core ML) |
| Idiomas soportados | no aplica (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`), aproximadamente 52 MB |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Nano, un detector de objetos basado en la familia DETR (transformer con consultas de objeto y emparejamiento tipo set prediction), en su variante mas pequena. Se ha afinado para predecir una unica clase, `vent`, y se ha exportado a Core ML en precision float16. La entrada esperada es una imagen redimensionada a 384x384 con interpolacion bilineal, escalada al rango 0-1 y normalizada con media (0.485, 0.456, 0.406) y desviacion tipica (0.229, 0.224, 0.225) en orden NCHW. La salida consta de `pred_boxes` (centro x, centro y, ancho y alto como fracciones de la imagen) y `pred_logits` (una puntuacion por consulta, antes de sigmoide). La aplicacion aplica un umbral de 0,5 y los ajustes completos se recogen en `preprocessing.json`.

El entrenamiento utilizo exclusivamente fotografias publicas con licencias permisivas y fotos propias del laboratorio: imagenes de Open Images con rejillas (fotos CC BY 2.0 con etiquetas CC BY 4.0), imagenes de COCO con licencia CC BY o sin copyright conocido, y fotografias de escaneo tomadas por el equipo durante visitas de muestreo de aire en edificios de tres ciudades. Las cajas de ventilacion se propusieron inicialmente con OWLv2 y fueron revisadas y corregidas manualmente con ayuda de Claude y ChatGPT. No se documenta el numero de imagenes de entrenamiento ni el numero de tokens o epocas.

## Capacidades

- Deteccion de rejillas y difusores de ventilacion en fotografias de interiores: difusores de techo, rejillas de retorno, rejillas de ranura larga y registros de pared.
- Deteccion de una unica clase (`vent`), con cajas delimitadoras y puntuaciones de confianza por consulta.
- Inferencia en dispositivo (on-device) en iOS e iPadOS mediante Core ML, con latencia de aproximadamente 30 ms por foto en iPad.
- Funcionamiento sin conexion a red, adecuado para escaneos en vivo mientras el usuario recorre una habitacion.
- Integracion con logica de agregacion en la app: una caja solo se convierte en ventilacion sugerida si el modelo la detecta en al menos dos fotos del mismo escaneo, lo que filtra la mayoria de falsos positivos puntuales.
- Generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, capacidades multilingues, modo thinking, audio: no disponibles (no aplica a un detector de objetos de una clase).

## Casos de uso

- Escaneo de calidad del aire interior: la aplicacion PhotographAir usa el modelo para localizar las rejillas de ventilacion de una habitacion y sugerir puntos de muestreo de aire; su latencia de 30 ms permite feedback en vivo mientras el tecnico mueve el iPad.
- Documentacion de edificios e inspecciones HVAC: un inspector puede fotografiar techos y paredes y obtener automaticamente las ubicaciones de difusores y rejillas, reduciendo el trabajo manual de anotacion.
- Auditorias energeticas y de ventilacion: identificar la posicion y densidad de rejillas en un espacio ayuda a estimar la distribucion del flujo de aire y a planificar mediciones con instrumentos.
- Etiquetado asistido de datasets: el modelo puede preanotar cajas de ventilacion en imagenes de interiores para que un humano las revise, acelerando la construccion de corpus de vision para HVAC.
- Aplicaciones moviles de mantenimiento de instalaciones: integrado en una app iOS, permite al personal de mantenimiento registrar rejillas en un plano o inventario sin infraestructura de servidor.
- Investigacion en vision aplicada a entornos construidos: sirve como componente ligero y reproducible (Apache 2.0) para estudios que necesiten detectar elementos de climatizacion en grandes colecciones de fotos de interiores.
- Filtrado previo en pipelines de analisis de aire: al ejecutarse on-device, puede descartar rapidamente fotos sin rejillas antes de enviarlas a modelos mas pesados en servidor.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo con cuatro detectores generales guiados por texto (OWLv2 base, OWLv2 large, Grounding DINO y Florence-2), evaluados sobre las mismas 765 fotos de test (escaneos de PhotographAir en Cancun, Ciudad de Guatemala y Toronto, 14 escaneos de habitacion, 21 ventilaciones fisicas que aparecen en 60 avistamientos dentro de 53 fotos). Para el modelo propio se entrenaron tres copias adicionales dejando fuera una ciudad cada una y se evaluaron solo en la ciudad no vista. Una deteccion cuenta como acierto con IoU >= 0,3 y una caja que solapa menos de 0,1 con cualquier ventilacion cuenta como falso positivo.

| Cajas erroneas por 100 fotos | Este modelo (avistamientos/60, fisicas/21) | OWLv2 base | OWLv2 large | Grounding DINO |
|---|---|---|---|---|
| 1 | 30, 7 | 24, 6 | 11, 2 | 0, 0 |
| 2 | 39, 10 | 30, 7 | 26, 5 | 0, 0 |
| 5 | 44, 13 | 35, 10 | 33, 8 | 0, 0 |
| 10 | 48, 16 | 41, 12 | 40, 11 | 8, 1 |

Florence-2 no aparece en la tabla porque no ofrece puntuacion de confianza ajustable: encuentra 43 avistamientos mientras dibuja unas 107 cajas erroneas por cada 100 fotos. Los modelos generales tardaron entre 1 y 2 segundos por foto en un Mac de sobremesa, frente a los aproximadamente 30 ms del modelo en iPad. El autor advierte que el test es pequeno: la ventaja sobre OWLv2 se mantuvo en aproximadamente 80 a 95 de cada 100 remuestreos aleatorios del conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el paquete Core ML pesa unos 52 MB en float16 y se ejecuta en el Neural Engine o GPU del dispositivo Apple.
- GPU recomendadas: no requiere GPU de servidor; esta pensado para chips Apple (iPad, iPhone, Mac con Neural Engine). Para ejecucion en escritorio, cualquier Mac con Core ML es suficiente.
- Cabe en GPU consumer: si, en el sentido de que el modelo es minusculo (52 MB); en GPUs NVIDIA requeriria conversion desde Core ML a otro runtime, no documentada por el autor.
- Opciones de despliegue: Core ML en iOS/iPadOS/macOS (formato nativo). Para otros runtimes (ONNX, TensorRT, llama.cpp no aplica) no se documenta soporte; habria que reconvertir desde el modelo base RF-DETR Nano.
- Latencia y throughput: aproximadamente 30 ms por foto en iPad; los detectores generales comparados tardan 1-2 s por foto en un Mac de sobremesa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| PhotographAir Vent Detector | Detector de 1 clase (RF-DETR Nano) | no disponible | 384x384 | Apache 2.0 | Hugging Face, Core ML | 30 ms en iPad; mejor precision con pocos falsos positivos en el test del autor |
| OWLv2 base | Detector abierto guiado por texto | no disponible | variable | Apache 2.0 | Hugging Face | Uso general; 1-2 s por foto en Mac; menor recall a igual tasa de falsos positivos |
| OWLv2 large | Detector abierto guiado por texto | no disponible | variable | Apache 2.0 | Hugging Face | Version mayor; en el test rinde por debajo de la base a igual presupuesto de falsos positivos |
| Grounding DINO | Detector abierto guiado por texto | no disponible | variable | Apache 2.0 | Hugging Face | Muy conservador: 0 detecciones a 1-2 falsos positivos por 100 fotos; 8 avistamientos a 10 falsos positivos |
| Florence-2 large | Modelo vision-lenguaje con deteccion | no disponible | variable | MIT (segun model card del autor original) | Hugging Face | Sin puntuacion de confianza ajustable; ~107 cajas erroneas por 100 fotos |

## Limitaciones y advertencias

- Modelo de una sola clase y de nicho: solo detecta ventilaciones; no sirve para otras tareas de vision ni para generacion de texto.
- Conjunto de test pequeno (765 fotos, 21 ventilaciones fisicas, 14 escaneos): el autor reconoce que la ventaja sobre OWLv2 es estadisticamente fragil (se mantiene en el 80-95 % de remuestreos).
- Entrenado con fotos de tres ciudades (Cancun, Ciudad de Guatemala, Toronto) y de Open Images/COCO; el rendimiento puede degradarse en tipologias de rejilla, iluminacion o paises no representados.
- Riesgo de falsos positivos en patrones visuales similares (rejillas de altavoces, conductos, texturas reticulares); la app mitiga esto exigiendo deteccion en al menos dos fotos del mismo escaneo.
- Dependencia de un umbral fijado a priori (0,5) y de un pipeline de preprocesado concreto (384x384, normalizacion ImageNet, NCHW); desviarse de estos ajustes altera los resultados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base RF-DETR Nano y los datos de terceros (Open Images CC BY 2.0, COCO CC BY) imponen obligaciones de atribucion que conviene revisar antes de redistribuir.
- Formato Core ML: fuera del ecosistema Apple requiere conversion no documentada; no hay versiones GGUF, ONNX ni safetensors publicadas.
- Sin datos publicados de sesgos, robustez ante oclusiones, rendimiento con poca luz ni evaluacion por subgrupos demograficos o geograficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elioconnor/photographair-vent-detector
- Modelo base RF-DETR Nano: https://huggingface.co/Roboflow/rf-detr-nano
- Open Images: https://storage.googleapis.com/openimages/web/index.html
- COCO: https://cocodataset.org
- OWLv2 base: https://huggingface.co/google/owlv2-base-patch16-ensemble
- OWLv2 large: https://huggingface.co/google/owlv2-large-patch14-ensemble
- Grounding DINO: https://huggingface.co/IDEA-Research/grounding-dino-base
- Florence-2 large: https://huggingface.co/florence-community/Florence-2-large
- Grafico comparativo y video explicativo: https://huggingface.co/elioconnor/photographair-vent-detector/resolve/main/photographair-vent-graph.mp4
