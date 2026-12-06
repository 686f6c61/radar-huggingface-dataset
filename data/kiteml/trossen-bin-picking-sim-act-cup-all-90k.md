# kiteml/trossen-bin-picking-sim-act-cup-all-90k

## Resumen

El modelo `kiteml/trossen-bin-picking-sim-act-cup-all-90k` es una política de control robótico basada en la arquitectura ACT (Action Chunking Transformer) publicada por Kite (kiteml) en Hugging Face. No es un modelo de lenguaje: es un modelo de imitación entrenado para una tarea concreta de manipulación bimanual, recoger un vaso rojo y depositarlo en una bandeja transparente, sobre una estación WidowX AI simulada. Recibe cuatro cámaras y 14 posiciones articulares, y emite 14 objetivos articulares en bloques de 100 pasos.

Con 51.685.006 parámetros y un repositorio de solo 0,4 GB, es un modelo pequeño y ligero, pensado para inferencia en bucle cerrado sobre un simulador. Se entrenó durante 90.000 pasos con batch 8 en una única A100 (unas 4 horas) sobre 119 episodios (48.069 fotogramas) procedentes de siete variantes del dataset `trossen-bin-picking-sim`, que cubren condiciones de iluminación, objetos extra y variaciones de escena.

Su relevancia es doble: por un lado, documenta de forma inusualmente transparente los resultados de evaluación en bucle cerrado (37 colocaciones correctas de 80 intentos) y los compara con políticas alternativas del mismo autor; por otro, sirve como referencia reproducible de cómo el número de pasos de entrenamiento y la diversidad del dataset afectan al éxito en una tarea robótica concreta. Está licenciado bajo Apache-2.0 y solo se ha validado en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación |
| Parametros totales | 51.685.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; emite chunks de 100 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje; no lee instrucciones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación robótica que predice secuencias de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y suaviza el control. En este caso, la política consume las imágenes de cuatro cámaras y las 14 posiciones articulares del robot, y produce 14 objetivos articulares para los siguientes 100 pasos. El modelo no procesa instrucciones en lenguaje natural: está especializado exclusivamente en la tarea del vaso.

El entrenamiento usó los 17 episodios de vaso del split de entrenamiento de cada uno de los siete datasets `kiteml/trossen-bin-picking-sim-*` (119 episodios, 48.069 fotogramas), renderizados el 22 de noviembre de 2026 con el nuevo escritorio. Se realizaron 90.000 pasos con batch 8 en una A100, aproximadamente 4 horas. Los pesos sustituyen a los entrenados sobre renders anteriores el 24 de noviembre de 2026. Existe una variante hermana (`...-act-cup-all`) con los mismos datos y ajustes pero solo 30.000 pasos.

## Capacidades

- Control robótico bimanual: genera objetivos articulares para los dos brazos de una estación WidowX AI.
- Percepción multimodal basada en cuatro cámaras: integra visión y estado propioceptivo (14 posiciones articulares).
- Predicción en chunks de 100 pasos de acción, lo que aporta estabilidad temporal al control.
- Ejecución de una tarea única y fija: recoger el vaso rojo y colocarlo en la bandeja transparente.
- Robustez parcial a condiciones visuales: evaluado bajo luz de sala, poca luz, luz cálida y con objetos extra en la mesa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesa texto: no lee instrucciones.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en imitación robótica: sirve como baseline reproducible para comparar arquitecturas ACT frente a otras políticas en una tarea de bin picking simulada, con resultados de éxito publicados y comparables.
- Estudio del efecto de los pasos de entrenamiento: la pareja de checkpoints a 30.000 y 90.000 pasos permite analizar cómo escala el rendimiento con el entrenamiento sin cambiar datos ni ajustes.
- Evaluación de robustez visual: sus resultados bajo cuatro condiciones de iluminación y con objetos extra permiten medir la sensibilidad de ACT a variaciones del entorno renderizado.
- Docencia y divulgación: al ser un modelo pequeño (51,7 M de parámetros, 0,4 GB) cargable con LeRobot 0.6, es adecuado para demostrar el flujo completo de entrenamiento e inferencia de una política robótica.
- Pruebas de integración en pipelines LeRobot: útil para validar la carga de políticas ACT, la inferencia en bucle cerrado y la gestión de chunks de acción en un simulador antes de escalar a modelos mayores.
- Generación de datos sintéticos de referencia: las trayectorias que produce pueden usarse para comparar distribuciones de acción frente a las grabaciones reales del mismo autor.
- Prototipado de control bimanual: sirve de punto de partida para adaptar la arquitectura a otras tareas de picking modificando el dataset de entrenamiento.

