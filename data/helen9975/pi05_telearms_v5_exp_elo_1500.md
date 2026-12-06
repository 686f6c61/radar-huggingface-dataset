# helen9975/pi05_telearms_v5_exp_elo_1500

## Resumen

pi05_telearms_v5_exp_elo_1500 es un ajuste fino completo del modelo de robótica π₀.₅ (`lerobot/pi05_base`) realizado por el usuario helen9975 sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-elo-1500`. Se trata de un modelo de política visomotora (vision-language-action) destinado al control de un robot bimanual YAM en tareas de manipulación de cubos, entrenado exclusivamente en simulación. El checkpoint final corresponde al paso 30.000 de entrenamiento y contiene 4.143.404.816 parámetros en formato safetensors.

El modelo forma parte de una familia de ocho experimentos v5 (Random-50/100/500/1000/1500, Elo-1500, Score-1500, DemInf-1500) entrenados con la misma receta y el mismo presupuesto de muestras (15,36 millones), lo que permite comparar el efecto de distintas estrategias de selección de datos. En este caso, la selección se hizo tomando 1.500 demostraciones por tarea del tercio superior según el ELO del jugador en el momento de la grabación.

Su relevancia radica en que documenta de forma reproducible un pipeline completo de ajuste fino de π₀.₅ sobre datos teleoperados bimanuales, con resultados de evaluación en simulación del 94,5% de éxito (189/200 episodios) en las diez tareas entrenadas. No obstante, el propio autor advierte que no se reservaron episodios de validación, por lo que no existe pérdida de validación y la generalización fuera de distribución no está medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (vision-language-action, transformer con experto de acción; ajuste fino completo de LLM, visión y experto de acción) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de acción con chunks de 50 pasos) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones de tarea son variantes de prompt por tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors (directorio `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de π₀.₅, una política visomotora que combina un modelo de lenguaje, un codificador visual y un experto de acción. El ajuste se realizó en bf16 con gradient checkpointing sobre 8 GPU H100 (un nodo), con batch de 64 por GPU (global 512) y 30.000 pasos, lo que equivale a 15,36 millones de muestras. Se usó AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. Las acciones se modelan en chunks de 50 pasos, con acciones relativas y pinzas absolutas. La pérdida de entrenamiento reciente reportada es 0,024.

Los datos de entrenamiento provienen de 15.000 demostraciones bimanuales simuladas del robot YAM, repartidas en 10 tareas, con 10.273.656 fotogramas a 30 Hz y tres cámaras de 224×224 píxeles, sin aleatorización de dominio. La selección de datos para esta variante tomó 1.500 demostraciones por tarea del tercio superior según el ELO del jugador, dentro de las demostraciones exitosas con puntuación y ELO registrados. Se emplearon variantes de prompt por tarea (`meta/task_prompt_variants.json`). El código corresponde a `helen9975/RoboEval-telearms` (rama `PI05_training`, commit `9dc9e9f`) con cambios locales (protecciones contra NaN, corrección de logging PyAV para acelerar la carga de datos, mínimo de episodios por tarea configurable) y LeRobot 0.6.1 (`e40b58a8`) con el parche del repositorio.

## Capacidades

