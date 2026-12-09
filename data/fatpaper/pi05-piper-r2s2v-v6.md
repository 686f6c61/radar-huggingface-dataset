# Fatpaper/pi05-piper-r2s2v-v6

## Resumen

El modelo `Fatpaper/pi05-piper-r2s2v-v6` es un checkpoint de política robótica basado en π₀.5 (pi0.5), desarrollado por el usuario Fatpaper sobre el ecosistema openpi y orientado al control de un robot Piper de doble brazo. Su tarea concreta es la manipulación de escritorio (`tidy_desk`): recoger papeles arrugados y bolígrafos de una mesa y organizarlos. No es un modelo de lenguaje general, sino un modelo visión-lenguaje-acción (VLA) que mapea observaciones multimodales (tres cámaras RGB de 224×224 y un vector de estado de 14 dimensiones) a una secuencia de 50×14 objetivos absolutos de articulación y pinza.

La versión v6 sustituye al modelo de aceleración de la v5 e incorpora cuatro mejoras verificadas en bucle cerrado sobre simulación SAPIEN con domain randomization: planificación de trayectorias temporalmente óptimas con TOPP-RA (solver de Seidel) en espacio libre, calibración precisa de la altura de mesa del robot real Cobot (`table_z` en [0.715, 0.738] m), 27 trayectorias de corrección on-policy Sim-DAgger para recuperarse de fallos de agarre, y mejoras de renderizado DR (incluida una papelera de rejilla en perspectiva). El repositorio ocupa 12,4 GB y contiene pesos JAX/Orbax con EMA listos para inferencia.

Es relevante para quienes investigan en robótica de manipulación con VLA, ya que documenta con detalle el pipeline de entrenamiento y validación (316 episodios, 209.635 fotogramas) y reporta tasas de éxito en bucle cerrado sobre seis layouts no vistos. La licencia es "other", sin idiomas declarados y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.5 (pi0.5), transformer multimodal con cabecera de acciones; pesos JAX/Orbax con EMA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 imagenes 224×224 CHW uint8 + state 14-D; salida: 50×14 acciones) |
| Tipos de cuantizacion | no disponible (pesos de inferencia en formato Orbax, sin GGUF ni safetensors cuantizados) |
| Idiomas soportados | no disponible (prompt por defecto en ingles: "Tidy up the crumpled papers and pens on the desk.") |
| Licencia | other |
| Formato de pesos | JAX/Orbax (directorio `params/`, ~12,4 GB); no se distribuye `train_state/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.5 de openpi, un VLA que combina un codificador visual, un backbone de lenguaje y una cabeza de difusion/flow para generar secuencias de acciones. La interfaz es fija: 14 dimensiones de estado (6 articulaciones por brazo más la pinza medida del brazo esclavo), tres imágenes de 224×224 en formato CHW uint8, y un prompt de texto; la salida son 50×14 objetivos absolutos de articulación y pinza, con un horizonte de acción recomendado de 15 o 16 pasos para la re-planificación RTC.

El entrenamiento se realizó íntegramente en simulación SAPIEN con domain randomization. El dataset consta de 316 episodios y 209.635 fotogramas: 289 episodios generados con planificación TOPP-RA en paralelo de ambos brazos y 27 episodios de corrección on-policy Sim-DAgger, con `table_z` restringido a [0.715, 0.738] m (mediana 0.729 m). La composición incluye 218 episodios con DR y 98 con estándar oscuro, sin fugas de datos de validación. Las innovaciones técnicas destacadas son la integración de TOPP-RA (solver de Seidel, `topp:10,2.1`) para trayectorias temporalmente óptimas en espacio libre con protección de velocidad 1,0× en la ventana de contacto, la calibración de altura de mesa específica del Cobot real, y el bucle de corrección Sim-DAgger con validación mediante `judge.py` (5/5). También se recalibraron las intrínsecas de muñeca (`fx≈819,8/815,7`) y se aplicó un reetiquetado de pinza `--action-only`.

## Capacidades

- Manipulación robótica de doble brazo para la tarea `tidy_desk`: recogida y organización de papeles arrugados y bolígrafos sobre una mesa.
- Generación de secuencias de acción de 50 pasos con objetivos absolutos de articulación y pinza (14-D).
- Percepción multimodal: procesa tres cámaras RGB de 224×224 junto con el estado propioceptivo de 14 dimensiones.
- Recuperación de fallos: las trayectorias Sim-DAgger le permiten reabrir la pinza y reorientar tras un agarre fallido en lugar de entrar en bucle.
- Aceleración temporal: planificación TOPP-RA con paralelización de ambos brazos (mediana de 20,33 s por episodio, ~2,66× respecto a la velocidad humana 1×).
- Adaptación a variaciones visuales mediante domain randomization (papelera de rejilla en perspectiva, mármol blanco, estándar oscuro al 30 %).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni razonamiento simbólico; el alcance es la política robótica específica.

## Casos de uso

- Automatización de tareas de ordenación de escritorio en laboratorio: el modelo ejecuta la recogida de papeles y bolígrafos en un robot Piper de doble brazo, adecuado por su entrenamiento específico en `tidy_desk` con 316 episodios y validación en seis layouts no vistos.
- Investigación en VLA con simulación a real: sirve como referencia reproducible para estudiar transferencia sim-a-real, ya que documenta calibración de altura de mesa, intrínsecas de cámara y parámetros de despliegue.
- Benchmark de planificación temporalmente óptima: la integración TOPP-RA permite evaluar políticas con aceleración controlada frente a ejecución a velocidad nativa, útil para comparar estrategias de scheduling en robótica.
- Estudio de recuperación ante fallos: los 27 episodios Sim-DAgger permiten analizar políticas que se recuperan de agarres fallidos, un caso poco cubierto en datasets de manipulación.
- Despliegue en entornos con mesa de altura conocida (Cobot): la restricción de `table_z` a [0.715, 0.738] m hace el modelo adecuado para celdas de trabajo calibradas, con la advertencia de que fuera de ese rango el rendimiento cae (50 % en `low_table` frente a 100 % en `nominal`).
- Validación de pipelines de inferencia robótica: el servicio `serve_policy.py` con interfaz fija (state 14-D, 3 imágenes, prompt) facilita integrarlo en pruebas de CI de sistemas robóticos y en comparativas de latencia con horizonte de acción 15/16.

## Benchmarks y rendimiento

Resultados de aceptación en bucle cerrado SAPIEN sobre seis layouts no vistos y tres niveles de presión, según la model card:

| Condicion | v5 `tidy_desk/acc` | v6 `tidy_desk/acc_topp` |
|---|---|---|
| `nominal` (mesa estandar) | 3/6 (50 %, 3,83/5) | 6/6 (100 %, 5,00/5; papel 100 %, boligrafo 100 %, mediana 25,8 s) |
| `low_table` (Cobot -2,5 cm) | 0/6 (0 %, 2,83/5; boligrafo 33,3 %) | 3/6 (50 %, 4,17/5; papel 72,2 %, boligrafo 100 %, minimo 20,5 s, pausa 0,43 s) |
| Colisiones entre brazos (18 partidas) | 1 | 0 |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es una política robótica y no un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa ~12,4 GB en formato Orbax, por lo que se requiere al menos esa cantidad de memoria más overhead de activaciones y del runtime JAX.
- GPU recomendadas: no especificadas en la model card; por el tamaño de pesos, se orienta a GPUs de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente memoria (p. ej. RTX 4090 de 24 GB), aunque no se confirma compatibilidad.
- Cabe en GPU consumer: probablemente en modelos con 24 GB o más, pero no confirmado por el autor.
- Opciones de despliegue: servidor `scripts/serve_policy.py` del ecosistema SANE/openpi (puerto 8001), con configuración `pi05_piper_dual_tidy_desk_sim_C6jtoppCobot_v6_training_rtc`; cliente ROS 2 para el robot Piper (`ros2_piper_dual_local.yaml`, `speed_percent: 100`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se recomienda `action_horizon` de 15 o 16 y se advierte de que un límite de velocidad del 5 % en el firmware anula la aceleración y provoca desfase entre brazo y pinza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Fatpaper/pi05-piper-r2s2v-v6` | no disponible | no disponible | 6/6 nominal, 3/6 low_table (SAPIEN) | other | Hugging Face, 12,4 GB |
| `Fatpaper/pi05-piper-r2s2v-v5` | no disponible | no disponible | 3/6 nominal, 0/6 low_table (SAPIEN) | other | Hugging Face (referencia en la model card) |
| π₀.5 base (openpi) | no disponible | no disponible | no disponible | no disponible | openpi |

