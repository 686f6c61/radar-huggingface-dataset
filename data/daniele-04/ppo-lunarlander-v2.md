# Daniele-04/ppo-LunarLander-v2

## Resumen

`ppo-LunarLander-v2` es un agente de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado con el algoritmo PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3. Lo publica el usuario Daniele-04 en Hugging Face como solución al entorno `LunarLander-v2` de Gymnasium, el clásico problema de control de un módulo lunar con 8 variables de estado y 4 acciones discretas (no encender motor, orientar a la izquierda, orientar a la derecha, propulsar).

No se trata de un modelo de lenguaje ni de una red neuronal de gran tamaño: es una política de control (actor) con dos capas densas de 64 unidades y activación tanh, entrenada durante 9.830.400 pasos de entorno en tres fases sucesivas de ajuste fino. Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo reproducible de un agente PPO que supera con holgura el umbral de 200 puntos exigido por el curso de Deep RL de Hugging Face, con una tasa de aterrizaje exitoso del 99,6 % en 256 episodios de test independiente.

El repositorio tiene un tamaño práctico de 0,0 GB (pesos muy ligeros), licencia no especificada y no declara idiomas ni pipeline de NLP: su pipeline es `reinforcement-learning`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor PPO con dos capas densas de 64 unidades y activacion tanh (política y función de valor) |
| Parametros totales | no disponible (red muy pequena; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observacion de 8 variables por paso) |
| Tipos de cuantizacion | no disponible (no se distribuye en formatos cuantizados; se carga como `.zip` de Stable-Baselines3) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`ppo-LunarLander-v2.zip`), cargable con `PPO.load` |

## Arquitectura y entrenamiento

El agente es un PPO estándar de Stable-Baselines3 con una política MLP de dos capas de 64 unidades y activación tanh. El entorno es el `LunarLander-v2` por defecto de Gymnasium, con límite de 1.000 pasos por episodio, sin escalado de recompensas, sin lógica de acción personalizada en despliegue y sin cambios en la física. El autor indica que también probó variantes con reflexión horizontal y refinamiento CMA-ES del actor, pero el checkpoint ganador usa únicamente PPO.

El entrenamiento se realizó en CPU en tres fases encadenadas, cada una cargando los pesos de política y valor de la anterior y reiniciando el optimizador:

- Fase 1: 3.014.656 pasos de entorno, semilla 84731, 16 entornos, 1024 pasos por rollout por entorno, batch size 256, 8 épocas, γ = 0,995, GAE λ = 0,97, coeficiente de entropía 0,003, learning rate de 0,0007 a 7e-05 programado sobre 3.145.728 pasos.
- Fase 2: 4.194.304 pasos, semilla 11693, 16 entornos, 1024 pasos por rollout, batch size 256, 6 épocas, γ = 0,9995, GAE λ = 0,965, entropía 0,0006, learning rate de 0,00032 a 3,5e-05.
- Fase 3: 2.621.440 pasos, semilla 32610, 16 entornos, 1024 pasos por rollout, batch size 256, 5 épocas, γ = 0,9995, GAE λ = 0,965, entropía 0,0003, learning rate de 0,000145 a 1,8e-05.

La selección de checkpoint se hizo con 32 episodios de desarrollo y una comparación final de 44 candidatos sobre los mismos 256 episodios de selección. El presupuesto de entrenamiento, las semillas y varios hiperparámetros cambiaron a la vez, por lo que el autor advierte que la mejora de 241,48 (mejor checkpoint con ajustes del curso) a 269,09 (agente seleccionado) no puede atribuirse a un único cambio.

## Capacidades

- Control continuo de un módulo lunar a partir de 8 variables de estado (posición, velocidad, ángulo, velocidad angular, contacto con las patas).
- Selección de 4 acciones discretas: no encender motor, orientar a la izquierda, orientar a la derecha y propulsar.
- Aterrizaje estable con recompensa positiva: 255 de 256 episodios exitosos en el test independiente.
- Política determinista (`deterministic=True`) reproducible con semillas fijas.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües: es exclusivamente un agente de control para `LunarLander-v2`.
- No tiene modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Docencia y laboratorios de deep RL: el agente sirve como referencia funcional para la unidad 1 del curso de Deep RL de Hugging Face, con notebook en italiano y scripts de evaluación reproducibles.
- Validación de pipelines de entrenamiento PPO: al cargarse con `PPO.load` y evaluarse con `evaluate.py`, permite comprobar que un entorno y una instalación de Stable-Baselines3 funcionan correctamente antes de escalar a problemas mayores.
- Reproducción de experimentos: el protocolo (`protocol.json`) y la comparación de selección (`selection.json`) permiten replicar la metodología de evaluación con 256 episodios y semillas disjuntas.
- Generación de vídeos de demostración: `replay.py` produce un MP4 del primer episodio del curso (semilla 940000) a la tasa de fotogramas nativa del simulador, útil para material divulgativo.
- Línea base para comparar algoritmos: su recompensa media de 288,65 ± 16,95 frente a una política aleatoria (−191,61 ± 112,39) sirve como referencia al evaluar SAC, DQN o CMA-ES en el mismo entorno.
- Estudio de ajuste fino por fases: las tres fases documentadas con hiperparámetros concretos permiten analizar el efecto de cambiar γ, λ y el learning rate sobre la estabilidad de la política.
- Pruebas de regresión de entornos Gymnasium: la nota del autor sobre la diferencia de 0,001 en el paso 126 de la semilla 730073 y la corrección de reseteo introducida en v3 son útiles para validar versiones del simulador.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por Hugging Face):

