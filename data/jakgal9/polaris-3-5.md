# Jakgal9/Polaris-3.5

## Resumen

Polaris 3.5 es una política de imitación basada en ACT (Action Chunking with Transformers) para el brazo izquierdo de un robot ALOHA 2 en simulación MuJoCo, desarrollada por Jakgal9 como proyecto de la asignatura de IA en robótica (UAM, 2026). Resuelve una tarea de clasificación de formas: en cada episodio aparece un bloque aleatorio (círculo, cuadrado o rectángulo) en una posición aleatoria y el robot debe cogerlo e insertarlo en el orificio correspondiente, con una holgura de 3,5 mm entre pieza y hueco.

El modelo es un ACT estándar de LeRobot (ResNet18 como backbone visual, d_model 512, 8 cabezas, encoder de 4 capas y decoder de 1, chunk de 100 acciones, CVAE con latente de 32) con 51,67 millones de parámetros. Se entrenó durante 150 000 pasos sobre 250 episodios (83 750 fotogramas a 30 fps) procedentes de Polarís 3.0, y alcanza un 96 % de éxito (86/90) sin ensamblado temporal y un 98 % (88/90) con temporal ensembling (modo Lens).

Su relevancia es acotada: no es un modelo de lenguaje, sino una política robótica de nicho para un entorno simulado concreto, útil como referencia reproducible de entrenamiento de ACT y de comparación entre checkpoints de una misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con CVAE; ResNet18 (ImageNet) como encoder visual, d_model 512, 8 cabezas, FFN 3200, encoder 4 capas, decoder 1 capa, chunk 100, latente CVAE 32, KL 10 |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control con chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot 0.6.1) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 100 acciones futuras a partir de observaciones (estado de 7 valores: 6 articulaciones más pinza, e imágenes de cámara frontal y de muñeca a 224×224). Incluye un CVAE con latente de 32 dimensiones y peso KL de 10, y usa ResNet18 preentrenado en ImageNet como extractor visual. El entrenamiento se hizo con LeRobot 0.6.1 sobre 250 episodios (83 750 fotogramas, 30 fps), 150 000 pasos con batch 16 (unas 29 épocas), optimizador AdamW con lr 1e-5 (incluido el backbone), weight decay 1e-4 y grad clip 10, en una RTX 5060 Laptop de 8 GB.

Polaris 3.5 es el resultado de continuar el entrenamiento de Polarís 3.0 desde el paso 100 000 hasta 150 000 sobre el mismo conjunto. Los checkpoints intermedios de 120 000 y 140 000 pasos obtenían 79/90 y 81/90, y solo el de 150 000 superó a Polarís 3.0. La mejora principal se concentró en la clase círculo con la semilla 1000 (13/14 frente a 10/14). El modo Lens no cambia los pesos: es la misma política ejecutada con temporal ensembling (`temporal_ensemble_coeff = 0.01`, `n_action_steps = 1`).

## Capacidades

- Control robótico de manipulación en simulación MuJoCo: coger un bloque y insertarlo en el orificio correspondiente (círculo, cuadrado o rectángulo) con tolerancia de 3,5 mm.
- Imitación de políticas (imitation learning) entrenada sobre demostraciones, con predicción de chunks de 100 acciones.
- Percepción visual multimodal a partir de dos cámaras (frontal y de muñeca) a 224×224 más el estado articular de 7 valores.
- Ejecución con temporal ensembling opcional (modo Lens) para mejorar la precisión a costa de mayor coste de inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de visión genérico ni de audio; las cámaras son parte fija de la observación de la política.

## Casos de uso

- Evaluación de políticas ACT en entornos simulados: usar el modelo como referencia reproducible para medir el efecto del número de pasos de entrenamiento sobre la tasa de éxito en la tarea de clasificación de formas.
- Estudio de temporal ensembling: comparar la misma política con y sin Lens (`temporal_ensemble_coeff = 0.01`, `n_action_steps = 1`) para cuantificar la ganancia de precisión (96 % frente a 98 % en los 90 episodios publicados).
- Benchmark de sim-to-real en robótica de manipulación: emplear la política como línea base antes de transferir a un ALOHA 2 físico, dado que la tarea exige una holgura de 3,5 mm y es sensible a errores de precisión.
- Docencia y formación en IA robótica: el modelo y su familia (Luna 1.0, Vega 2.0/2.5, Ikar 2.6, Polarís 3.0/3.5) ilustran el ciclo completo de entrenamiento, sobreentrenamiento y selección de checkpoint.
- Análisis de sobreajuste y selección de checkpoints: comparar los resultados de los pasos 120 000 (79/90), 140 000 (81/90) y 150 000 (86/90) para estudiar la evolución del rendimiento por clase y semilla.
- Integración en pipelines de LeRobot: cargar la política con `ACTPolicy.from_pretrained("Jakgal9/Polaris-3.5")` y reutilizar los estadísticos de normalización incluidos en los ficheros de preprocesado y postprocesado para evaluar en MuJoCo.
- Investigación sobre precisión de inserción: usar la tarea con holgura de 3,5 mm como caso de prueba para métodos de control fino y ensamblado temporal en robótica de precisión.

