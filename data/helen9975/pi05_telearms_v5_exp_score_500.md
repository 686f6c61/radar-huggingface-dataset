# helen9975/pi05_telearms_v5_exp_score_500

## Resumen

`pi05_telearms_v5_exp_score_500` es un checkpoint de robótica de tipo vision-language-action (VLA) obtenido mediante ajuste fino completo de π₀.₅ (`lerobot/pi05_base`) sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-score-500`. Lo publica el usuario `helen9975` como parte de una serie de experimentos de escalado de datos (selecciones Random, Elo y Score con 50, 100, 500, 1.000 y 1.500 demostraciones por tarea) destinados a comparar el efecto del volumen y la calidad de los datos de demostración en el rendimiento de manipulación bimanual.

El modelo resuelve tareas de manipulación robótica bimanual con el robot YAM en simulación: 10 tareas distintas con cubos, parches y alineaciones semánticas. El checkpoint final corresponde al paso 30.000 (15,36 millones de muestras vistas) y reporta una tasa de éxito agregada del 92,5 % (185/200 episodios) en las 10 tareas entrenadas, con un intervalo de Wilson al 95 % de 88-95 %. Con 4.143.404.816 parámetros y un repositorio de 9,4 GB, es relevante ahora como referencia reproducible de escalado de datos en políticas VLA de manipulación bimanual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅: LLM + codificador de visión + experto de acción |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; el repo no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones de tarea son en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de π₀.₅ (`lerobot/pi05_base`), una política VLA que combina un modelo de lenguaje, un codificador de visión y un experto de acción entrenado para predecir secuencias de acciones. El ajuste fino abarca los tres componentes (LLM, visión y experto de acción) en precisión bf16 con gradient checkpointing. El entrenamiento se realizó sobre 5.000 demostraciones simuladas bimanuales del robot YAM repartidas en 10 tareas, con 3.015.676 fotogramas a 30 Hz, tres cámaras de 224×224 y sin aleatorización de dominio. Cada tarea aporta 500 demostraciones: las primeras 500 en orden de UUID (aleatorio) de las 1.500 del conjunto Score-1500, que a su vez se muestrean de la banda de alta proficiencia según la puntuación de demostración.

El procedimiento usó 8 GPU H100 en un nodo, lote de 64 por GPU (lote global de 512) y 30.000 pasos, equivalentes a 15,36 millones de muestras, el mismo presupuesto que el resto de ejecuciones v5 para permitir comparaciones. Se optimizó con AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de calentamiento y decaimiento coseno hasta 1e-5. Las acciones se representan como fragmentos de 50 pasos, relativas con pinzas absolutas. La pérdida de entrenamiento reciente fue de 0,008. No se reservaron episodios de validación, por lo que no hay pérdida de validación. Se aplicaron variantes de prompt por tarea (`meta/task_prompt_variants.json`).

## Capacidades

- Generación de acciones de manipulación bimanual a partir de observaciones visuales (tres cámaras de 224×224) e instrucciones de tarea.
- Control de robot YAM en simulación para 10 tareas específicas de colocación y alineación de cubos.
- Planificación de fragmentos de acción de 50 pasos (25 pasos en evaluación).
- Ejecución de tareas secuenciales y semánticas (por ejemplo, "Semantic Cube On Red Patch A Up" o "Sequential Push Block to Target").
- Condicionamiento por prompt de tarea con variantes configurables.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación reproducible de escalado de datos: el checkpoint sirve como punto de comparación dentro de la serie v5 (selecciones Random, Elo y Score a 50/100/500/1.000/1.500 demostraciones por tarea) entrenada con el mismo presupuesto de 15,36 millones de muestras, lo que permite aislar el efecto del volumen y la calidad de los datos.
- Investigación en manipulación bimanual simulada: útil para estudiar políticas VLA en tareas de colocación de cubos, alineación de caras de letras y empuje secuencial con el robot YAM, con escenas fijas por semilla (900000001+) que facilitan la reproducibilidad.
- Línea base para ajuste fino posterior: al ser un ajuste completo de π₀.₅ con pesos safetensors y soporte de LeRobot 0.6.1, puede reutilizarse como inicialización para nuevas tareas o conjuntos de datos de manipulación.
- Validación de recetas de entrenamiento: la configuración documentada (AdamW, LR pico 1e-4, 1.000 pasos de calentamiento, decaimiento coseno, fragmentos de 50 pasos) permite replicar o modificar la receta en 8×H100 y comparar curvas de pérdida y éxito.
- Análisis de calidad de demostraciones: al derivarse de una selección por banda de proficiencia (Score-1500), el modelo permite medir cuánto aporta filtrar demostraciones de alta puntuación frente a selección aleatoria o por ELO.
- Estudio de tareas de precisión semántica: tareas como "Semantic Cube On Red Patch A Up" (16/20) o "Front Edge Cube Row" (15/20) sirven para identificar dónde falla la política y orientar mejoras en datos o arquitectura.
- Benchmark interno de manipulación: la métrica de éxito por tarea con 20 episodios y semillas fijas puede integrarse en un pipeline de evaluación automatizado (`training/evaluate_pi.py suite`) para comparar checkpoints.

## Benchmarks y rendimiento

Evaluación en simulación con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea (semillas fijas 900000001+), hasta 5.400 pasos, fragmentos de acción de 25 pasos; éxito si la tarea se completa en cualquier momento.

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 19/20 |
| Front Edge Cube Row | 15/20 |
| Front To Back Cube Line | 19/20 |
| L Cube Arrangement | 18/20 |
| Letter Face Alignment | 19/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 16/20 |
| Sequential Push Block to Target | 19/20 |
| Three Cube Wall Row | 20/20 |
| **Total** | **185/200 = 92,5 %** (IC Wilson 95 %: 88-95 %) |

Pérdida de entrenamiento reciente: 0,008. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 4.143.404.816 parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB; el repositorio completo ocupa 9,4 GB. La VRAM real depende del codificador de visión, del experto de acción y del búfer de observaciones (tres cámaras de 224×224), no detallados.
- GPU recomendadas: el entrenamiento se realizó en 8×H100 (1 nodo). Para inferencia no se especifican GPU; por tamaño de pesos, cabría en GPU de 16-24 GB en bf16 si el resto de componentes lo permite, pero no está confirmado.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`); el checkpoint se carga como `pretrained_model/` de LeRobot. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación usa fragmentos de acción de 25 pasos y hasta 5.400 pasos por episodio, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05_telearms_v5_exp_score_500` | 4.143.404.816 | no disponible | 92,5 % (185/200) en 10 tareas simuladas | no disponible | Hugging Face, LeRobot |
| `lerobot/pi05_base` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face, LeRobot |
| Otros checkpoints v5 (Random/Elo/Score a 50/100/500/1000/1500) | mismo presupuesto de entrenamiento | no disponible | no disponible en la información | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación con `pi05_base` y con el resto de ejecuciones v5 solo puede hacerse por configuración de entrenamiento, no por métricas publicadas.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación y sin aleatorización de dominio: el rendimiento en el robot físico o en escenas distintas no está validado.
- No se reservaron episodios de validación, por lo que no existe pérdida de validación ni estimación de generalización fuera de las semillas de evaluación fijas.
- La evaluación usa 20 episodios por tarea con semillas fijas (900000001+); el intervalo de Wilson del 95 % (88-95 %) refleja la incertidumbre de una muestra pequeña.
- Tareas con menor éxito: "Front Edge Cube Row" (15/20) y "Semantic Cube On Red Patch A Up" (16/20), lo que indica fragilidad en tareas de precisión semántica y de fila en el borde frontal.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas no disponibles; las instrucciones de tarea están en inglés según los ejemplos de la model card.
- Riesgo de alucinación en el sentido de acciones incorrectas no cuantificado; no hay datos de seguridad ni de modos de fallo.
- Dependencia de una versión concreta de LeRobot (0.6.1 @ e40b58a8) y de un parche del repositorio; cambios de versión pueden romper la carga.
- El repositorio ocupa 9,4 GB y requiere gestionar pesos safetensors de 4.143.404.816 parámetros; no se documentan cuantizaciones para reducir huella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_500
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-500
- Conjunto de datos Score-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Modelo base π₀.₅: https://huggingface.co/lerobot/pi05_base
- Repositorio de código: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f`
- LeRobot 0.6.1 @ `e40b58a8` (con parche en `tools/install_lerobot_patch.py`)