| Evaluacion | Episodios | Recompensa media | Desviacion tipica poblacional | Media − DT | Aterrizajes |
|---|---:|---:|---:|---:|---:|
| Curso, determinista | 10 | 288,65 | 16,95 | 271,70 | 10/10 |
| Test independiente, determinista | 256 | 289,68 | 23,39 | 266,29 | 255/256 |
| Politica aleatoria uniforme, mismas semillas | 256 | −191,61 | 112,39 | −304,00 | 0/256 |

Datos adicionales del test independiente: mediana de retorno 290,02, percentil 5 de 258,54, un choque y ningún timeout. Un bootstrap por percentiles con 5.000 remuestras sobre los 256 episodios da un intervalo del 95 % de 256,28 a 273,72 para media menos desviación típica. El verificador del curso resta los dos valores redondeados a dos decimales y exige al menos 200 puntos.

## Requisitos de hardware

- VRAM estimada: no aplica; el agente se ejecuta en CPU y los pesos ocupan una fracción mínima de disco (repositorio de 0,0 GB).
- GPU recomendadas: no se requiere GPU; el autor entrenó y evaluó en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en cualquier equipo consumer, incluido un portátil sin GPU dedicada.
- Despliegue: carga con `stable_baselines3.PPO.load("ppo-LunarLander-v2.zip", device="cpu")` y el entorno `gymnasium.make("LunarLander-v2")`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no publicados. El autor indica que la reproducción completa de los 256 episodios en el mismo orden reprodujo todos los registros en la máquina de entrenamiento, con una única diferencia de 0,001 en el paso 126 de la semilla 730073.
- Entorno recomendado: Python 3.12, PyTorch 2.8.0 (build CPU), Gymnasium 0.29.1 fijado por compatibilidad con el entorno v2 del curso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento en LunarLander-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daniele-04/ppo-LunarLander-v2 | Red MLP 64×64 (recuento no publicado) | 8 variables de estado, 4 acciones | 288,65 ± 16,95 (10 episodios); 289,68 ± 23,39 (256 episodios) | no disponible | Hugging Face, formato `.zip` SB3 |
| Agente de referencia del curso Deep RL de Hugging Face | no disponible | 8 variables de estado, 4 acciones | Umbral de aprobado: 200 puntos | no disponible | Hugging Face Spaces / curso |
| Politica aleatoria uniforme | 0 | 8 variables de estado, 4 acciones | −191,61 ± 112,39 | no aplica | Línea base del entorno |

No se han identificado en la información disponible otros checkpoints comparables de PPO para `LunarLander-v2` con métricas publicadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El rendimiento está acotado al entorno `LunarLander-v2` con la física y las recompensas por defecto; no hay evidencia de generalización a otras variantes ni a `LunarLanderContinuous`.
- La recompensa media depende de la versión de Gymnasium: el autor fija 0.29.1 y advierte de que la corrección de reseteo de mundo de la v3 afecta a la reproducibilidad.
- El orden de las semillas influye en la reproducción: cambiar el orden puede alterar resultados (diferencia observada de 0,001 en la semilla 730073, paso 126).
- El autor reconoce que el presupuesto de entrenamiento, las semillas y varios hiperparámetros cambiaron simultáneamente entre fases, por lo que la mejora respecto al mejor checkpoint del curso no es atribuible a una sola variable.
- Los resultados del model-index están marcados como `verified: false`: son datos declarados por el autor, no verificados por la plataforma.
- El intervalo de confianza del bootstrap describe la variación entre episodios para unos pesos fijos; reentrenar puede añadir variación adicional.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daniele-04/ppo-LunarLander-v2
- Pesos descargables: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/resolve/main/ppo-LunarLander-v2.zip?download=true
- Vídeo de repetición: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/resolve/main/replay.mp4
- Notebook en italiano: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/blob/main/LunarLander.ipynb
- Protocolo de evaluación: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/blob/main/protocol.json
- Comparación de selección: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/blob/main/selection.json
- Curso de Deep RL de Hugging Face, unidad 1: https://huggingface.co/learn/deep-rl-course/unit1/hands-on
- Verificador del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py
- Historial de versiones de LunarLander en Gymnasium: https://gymnasium.farama.org/environments/box2d/lunar_lander/#version-history
