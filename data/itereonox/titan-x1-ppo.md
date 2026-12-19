# Itereonox/titan-x1-ppo

## Resumen

Titan-X1 (checkpoint `titan-x1-ppo`) es un conjunto de políticas de aprendizaje por refuerzo entrenadas desde cero con PPO para un humanoide bípedo modular simulado en MuJoCo. Lo publica la organización Itereonox, con autoría de Udayan012, y el problema que aborda es la locomoción erguida emergente combinada con evitación de obstáculos mediante un LiDAR de pecho de 9 rayos, lo que permite desplazamientos laterales (strafe) además de la marcha frontal.

A diferencia de un modelo de lenguaje, no es un transformer ni un modelo generativo: es una red `ActorCritic` de tipo MLP con capas de 128 unidades y activación Tanh, con normalización de observaciones (`RunningNorm`) y recorte a `[-5, 5]`. El repositorio es muy ligero (0,0 GB reportados, checkpoints de unos 237 KB cada uno) y se distribuye con licencia MIT, lo que facilita su reutilización en entornos propios de MuJoCo.

Su relevancia ahora es acotada pero clara: sirve como referencia reproducible de un pipeline PPO completo (entorno, módulos de marcha y evitación, bucle de entrenamiento y evaluación) entrenado en CPU en unas 11,9 horas, con checkpoints intermedios que documentan la progresión del aprendizaje. No hay información sobre idiomas ni sobre capacidades de texto, porque el modelo no opera sobre lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ActorCritic MLP (128 → 128, activación Tanh) con RunningNorm y recorte de observaciones a [-5, 5] |
| Parametros totales | No disponible (los checkpoints ocupan unos 237 KB, lo que sugiere del orden de decenas de miles de parámetros, pero no se publica el recuento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de RL; la observación es el estado del entorno, no una secuencia de texto) |
| Tipos de cuantizacion | No disponible (no se documenta cuantización; los pesos se distribuyen en precisión de entrenamiento en PyTorch) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` de PyTorch; cada fichero es un diccionario con las claves `model`, `mean`, `var`, `iter` y `return` |

## Arquitectura y entrenamiento

La política es una red `ActorCritic` con dos capas ocultas de 128 unidades y activación Tanh, entrenada desde cero con una implementación propia de PPO. Los hiperparámetros documentados son `γ = 0.99`, `λ = 0.95`, clip de 0,2 y coeficiente de entropía de 0,0025. El bucle usa `steps_per_iter = 2048`, 6 épocas PPO por iteración y minibatches de 256. El horario de tasa de aprendizaje es un decaimiento lineal de `2.5e-4` a `5.0e-5` durante las primeras 2000 iteraciones y después se mantiene constante.

El entorno es `TitanX1Env`, definido en `assets/titan_x1.xml`, con módulos separados: `src/stand_env.py` para el mantenimiento de la postura erguida, `src/walk_module.py` con una frecuencia de marcha de 1,05 Hz y `src/avoidance_module.py` con un LiDAR de pecho de 9 rayos y cajas de obstáculos aleatorizadas. El entrenamiento completo duró aproximadamente 11,9 horas (42 973 s) en CPU local, lo que indica que el coste computacional del pipeline es bajo y reproducible en hardware doméstico.

Se publican tres checkpoints: `policy_iter_0200.pt` (iteración 200, unas 409,6k muestras, fase temprana con primeras reacciones al LiDAR), `best_policy.pt` (iteración 16 894, unas 34,6M muestras, retorno registrado de 8184,22) y `policy_iter_20000.pt` (iteración 20 000, 40,96M muestras, retorno de 6720,21, con tasa de aprendizaje final de `5.00e-05`).

## Capacidades

- Locomoción bípeda erguida emergente en simulación MuJoCo, sin controlador de marcha programado a mano.
- Evitación de obstáculos mediante un LiDAR de pecho de 9 rayos, con desplazamiento lateral (strafe) como respuesta.
- Marcha con frecuencia de paso de 1,05 Hz gestionada por el módulo `walk_module`.
- Generalización a entornos nuevos: el autor invita explícitamente a insertar los checkpoints en salas y entornos MuJoCo propios.
- Evaluación interactiva incluida mediante `eval.py`, que carga cualquiera de los checkpoints y ejecuta el episodio en MuJoCo.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción bípeda: usar `best_policy.pt` como línea base reproducible de PPO para comparar variantes de recompensa, arquitectura o curriculum de obstáculos en `TitanX1Env`.
- Estudio de la progresión del aprendizaje: los tres checkpoints publicados permiten analizar la transición desde reacciones tempranas al LiDAR (iteración 200) hasta la política estabilizada (iteración 20 000) sin reentrenar.
- Pruebas de evitación de obstáculos en interiores simulados: cargar la política en salas MuJoCo con cajas aleatorizadas para medir tasas de colisión y desplazamiento lateral efectivo.
- Docencia y formación en RL: el pipeline completo (entorno XML, módulos de marcha y evitación, PPO propio y script de evaluación) cabe en un repositorio ligero y se entrenó en CPU en menos de 12 horas, lo que lo hace viable en aulas y laboratorios sin GPU.
- Integración como componente de bajo nivel en arquitecturas jerárquicas: la política puede actuar como controlador de locomoción bajo un planificador de alto nivel que emita consignas de dirección y velocidad.
- Prototipado de simulación a realidad en robótica: servir de punto de partida para transferencia sim-to-real de políticas bípedas antes de invertir en entrenamientos con dominios aleatorizados más costosos.
- Benchmarking de frameworks de RL: al ser una implementación PPO autocontenida con hiperparámetros documentados, permite contrastar implementaciones de PPO (SB3, CleanRL, etc.) sobre el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, porque el modelo no es de lenguaje. Los únicos datos de rendimiento son los retornos registrados durante el entrenamiento:

| Checkpoint | Iteración | Muestras aprox. | Retorno registrado | Tamaño |
|---|---:|---:|---:|---:|
| `weights/policy_iter_0200.pt` | 200 | ~409,6k | No disponible | ~237 KB |
| `weights/best_policy.pt` | 16 894 | ~34,6M | 8184,22 | 236,5 KB |
| `weights/policy_iter_20000.pt` | 20 000 | 40,96M | 6720,21 | 236,7 KB |

No se especifica la métrica de retorno ni la función de recompensa, por lo que los valores no son comparables con otros entornos sin la definición completa del entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; los checkpoints ocupan unos 237 KB y la red es un MLP de 128 → 128, por lo que la inferencia cabe en CPU sin problema.
- GPU recomendadas: no se requiere GPU. El propio entrenamiento completo se realizó en CPU local en unas 11,9 horas.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi o portátiles sin acelerador, siempre que se pueda ejecutar MuJoCo.
- Opciones de despliegue: PyTorch (`torch`) más MuJoCo (`mujoco`) y NumPy; la descarga se hace con `huggingface_hub.snapshot_download`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Al ser una política de control en bucle cerrado, la métrica relevante sería la frecuencia de control alcanzable en MuJoCo, que no se documenta.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el ecosistema habitual de políticas bípedas en MuJoCo incluye entornos como Humanoid de Gymnasium/MuJoCo o unidades de locomoción de Isaac Gym, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia de esos modelos en la información disponible, por lo que no se puede construir una comparativa con cifras verificables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Titan-X1 (Itereonox/titan-x1-ppo) | No disponible (~237 KB por checkpoint) | No aplica | Retorno 8184,22 en `best_policy.pt` | MIT | Hugging Face |
| Alternativas de locomoción bípeda en MuJoCo | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es una política de RL para un entorno concreto (`TitanX1Env`); fuera de ese entorno o de variantes compatibles su comportamiento no está garantizado.
- No se documenta la función de recompensa ni la métrica de retorno, lo que dificulta interpretar los valores 8184,22 y 6720,21 o compararlos con otros trabajos.
- El retorno de `policy_iter_20000.pt` (6720,21) es inferior al de `best_policy.pt` (8184,22), de modo que el checkpoint final no es el mejor en retorno registrado; conviene evaluar ambos antes de elegir uno para producción.
- Entrenado íntegramente en simulación (MuJoCo) y en CPU; no hay evidencia de transferencia sim-to-real ni de robustez ante perturbaciones físicas no modeladas.
- El repositorio reporta 0 descargas y 1 like, y el tamaño del repo figura como 0,0 GB: es un proyecto muy reciente y sin validación externa conocida.
- La licencia MIT permite uso comercial y modificación, pero no se ofrece ninguna garantía sobre el comportamiento de la política.
- No hay información sobre sesgos, idiomas ni alucinación porque el modelo no procesa lenguaje ni datos textuales; esas categorías de riesgo no aplican.
- El autor invita a reutilizar los checkpoints en entornos propios, pero no se documentan protocolos de evaluación estandarizados ni semillas múltiples, por lo que la reproducibilidad de los retornos reportados no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Itereonox/titan-x1-ppo
- Perfil del autor: https://huggingface.co/Udayan012
- Organización: https://huggingface.co/Itereonox
- Vídeo de demostración: https://huggingface.co/Itereonox/titan-x1-ppo/resolve/main/videos/comparison_sheet.mp4