## Benchmarks y rendimiento

Resultados publicados por el autor (éxito = bloque insertado en el orificio correcto; 30 episodios por semilla):

| Semilla | Sin ensamblado temporal | Con temporal ensembling (Lens) |
|---|---|---|
| 1000 | 29/30 | 30/30 |
| 2000 | 30/30 | 29/30 |
| 3000 | 27/30 | 29/30 |
| Total | 86/90 (96 %) | 88/90 (98 %) |

Desglose por forma (sin ensamblado temporal): semilla 1000, círculo 13/14, rectángulo 8/8, cuadrado 8/8; semilla 3000, círculo 7/8, rectángulo 10/11, cuadrado 10/11.

Evolución durante el entrenamiento continuado desde Polarís 3.0:

| Checkpoint | Éxito |
|---|---|
| 120 000 pasos | 79/90 |
| 140 000 pasos | 81/90 |
| 150 000 pasos (Polaris 3.5) | 86/90 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros en safetensors (repo de 0,2 GB), la inferencia en fp32 ronda los 0,2 GB de pesos más las activaciones de ResNet18 y del transformer, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en una RTX 5060 Laptop de 8 GB; para inferencia basta una GPU consumer modesta (por ejemplo, RTX 3060 o superior) o incluso CPU para evaluación puntual.
- Cabe en GPU consumer: sí, con amplio margen; el límite práctico lo marca el entorno de simulación MuJoCo, no el modelo.
- Opciones de despliegue: LeRobot 0.6.1 mediante `ACTPolicy.from_pretrained("Jakgal9/Polaris-3.5")`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polaris 3.5 | 51,67 M | chunk de 100 acciones | 86/90 (96 %) sin Lens; 88/90 (98 %) con Lens | no disponible | Hugging Face (Jakgal9/Polaris-3.5) |
| Polarís 3.0 | no disponible | chunk de 100 acciones | inferior a 86/90 (superado por 3.5 en el paso 150 000) | no disponible | Hugging Face (Jakgal9/Polaris-3.0) |
| Vega 2.5 | no disponible | no disponible | no disponible | no disponible | Hugging Face (Jakgal9/Vega-2.5) |
| Ikar 2.6 | no disponible | no disponible | no disponible (ejemplo de sobreajuste) | no disponible | Hugging Face (Jakgal9/Ikar-2.6) |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables más allá de lo indicado; el autor los presenta como eslabones de una misma familia de entrenamiento.

## Limitaciones y advertencias

- Ámbito muy restringido: solo resuelve la tarea de clasificación de formas con el brazo izquierdo de ALOHA 2 en MuJoCo; no es transferible a otras tareas sin reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Sin datos de sesgos, idiomas ni robustez fuera de la distribución de entrenamiento (posiciones y formas aleatorias del conjunto de 250 episodios).
- Riesgo de alucinación no aplicable en el sentido de modelos de lenguaje, pero sí existe riesgo de fallo de agarre o inserción cuando la holgura de 3,5 mm exige precisión milimétrica; la tasa de éxito no es del 100 % (86/90 sin Lens).
- El rendimiento publicado se basa en 90 episodios (30 por semilla); la variabilidad entre semillas es notable (27/30 en la semilla 3000 frente a 30/30 en la 2000).
- El modo Lens mejora el éxito (98 %) pero implica ejecutar temporal ensembling con `n_action_steps = 1`, lo que aumenta el coste computacional por paso de control.
- No hay evidencia publicada de transferencia sim-to-real ni de comportamiento fuera de MuJoCo.
- Proyecto académico (UAM, 2026) con 35 descargas y 0 likes: no hay validación externa ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakgal9/Polaris-3.5
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Vega 2.0: https://huggingface.co/Jakgal9/Vega-2.0
- Vega 2.5: https://huggingface.co/Jakgal9/Vega-2.5
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polarís 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
- LeRobot (librería): no se proporciona enlace en la información disponible
- Paper, blog o demo: no disponibles en la información proporcionada
