# Daniele-04/ppo-LunarLander-v2

## Resumen

`Daniele-04/ppo-LunarLander-v2` es una política de aprendizaje por refuerzo profundo entrenada con el algoritmo PPO (Proximal Policy Optimization) de Stable-Baselines3 para resolver el entorno LunarLander-v2 de Gymnasium. El objetivo del entorno es controlar un módulo lunar en 2D y aterrizarlo de forma estable entre dos banderas, con recompensa terminal de +100 por aterrizaje exitoso. El autor, Daniele-04, publica el modelo como parte de un curso de Deep RL, junto con notebooks, registros de vuelo y scripts de evaluación reproducibles.

La relevancia de este artefacto es acotada pero precisa: no es un modelo de lenguaje, sino una política pequeña (red MLP de dos capas de 64 unidades tanh, unos pocos miles de parámetros) que se usa como referencia educativa y como caso de estudio de evaluación rigurosa en RL. El autor reporta un retorno medio de 289,07 con desviación típica poblacional de 16,55 en la evaluación del curso (10 episodios) y una tasa de aterrizaje de 9.998/10.000 episodios en una prueba retenida. Es relevante ahora porque documenta el bucle completo de entrenamiento, selección y validación con datos brutos.

El repositorio es muy ligero (0,0 GB según Hugging Face), con 43 descargas y 0 likes en el momento de la consulta, creado el 23 de diciembre de 2026 y actualizado el mismo día.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas ocultas de 64 unidades con activación tanh (política PPO actor-crítico) |
| Parametros totales | No disponible (red muy pequeña; no se declara el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada de vector de observación de 8 variables de estado por paso; límite de episodio de 1.000 pasos |
| Tipos de cuantizacion | No aplica (política RL, no modelo de lenguaje) |
| Idiomas soportados | No aplica (no procesa texto; los notebooks de la card están en italiano) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la información proporcionada (el autor ofrece `ppo-LunarLander-v2.zip`); librería `stable-baselines3` |

## Arquitectura y entrenamiento

La política es una red neuronal de dos capas ocultas con 64 unidades tanh por capa que selecciona las cuatro acciones discretas del entorno LunarLander-v2 (no hacer nada, encender motor izquierdo, encender motor principal, encender motor derecho) a partir de los ocho valores del vector de observación. El entrenamiento se realizó con PPO en Stable-Baselines3, con evaluación determinista de las predicciones en todo el proceso de validación.

El agente original se entrenó durante 9.830.400 pasos. Dos etapas posteriores de ajuste fino aportaron 4.456.448 y 5.767.168 pasos adicionales en la línea de descendencia seleccionada. El ajuste fino modificó la frecuencia con la que el simulador muestrea condiciones iniciales difíciles; la física, las recompensas y el límite de 1.000 pasos por episodio se mantuvieron sin cambios. La selección de etapas se decidió usando un conjunto de regresión de 3.072 vuelos, por lo que ese conjunto no constituye evidencia independiente de generalización.

Conjuntos de evaluación declarados por el autor: evaluación del curso (10 episodios), control previo (256 episodios), regresión (3.072 episodios, usado en la selección) y prueba retenida (10.000 episodios). La prueba retenida mezcló 6.666 arranques sin filtrar, 1.667 arranques difíciles hacia abajo y 1.667 arranques difíciles hacia arriba, por lo que la tasa agregada depende de esa mezcla.

## Capacidades

- Control de política en el entorno LunarLander-v2: selección de las cuatro acciones discretas a partir de 8 variables de estado.
- Inferencia determinista con PPO (modo de evaluación de las predicciones).
- Aterrizaje exitoso en 10/10 episodios en la evaluación del curso y 9.998/10.000 en la prueba retenida declarada.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio ni tool calling.
- No soporta tool calling ni function calling.
- No está diseñado para agentes de propósito general ni razonamiento multi-paso fuera del bucle del simulador.
- Multilingüismo no aplica: no hay interfaz de texto; el material asociado (notebook en italiano) está en italiano.

## Casos de uso

- Docencia de refuerzo profundo: el repositorio incluye notebook, `evaluate.py`, `results.json` y `flights.csv` para que el alumno reproduzca la evaluación con los comandos indicados y compare retornos por episodio.
- Reproducibilidad de experimentos PPO: el autor documenta pasos totales, etapas de ajuste fino, pesos con SHA-256 y comparación emparejada (`comparison.json`), un ejemplo útil de trazabilidad en RL.
- Evaluación de generalización de políticas: la división entre conjunto de selección (3.072 vuelos) y prueba retenida (10.000) sirve como plantilla metodológica para detectar sobreajuste a condiciones iniciales concretas.
- Análisis de condiciones iniciales difíciles: la prueba incluye arranques hacia abajo y hacia arriba; se puede estudiar el impacto de cada grupo en la tasa de éxito agregada.
- Integración en entornos de simulación con Gymnasium y Stable-Baselines3: la política se carga como `PPO.load` desde el archivo zip del autor.
- Referencia para entrenamiento asíncrono o distribuido de PPO a pequeña escala: el desglose de pasos por etapa permite dimensionar presupuestos de entrenamiento.
- Benchmarking de comparación emparejada: el par de políticas (intermedio 256/256 frente al final 9.998/10.000) permite ensayar métricas emparejadas y análisis de recuperación de fallos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card y en el `model-index`:

| Episodios | Aterrizajes | Retorno medio | DE poblacional | Media menos DE |
|---|---|---|---|---|
| Curso | 10/10 | 289,0715 | 16,5457 | 272,53 |
| Control previo | 256/256 | 291,3100 | 18,7116 | 272,60 |
| Regresión | 3.072/3.072 | 297,3423 | 19,8535 | 277,49 |
| Prueba retenida | 9.998/10.000 | 297,5102 | 20,2759 | 277,23 |

Métricas del `model-index`: tarea `reinforcement-learning`, dataset `LunarLander-v2`, `mean_reward` = 289,0715017 +/- 16,545717232318893, con `verified: false`.

El autor indica que la política de comparación (intermedia, 256/256) aterrizó 9.990 veces en el mismo conjunto; la política final recuperó los diez fallos y falló en dos arranques distintos. La evaluación usa predicciones PPO deterministas y retornos sin redondear. No hay benchmark comparativo frente a otros modelos publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que la red es un MLP de dos capas de 64 unidades y la entrada es un vector de 8 valores; el recuento exacto de parámetros no está declarado.
- GPU recomendadas: innecesarias. La evaluación se reproduce con PyTorch 2.8.0 en modo CPU (`--index-url https://download.pytorch.org/whl/cpu`).
- Cabe en cualquier GPU de consumo y también en CPU; no compite con modelos grandes por memoria.
- Opciones de despliegue: carga mediante `stable-baselines3` (`PPO.load`) y evaluación con el script `evaluate.py` del repositorio; no está destinado a vLLM, llama.cpp, Ollama ni TGI, que son servidores de inferencia para modelos de lenguaje.
- Latencia y throughput: no disponibles; la carga computacional es una pasada de MLP por paso, con episodios limitados a 1.000 pasos en el simulador.
- Tamaño del repositorio: 0,0 GB en Hugging Face; el autor ofrece `ppo-LunarLander-v2.zip` como descarga separable.

## Comparativa con modelos similares

No se dispone de una comparativa publicada en la información proporcionada. Se indica a continuación el único comparador con datos explícitos en la model card:

| Modelo | Aterrizajes en prueba retenida | Retorno medio | Contexto / entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daniele-04/ppo-LunarLander-v2 (final) | 9.998/10.000 | 297,5102 | LunarLander-v2, 1.000 pasos | No disponible | Hugging Face |
| Política intermedia 256/256 del mismo autor | 9.990/10.000 | No disponible | LunarLander-v2 | No disponible | En el mismo repositorio |
| Otros agentes PPO para LunarLander-v2 | No disponible | No disponible | LunarLander-v2 | No disponible | No se ha verificado |

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre permisos de uso comercial, redistribución ni atribución.
- El conjunto de regresión (3.072 vuelos) se empleó para decidir si continuar el entrenamiento, por lo que no ofrece evidencia independiente de generalización.
- La tasa de éxito de la prueba retenida depende de la composición muestral (6.666 arranques sin filtrar, 1.667 difíciles hacia abajo, 1.667 difíciles hacia arriba); campañas con otra mezcla pueden dar tasas distintas.
- La política se ajustó a un entorno concreto (física, recompensas y límite de 1.000 pasos fijos); no se declara transferencia a variantes de LunarLander o a otros entornos.
- La métrica `mean_reward` del `model-index` está marcada como `verified: false`; se basa en 10 episodios con DE de 16,55, por lo que la media menos DE (272,53) es una referencia mejor de estabilidad que la media sola.
- No hay capacidades de lenguaje ni de agentes fuera del bucle del simulador; no es utilizable como modelo de chat, código o visión.
- El repositorio tiene 43 descargas y 0 likes en la fecha consultada, con un tamaño declarado de 0,0 GB que no permite inferir el volumen de pesos sin descargar el zip.
- El material auxiliar está parcialmente en italiano (notebook y comentarios), lo que puede afectar a la lectura por terceros.
- La reproducibilidad declarada depende de versiones concretas (PyTorch 2.8.0 y `requirements.txt`) y de un entorno Python 3.12.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daniele-04/ppo-LunarLander-v2
- Comprobador del curso (Space): https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course
- Reproducción con el vídeo de vuelo: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/resolve/main/replay.mp4
- Notebook de evaluación: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/blob/main/LunarLander.ipynb
- Notebook de entrenamiento (historial): https://huggingface.co/Daniele-04/ppo-LunarLander-v2/blob/3ebc7606debeee2598d561a9f2759abeb5aa01c9/LunarLander.ipynb
- Descarga de pesos: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/resolve/main/ppo-LunarLander-v2.zip
- Documentación de Stable-Baselines3: https://stable-baselines3.readthedocs.io/
