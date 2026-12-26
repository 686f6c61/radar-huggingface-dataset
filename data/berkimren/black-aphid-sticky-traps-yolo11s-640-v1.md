# berkimren/black-aphid-sticky-traps-yolo11s-640-v1

## Resumen

black-aphid-sticky-traps-yolo11s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, desarrollado por el usuario berkimren, especializado en la deteccion de pulgon negro (black aphid) sobre trampas cromotropicas de pegamento en invernaderos. Resuelve el problema del conteo automatizado de plagas en agricultura protegida, una tarea clave para el seguimiento de poblaciones de insectos y la toma de decisiones de control fitosanitario.

Se trata de un detector de una sola clase, entrenado a partir de pesos preentrenados en COCO, con tamaño de imagen de 640 px y hasta 100 epocas de entrenamiento en una unica GPU. El conjunto de datos asociado, publicado en Zenodo bajo licencia CC BY 4.0, contiene 220 imagenes con 13.182 cajas anotadas, lo que lo convierte en un modelo de nicho con un dominio muy acotado. Su relevancia actual radica en formar parte de una linea de trabajo abierta (PestNu) para vision artificial aplicada a la agricultura.

El modelo se distribuye a traves de Hugging Face con libreria Ultralytics y licencia AGPL-3.0 en los pesos, lo que condiciona su uso comercial sin licencia empresarial. Sus metricas de validacion son moderadas, con un mAP@50 del 54,3 %, coherente con la dificultad de detectar objetos muy pequenos y con el sesgo de particion que el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, detector one-stage basado en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 para los pesos; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en la familia YOLO11S de Ultralytics, un detector de objetos de una sola etapa con backbone CNN y cabezal de deteccion multi-escala, optimizado para un equilibrio entre precision y coste computacional. Se partio de pesos preentrenados en COCO y se afino durante un maximo de 100 epocas con imagenes de 640 px en una unica GPU.

Los datos de entrenamiento provienen del conjunto berkimren/black-aphid-sticky-traps-yolo (derivado del dataset de Zenodo "Black Aphids Glue Paper Traps Dataset", DOI 10.5281/zenodo.14097660), con 220 imagenes y 13.182 cajas anotadas en una sola clase (black aphid). El autor mantiene la particion original de 175 imagenes de entrenamiento y 45 de validacion, si bien advierte que la misma trampa puede aparecer en ambos conjuntos en dias distintos, lo que puede inflar ligeramente las metricas de validacion. No se informa de tecnicas de RLHF, DPO ni decodificacion especulativa; se trata de un ajuste supervisado convencional de deteccion.

## Capacidades

- Deteccion de objetos de una unica clase: pulgon negro sobre trampas cromotropicas de pegamento en invernaderos.
- Localizacion con cajas delimitadoras y puntuacion de confianza por objeto, apta para conteo agregado.
- Inferencia sobre imagenes individuales a traves de la API de Ultralytics (model.predict).
- Compatible con el ecosistema Ultralytics para entrenamiento, validacion y exportacion a otros formatos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento ni de vision general fuera del dominio de deteccion de plagas.

## Casos de uso

- Conteo automatizado de pulgon negro en invernaderos: el modelo detecta cada insecto sobre la trampa adhesiva y permite estimar la densidad de poblacion por imagen para monitorizar la evolucion de la plaga a lo largo del ciclo del cultivo.
- Seguimiento temporal de la presion de plaga: al procesar de forma periodica imagenes de las mismas trampas, los recuentos generados sirven para construir curvas de poblacion y decidir el umbral de intervencion fitosanitaria.
- Integracion en estaciones de captura con camara: al ser un modelo YOLO11S ligero, puede ejecutarse en dispositivos de borde junto a la camara y enviar solo los recuentos, reduciendo el ancho de banda y la intervencion manual.
- Apoyo a la agricultura de precision: los datos de deteccion pueden alimentar paneles de gestion que crucen cantidad de insectos con variables climaticas de temperatura y humedad dentro del invernadero.
- Aceleracion de la revision de trampas: en lugar de inspeccionar manualmente cada trampa, los operarios reciben un recuento sugerido y revisan solo las imagenes con mayor incertidumbre o cercanas al umbral de accion.
- Base para modelos derivados: el modelo sirve como punto de partida (fine-tuning) para nuevos cultivos, nuevas especies de plagas o distintas condiciones de captura gracias al framework Ultralytics.
- Investigacion en vision agricola: util como referencia reproducible y punto de comparacion para estudios sobre deteccion de insectos pequenos en imagenes de campo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,54261 (54,3 %) |
| box mAP@50-95 | 0,17812 (17,8 %) |
| Precision | 65,7 % |
| Recall | 50,0 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| black aphid | 53,0 % | 64,7 % | 50,8 % |

No se han publicado resultados de benchmarks adicionales ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un YOLO11S a 640 px el consumo tipico es moderado, pero el autor no publica cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizo en 1 GPU sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada, aunque YOLO11S es un tamano pequeno dentro de la familia YOLO11.
- Opciones de despliegue: Ultralytics (via ultralytics.YOLO y best.pt); exportacion a otros formatos segun el soporte de Ultralytics (no detallada por el autor).
- Latencia y throughput: no disponible.
- Nota: el autor recomienda entrenar a alta resolucion porque los objetos son muy pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mAP@50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| black-aphid-sticky-traps-yolo11s-640-v1 | no disponible | no aplica (vision) | 54,3 % (dominio especifico) | AGPL-3.0 (pesos), CC BY 4.0 (datos) | Hugging Face |
| YOLO11S generico (Ultralytics, COCO) | no disponible | no aplica (vision) | no comparable en este dominio | AGPL-3.0 | Ultralytics / Hugging Face |
| Otros detectores de plagas en trampas | no disponible | no aplica (vision) | no disponible | variable | no disponible |

No se dispone de comparativas publicadas con modelos de la misma tarea en el dominio de deteccion de pulgon negro en trampas adhesivas; los datos de rendimiento de alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de un posible sesgo optimista en la validacion: la misma trampa puede aparecer en los conjuntos de entrenamiento y validacion en dias distintos.
- Objetos muy pequenos: se recomienda entrenar a alta resolucion, lo que condiciona el rendimiento si se usa a 640 px en produccion.
- No todas las insectos de las trampas saturadas estan etiquetados, lo que introduce ruido en las anotaciones y en el conteo.
- mAP@50-95 de solo 17,8 % y recall del 50,0 %: el detector puede omitir aproximadamente la mitad de los insectos presentes, por lo que no es fiable para recuentos absolutos precisos sin revision humana.
- Especializacion extrema: una sola clase y un dominio concreto (invernadero, trampas de pegamento); no generaliza a otras plagas ni a otros contextos sin reentrenamiento.
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial requiere una licencia Enterprise de Ultralytics; la obligacion de compartir codigo derivado es relevante para despliegues en productos.
- Los datos de entrenamiento estan bajo CC BY 4.0, por lo que se exige cita a los autores del dataset en trabajos derivados.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion, enfoque o saturacion de la trampa no representadas en el conjunto de 220 imagenes.
- No se publican datos de latencia, throughput ni requisitos de hardware, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/black-aphid-sticky-traps-yolo11s-640-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/black-aphid-sticky-traps-yolo
- Dataset original en Zenodo (DOI): https://doi.org/10.5281/zenodo.14097660
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/serada-siyah-yaprak-biti-tespiti-yapiskan-tuz-yolo11s
