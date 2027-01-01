# abhishek072/robocheck-hiw-500-restocking-fridge

## Resumen
robocheck-hiw-500-restocking-fridge es un modelo de segmentacion temporal de acciones orientado a robotica, publicado por el usuario abhishek072 dentro del ecosistema de la herramienta open source robocheck. Su funcion concreta es generar borradores de etiquetas de subtareas (nombre del paso, fotograma inicial y fotograma final) para la tarea "restocking fridge" del dataset HIW-500 de BitRobot. Estas etiquetas se revisan manualmente en robocheck y sirven como punto de partida para refinar anotaciones de grabaciones de robots.

Tecnicamente no es un LLM, sino un modelo compacto de segmentacion temporal: una red MS-TCN con decodificacion de Viterbi que opera sobre caracteristicas congeladas de V-JEPA 2.1 ViT-L. El artefacto publicado ocupa 958.075 bytes (un fichero `model.pt`), usa solo la camara de cabeza (`observation.images.head`) y conoce 17 nombres de paso distintos. Se entrenó con 17 episodios del dataset HIW-500 con etiquetas corregidas por un revisor.

Es relevante ahora porque representa un caso real de anotacion asistida de datos de robotica: un modelo pequeño, barato de ejecutar y centrado en una sola tarea, que sirve como base inicial mejorable con revisiones humanas. El propio autor advierte que su rendimiento queda por debajo de las etiquetas originales del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MS-TCN temporal con decodificacion de Viterbi sobre caracteristicas congeladas V-JEPA 2.1 ViT-L |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (campos de texto: 17 nombres de paso) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch), 958.075 bytes, SHA-256 `2f090de77bde8f65f456a1be0bf1998886b1e9e9b1f6aa66d6c22abc4e461f8f` |

## Arquitectura y entrenamiento
El modelo es una red temporal MS-TCN (Multi-Stage Temporal Convolutional Network) que recibe como entrada las caracteristicas visuales extraidas por un codificador V-JEPA 2.1 ViT-L congelado. Los pesos de V-JEPA no se distribuyen en este repositorio: robocheck los descarga por separado. Sobre el flujo de fotogramas procesado desde la camara de cabeza, la MS-TCN produce predicciones por fotograma que se decodifican con Viterbi para obtener segmentos coherentes. La salida son etiquetas de subtarea con nombre de paso, inicio y fin, limitadas a un conjunto cerrado de 17 nombres.

El entrenamiento emplea 17 episodios del dataset BitRobot/HIW-500-LeRobot (licencia CC BY 4.0) con etiquetas de subtarea corregidas por un unico revisor. De esas revisiones, 12 partieron de borradores generados por Claude, 4 de la primera version de este modelo y 1 de las etiquetas originales del dataset, por lo que las anotaciones pueden estar sesgadas hacia esas fuentes. Los episodios de evaluacion (2702, 5921, 7216, 10028, 18890) no se usaron en entrenamiento. No se documentan el numero de tokens ni datos sobre preferencia como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades
- Segmentacion temporal de acciones: predice tramos de subtarea con nombre, fotograma inicial y fotograma final sobre secuencias de video de un solo episodio.
- Clasificacion en un vocabulario cerrado de 17 nombres de paso asociados a la tarea "restocking fridge".
- Procesamiento de video grabado con la camara de cabeza (`observation.images.head`); no hay soporte documentado para otras camaras.
- Generacion de borradores de etiquetas para revision manual en robocheck.
- Sin soporte documentado de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- Sin capacidades multilingues en el sentido habitual: los unicos campos de texto son los nombres de paso.
- Sin capacidades de vision general (VQA, deteccion, descripcion) ni de audio: el uso de Vision solo sirve para extraer caracteristicas.

## Casos de uso
- Anotacion asistida de datos de robotica: el modelo genera propuestas de subtarea sobre un episodio y un revisor las confirma o corrige en robocheck. Es adecuado porque la interfaz esta disenada para revisar y editar directamente esos segmentos.
- Acelerar el etiquetado de un dataset proprio empezo a partir de HIW-500: el modelo actua como primer borrador mientras el revisor reduce el tiempo por episodio frente a etiquetar desde cero.
- Entrenamiento incremental del propio modelo: las correcciones humanas se pueden reutilizar para reentrenar y mejorar la version siguiente, segun el flujo descrito en la model card.
- Inspeccion de la segmentacion temporal en el visor de robocheck para detectar errores de inicio y fin de paso antes de exportar las etiquetas.
- Procesamiento de lotes de episodios de la tarea "restocking fridge" para preetiquetar y luego filtrar los de mayor confianza.
- Base de referencia para experimentos de segmentacion temporal: compara MS-TCN con Viterbi sobre V-JEPA congelado frente a otras aproximaciones en el mismo dataset.
- Prueba de concepto en infraestructura limitada: el fichero de 958 KB y las caracteristicas precomputadas lo hacen ligero de desplegar en entornos sin GPU grande.

