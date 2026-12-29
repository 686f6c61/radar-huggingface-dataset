# helen9975/pi05_telearms_v5_full_recap0_bc

## Resumen
`helen9975/pi05_telearms_v5_full_recap0_bc` es un checkpoint de politica robotica (vision-language-action) de tipo pi05, ajustado por `helen9975` sobre el modelo base `helen9975/pi05_telearms_v5_full`. Se trata del control de SFT (supervised fine-tuning) de la ronda 0 del experimento RECAP: se entrenó con los mismos datos, episodios, pasos y tasa de aprendizaje que `helen9975/pi05_telearms_v5_full_recap0`, pero sin etiquetas de ventaja, de modo que la única diferencia entre ambos es el condicionamiento por ventaja (advantage conditioning). El modelo final corresponde al paso 20.000.

El checkpoint resuelve tareas de manipulación bimanual con el conjunto de robots YAM (`bimanual-yam`), recibiendo instrucciones en lenguaje natural e imágenes de tres cámaras y emitiendo acciones en trozos (action chunks) de 50 pasos, con acciones relativas y pinzas absolutas. Se entrenó sobre el dataset `mliu48/telearms-yam-cube-v5-realistic` (revisión `052e5550`), que contiene 864.347 episodios y 1.050 millones de fotogramas a 30 Hz, sin episodios reservados para validación.

