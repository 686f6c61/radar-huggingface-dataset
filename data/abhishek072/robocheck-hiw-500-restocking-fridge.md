# abhishek072/robocheck-hiw-500-restocking-fridge

## Resumen

Robocheck HIW-500 restocking fridge es un modelo de segmentacion temporal de acciones orientado a robotica, publicado por el usuario abhishek072 bajo el paraguas del proyecto RoboCheck. Su funcion concreta es generar borradores de etiquetas de subtareas (nombre de paso, fotograma de inicio y fotograma de fin) para la tarea "restocking fridge" del conjunto de datos HIW-500 de BitRobot, de forma que una persona pueda revisarlas y corregirlas en la aplicacion de anotacion RoboCheck.

Tecnicamente se trata de una red temporal MS-TCN que opera sobre caracteristicas congeladas de V-JEPA 2.1 ViT-L y decodifica la secuencia con Viterbi. Lee unicamente la camara de cabeza y distingue 17 nombres de paso. El artefacto distribuido es un unico fichero de pesos de 958.075 bytes (menos de 1 MB), con licencia Apache 2.0.

Es relevante ahora porque ejemplifica una tendencia concreta en IA abierta aplicada a robotica: modelos pequenos y especializados que aceleran el etiquetado humano de trazas de manipulacion, en lugar de grandes modelos generalistas. El propio autor advierte de que es un modelo temprano pensado como punto de partida para mejorar con mas revisiones, y que rinde por debajo de las etiquetas ya presentes en el conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MS-TCN (red temporal de convoluciones dilatadas) con decodificacion Viterbi sobre caracteristicas congeladas de V-JEPA 2.1 ViT-L |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye un unico fichero `model.pt` sin variantes cuantizadas |
| Idiomas soportados | no disponible (modelo no linguistico; 17 nombres de paso de subtarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`, 958.075 bytes, SHA-256 `2f090de77bde8f65f456a1be0bf1998886b1e9e9b1f6aa66d6c22abc4e461f8f`) |

## Arquitectura y entrenamiento

El modelo es una red MS-TCN encargada de segmentacion temporal de acciones que consume caracteristicas congeladas extraidas por V-JEPA 2.1 ViT-L. Los pesos de V-JEPA no se incluyen en el repositorio: RoboCheck los descarga por separado y el fichero `model.pt` se trata como datos planos, nunca como codigo. La salida se convierte en segmentos de subtarea mediante decodificacion Viterbi. La entrada se limita a la camara de cabeza (`observation.images.head`) y el espacio de etiquetas contiene 17 nombres de paso.

El entrenamiento se hizo sobre 17 episodios del conjunto HIW-500 de BitRobot (CC BY 4.0) con etiquetas de subtarea corregidas por un unico revisor. De esas revisiones, 12 partieron de borradores generados por Claude, 4 de una primera version de este mismo modelo y 1 de las etiquetas del conjunto de datos, por lo que las etiquetas de entrenamiento pueden sesgarse hacia esas fuentes. Los episodios de test (2702, 5921, 7216, 10028 y 18890) no se usaron nunca durante el entrenamiento.

## Capacidades

- Prediccion de etiquetas de subtarea para una tarea concreta ("restocking fridge") del conjunto HIW-500: nombre de paso, fotograma de inicio y fotograma de fin.
- Distincion entre 17 nombres de paso distintos.
- Procesamiento de trazas de video de robotico desde una unica camara (head camera).
- Segmentacion temporal con decodificacion Viterbi para obtener segmentos coherentes como secuencia.
- Integracion con el flujo de revision humana de RoboCheck (`make import-labels`, `make use-model`, `make review`).
- Generacion de borradores para acelerar la anotacion manual, no como sustituto de la revision.
- No soporta tool calling, agentes, vision general, audio ni capacidades multilingues textuales.

## Casos de uso

- Etiquetado asistido de tareas de robotica: el modelo propone segmentos de subtarea que el revisor corrige en la interfaz de RoboCheck, reduciendo el trabajo de anotacion manual en episodios de "restocking fridge".
- Preparacion de datos para politicas de imitacion: a partir de las etiquetas revisadas se construyen segmentos temporales consistentes que sirven como supervisores para entrenar politicas de manipulacion por subtarea.
- Arranque en frio de nuevos conjuntos de datos: aplicar RoboCheck con este modelo como punto de partida y despues afinar con un modelo propio entrenado sobre las revisiones acumuladas.
- Auditoria de etiquetas existentes: usar las predicciones como segunda opinion para detectar segmentos de subtarea mal delimitaados o mal nombrados en HIW-500.
- Investigacion en segmentacion temporal de acciones: permite reproducir una linea base MS-TCN + V-JEPA sobre caracteristicas congeladas con un coste computacional minimo.
- Analisis de tiempo de ciclo en almacenes robotizados: identificar duraciones de cada subtarea dentro de los episodios para estudiar cuellos de botella en el proceso de reposicion.
- Docencia y prototipado: el modelo cabe en un fichero de menos de 1 MB y se puede integrar en pipelines de investigacion sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Segment F1 (nombre correcto y al menos el 50 % de solapamiento) sobre los 5 episodios de test:

| Etiquetas | 5 episodios de test |
|---|---|
| Etiquetas propias del conjunto de datos | 77.0 |
| Este modelo | 59.4 |
| Primera version del modelo, entrenada con 13 episodios | 64.1 |

El modelo nunca se entreno con los episodios de test (2702, 5921, 7216, 10028, 18890). El autor senala que, con solo 5 episodios, la diferencia entre versiones queda dentro del margen del azar.

## Requisitos de hardware

- Inferencia sobre caracteristicas congeladas de V-JEPA 2.1 ViT-L: el coste dominante no es `model.pt` (menos de 1 MB) sino la extraccion de caracteristicas V-JEPA, que RoboCheck descarga y ejecuta por separado.
- VRAM estimada: no disponible en la informacion proporcionada. Por tamano del componente MS-TCN, este cabe en CPU; la extraccion V-JEPA ViT-L requiere GPU para un uso practico.
- GPU recomendadas: no disponibles de forma explicita; por el componente V-JEPA ViT-L son razonables GPUs con 16 GB o mas, aunque el autor no documenta requisitos.
- Opciones de despliegue: integracion nativa en RoboCheck (`make import-labels`, `make use-model`, `make review`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Segment F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robocheck HIW-500 restocking fridge | no disponible (pesos < 1 MB) | no disponible | 59.4 | Apache 2.0 | Hugging Face, libreria RoboCheck |
| Primera version del mismo modelo (13 episodios) | no disponible | no disponible | 64.1 | no disponible | no disponible como repositorio independiente |
| Etiquetas originales de HIW-500 (BitRobot) | no aplica (etiquetado humano) | no aplica | 77.0 | CC BY 4.0 | Hugging Face Datasets |

No se han identificado en la informacion proporcionada otros modelos comparables de segmentacion de subtareas para HIW-500 "restocking fridge".

## Limitaciones y advertencias

- Es un modelo temprano, pensado como punto de partida para mejorar con mas revisiones; su F1 (59.4) queda por debajo de las etiquetas originales del conjunto (77.0).
- Las etiquetas de entrenamiento partieron en 12 de 17 casos de borradores de Claude, en 4 de la primera version del modelo y en 1 de las etiquetas originales, por lo que puede arrastrar sesgos de esas fuentes.
- Revisa un unico revisor, no hay validacion cruzada entre anotadores.
- Evalua con solo 5 episodios de test: el margen de error es amplio y las diferencias pequenas no son concluyentes.
- Funciona sobre una unica tarea ("restocking fridge"), una unica camara (head camera) y un vocabulario fijo de 17 pasos.
- No debe usarse como sustituto del etiquetado humano sin revision; su proposito explicito es generar borradores.
- Los pesos de V-JEPA no estan incluidos; la dependencia externa de V-JEPA 2.1 ViT-L introduce un requisito de licencia y descarga adicional que debe verificarse por separado.
- Limitaciones de contexto, idioma y cuantizacion no aplicables o no disponibles.
- Licencia Apache 2.0 en el artefacto del modelo; el conjunto HIW-500 se publica bajo CC BY 4.0 y requiere atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhishek072/robocheck-hiw-500-restocking-fridge
- Repositorio RoboCheck: https://github.com/abhishek0093/robocheck
- Demo del flujo de revision: https://raw.githubusercontent.com/abhishek0093/robocheck/main/docs/media/demo.gif
- Conjunto de datos HIW-500-LeRobot: https://huggingface.co/datasets/BitRobot/HIW-500-LeRobot
