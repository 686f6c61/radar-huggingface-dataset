# abhishek072/robocheck-fineart-pick-place-hat

## Resumen

robocheck-fineart-pick-place-hat es un modelo de segmentación temporal de acciones orientado a robótica, publicado por el usuario abhishek072 en Hugging Face dentro del ecosistema robocheck. Su función es generar borradores de etiquetas de subtareas (nombre del paso, fotograma inicial y fotograma final) para la tarea "Pick & Place hat" del conjunto de datos FineART (lerobot/FineART), de modo que una persona pueda revisarlas en la aplicación robocheck.

El modelo combina un pequeño MS-TCN (multi-stage temporal convolutional network) con decodificación de Viterbi sobre características congeladas de V-JEPA 2.1 ViT-L extraídas de la cámara alta (`observation.images.cam_high`). Reconoce 5 nombres de paso sin referencias a colores ni posiciones (por ejemplo, "put cap into bin"). El archivo `model.pt` ocupa 942.139 bytes y los pesos de V-JEPA no se incluyen: robocheck los descarga por separado.

Es relevante como ejemplo temprano y abierto (Apache 2.0) de anotación asistida de subtareas en datasets LeRobot, aunque el propio autor advierte de que todavía no supera la línea base del orden habitual de pasos y de que se entrenó con solo 12 episodios, 3 de ellos con la variante de colocar la gorra en una estantería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MS-TCN (red convolucional temporal multi-etapa) con decodificación de Viterbi sobre características congeladas de V-JEPA 2.1 ViT-L |
| Parametros totales | no disponible (pesos del modelo en 942.139 bytes; V-JEPA 2.1 ViT-L no incluido en el archivo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch); SHA-256 `e1014b9b2bc62040b21753da2c34075ff8ac0412a8372da0abe99197f795c9a3` |

## Arquitectura y entrenamiento

El modelo usa un MS-TCN de tamaño reducido que procesa las características visuales congeladas extraídas por V-JEPA 2.1 ViT-L de la cámara alta y produce secuencias de etiquetas de subtarea que se refinan mediante decodificación de Viterbi. Solo consume la vista de cámara alta y está limitado a 5 nombres de paso, sin información de color ni de posición. Los pesos de V-JEPA no están incluidos en el archivo `model.pt`; robocheck los descarga al usar el modelo. La librería asociada es `robocheck`, y el archivo se trata como datos planos, nunca como código ejecutable.

El entrenamiento se realizó con 12 episodios de FineART (Scale AI y Hugging Face LeRobot, CC BY 4.0), partiendo de las etiquetas escritas por humanos del propio dataset y con revisión de un único anotador. Solo 3 de los 12 episodios corresponden a la variante en la que se coloca la gorra en una estantería, escenario en el que el modelo es débil. Los nombres sinónimos ("container" y "bin") se fusionaron tras observar los 4 episodios de prueba. No se entrenó con ninguno de los 44 episodios empleados en la evaluación.

## Capacidades

- Segmentación temporal de acciones: predice pasos de subtarea con nombre, fotograma de inicio y fotograma de fin.
- Reconocimiento de 5 nombres de paso para la tarea "Pick & Place hat" del dataset FineART.
- Procesamiento exclusivo de vídeo de la cámara alta (`observation.images.cam_high`).
- Generación de borradores de etiquetas para revisión humana en robocheck.
- Decodificación de Viterbi para imponer coherencia temporal en las secuencias de etiquetas.
- No soporta tool calling, function calling ni agentes.
- Capacidades multilingües: no disponibles.
- Capacidades de visión general, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Anotación asistida de subtareas en datasets LeRobot: el modelo propone nombre, inicio y fin de cada paso para que un revisor los corrija en robocheck, reduciendo el trabajo manual en episodios de manipulación.
- Control de calidad de etiquetas existentes: comparar las etiquetas humanas de un dataset con las predicciones del modelo para detectar pasos mal delimitados o nombres inconsistentes.
- Preprocesado de datos para entrenamiento de políticas robóticas: generar segmentaciones temporales que se usen como señal auxiliar en pipelines de aprendizaje por imitación.
- Revisión rápida de nuevos episodios de FineART: importar etiquetas con `make import-labels`, aplicar el modelo con `make use-model` y abrir `make review`.
- Estudio de baselines en segmentación temporal: servir como referencia reproducible de un MS-TCN con V-JEPA congelado frente a heurísticas de orden de pasos.
- Prototipado de herramientas de anotación: integrar el formato de salida (nombre, start frame, end frame) en interfaces propias de revisión de datos de robótica.

## Benchmarks y rendimiento

Segment F1 (nombre correcto y al menos solapamiento del 50 %):

| Etiquetas | 40 episodios extra, contra etiquetas del dataset | 4 episodios de prueba, contra revisión |
|---|---|---|
| Etiquetas propias del dataset | - | 95.3 |
| Este modelo | 54.1 | 45.7 |
| Misma receta, media de 3 semillas | 49.3 | - |
| Orden habitual de pasos, sin vídeo | 54.7 | - |

Ninguno de los 44 episodios de evaluación se usó en entrenamiento. El modelo no supera aún el orden habitual de pasos, y la columna de los 4 episodios de prueba está sesgada a favor de las etiquetas del dataset porque las revisiones partieron de ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo `model.pt` pesa 942.139 bytes, pero requiere además los pesos de V-JEPA 2.1 ViT-L, que robocheck descarga y no están cuantificados en la información disponible.
- GPU recomendadas: no disponibles.
- Ejecución en GPU de consumo: no disponible; el tamaño reducido del MS-TCN sugiere viabilidad, pero no hay datos confirmados en la documentación.
- Opciones de despliegue: flujo propio de robocheck (`make import-labels`, `hf download`, `make use-model`, `make review`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Modelo temprano: el propio autor indica que sirve como punto de partida para mejorar con más revisiones y que puntúa por debajo de las etiquetas ya existentes en el dataset.
- No supera la línea base del orden habitual de pasos sin vídeo: 54.1 frente a 54.7 en Segment F1 sobre los 40 episodios extra.
- Entrenado con solo 12 episodios y revisado por un único anotador.
- Débil en la variante de colocar la gorra en una estantería, presente en solo 3 de los 12 episodios de entrenamiento.
- Limitado a la tarea "Pick & Place hat", a 5 nombres de paso y a la cámara alta; no usa colores ni posiciones.
- Sesgo de evaluación en la columna de los 4 episodios de prueba, ya que las revisiones partieron de las etiquetas del dataset.
- Riesgo de alucinación: no documentado; al tratarse de segmentación temporal, el riesgo se traduce en pasos mal delimitados o mal nombrados.
- Licencia Apache 2.0 para el modelo; los datos FineART son CC BY 4.0 y los pesos de V-JEPA se descargan aparte, con su propia licencia.
- Antes de usar en producción, revisar el SHA-256 del archivo y validar las predicciones con anotación humana.

## Enlaces

- Hugging Face: https://huggingface.co/abhishek072/robocheck-fineart-pick-place-hat
- Repositorio robocheck: https://github.com/abhishek0093/robocheck
- Dataset FineART: https://huggingface.co/datasets/lerobot/FineART
- Vídeo de demostración del README: https://raw.githubusercontent.com/abhishek0093/robocheck/main/docs/media/demo.gif
- Dataset HIW-500-LeRobot (material del vídeo): https://huggingface.co/datasets/BitRobot/HIW-500-LeRobot
