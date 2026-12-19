# helen9975/pi05_telearms_v5_exp_elo_100

## Resumen

pi05_telearms_v5_exp_elo_100 es un checkpoint de robótica que consiste en un ajuste fino completo del modelo π₀.₅ (`lerobot/pi05_base`) sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-elo-100`. Lo publica el usuario helen9975 dentro de una serie de experimentos de escalado de datos (v5) para manipulación bimanual en simulación con robots YAM. El modelo recibe tres cámaras de 224×224 y produce acciones de manipulación en fragmentos de 50 pasos, con acciones relativas y pinzas absolutas.

El entrenamiento se realizó sobre 1.000 demostraciones simuladas de 10 tareas (693.520 fotogramas a 30 Hz), seleccionadas por el ELO del jugador en el momento de la grabación (primeras 100 demostraciones por tarea de un conjunto ELO-1500), sin aleatorización de dominio. Se trata de un ajuste fino completo (LLM, visión y experto de acción) en bf16 con gradient checkpointing, ejecutado durante 30.000 pasos (15,36 millones de muestras) en 8 × H100.

El checkpoint final alcanza un 78,0 % de éxito (156/200 episodios, intervalo de Wilson al 95 %: 72-83 %) en evaluación en simulación sobre las 10 tareas entrenadas. Es relevante como referencia reproducible de escalado de datos por selección ELO, con la misma receta y presupuesto de muestras que el resto de modelos de la serie v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (LLM + codificador de visión + experto de acción), librería LeRobot |
| Parametros totales | 4.143.404.816 (≈4,14 mil millones, según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16; no se documenta cuantización) |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones son variantes de prompt por tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y aplica un ajuste fino completo de todos los componentes: el modelo de lenguaje, el codificador de visión y el experto de acción. La entrada consta de tres cámaras de 224×224 y variantes de prompt por tarea (`meta/task_prompt_variants.json`). La salida son fragmentos de acción de 50 pasos, con acciones relativas y pinzas absolutas.

El conjunto de datos de entrenamiento contiene 1.000 demostraciones bimanuales simuladas de 10 tareas (100 por tarea), 693.520 fotogramas a 30 Hz, sin aleatorización de dominio. La selección ELO-100 toma las primeras 100 demostraciones en orden UUID (aleatorio) del conjunto ELO-1500, que a su vez muestrea 1.500 demostraciones por tarea del tercio superior por ELO del jugador. Los conjuntos ELO son anidados (ELO-50 ⊂ ELO-100 ⊂ ... ⊂ ELO-1500).

El entrenamiento usó 8 × H100 (un nodo), batch 64 por GPU (global 512), 30.000 pasos = 15,36 millones de muestras, AdamW (β = 0,9, 0,95; weight decay 0,01), LR máximo 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. La pérdida de entrenamiento reciente es 0,006. No se reservaron episodios de validación, por lo que no hay pérdida de validación. El código corresponde a `helen9975/RoboEval-telearms` rama `PI05_training` @ `9dc9e9f` con cambios locales (protecciones NaN, corrección de registro PyAV, mínimo de episodios por tarea configurable) y LeRobot 0.6.1 @ `e40b58a8` con el parche del repositorio (`tools/install_lerobot_patch.py`).

## Capacidades

- Control robótico bimanual en simulación para 10 tareas de manipulación de cubos y bloques (colocación, alineación, apilado, empuje secuencial, disposición semántica).
- Política visomotora: procesa tres cámaras de 224×224 y emite acciones de 50 pasos.
- Ejecución de instrucciones por tarea mediante variantes de prompt.
- Acciones relativas con pinzas absolutas, adecuadas para control continuo a 30 Hz.
- No se documentan capacidades de generación de texto, razonamiento general, tool calling, agentes ni multilingüismo; el modelo es específico de robótica.

## Casos de uso

- Evaluación de políticas bimanuales en simulación: usar el checkpoint como referencia de la serie v5 (selección ELO-100) para comparar con las variantes Random, Elo y Score a 50/100/500/1000/1500 demostraciones por tarea bajo la misma receta y presupuesto de 15,36 millones de muestras.
- Estudio de escalado de datos por ELO: analizar cómo la selección de demostraciones según la habilidad del jugador afecta al éxito en tareas concretas (por ejemplo, 20/20 en "Red Cube In Front Of Blue Cube" frente a 9/20 en "Semantic Cube On Red Patch A Up").
- Reproducción de experimentos: reentrenar con el código y la configuración documentados (`PI05_training` @ `9dc9e9f`, LeRobot 0.6.1 con parche) para validar resultados en las mismas escenas y semillas fijas (900000001+).
- Punto de partida para ajuste fino en nuevas tareas: el checkpoint ya está adaptado a manipulación bimanual YAM con tres cámaras, por lo que sirve como inicialización para tareas adicionales del mismo entorno.
- Análisis de fallos por tarea: las tareas con menor éxito (9/20 y 10/20) son candidatas para diagnóstico de datos o de política antes de desplegar en simulación.
- Integración en pipelines de evaluación con LeRobot: cargar el modelo con la librería `lerobot` y ejecutar `training/evaluate_pi.py suite` para obtener métricas reproducibles con semillas fijas.

## Benchmarks y rendimiento

Evaluación en simulación con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea (semillas fijas 900000001+, mismas escenas para todos los modelos v5), hasta 5.400 pasos, fragmentos de acción de 25 pasos; éxito si la tarea se completa en cualquier momento. Resultado global: 156/200 = 78,0 % (intervalo de Wilson al 95 %: 72-83 %).

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 16/20 |
| Front Edge Cube Row | 10/20 |
| Front To Back Cube Line | 16/20 |
| L Cube Arrangement | 12/20 |
| Letter Face Alignment | 18/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 19/20 |
| Semantic Cube On Red Patch A Up | 9/20 |
| Sequential Push Block to Target | 18/20 |
| Three Cube Wall Row | 18/20 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es de robótica y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,14 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 8,3 GB; el tamaño del repositorio es de 9,4 GB. La VRAM total dependerá del runtime y de las tres cámaras de entrada.
- GPU recomendadas: el entrenamiento se realizó en 8 × H100 (un nodo). Para inferencia no se documentan GPU recomendadas.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos (≈8,3 GB en bf16) sería viable en GPU con 12 GB o más, pero no se documenta.
- Opciones de despliegue: librería `lerobot` (el modelo se carga como checkpoint de LeRobot); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_elo_100 | 4.143.404.816 | no disponible | 78,0 % (156/200) en 10 tareas simuladas | no disponible | Hugging Face (35 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras variantes v5 (Random, Elo, Score a 50/100/500/1000/1500) | misma receta y presupuesto | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación y sin aleatorización de dominio; el rendimiento en el mundo real no está validado.
- Sin episodios de validación reservados: no existe pérdida de validación y la evaluación se limita a 20 episodios por tarea en las mismas escenas fijas.
- El intervalo de confianza del 78,0 % es amplio (72-83 %), y hay tareas con éxito bajo (9/20 y 10/20).
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: el modelo no es de texto general; las instrucciones son variantes de prompt por tarea.
- Riesgo de sobreajuste a las 10 tareas entrenadas y a la configuración de tres cámaras de 224×224 y robots YAM.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto más allá de las propias de un modelo de política robótica.
- El checkpoint corresponde a los archivos `pretrained_model/`; es necesario respetar la estructura de LeRobot para cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_100
- Dataset: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-100
- Dataset ELO-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base: `lerobot/pi05_base` (referenciado en la model card; sin URL explícita)
- Código: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f` (referenciado en la model card; sin URL explícita)
- Librería: LeRobot 0.6.1 @ `e40b58a8` (referenciado en la model card; sin URL explícita)
