# abhishek072/robocheck-fineart-pick-place-hat

## Resumen

robocheck-fineart-pick-place-hat es un modelo de segmentación temporal de acciones para robótica publicado por el usuario abhishek072 dentro del proyecto robocheck, una herramienta open source que convierte grabaciones de robots en etiquetas de subtareas revisadas por humanos. El modelo predice, para la tarea "Pick & Place hat" del conjunto de datos FineART, etiquetas de subtarea (nombre del paso, fotograma de inicio y fotograma de fin) que después una persona revisa y corrige.

Técnicamente es una red temporal pequeña MS-TCN con decodificación de Viterbi que opera sobre características congeladas de V-JEPA 2.1 ViT-L (los pesos de V-JEPA no se incluyen en el repositorio; robocheck los descarga aparte). El artefacto pesa 942.139 bytes y solo consume la cámara alta (`observation.images.cam_high`). Conoce 5 nombres de paso sin colores ni posiciones, por ejemplo "put cap into bin".

Es relevante como ejemplo temprano de un flujo de trabajo de etiquetado asistido por modelo para datos de robótica, pero el propio autor advierte de que es un punto de partida: rinde por debajo de las etiquetas humanas del dataset e incluso por debajo de la heurística del orden habitual de pasos, por lo que su valor hoy es experimental y no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MS-TCN (red temporal convolucional multi-etapa) con decodificacion de Viterbi sobre caracteristicas congeladas de V-JEPA 2.1 ViT-L |
| Parametros totales | no disponible (el artefacto `model.pt` ocupa 942.139 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentacion temporal por episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, cargado como datos planos por robocheck) |

## Arquitectura y entrenamiento

El modelo es una red temporal MS-TCN que toma como entrada características de vídeo extraídas por un codificador V-JEPA 2.1 ViT-L congelado y produce etiquetas de subtarea por fotograma, refinadas con decodificación de Viterbi para imponer coherencia temporal. La entrada se limita a la cámara alta (`observation.images.cam_high`) y el vocabulario de salida comprende 5 nombres de paso, sin atributos de color ni de posición.

Se entrenó con 12 episodios de FineART (Scale AI y Hugging Face LeRobot, CC BY 4.0), partiendo de las etiquetas escritas por humanos del propio dataset y con las subtareas revisadas por un único revisor. Solo 3 de los 12 episodios colocan tapas en una estantería, escenario en el que el modelo es débil. Los nombres sinónimos ("container" y "bin") se fusionaron tras observar los 4 episodios de test. No se documenta en la información disponible el número de tokens, ni el uso de RLHF, DPO u otras técnicas de ajuste por preferencias.

## Capacidades

- Predicción de etiquetas de subtarea (nombre, fotograma de inicio y fotograma de fin) para la tarea concreta "Pick & Place hat" del dataset FineART.
- Segmentación temporal de acciones en vídeo de robot usando únicamente la cámara alta.
- Reconocimiento de 5 nombres de paso genéricos, sin colores ni posiciones.
- Integración con la herramienta robocheck para revisión humana y reentrenamiento a partir de las correcciones.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües, modo de pensamiento, audio.

## Casos de uso

- Etiquetado asistido de subtareas en robocheck: el modelo propone pasos, fotogramas de inicio y de fin para la tarea "Pick & Place hat" y el revisor corrige; es adecuado porque robocheck está diseñado para leer `model.pt` como datos y cargar las propuestas directamente en la interfaz de revisión (`make use-model` + `make review`).
- Arranque rápido de un flujo de anotación sobre FineART: permite disponer de borradores de etiquetas sin entrenar desde cero, aunque conviene contrastarlos con las etiquetas humanas del dataset, que obtienen 95,3 de Segment F1 frente a 45,7 del modelo en los 4 episodios de test.
- Generación de puntos de partida para entrenar modelos posteriores: las correcciones del revisor sobre las propuestas del modelo se usan como datos de entrenamiento en robocheck, de modo que el modelo actúa como inicializador del ciclo de mejora.
- Investigación sobre segmentación temporal débilmente supervisada: sirve como línea base reproducible (receta MS-TCN + V-JEPA congelado) para comparar con métodos más potentes en segmentación de acciones robóticas.
- Validación de la heurística de orden de pasos: al comparar las predicciones del modelo (54,1 de Segment F1 en 40 episodios) con la heurística sin vídeo (54,7), se puede evaluar cuánta señal aporta realmente el vídeo frente a la secuencia típica de pasos.
- Prototipado de herramientas de anotación para nuevos datasets: el mismo pipeline (etiquetas borrador + revisión humana + reentrenamiento) puede trasladarse a otras tareas usando la opción "Label from scratch" de robocheck cuando el modelo no cubre la tarea.

