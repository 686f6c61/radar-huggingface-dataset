# berkimren/deepbacs-ecoli-growth-stages-yolo26n-320-v1

## Resumen

deepbacs-ecoli-growth-stages-yolo26n-320-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO26N, entrenado por el usuario berkimren para identificar estadios de crecimiento de *E. coli* (microcolony, rod y dividing) en imagenes de microscopia de campo claro. Se construye sobre pesos preentrenados en COCO y se ajusta a 320 px de resolucion durante un maximo de 1 epoca sobre un unico GPU.

El modelo se publica como linea base de transparencia, no como detector utilizable. El propio autor advierte de que el entrenamiento no produjo un detector funcional: los valores declarados de mAP@50 (0,00009) y mAP@50-95 (0,00002) son practicamente nulos, con precision del 0,0 % y recall del 1,6 %. Su relevancia es, por tanto, metodologica: documenta un intento fallido o truncado sobre el dataset DeepBacs y sirve como punto de partida reproducible para futuros ajustes con mas epocas y resolucion.

El problema que aborda es la deteccion automatica de fases de crecimiento bacteriano en imagenes de microscopia, una tarea de analisis de imagen biologica que normalmente requiere modelos especializados y datasets anotados con cuidado. En este caso, el modelo no resuelve esa tarea de forma satisfactoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26N (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | no disponible (la model card muestra carga de `best.pt` con Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26N de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa pensada para inferencia en tiempo real y despliegue ligero. El modelo parte de pesos preentrenados en COCO y se ajusta sobre el dataset `berkimren/deepbacs-ecoli-growth-stages-yolo` a una resolucion de entrada de 320 px.

El dataset contiene 160 imagenes de microscopia de campo claro de 256x256 px con 1.985 cajas anotadas: rod (1.129), dividing (706) y microcolony (150). El split mantiene el conjunto de test original y usa la posicion de imagen 7 del conjunto de entrenamiento como validacion (80 / 20 / 60), de modo que ninguna posicion aparece en dos splits. El entrenamiento se realizo durante un maximo de 1 epoca en un solo GPU en la plataforma EVREN. No se documentan tecnicas de aumento de datos, funciones de perdida especificas ni estrategias de regularizacion mas alla del ajuste estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de campo claro: clases microcolony, rod y dividing.
- Inferencia con la API de Ultralytics (`YOLO(...).predict(..., imgsz=320)`).
- Entrada de imagen a 320 px de resolucion.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general ni capacidades multilingues.
- No soporta tool calling, function calling ni modos de agente.
- No incluye modo de razonamiento ni etiquetas think.
- Capacidad efectiva actual: practicamente nula, segun los propios metricas del autor (mAP@50 de 0,00009).

## Casos de uso

- Documentacion de lineas base fallidas: reproducir el ajuste de YOLO26N sobre DeepBacs para comparar con futuros experimentos con mas epocas o mayor resolucion. Es adecuado como referencia negativa, no como detector.
- Auditoria de pipelines de entrenamiento: servir como ejemplo de configuracion (320 px, 1 epoca, split por posicion de imagen) para validar que el flujo de Ultralytics funciona antes de lanzar entrenamientos largos.
- Estudio de sensibilidad al numero de epocas: comparar este resultado con versiones mas entrenadas para cuantificar cuanto mejora el mAP al aumentar el presupuesto de entrenamiento.
- Analisis de splits por posicion: el split 80 / 20 / 60 por posicion de imagen evita fuga de datos entre conjuntos y puede usarse como plantilla metodologica en tareas de microscopia.
- Educacion y divulgacion: ilustrar en un blog o curso por que un mAP cercano a cero indica que el modelo no ha aprendido la tarea y como interpretar precision y recall por clase.
- No se recomienda para ningun uso en produccion, analisis biologico real ni prediccion sobre imagenes nuevas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,00009 (0,009 %) |
| box mAP@50-95 | 0,00002 (0,002 %) |
| Precision | 0,0 % |
| Recall | 1,6 % |

Desglose por clase declarado en la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| microcolony | 0,0 % | 0,1 % | 4,8 % |
| rod | 0,0 % | 0,0 % | 0,0 % |
| dividing | 0,0 % | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por ser un YOLO26N a 320 px, se espera un consumo bajo, pero no hay cifra oficial.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU en la plataforma EVREN, sin especificar modelo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de variante N y resolucion 320 px es previsible que si, pero no hay dato oficial.
- Opciones de despliegue: Ultralytics (carga de `best.pt`), y en general los formatos de exportacion de Ultralytics; no se documentan otras en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepbacs-ecoli-growth-stages-yolo26n-320-v1 | no disponible | no aplica | mAP@50 = 0,00009 | AGPL-3.0 | Hugging Face |
| YOLOv2 DeepBacs (Spahn & Heilemann, 2021) | no disponible | no aplica | no disponible en la informacion | CC BY 4.0 (dataset) | Zenodo, DOI 10.5281/zenodo.5551016 |
| Otras variantes de YOLO26n preentrenadas en COCO | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la unica referencia cercana es el modelo YOLOv2 original del dataset DeepBacs, cuyas metricas no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que este entrenamiento no produjo un detector utilizable y de que se publica solo por transparencia; no debe usarse para predicciones.
- Los valores de mAP@50 y mAP@50-95 son practicamente nulos (0,00009 y 0,00002); la precision es del 0,0 % y el recall del 1,6 %.
- Entrenado durante un maximo de 1 epoca a 320 px, lo que es insuficiente para que el modelo aprenda la tarea.
- Clases fuertemente desbalanceadas en el dataset (rod 1.129, dividing 706, microcolony 150), lo que puede agravar el fallo en clases minoritarias.
- Las imagenes de una misma posicion se tomaron entre el minuto 1 y el 80 y son muy parecidas entre si, lo que reduce la diversidad efectiva del entrenamiento.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia enterprise de Ultralytics.
- Dataset de investigacion (research use only), con licencia CC BY 4.0 y obligacion de citar a los autores del dataset.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de dominio, aunque al ser un detector con metricas nulas cualquier prediccion debe considerarse ruido.
- No soporta otros idiomas ni modalidades distintas de imagen de microscopia de campo claro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/deepbacs-ecoli-growth-stages-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/deepbacs-ecoli-growth-stages-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.5551016
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/e-coli-buyume-evresi-tespiti-aydinlik-alan-mikroskobu-deepbacs-3-sinif-cc-by-40-yolo26n
- Repositorio Ultralytics: no disponible en la informacion proporcionada.