No se dispone de datos de benchmarks ni de especificaciones de parámetros de los modelos comparables en la información proporcionada; la comparación se limita a los resultados de aceptación reportados por el propio autor entre v5 y v6.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado únicamente para la tarea `tidy_desk` (papeles arrugados y bolígrafos); no generaliza a otras tareas de manipulación.
- Dependencia de la altura de mesa: el entrenamiento restringe `table_z` a [0.715, 0.738] m; en mesas más bajas (`low_table`, -2,5 cm) la tasa de éxito cae al 50 % y en v5 llegaba a 0 %.
- Riesgo de alucinación en el sentido de acciones no válidas: como política, puede generar trayectorias que fallen o colisionen; la model card reporta 0 colisiones en 18 partidas de validación, pero no garantiza ausencia de fallos en producción.
- Sesgos de dominio: entrenado en simulación SAPIEN con DR limitada (218 episodios DR + 98 estándar oscuro); el gap sim-a-real puede manifestarse en iluminación, texturas o cámaras distintas a las calibradas.
- Restricciones de licencia: licencia "other" sin términos explícitos en la información disponible; es necesario revisar el texto completo antes de uso comercial.
- Advertencia operativa: no usar `speed_percent: 5`; se recomienda `JS` con `speed_percent: 100` o modo `J` con velocidad 50–80 %, `action_horizon` 15/16, supervisión humana en la primera ejecución y parada de emergencia hardware.
- Idiomas: no se declaran idiomas soportados; el prompt por defecto está en inglés, y no hay evidencia de robustez multilingüe.
- Sin métricas de latencia ni throughput publicadas, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/Fatpaper/pi05-piper-r2s2v-v6
- Modelo predecesor v5: https://huggingface.co/Fatpaper/pi05-piper-r2s2v-v5
- Repositorio openpi (ecosistema π₀.5): no disponible en la información proporcionada
- Paper de π₀.5: no disponible en la información proporcionada
- Repositorio SANE (commit fijado `c9d724acd746dc521a748577ebe97ec1aa133f66`): no disponible como URL en la información proporcionada
- Demo o blog: no disponible en la información proporcionada
