# mulligan/sim-square-narrow-r03-mulligan-idql

## Resumen

`mulligan/sim-square-narrow-r03-mulligan-idql` es un agente de control robótico basado en el algoritmo IDQL (Implicit Diffusion Q-Learning) desarrollado por el proyecto Mulligan, publicado en arXiv:2610.05882 y con código abierto en GitHub. Resuelve una tarea de manipulación concreta de robótica simulada —`sim-square-narrow`— a partir de observaciones del estado del entorno, sin entrada visual ni de lenguaje.

El modelo es un actor de difusión emparejado con un crítico escalar IQL, distribuido en cinco checkpoints independientes (uno por semilla: seeds 1 a 5), todos en el paso de entrenamiento 150001. El repositorio ocupa 1,4 GB e incluye `policy.pt` (checkpoint de PyTorch) y `stats.json` con los normalizadores de las observaciones.

Su relevancia es doble: por un lado, demuestra la combinación de policy gradients por difusión con Q-learning off-policy para agentes de manipulación; por otro, forma parte de un benchmarking sistemático y reproducible con datos de DAgger y rollouts por ronda, con evaluaciones en una rejilla de estados iniciales no vistos. Conviene subrayar que no es un modelo de lenguaje ni multimodal: es una policy de robótica, por lo que las fichas habituales de arquitectura transformer y benchmarks de texto no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (diffusion policy) con critico escalar IQL; agente IDQL state-based |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada por observacion de estado, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | No disponible (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y normalizadores en `stats.json`; un directorio por semilla (seed-1 a seed-5) |

## Arquitectura y entrenamiento

El agente sigue IDQL: un actor basado en modelos de difusión que genera acciones condicionadas por la observación, entrenado como policy gradient con pesos derivados de un crítico escalar IQL (Implicit Q-Learning). El crítico proporciona ventajas off-policy, de modo que la policy aprende de datos recopilados por otras políticas sin requerir on-policy sampling estricto. La entrada es el estado del entorno simulado (`sim-square-narrow`), sin percepción visual ni texto.

El entrenamiento integra siete datasets del proyecto: teleoperación inicial (`c00-teleop-sobol`), datos DAgger de Mulligan en las rondas c01, c02 y c03, y rollouts de policy de SOBOL (c01) y de Mulligan (c02, c03). El checkpoint publicado corresponde al paso 150001 en la celda de campaña `square_narrow_r3_mulligan_with_cf_human_only`. Se entrenaron y publicaron cinco semillas (1 a 5), cada una con su propio config en `release/run-configs/`. No se detalla en la información disponible el número total de tokens, episodios ni si hubo fases de RLHF/DPO (no aplica en robótica). Los pesos son pickles de PyTorch y requieren ejecutarse en entorno de confianza; el autor publica SHA-256 de todos los ficheros en `release.json`.

## Capacidades

- Control robótico continuo de manipulación en simulación para la tarea `sim-square-narrow` a partir del estado del entorno.
- Política de difusión que genera acciones multimodales, útil cuando la solución de la tarea no es única.
- Aprendizaje off-policy: la policy puede entrenarse con rollouts de otras policies (DAgger y SOBOL), no solo con sus propios datos.
- Evaluación reproducible por semilla: cinco checkpoints entrenados con las mismas recetas para medir varianza entre semillas.
- No soporta tool calling ni function calling.
- No soporta agentes conversacionales, razonamiento multietapa en lenguaje, ni capacidades multilingües.
- No incluye visión, audio ni entrada multimodal (es policy state-based).
- Compatible con el pipeline `robotics` de Hugging Face para su descarga e inspección.

## Casos de uso

- Entrenamiento de referencia en manipulación simulada: usar los cinco checkpoints como línea base de IDQL frente a políticas de imitación puras (BC) en la tarea `sim-square-narrow` y medir varianza entre semillas.
- Generación de datos para DAgger: desplegar la policy en el simulador para recopilar rollouts etiquetados y añadirlos al siguiente dataset de agregación.
- Investigación en offline RL off-policy: comparar el crítico escalar IQL con otras implementaciones de critic weighting combinadas con actor de difusión.
- Ajuste por celda experimental: reentrenar con los config publicados en `release/run-configs/` cambiando la composición de datasets (teleop, DAgger, rollouts) para aislar el efecto de cada fuente de datos.
- Verificación de reproducibilidad: comprobar que el SHA-256 de `release.json` coincide y reproducir las evaluaciones del dataset `sim-square-narrow-r00-r03-eval` sección por semilla.
- Integración con el entorno Mulligan: cargar `policy.pt` más `stats.json` en el loop de evaluación del repositorio `ankile/mulligan` para replicar las cifras publicadas en Policy Arena.

## Benchmarks y rendimiento

Las evaluaciones de la model card se realizaron sobre una rejilla de estados iniciales no vistos (dataset `sim-square-narrow-r00-r03-eval`), con 8000 rollouts por semilla:

| Semilla | Dataset de evaluacion | N | Exitos |
|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 8000 | 7563 |
| seed-2 | sim-square-narrow-r00-r03-eval | 8000 | 7710 |
| seed-3 | sim-square-narrow-r00-r03-eval | 8000 | 7668 |
| seed-4 | sim-square-narrow-r00-r03-eval | 8000 | 7648 |
| seed-5 | sim-square-narrow-r00-r03-eval | 8000 | 7684 |

La tasa de éxito entre semillas está en el intervalo 94,5 %–96,4 %, con la mayoría entre 95,6 % y 96,4 %. No se han publicado en la información disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamaño total del repositorio (1,4 GB para cinco checkpoints) sugiere un modelo pequeño ejecutable en CPU o en GPU de gama media, pero no se publica la cifra por checkpoint.
- GPUs recomendadas: no disponibles; no se indica hardware objetivo ni de entrenamiento.
- Compatibilidad con GPU consumer: no confirmada; por el tamaño del repositorio es probable que quepa en RTX 3060/4090 o incluso en CPU, pero es una inferencia no documentada.
- Opciones de despliegue: `policy.pt` cargable con PyTorch; vLLM, llama.cpp, Ollama y TGI no son aplicables a este formato de checkpoint. Para el bucle de inferencia debe usarse el código de Mulligan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos alternativos comparables con sus parámetros, contexto, rendimiento o licencia. Sólo se conocen referencias internas de Mulligan: la política SOBOL cuyos rollouts aparecen en los datasets de entrenamiento (`c01-sobol-policy-rollouts`) y el resto de checkpoints del proyecto en el mismo repositorio de la organización `mulligan`. Ninguno con especificaciones publicadas en el material disponible.

| Modelo | Tamano | Contexto | Rendimiento en sim-square-narrow | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDQL R3 (este modelo) | no disponible | no aplica | 94.5 %–96.4 % (7123–7710 de 8000) | MIT | Hugging Face |
| SOBOL c01 rollouts | no disponible | no disponible | no disponible | no disponible | Hugging Face (solo datos) |
| Otras celdas de Mulligan | no disponible | no disponible | no disponible | no disponible | Hugging Face / Policy Arena |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; en robótica el riesgo principal es sesgo hacia las condiciones de simulación y los estados iniciales del dataset de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de texto; sí existe riesgo de acciones fuera de la distribución de entrenamiento, especialmente con observaciones anómalas.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje; la "entrada" es el estado del simulador y no se publica su dimensión.
- El aviso del autor indica que los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en un entorno de confianza; verificar los SHA-256 de `release.json` antes de cargarlos.
- Restricciones de licencia: MIT permite uso comercial con atribución y conservación de copyright; no se documentan restricciones adicionales.
- La evaluación reportada proviene de una única tarea y una rejilla concreta de estados iniciales; extender los resultados a otros entornos o robóticas reales no está justificado por los datos publicados.
- No hay información sobre calibración, seguridad ni comportamiento ante fallos; en producción (si se trasladara a hardware real) sería imprescindible añadir capas de seguridad de bajo nivel.
- El proyecto referencia datasets que se publican bajo la organización `mulligan`; comprobar sus licencias individuales antes de reutilizarlos, pues la licencia MIT del modelo no implica automáticamente licencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol , https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan , https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts , https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan , https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts , https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan , https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
