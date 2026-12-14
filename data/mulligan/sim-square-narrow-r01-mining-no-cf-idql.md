# mulligan/sim-square-narrow-r01-mining-no-cf-idql

## Resumen

El modelo `mulligan/sim-square-narrow-r01-mining-no-cf-idql` es un agente de control robótico basado en el algoritmo IDQL (Implicit Diffusion Q-Learning), desarrollado por el autor `mulligan` como parte del proyecto Mulligan, un banco de evaluaciones para políticas robóticas. No se trata de un modelo de lenguaje, sino de un checkpoint de política entrenado para resolver la tarea simulada `sim-square-narrow`, probablemente una variante de manipulación de precisión en un entorno cuadrado estrecho. El modelo está pensado para ser evaluado en el Policy Arena del proyecto, no para uso conversacional.

Técnicamente, combina un actor de difusión que genera acciones y un crítico escalar basado en IQL (Implicit Q-Learning), una arquitectura habitual en aprendizaje por refuerzo offline. El checkpoint se distribuye en formato PyTorch (`policy.pt`) junto con ficheros de normalización (`stats.json`), y se ofrecen cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 150001. El repositorio ocupa 1,4 GB y se publica bajo licencia MIT.

La relevancia de este modelo es acotada: se enmarca en un pipeline de investigación en robótica (teleoperación SoBol, DAgger y rollouts de política) y sirve como referencia reproducible para comparar variantes de entrenamiento dentro de la campaña `square_narrow_r1_mulligan_no_cf_human_only`. No dispone de datos de benchmarks públicos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión + crítico escalar IQL (IDQL, aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; estado de observación del entorno) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) + normalizadores `stats.json`; SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El modelo implementa IDQL, que separa la política en dos componentes: un actor de difusión que modela la distribución de acciones y un crítico escalar entrenado con IQL para estimar valores Q sin necesidad de consultar políticas fuera de distribución. Esta combinación permite entrenar con datos offline heterogéneos, incluyendo teleoperación y rollouts de políticas previas, sin sufrir el problema de sobreestimación típico de Q-learning offline.

Los datos de entrenamiento proceden de tres conjuntos: `sim-square-narrow-c00-teleop-sobol` (demostraciones de teleoperación), `sim-square-narrow-c01-dagger-mulligan-no-cf` (datos de DAgger, es decir, correcciones humanas sobre rollouts del agente) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de política). El checkpoint corresponde al paso 150001 y se publican cinco semillas con sus configuraciones de ejecución en `release/run-configs/`. No se especifican en la información disponible el número total de transiciones, la composición exacta del dataset ni detalles de hiperparámetros del actor de difusión.

## Capacidades

- Control robótico de precisión en la tarea simulada `sim-square-narrow` (manipulación en un espacio cuadrado estrecho).
- Generación de acciones continuas mediante muestreo de difusión condicionado al estado del entorno.
- Aprendizaje por refuerzo offline a partir de datos mixtos (teleoperación, DAgger y rollouts).
- Evaluación reproducible en el Policy Arena de Mulligan mediante cinco semillas independientes.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso en lenguaje natural ni agentes conversacionales.
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en RL offline: servir como línea base reproducible para comparar IDQL frente a otros algoritmos (por ejemplo, IQL puro o difusión condicionada) en la misma tarea y con los mismos datos.
- Reproducción de experimentos: las configuraciones de ejecución y los SHA-256 permiten reconstruir exactamente cada semilla y validar resultados de la campaña `square_narrow_r1_mulligan_no_cf_human_only`.
- Evaluación comparativa en Policy Arena: el checkpoint está pensado para ser puntuado en el banco de evaluaciones del proyecto Mulligan junto a otras variantes de la misma tarea.
- Estudio de robustez ante semillas: las cinco semillas publicadas permiten analizar la varianza del rendimiento de la política y detectar inestabilidades de entrenamiento.
- Punto de partida para DAgger iterativo: al haberse entrenado con datos de DAgger, puede usarse como política inicial para recolectar nuevas correcciones humanas en la siguiente ronda.
- Integración en pipelines de simulación robótica: el formato PyTorch estándar (`policy.pt` + `stats.json`) facilita cargarlo en entornos de simulación compatibles con el código de Mulligan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, retornos medios ni comparaciones numéricas con otras políticas para la tarea `sim-square-narrow`.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada `policy.pt` individual es sustancialmente menor y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para el checkpoint individual (por ejemplo, RTX 3060 o superiores); no se requiere hardware de centro de datos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con al menos unos pocos GB de VRAM, dado el tamaño del repositorio.
- Opciones de despliegue: carga directa con PyTorch en un entorno de simulación; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependerán del simulador y del número de pasos de difusión del actor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r01-mining-no-cf-idql` | IDQL (difusión + IQL) | no disponible | no aplica | MIT | Hugging Face |
| Otras variantes de la campaña `square_narrow_r1` de Mulligan | Políticas RL offline (por ejemplo, con filtrado de datos) | no disponible | no aplica | MIT (previsiblemente) | Hugging Face (organización `mulligan`) |
| IQL estándar (referencia algorítmica) | RL offline basado en valor | no disponible | no aplica | variable | Implementaciones públicas |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a la categoría algorítmica y a la licencia.

## Limitaciones y advertencias

- Modelo específico de una única tarea simulada (`sim-square-narrow`); no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, código ni conversación.
- Riesgo de sobreajuste a la distribución de datos de entrenamiento (teleoperación y DAgger); el rendimiento fuera de esa distribución no está documentado.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza, tal como advierte el autor.
- No se publican métricas de éxito ni comparaciones con líneas base, lo que impide valorar su calidad relativa sin ejecutar la evaluación en Policy Arena.
- La licencia MIT permite uso comercial, pero la ausencia de benchmarks y de documentación sobre seguridad hace desaconsejable su despliegue directo en sistemas físicos sin validación adicional.
- No se especifican sesgos ni limitaciones idiomáticas por no tratarse de un modelo lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mining-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