Es relevante porque ofrece una referencia estricta de control frente al modelo con etiquetas de ventaja, lo que permite aislar el efecto del condicionamiento por ventaja en un caso real de robótica bimanual a gran escala. Los pesos suman 4.143.404.816 parámetros (aproximadamente 4,14 mil millones) y el repositorio ocupa 9,4 GB. La evaluación publicada es exclusivamente en simulación, con un 89,5 % de éxito (179/200 episodios) en las 10 tareas del conjunto v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de politica vision-language-action pi05 (piloto de forecast/recap) con brazos de accion, según la libreria LeRobot; detalle interno no disponible |
| Parametros totales | 4.143.404.816 (~4,14 mil millones), según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; entrada de 3 camaras reescaladas a 224x224 y trozos de accion de 50 pasos |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF ni int8/int4) |
| Idiomas soportados | no disponibles (instrucciones de tarea en texto plano; no se documenta multilingüismo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (los archivos corresponden a `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento
El modelo es un checkpoint de la familia pi05 (politica de robótica de tipo VLA) gestionado mediante LeRobot 0.6.1 (commit `e40b58a8`, con parche del repositorio). Se entrenó por ajuste completo (LLM, visión y experto de acción) en bf16 con gradient checkpointing, partiendo por warm start de `helen9975/pi05_telearms_v5_full` (paso 195.313, `a825b31e`) con un optimizador y un horario nuevos. Las instrucciones por tarea se presentaron en variantes de prompt.

El entrenamiento utilizó 16 GPU H100 (2 nodos de 8), lote de 64 por GPU (lote global de 1.024), 20.000 pasos (20,48 millones de muestras), AdamW (beta 0,9 y 0,95, weight decay 0,01), LR máximo de 2,5e-5, 1.000 pasos de warmup y decaimiento coseno. Los datos son el dataset `mliu48/telearms-yam-cube-v5-realistic` (revisión `052e5550`), fijado en `training/episode_lists/v5_full_052e5550.json`, con 864.347 episodios y 1.050 millones de fotogramas a 30 Hz procedentes de tres cámaras con letterboxing a 224x224, y sin episodios reservados. El código corresponde a `frodobots-org/telearms-roboplayground`, rama `v5-realistic` en el commit `1f331e0` (`train_v5.sh full-recap-bc`), más parches locales para carga de datos a escala de mil millones de fotogramas (índice de fotogramas compacto, comprobación de carga vectorizada y tolerancia de marca de tiempo float32 de 4e-3). No se documenta RLHF ni DPO; el condicionamiento por ventaja es la única diferencia respecto al modelo RECAP 0 con ventajas.

## Capacidades
- Manipulación robótica bimanual guiada por instrucciones en lenguaje natural: ejecuta tareas sobre cubos y bloques (colocación, alineación, apilado, formaciones en fila, empuje secuencial).
- Generación de acciones en trozos de 50 pasos con acciones relativas y pinzas absolutas.
- Percepción multimodelo de tres cámaras (letterbox a 224x224) combinada con el prompt de tarea.
- Control a nivel de política (no es un modelo de chat generalista): responde a la instrucción indicada en la model card como "instrucción plana".
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multietapa.
- No se documenta modo thinking, visión a mayor resolución, audio ni capacidades multilingües específicas.

## Casos de uso
- Evaluación controlada de condicionamiento por ventaja: usar este checkpoint como referencia SFT sin ventajas frente a `pi05_telearms_v5_full_recap0` en la misma suite de 10 tareas y los mismos seeds (900000001+) para cuantificar el efecto aislado del advantage conditioning.
- Colocación de cubos y bloques en simulación: ejecutar las tareas "Cube Patch Placement" o "Red Cube In Front Of Blue Cube", que obtuvieron 20/20, para validar pipelines de evaluación, carga de datos y reproducción de resultados.
- Investigación en manipulación bimanual: comparar el rendimiento de una política pi05 de 4,14 mil millones de parámetros con acciones relativas y pinzas absolutas frente a políticas de menor tamaño en tareas de apilado y alineación.
- Integración en LeRobot: cargar el checkpoint con LeRobot 0.6.1 (y el parche del repositorio) en `frodobots-org/telearms-roboplayground` para reproducir el bucle de entrenamiento `full-recap-bc` y comprobar la tolerancia de marcas de tiempo float32.
- Desarrollo de pipelines de evaluación reproducibles: la suite `training/evaluate_pi.py suite` con semillas fijas y hasta 5.400 pasos permite repetir experimentos y medir varianza entre checkpoints (179/200 = 89,5 %, IC Wilson al 95 % de 84-93 %).
- Estudio de fallos por tarea: las tareas con menor éxito ("Front Edge Cube Row", 12/20; "Letter Face Alignment", 14/20) sirven para analizar errores de percepción o de colocación y orientar recogida de datos adicional.

## Benchmarks y rendimiento
Resultados de simulación publicados en la model card (`training/evaluate_pi.py suite`, 20 episodios por tarea, semillas 900000001+, hasta 5.400 pasos, trozos de acción de 25 pasos, instrucción plana; éxito si la tarea se completa en algún momento):

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 12/20 |
| Front To Back Cube Line | 19/20 |
| L Cube Arrangement | 16/20 |
| Letter Face Alignment | 14/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 19/20 |
| Semantic Cube On Red Patch A Up | 19/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 20/20 |
| Total | 179/200 = 89,5 % (IC Wilson al 95 %: 84-93 %) |

No se han publicado comparativas numéricas frente a modelos similares en la información disponible.

## Requisitos de hardware
- Inferencia: no se documentan requisitos de VRAM; con 4.143.404.816 parámetros en bf16 el peso ocupa aproximadamente 8,3 GB, lo que sugiere un mínimo de ~10-12 GB de VRAM solo para los pesos, sin contar overhead de activaciones y las tres cámaras de entrada.
- Entrenamiento: 16 GPU H100 (2 nodos de 8), lote 64/GPU, bf16 y gradient checkpointing durante 20.000 pasos.
- GPU de consumo: no se documenta compatibilidad; con cuantización no disponible en la model card, la viabilidad en RTX 4090 (24 GB) no está confirmada.
- Despliegue: LeRobot 0.6.1 (commit `e40b58a8`) con el parche del repositorio `frodobots-org/telearms-roboplayground` y la rama `v5-realistic`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_full_recap0_bc` (este) | 4.143.404.816 | no disponible | 179/200 = 89,5 % en suite v5 (simulación) | no disponible | Hugging Face, 45 descargas |
| `helen9975/pi05_telearms_v5_full_recap0` | no disponible (mismo base y configuración) | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| `helen9975/pi05_telearms_v5_full` | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (modelo base, paso 195.313) |

La comparación detallada de arquitectura, contexto y rendimiento con los dos modelos hermanos no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Licencia no disponible: no se confirma el uso comercial ni la redistribución de los pesos; debe verificarse con el autor antes de cualquier despliegue.
- Entrenado exclusivamente en el dataset `mliu48/telearms-yam-cube-v5-realistic` (revisión `052e5550`) y sin episodios reservados ("no episodes held out"), por lo que no hay validación fuera de distribución.
- Evaluación solo en simulación ("Evaluation: simulation"), con semillas fijas y las mismas escenas que los experimentos v5; no hay evidencia pública de transferencia al robot real.
- Uso restringido a instrucciones planas: el modelo es el control SFT de RECAP 0 sin etiquetas de ventaja; no se debe esperar comportamiento de condicionamiento por ventaja.
- Las dos tareas con peor éxito ("Front Edge Cube Row", 12/20, y "Letter Face Alignment", 14/20) muestran tasas de fallo del 40 % y 30 % respectivamente en simulación.
- Semántica de éxito laxa: "success = the task succeeded at any point", lo que puede sobreestimar la fiabilidad de ejecución continua.
- Riesgo de deriva (drift) de la política al ejecutar trozos de 25 pasos en evaluación frente a trozos de 50 pasos en entrenamiento.
- Idiomas y sesgos no documentados.
- Dependencias no estándar: requiere LeRobot 0.6.1 con parche, el commit `1f331e0` de `telearms-roboplayground` y parches locales de carga de datos; sin ellos no se reproduce el entrenamiento.
- No hay cuantizaciones publicadas ni benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) por ser un modelo de robótica.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0_bc
- Modelo base: https://huggingface.co/helen9975/pi05_telearms_v5_full
- Modelo hermano (RECAP 0 con ventajas): https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0
- Dataset: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic (revisión `052e5550`)
- Código: `frodobots-org/telearms-roboplayground`, rama `v5-realistic` @ `1f331e0` (URL no disponible en la información proporcionada)
- LeRobot 0.6.1 @ `e40b58a8` (URL no disponible en la información proporcionada)