## Benchmarks y rendimiento

Segment F1 (nombre correcto y al menos la mitad de solapamiento):

| Etiquetas | 40 episodios distintos, contra las etiquetas del dataset | 4 episodios de test, contra la revisión |
|---|---|---|
| Etiquetas propias del dataset | - | 95,3 |
| Este modelo | 54,1 | 45,7 |
| Misma receta, media de 3 semillas | 49,3 | - |
| Orden habitual de pasos, sin vídeo | 54,7 | - |

El modelo no se entrenó con ninguno de esos 44 episodios. El autor señala que todavía no supera al orden habitual de pasos y que en la última columna las revisiones partían de las etiquetas del dataset, lo que favorece a estas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto `model.pt` pesa 942.139 bytes y el coste dominante es el codificador V-JEPA 2.1 ViT-L congelado que robocheck descarga aparte.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del artefacto (menos de 1 MB) la red temporal es trivial, pero el requisito real depende de V-JEPA ViT-L.
- Opciones de despliegue: robocheck (librería `robocheck`, carga `model.pt` como datos planos), con los comandos `make import-labels`, `hf download` y `make use-model`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| robocheck-fineart-pick-place-hat | MS-TCN sobre V-JEPA 2.1 ViT-L congelado | no disponible (artefacto de 942.139 bytes) | no disponible | Segment F1 54,1 (40 episodios) / 45,7 (4 test) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Etiquetas humanas de FineART | Anotación manual | - | - | Segment F1 95,3 (4 test) | CC BY 4.0 (dataset) | Dataset lerobot/FineART |
| Heurística de orden habitual de pasos | Regla sin vídeo | - | - | Segment F1 54,7 (40 episodios) | - | No aplica |

No se dispone de información sobre otros modelos comparables de segmentación de subtareas robóticas en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea ("Pick & Place hat") de un único dataset (FineART); no generaliza a otros vídeos ni a otras tareas sin reentrenar.
- Rendimiento inferior a las etiquetas humanas del dataset (45,7 frente a 95,3 de Segment F1 en los 4 episodios de test) y ligeramente inferior a la heurística del orden habitual de pasos (54,1 frente a 54,7 en 40 episodios).
- Debilidad conocida en el caso de colocar tapas en una estantería: solo 3 de los 12 episodios de entrenamiento cubren ese escenario.
- Entrenado con etiquetas revisadas por un único revisor y con solo 12 episodios, lo que limita la diversidad y aumenta el riesgo de sesgo hacia ese revisor y ese conjunto.
- Los nombres de paso se fusionaron ("container" y "bin") tras inspeccionar los 4 episodios de test, por lo que esa decisión de diseño pudo influir en la evaluación.
- Solo usa la cámara alta; no explota otras cámaras ni información de profundidad o propiocepción.
- Los pesos de V-JEPA 2.1 ViT-L no están en el repositorio y deben descargarse por separado mediante robocheck.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de origen (FineART) es CC BY 4.0 y exige atribución; conviene revisar los términos de ambos antes de un uso en producción.
- No se han publicado datos de sesgos, tasas de alucinación ni comportamiento multilingüe (no aplican a un modelo de segmentación temporal).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhishek072/robocheck-fineart-pick-place-hat
- Repositorio de robocheck: https://github.com/abhishek0093/robocheck
- Dataset FineART: https://huggingface.co/datasets/lerobot/FineART
- Dataset HIW-500 (usado en la demo): https://huggingface.co/datasets/BitRobot/HIW-500-LeRobot
- Demo en vídeo: https://raw.githubusercontent.com/abhishek0093/robocheck/main/docs/media/demo.gif