## Benchmarks y rendimiento

Evaluación en bucle cerrado sobre una copia simulada de la estación, 20 ejecuciones por test sobre dos layouts de vaso no vistos en entrenamiento (colocaciones correctas sobre 20):

| Política | Luz de sala | Poca luz | Luz cálida | Objetos extra | Total (de 80) |
|---|---|---|---|---|---|
| Este modelo (all, 90k) | 9 | 10 | 8 | 10 | 37 |
| all, 30k | 10 | 10 | 10 | 10 | 40 |
| baseline, 90k | 10 | 1 | 0 | 5 | 16 |
| baseline, 30k | 1 | 0 | 0 | 2 | 3 |
| Grabaciones reales, 30k | 9 | 8 | 9 | 8 | 34 |

Todas las colocaciones correctas se producen en el layout en el que el brazo izquierdo recoge el vaso. Los tests, límites y ejecuciones completas están en el repositorio `kite-ml/trossen-bin-picking-sim-datasets`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos en safetensors (0,4 GB de repositorio), la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en una A100; para inferencia basta con GPUs consumer (RTX 3060, RTX 4090, etc.) o incluso CPU para pruebas puntuales.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: LeRobot 0.6 o superior mediante `ACTPolicy.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos | Datos | Éxito (de 80) | Licencia |
|---|---|---|---|---|---|
| Este modelo (all, 90k) | 51,7 M | 90.000 | 7 datasets | 37 | Apache-2.0 |
| kiteml/...-act-cup-all (30k) | 51,7 M | 30.000 | 7 datasets | 40 | Apache-2.0 |
| kiteml/...-act-cup-baseline-90k | 51,7 M | 90.000 | baseline | 16 | Apache-2.0 |
| kiteml/...-act-cup-baseline (30k) | 51,7 M | 30.000 | baseline | 3 | Apache-2.0 |
| kiteml/...-act-cup-real (30k) | 51,7 M | 30.000 | grabaciones reales | 34 | Apache-2.0 |

No se dispone de comparación con políticas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no se ha probado en un robot real.
- Tarea única: no lee instrucciones y solo funciona para el vaso; no es reutilizable para otras tareas sin reentrenar.
- Rendimiento limitado: 37 de 80 colocaciones correctas en el mejor de los casos documentados, lejos de un uso productivo sin supervisión.
- Dependencia del layout: todos los éxitos se dan en el layout donde el brazo izquierdo recoge el vaso; el resto de configuraciones no se resuelven.
- Sensibilidad a la condición visual: el rendimiento varía entre 8 y 10 éxitos según iluminación y presencia de objetos extra.
- Riesgo de alucinación no aplica en sentido textual, pero sí existe riesgo de acciones erróneas o colocaciones fallidas en bucle cerrado.
- Sesgos conocidos: no documentados; el modelo hereda los sesgos de los datos derivados del dataset público `bin_picking` de Trossen Robotics.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de datos de Trossen Robotics conviene revisar las condiciones de dicho dataset.
- Sin datos de cuantización ni de latencia: no hay información para planificar despliegues con requisitos estrictos de tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all-90k
- Variante 30.000 pasos: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all
- Política sobre grabaciones reales: https://huggingface.co/kiteml/trossen-bin-picking-act-cup-real
- Baseline 30.000 pasos: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-baseline
- Baseline 90.000 pasos: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-baseline-90k
- Tests y ejecuciones: https://github.com/kite-ml/trossen-bin-picking-sim-datasets
- Kite: https://kiteml.com
- Dataset base de Trossen Robotics: `bin_picking` (Apache-2.0)
- LeRobot: https://github.com/huggingface/lerobot
