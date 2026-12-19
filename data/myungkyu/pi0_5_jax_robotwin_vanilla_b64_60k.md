# Myungkyu/pi0_5_jax_robotwin_vanilla_b64_60k

## Resumen

pi0_5_jax_robotwin_vanilla_b64_60k es un checkpoint de ajuste fino completo (fine-tune) del modelo de vision-lenguaje-accion (VLA) Pi0.5 de Physical Intelligence, entrenado en JAX sobre la implementación openpi y adaptado al banco de pruebas RoboTwin 2.0. Lo publica el usuario Myungkyu como baseline "vanilla" del leaderboard de RoboTwin 2.0, en la configuración de co-entrenamiento con 50 tareas y 50 episodios de demostración por tarea (`demo_clean`), sobre el robot Aloha-AgileX y con la exportación oficial de LeRobot.

El modelo parte de `pi05_base` (los pesos JAX publicados por Physical Intelligence en `gs://openpi-assets/checkpoints/pi05_base`) y se entrena con la receta oficial de RoboDojo `pi05_base_aloha_full_sim_arx-x5_seed_0`, con batch 64 y 60.000 pasos. Acepta como entrada las imágenes de cabeza y de las dos muñecas, un estado articular de 14 dimensiones y la instrucción de la tarea, y produce 14 objetivos articulares absolutos.

