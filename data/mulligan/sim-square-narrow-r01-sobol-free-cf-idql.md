# mulligan/sim-square-narrow-r01-sobol-free-cf-idql

## Resumen

El modelo `mulligan/sim-square-narrow-r01-sobol-free-cf-idql` es un agente de aprendizaje por refuerzo para robótica basado en IDQL (Implicit Diffusion Q-Learning), desarrollado por el autor `mulligan` en el marco del proyecto Mulligan. No se trata de un modelo de lenguaje, sino de una política de control entrenada para la tarea de simulación `sim-square-narrow`, que consiste en manipular una pieza cuadrada en un entorno estrecho. El agente combina un actor de difusión con un crítico escalar de tipo IQL, y se distribuye como checkpoints de PyTorch (`policy.pt`) junto con ficheros de normalización (`stats.json`).

La relevancia del artefacto es metodológica: forma parte de una campaña de evaluación comparativa (ronda R1, brazo `sobol-with-cf`) con cinco semillas independientes, lo que permite medir la varianza del entrenamiento y comparar recetas de datos (teleoperación, DAgger con correcciones humanas y rollouts de política). El repositorio ocupa 1,4 GB y se publica bajo licencia MIT.

Al ser un agente state-based para robótica, no dispone de arquitectura transformer, parámetros en el sentido habitual de un LLM ni ventana de contexto lingüística. La información disponible en la model card es limitada a metadatos de entrenamiento, checkpoints y procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión con crítico escalar IQL (state-based, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada basada en estado de la simulación) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no aplica; agente robótico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) y `stats.json`; SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El agente implementa IDQL, un algoritmo offline de aprendizaje por refuerzo que desacopla la estimación de valor de la extracción de política. El crítico es un IQL escalar que aprende valores Q y V sin consultar acciones fuera del dataset, y el actor es un modelo de difusión que genera acciones condicionadas al estado y muestrea de la distribución implícita inducida por el crítico. La política opera sobre observaciones de estado del simulador, no sobre píxeles ni texto.

El entrenamiento se realizó hasta el paso 150001 y se distribuyen cinco semillas (1 a 5), cada una en su propia carpeta con un fichero de configuración de ejecución asociado (`release/run-configs/...__seed-N.json`). Los datos provienen de tres conjuntos: teleoperación con secuencias Sobol (`c00-teleop-sobol`), DAgger con correcciones humanas (`c01-dagger-sobol-with-cf`) y rollouts de política (`c01-sobol-policy-rollouts`). La celda de campaña se denomina `square_narrow_r1_sobol_with_cf_human_only`. No se detalla en la información disponible el número de transiciones, la composición exacta del dataset ni si hubo ajuste adicional tras el entrenamiento offline.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` (manipulación de una pieza cuadrada en un espacio estrecho).
- Política state-based: consume observaciones de estado del entorno y emite acciones continuas.
- Muestreo de acciones mediante difusión, lo que permite representar distribuciones multimodales de comportamiento.
- Evaluación multi-semilla: cinco checkpoints independientes para estimar robustez y varianza.
- Integración con el ecosistema Mulligan y el banco de evaluación Policy Arena.
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingües.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación en RL offline: usar los cinco checkpoints como referencia reproducible para comparar algoritmos de tipo IDQL frente a IQL, CQL o TD3+BC en la misma tarea y con las mismas semillas.
- Estudio de recetas de datos: comparar el efecto de entrenar solo con teleoperación frente a mezclar DAgger con correcciones humanas y rollouts de política, aprovechando que la campaña documenta ambas fuentes.
- Inicialización de políticas para fine-tuning: partir de `policy.pt` como política preentrenada y continuar el entrenamiento con datos nuevos del mismo simulador.
- Evaluación de robustez: analizar la dispersión de rendimiento entre las semillas 1 a 5 para decidir cuántas semillas son necesarias en experimentos futuros.
- Baseline en competiciones o benchmarks de robótica simulada: servir como punto de comparación en Policy Arena para agentes de manipulación en espacios estrechos.
- Reproducción de experimentos: los ficheros de configuración de ejecución permiten reconstruir cada entrenamiento con las recetas del repositorio de código de Mulligan.
- Docencia y divulgación: ejemplo práctico y ligero (1,4 GB) de un pipeline completo de RL offline con actor de difusión y crítico IQL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (1,4 GB) incluye cinco checkpoints, por lo que cada `policy.pt` individual es sustancialmente menor y cabe con holgura en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y memoria suficiente para cargar un checkpoint individual; una RTX 3060 o superior es probablemente suficiente, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño reducido de cada checkpoint.
- Opciones de despliegue: carga directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia requiere muestreo iterativo del actor de difusión, cuyo coste depende del número de pasos de denoising, no especificado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulligan/sim-square-narrow-r01-sobol-free-cf-idql | IDQL (actor de difusión + crítico IQL) | no disponible | no aplica | MIT | Hugging Face |
| Políticas IQL estándar | IQL (actor determinista/gaussiano) | no disponible | no aplica | variable | Implementaciones abiertas |
| Políticas de difusión condicionadas (Diffusion Policy) | Actor de difusión supervisado | no disponible | no aplica | variable | Repositorios académicos |
| Otros brazos de la campaña Mulligan (rondas R0-R3) | IDQL u otras recetas | no disponible | no aplica | MIT (presumible) | Hugging Face (organización mulligan) |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-narrow`) y de un único simulador; no generaliza a otros entornos sin reentrenamiento.
- Política state-based: no procesa imágenes ni texto, por lo que no puede emplearse como modelo de visión-lenguaje-acción.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza, tal como advierte el autor.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser un agente de control, el riesgo relevante es la degradación de la política ante estados no vistos.
- No hay información sobre el rendimiento real de la política ni sobre su tasa de éxito en la tarea.
- La licencia MIT permite uso comercial, pero la ausencia de benchmarks y de documentación de robustez desaconseja su uso en producción sin evaluación previa.
- El repositorio no incluye el código de entrenamiento; las recetas residen en el repositorio de código de Mulligan, lo que puede dificultar la reproducción completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-free-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger con correcciones: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-with-cf
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