## Benchmarks y rendimiento
Segment F1, definido como nombre correcto con al menos la mitad de solapamiento, sobre 5 episodios de test (2702, 5921, 7216, 10028, 18890):

| Etiquetas | Segment F1 (5 episodios de test) |
|---|---|
| Etiquetas propias del dataset | 77,0 |
| Este modelo | 59,4 |
| Su primera version, entrenada con 13 episodios | 64,1 |

El autor indica que con 5 episodios la diferencia entre las dos versiones del modelo esta dentro del margen de azar. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. La red MS-TCN pesa unos 958 KB; el coste dominante es ejecutar el codificador V-JEPA 2.1 ViT-L, que robocheck descarga aparte.
- GPU recomendadas: no disponibles. Cualquier GPU capaz de ejecutar V-JEPA 2.1 ViT-L en inferencia o de precomputar caracteristicas deberia ser suficiente.
- Encaje en GPU de consumo: probable, dado el tamano del modelo y de los ficheros de pesos, pero no confirmado con datos oficiales.
- Opciones de despliegue: no aplican vLLM, TGI, llama.cpp ni Ollama; el modelo se carga a traves de robocheck (`make use-model ARGS="model.pt"`), con descarga desde Hugging Face (`hf download abhishek072/robocheck-hiw-500-restocking-fridge model.pt --local-dir .`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Segment F1 (5 episodios de test) | Licencia |
|---|---|---|---|---|
| robocheck-hiw-500-restocking-fridge | MS-TCN + Viterbi sobre V-JEPA 2.1 ViT-L | Restocking fridge, 17 pasos | 59,4 | Apache 2.0 |
| Primera version de robocheck (13 episodios) | MS-TCN + Viterbi sobre V-JEPA | Restocking fridge | 64,1 | Apache 2.0 (segun el repositorio) |
| Etiquetas originales de BitRobot/HIW-500-LeRobot | Anotacion humana del dataset | Restocking fridge | 77,0 | CC BY 4.0 |

No hay otros modelos publicados comparables en la informacion disponible.

## Limitaciones y advertencias
- Rendimiento inferior al de las etiquetas originales del dataset (59,4 frente a 77,0 en segment F1): no debe usarse como sustituto de anotacion humana.
- Con solo 5 episodios de test, las diferencias entre versiones estan dentro del azar; los numeros tienen poca significacion estadistica.
- Sesgo de anotacion: 12 de las 17 revisiones partieron de borradores de Claude, 4 de la version previa del modelo y 1 de las etiquetas del dataset; las etiquetas pueden heredar los errores de esas fuentes.
- Conoce una sola tarea ("restocking fridge") y un vocabulario cerrado de 17 nombres de paso; no generaliza a otras tareas sin reentrenamiento.
- Solo utiliza la camara de cabeza (`observation.images.head`); no hay soporte documentado para otras camaras ni sensores.
- Altas probabilidades de errores en los limites de segmento (inicio y fin de paso), que es precisamente lo que robochock obliga a revisar.
- Licencia Apache 2.0 en el modelo, pero los datos de entrenamiento provienen de HIW-500 con CC BY 4.0: es necesario mantener la atribucion correspondiente.
- El modelo se carga como datos (`model.pt`), nunca como codigo, en robochock; no distribuye los pesos de V-JEPA, que se descargan por separado.
- Sin datos de latencia, throughput ni requisitos de VRAM, no se puede garantizar el comportamiento en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/abhishek072/robocheck-hiw-500-restocking-fridge
- Repositorio robocheck: https://github.com/abhishek0093/robocheck
- Dataset HIW-500-LeRobot: https://huggingface.co/datasets/BitRobot/HIW-500-LeRobot
- Demostracion en video: https://raw.githubusercontent.com/abhishek0093/robocheck/main/docs/media/demo.gif