- Control visomotor bimanual: genera secuencias de acciones para un robot YAM de dos brazos a partir de observaciones de tres cámaras de 224×224 y de un prompt de tarea.
- Ejecución de tareas de manipulación de cubos: colocación de parches, alineación de filas y líneas de cubos, disposición en L, alineación de caras con letras, relaciones espaciales (delante, a la izquierda), apilamiento semántico sobre parches y empuje secuencial de bloques hacia un objetivo.
- Seguimiento de instrucciones por prompt: soporta variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`.
- Generación de acciones en chunks de 50 pasos con acciones relativas y pinzas absolutas.
- Operación en simulación: el modelo está entrenado y evaluado exclusivamente en entornos simulados, sin aleatorización de dominio.
- No se documentan capacidades de tool calling, razonamiento multi-paso en lenguaje, visión general, audio ni modo de pensamiento.

## Casos de uso

- Evaluación comparativa de estrategias de selección de datos: al formar parte de una familia de ocho ejecuciones con la misma receta y presupuesto, permite aislar el efecto del filtrado por ELO frente a selección aleatoria, por puntuación o por diversidad en el rendimiento final de la política.
- Investigación en aprendizaje por imitación bimanual: sirve como referencia reproducible para estudiar cómo el ajuste fino completo de π₀.₅ sobre demostraciones teleoperadas afecta a tareas de manipulación con dos brazos en simulación.
- Desarrollo de pipelines de entrenamiento en LeRobot: el repositorio de código asociado (con protecciones contra NaN y mejoras de carga de datos) puede reutilizarse para entrenar variantes sobre otros conjuntos de demostraciones.
- Pruebas de robustez en simulación: con 20 episodios por tarea y semillas fijas (900000001 en adelante), el modelo permite repetir evaluaciones controladas y comparar escenas idénticas entre variantes.
- Generación de datos sintéticos de política: las trayectorias generadas pueden usarse para análisis de comportamiento, depuración de entornos simulados o como política de referencia en estudios de destilación.
- Docencia y divulgación: el modelo y su model card documentan de forma detallada la receta de entrenamiento (hiperparámetros, presupuesto de muestras, evaluación), lo que lo hace útil como ejemplo práctico de ajuste fino de un modelo VLA en robótica.

## Benchmarks y rendimiento

Evaluación en simulación con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea (semillas fijas 900000001 en adelante, mismas escenas para los ocho modelos del experimento), hasta 5.400 pasos, chunks de acción de 25 pasos; éxito si la tarea se completa en algún momento.

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 18/20 |
| Front To Back Cube Line | 20/20 |
| L Cube Arrangement | 16/20 |
| Letter Face Alignment | 17/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 18/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 20/20 |
| **Total** | **189/200 = 94,5%** (intervalo de Wilson al 95%: 90-97%) |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones numéricas con las otras siete variantes v5.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.143.404.816 parámetros, en bf16 se requieren aproximadamente 8,3 GB solo para pesos; sumando activaciones, buffers de visión (tres cámaras de 224×224) y overhead del runtime, se estima un mínimo práctico de 16-24 GB de VRAM. No se documentan cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en 8× H100. Para inferencia, una H100 o A100 de 40/80 GB es holgada; una RTX 4090 (24 GB) podría ser suficiente en bf16 según la estimación anterior, aunque no está verificado en la información disponible.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con cuantización, pero no se documentan cuantizaciones ni pruebas en hardware de consumo.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`) y el código de `helen9975/RoboEval-telearms` (rama `PI05_training`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no están orientados a políticas VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_elo_1500 | 4.143.404.816 | no disponible | 94,5% de éxito en simulación (10 tareas, 200 episodios) | no disponible | Hugging Face (77 descargas) |
| lerobot/pi05_base | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras variantes v5 del mismo autor (Random-50/100/500/1000/1500, Score-1500, DemInf-1500) | misma receta y presupuesto | no disponible | no disponible en la información | no disponible | no disponible en la información |

No se dispone de datos numéricos de las variantes hermanas ni de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulación, sin aleatorización de dominio: el rendimiento en un robot físico o en escenas con condiciones distintas a las de entrenamiento no está medido y probablemente sea inferior.
- No se reservaron episodios de validación: no existe pérdida de validación y la evaluación se realizó sobre las mismas diez tareas entrenadas, por lo que el 94,5% no mide generalización fuera de distribución.
- La evaluación usa 20 episodios por tarea con semillas fijas compartidas entre los ocho modelos del experimento; el intervalo de Wilson (90-97%) refleja la incertidumbre con esa muestra.
- Sesgos conocidos: la selección por ELO del jugador puede sobrerrepresentar estilos de teleoperación de jugadores con mayor puntuación; no se documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero la política puede generar trayectorias plausibles que no completen la tarea; las tasas de fallo por tarea oscilan entre 0/20 y 4/20.
- Limitaciones de idioma: no se documentan; las instrucciones de tarea son variantes de prompt predefinidas, no lenguaje natural libre.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Dependencia de un parche específico de LeRobot 0.6.1 y de cambios locales en el código: la reproducibilidad requiere el commit exacto (`9dc9e9f` y `e40b58a8`).
- Tamaño del repositorio de 18,7 GB, lo que condiciona el almacenamiento y la transferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_1500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Código de entrenamiento y evaluación: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f`
- LeRobot 0.6.1: commit `e40b58a8`