Su relevancia es doble: por un lado, sirve como referencia reproducible para comparar métodos de manipulación bimanual en RoboTwin 2.0; por otro, demuestra un flujo de entrenamiento JAX/openpi con pesos en formato Orbax, poco habitual en el ecosistema Hugging Face, donde dominan los checkpoints PyTorch. El repositorio ocupa 12,4 GB y no se especifica licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (VLA, vision-lenguaje-accion) sobre openpi en JAX; backbone base `pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en Orbax sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax (params/ con pesos EMA 0.99); configuración en openpi.json |

## Arquitectura y entrenamiento

El modelo es un VLA basado en Pi0.5, la arquitectura de Physical Intelligence que mapea observaciones visuales y estado propioceptivo más una instrucción en lenguaje natural a acciones continuas de robot. En esta ficha concreta, la adaptación se hace mediante el adaptador `Pi_05` de XPolicyLab con openpi vendido en JAX, y sigue la receta oficial de RoboDojo `pi05_base_aloha_full_sim_arx-x5_seed_0`. El ajuste fino es completo sobre `pi05_base`, con chunk de acción de 50 pasos, articulaciones en representación delta y pinzas en valores absolutos, y normalización por cuantiles usando `assets/aloha_agilex_sim/norm_stats.json`.

El entrenamiento usa batch 64 durante 60.000 pasos sobre el dataset TianxingChen/RoboTwin2.0 (50 tareas × 50 episodios `demo_clean`, robot Aloha-AgileX). El checkpoint publicado es el final e incluye los pesos EMA con decaimiento 0,99 en `params/`, pero no el estado del optimizador. Las entradas son tres cámaras (cabeza, muñeca izquierda y muñeca derecha), un vector de estado articular de 14 dimensiones y la instrucción de la tarea; la salida es un vector de 14 objetivos articulares absolutos. No se documentan detalles sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Ejecución de tareas de manipulación bimanual en simulación con el robot Aloha-AgileX, con control articular de 14 grados de libertad y pinzas absolutas.
- Política condicionada por lenguaje: acepta una instrucción textual de tarea y produce trayectorias de acción coherentes con ella.
- Percepción multimodal con tres vistas simultáneas (cabeza y ambas muñecas), lo que permite razonamiento espacial y coordinación entre brazos.
- Predicción de chunks de acción de 50 pasos, orientada a control en bucle cerrado con replanificación.
- Ajuste específico al dominio RoboTwin 2.0 en su configuración de co-entrenamiento de 50 tareas.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del dominio robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Baseline de referencia en el leaderboard de RoboTwin 2.0: permite medir la mejora de nuevos métodos de VLA frente a un ajuste fino "vanilla" con la receta oficial, usando exactamente las mismas 50 tareas y el mismo protocolo de evaluación.
- Investigación en manipulación bimanual simulada: el modelo sirve para estudiar cómo el co-entrenamiento de 50 tareas afecta a la generalización entre tareas con el robot Aloha-AgileX.
- Reproducción de experimentos en JAX/openpi: al estar los pesos en Orbax y la configuración en `openpi.json`, es útil para equipos que quieran validar pipelines de entrenamiento en JAX sin pasar por PyTorch.
- Punto de partida para ajuste fino posterior: los pesos EMA 0.99 y la normalización por cuantiles incluida permiten continuar el entrenamiento sobre tareas nuevas del mismo dominio sin rehacer la normalización.
- Evaluación de políticas con instrucciones en lenguaje natural: útil para probar la sensibilidad del modelo a variaciones en la redacción de la instrucción de tarea en un entorno controlado.
- Estudio de representaciones de acción (delta de articulaciones con pinzas absolutas): el checkpoint permite analizar el efecto de esta parametrización frente a alternativas absolutas o relativas en tareas de RoboTwin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos en precisión de entrenamiento (Orbax, sin cuantizar). No se indica el número de parámetros, por lo que no se puede estimar con precisión la VRAM de inferencia.
- Al ser un modelo VLA con tres cámaras y un backbone tipo Pi0.5, se espera que la inferencia requiera GPU con al menos 16-24 GB de VRAM en precisión reducida, aunque este dato no está confirmado en la información disponible.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es razonable esperar GPU de datacenter (A100, H100) para entrenamiento y GPU consumer de gama alta (RTX 4090) para inferencia, pero no hay confirmación en la ficha.
- Opciones de despliegue: openpi en JAX (formato nativo Orbax). No se documentan conversiones a GGUF, vLLM, Ollama ni TGI; el pipeline declarado en Hugging Face es `robotics`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0_5_jax_robotwin_vanilla_b64_60k | no disponible | no disponible | RoboTwin 2.0, Aloha-AgileX | no disponible | Hugging Face (JAX/Orbax) |
| lerobot/pi05_base | no disponible | no disponible | Base Pi0.5 en PyTorch | no disponible | Hugging Face |
| pi05_base (openpi, Physical Intelligence) | no disponible | no disponible | Base Pi0.5 en JAX | no disponible | gs://openpi-assets (GCS) |

La comparación se limita a los checkpoints citados en la model card. `lerobot/pi05_base` es la versión PyTorch de Pi0.5 y no es el punto de partida de este checkpoint, aunque comparte arquitectura base. `pi05_base` de openpi es el origen real del ajuste fino. No se dispone de datos de benchmarks ni de parámetros para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al estar entrenado solo con 50 tareas de RoboTwin 2.0 en simulación, se espera un sesgo fuerte hacia ese dominio y ese robot (Aloha-AgileX), aunque no se documenta explícitamente.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo relevante es la ejecución de acciones incorrectas o inseguras fuera del dominio de entrenamiento.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud de contexto. Las instrucciones de tarea provienen del dataset RoboTwin 2.0, por lo que el modelo puede degradarse con instrucciones fuera de esa distribución.
- Restricciones de licencia: la licencia no está disponible en la ficha, por lo que no se puede confirmar el uso comercial. Además, el checkpoint deriva de `pi05_base` de Physical Intelligence, cuyos términos deben consultarse por separado.
- Caveats para producción: el checkpoint no incluye el estado del optimizador, está orientado a simulación y no se han publicado métricas de éxito en tareas. No hay evidencia de robustez en robot real ni de generalización más allá de las 50 tareas de RoboTwin 2.0.
- El formato Orbax y la dependencia de openpi en JAX reducen la portabilidad frente a checkpoints PyTorch estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/pi0_5_jax_robotwin_vanilla_b64_60k
- Dataset: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Modelo base en PyTorch (referencia, no origen del checkpoint): https://huggingface.co/lerobot/pi05_base
- Pesos base openpi (JAX, origen del ajuste fino): gs://openpi-assets/checkpoints/pi05_base
