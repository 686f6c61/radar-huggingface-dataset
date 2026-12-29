# berkimren/rescue-victim-body-parts-yolo26s-seg-640-v1

## Resumen
rescue-victim-body-parts-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren. Identifica y segmenta cinco clases relacionadas con escenarios de busqueda y rescate: cabeza, torso, brazo, pierna y rescatista. La segmentacion por partes del cuerpo permite a robots de rescate estimar la postura de una victima y distinguirla de los propios operarios.

El modelo se entrenó a partir de pesos preentrenados en COCO, a resolución de 640 px y hasta 100 epocas en una unica GPU. Sobre el conjunto de validacion alcanza un 87,5 % de mAP@50 en cajas y un 87,3 % en mascaras, con 72,8 % de mAP@50-95 en cajas. Su utilidad practica radica en la deteccion de victimas parcialmente ocultas en entornos simulados de desastre, aunque no existe validacion con victimas reales.

Es relevante porque cubre una tarea de nicho poco representada en modelos abiertos (deteccion de partes corporales en contextos de catastrofe) y ofrece un pipeline estándar de Ultralytics, desplegable con la libreria oficial en entornos de robotica y respuesta a emergencias. La licencia AGPL-3.0 condiciona, no obstante, su uso comercial sin licencia enterprise de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, trasformer no; CNN de una etapa con rama de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, archivo best.pt) |

Otros datos: libreria `ultralytics`, pipeline `image-segmentation`, 5 clases (arm, head, leg, rescuer, torso), tamano del repo 0,0 GB (es decir, sin datos reportados o pesos no listados en el recuento).

## Arquitectura y entrenamiento
El modelo es un YOLO26S-SEG de Ultralytics, es decir, un detector de una etapa con rama de segmentacion de instancias que produce simultaneamente cajas y mascaras por objeto. Fue inicializado desde pesos preentrenados en COCO y ajustado durante hasta 100 epocas con entrada a 640 px sobre una sola GPU.

Los datos de entrenamiento provienen del conjunto berkimren/rescue-victim-body-parts-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.15574656), con 2.276 imagenes de 640x640 px y 8.380 poligonos: brazo (2.651), cabeza (1.236), pierna (1.689), rescatista (1.094) y torso (1.710). El split agrupa copias de una misma foto y fotogramas consecutivos para evitar fuga de datos, con 1.594 / 367 / 315 imagenes. Algunas imagenes son copias rotadas del origen. No hay victimas reales en el conjunto: se trata de escenas simuladas y puestas en escena. El entrenamiento se ejecuto en la plataforma EVREN. No se informa de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Segmentacion de instancias de cinco clases: cabeza, torso, brazo, pierna y rescatista.
- Deteccion de cajas y mascaras simultaneas por objeto, util para estimar postura y localizacion.
- Distincion entre victima y rescatista, relevante para robots que operan en la misma escena.
- Integracion directa con la libreria Ultralytics (model.predict, results[0].show).
- Funcionamiento sobre imagenes de 640x640 px como tamano de referencia.
- No dispone de procesamiento de texto, tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso
- Robots de busqueda y rescate en entornos simulados de desastre: el modelo segmenta partes corporales para localizar victimas parcialmente ocultas y distinguirlas del personal de rescate en la imagen.
- Estimacion de postura de victimas: las mascaras de cabeza, torso, brazos y piernas permiten inferir orientacion y posicion antes de que un robot se aproxime.
- Planificacion de rutas de aproximacion: el robot puede evitar pasar por encima de un rescatista identificado como clase separada.
- Analisis de imagenes de dron en operaciones de catastrofe: la segmentacion por partes ayuda a reconocer cuerpos aunque esten parcialmente tapados por escombros.
- Prototipado rapido con Ultralytics: permite cargar `best.pt` con `hf_hub_download` e integrarlo en pipelines de inferencia sin reentrenamiento.
- Evaluacion de modelos de vision en investigacion sobre deteccion de victimas: sirve como linea base YOLO26S-SEG con metricas publicadas por el autor.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre el conjunto de validacion de la tarea de segmentacion:

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 0,87504 | 0,873 |
| mAP@50-95 | 0,72751 | 0,698 |
| Precision | 0,907 | 0,911 |
| Recall | 0,789 | 0,792 |

Rendimiento por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| leg | 0,930 | 0,901 | 0,876 |
| head | 0,896 | 0,921 | 0,828 |
| torso | 0,893 | 0,934 | 0,789 |
| arm | 0,831 | 0,890 | 0,764 |
| rescuer | 0,825 | 0,884 | 0,690 |

No se han publicado resultados de benchmarks en otros conjuntos ni comparativas oficiales con modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano S y la entrada de 640 px, un modelo YOLO de este tipo suele ejecutarse en GPU consumer, pero no se proporcionan cifras.
- GPU recomendadas: no disponibles en la informacion.
- Cabe en GPU consumer: no confirmado; no se especifican requisitos.
- Opciones de despliegue: libreria Ultralytics (PyTorch); no se documentan exportaciones a otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma tarea (segmentacion de partes corporales para rescate) ni tablas comparativas con otras variantes YOLO.

## Limitaciones y advertencias
- Entrenado exclusivamente con escenas simuladas y puestas en escena; no hay victimas reales en el conjunto de datos, por lo que la generalizacion a escenarios reales es incierta.
- Licencia AGPL-3.0 por el uso de Ultralytics YOLO: el uso comercial requiere licencia enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a Kevin Achig (2025), DOI 10.5281/zenodo.15574656.
- Riesgo de alucinacion/falsos positivos en imagenes fuera del dominio simulado; no se reportan pruebas en dominio real.
- Recall mas bajo en las clases rescatista (0,690) y brazo (0,764), lo que puede provocar omisiones en esas categorias.
- Sesgos desconocidos en cuanto a iluminacion, oclusion y caracteristicas de las personas representadas; no se documentan.
- El repositorio figura con 0,0 GB y cero descargas, por lo que la disponibilidad y el mantenimiento de los pesos no estan verificados.
- No hay informacion sobre cuantizacion, exportacion a ONNX/TensorRT ni licencia alternativa.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/berkimren/rescue-victim-body-parts-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/rescue-victim-body-parts-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.15574656
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/arama-kurtarmada-kazazede-uzuv-ve-kurtarici-b-yolo26s-seg
