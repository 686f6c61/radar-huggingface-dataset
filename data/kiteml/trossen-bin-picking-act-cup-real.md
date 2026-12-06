# kiteml/trossen-bin-picking-act-cup-real

## Resumen

ACT (Action Chunking Transformer) es una política de control robótico entrenada por Kite (kiteml) para una estación bimanual Trossen WidowX AI. El modelo resuelve una tarea concreta de manipulación: recoger un vaso rojo y depositarlo en una bandeja transparente. No es un modelo de lenguaje, sino un modelo de imitación que mapea observaciones visuales y propioceptivas a comandos motores.

La arquitectura es la de ACT tal como la implementa LeRobot: un transformer que predice bloques de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado en tareas de manipulación. El modelo consume las imágenes de cuatro cámaras y las 14 posiciones articulares del robot, y emite 14 objetivos articulares para los siguientes 100 pasos de control.

Es relevante como ejemplo de política de imitación entrenada sobre datos reales de un dataset público de robótica (Trossen `bin_picking`), con evaluación en bucle cerrado sobre una réplica simulada de la estación. Su alcance es deliberadamente estrecho: no interpreta instrucciones y solo funciona para la tarea del vaso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) sobre LeRobot 0.6+ |
| Parametros totales | 51.685.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de acción de 100 pasos por chunk |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la formulación ACT: un transformer que toma como entrada las observaciones (cuatro cámaras más las 14 posiciones articulares) y predice un chunk de 100 acciones, cada una compuesta por 14 objetivos articulares. Esta predicción por bloques mitiga el problema de compounding error típico de las políticas paso a paso.

El entrenamiento usó 18 grabaciones de la tarea del vaso del dataset público `bin_picking` de Trossen Robotics, excluyendo los episodios fuente 4 y 14, reservados para test. En total, 7.318 fotogramas con las cámaras tal como se grabaron. Se ejecutaron 30.000 pasos con batch 8 en una única A100, aproximadamente 1 hora y 50 minutos. Los pesos publicados corresponden a esos 30.000 pasos. No se documenta RLHF, DPO ni ajuste por refuerzo: es imitación supervisada pura sobre demostraciones.

## Capacidades

- Control visuomotor bimanual: genera objetivos articulares para los dos brazos a partir de cuatro vistas de cámara.
- Predicción de chunks de acción: 100 pasos por inferencia, lo que estabiliza la ejecución.
- Tarea única especializada: recoger el vaso rojo y colocarlo en la bandeja transparente.
- No soporta instrucciones en lenguaje natural; la model card indica explícitamente que no lee la instrucción.
- No incluye tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.
- Integración con el ecosistema LeRobot mediante `ACTPolicy.from_pretrained`.

## Casos de uso

- Evaluación de políticas de imitación sobre datos reales: sirve como referencia para comparar contra políticas entrenadas en simulación (`kiteml/trossen-bin-picking-sim-act-cup-all`), ya que ambas se evaluaron sobre los mismos puntos de partida.
- Investigación en action chunking: permite reproducir el efecto del horizonte de 100 pasos sobre la tasa de éxito en una tarea de pick-and-place.
- Benchmark de robustez ante iluminación: se midió su rendimiento bajo luz de sala, luz baja, luz cálida y con objetos extra, lo que lo hace útil para estudiar sensibilidad a condiciones visuales.
- Base para fine-tuning en tareas de bin picking: al partir de pesos entrenados con datos reales de la estación, puede adaptarse a objetos o destinos distintos con menos demos.
- Validación de pipelines LeRobot 0.6+: útil para verificar la carga, serialización e inferencia de políticas ACT en ese framework.
- Estudio de la brecha sim-to-real: al estar entrenado solo con datos reales y evaluado en un simulador con texturas reales, permite analizar discrepancias entre dominios.

## Benchmarks y rendimiento

Evaluación en bucle cerrado sobre una copia simulada de la estación, 20 ejecuciones por condición y dos layouts de test reservados:

| Condición | Éxitos / 20 |
|---|---|
| Luz de sala | 9 |
| Luz baja | 8 |
| Luz cálida | 9 |
| Objetos extra en la mesa | 8 |
| Total | 34 / 80 |

Todas las colocaciones exitosas ocurrieron en el layout en el que el brazo izquierdo recoge el vaso. La política de simulación `kiteml/trossen-bin-picking-sim-act-cup-all` logró 40 de 80 en los mismos puntos de partida, incluyendo los 34 de esta política y 6 adicionales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros en safetensors y un repo de 0,2 GB, el peso de los parámetros es de aproximadamente 0,2 GB en fp32.
- GPU de entrenamiento documentada: una A100 (30.000 pasos, batch 8, ~1 h 50 min).
- GPU recomendadas para inferencia: cualquier GPU con al menos unos pocos GB libres; no se documentan requisitos mínimos.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifica el modelo concreto probado.
- Despliegue: LeRobot 0.6 o superior mediante `ACTPolicy.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Datos de entrenamiento | Éxitos en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/trossen-bin-picking-act-cup-real` | 51.685.006 | 18 episodios reales (7.318 frames) | 34 / 80 | Apache-2.0 | Hugging Face |
| `kiteml/trossen-bin-picking-sim-act-cup-all` | no disponible | 17 episodios simulados | 40 / 80 | Apache-2.0 | Hugging Face |

No se dispone de información sobre otras políticas ACT comparables en la información proporcionada.

## Limitaciones y advertencias

- Tarea única: solo recoge el vaso rojo; no interpreta instrucciones ni generaliza a otros objetos.
- Evaluación exclusivamente en simulación: la model card afirma que no se ha ejecutado en un robot real.
- Tasa de éxito moderada: 34 de 80 (42,5 %) en el conjunto de test, con resultados similares en las cuatro condiciones de iluminación y clutter.
- Sesgo de layout: todos los éxitos se producen en el layout donde el brazo izquierdo recoge el vaso; no hay evidencia de funcionamiento en el layout con el brazo derecho.
- Dependencia de la estación concreta: entrenado para una WidowX AI bimanual con cuatro cámaras y 14 articulaciones; no es portable a otra configuración sin reentrenamiento.
- Riesgo de sobreajuste a las cámaras y texturas del dataset original, aunque el simulador replica parte de esa apariencia.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías de seguridad ni de funcionamiento fuera del entorno evaluado.
- No hay datos de sesgos sociales, alucinación lingüística ni cobertura idiomática porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/trossen-bin-picking-act-cup-real
- Política de simulación comparada: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all
- Repositorio de tests y resultados: https://github.com/kite-ml/trossen-bin-picking-sim-datasets
- Dataset de Trossen Robotics `bin_picking`: s3://trossen-public-datasets-977e8d43bcff/bin_picking/ (Apache-2.0)
- LeRobot (framework): https://github.com/huggingface/lerobot
- Kite: https://kiteml.com
