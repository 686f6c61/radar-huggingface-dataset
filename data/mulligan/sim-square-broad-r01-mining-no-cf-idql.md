# mulligan/sim-square-broad-r01-mining-no-cf-idql

## Resumen

`sim-square-broad-r01-mining-no-cf-idql` es un agente de control robótico entrenado con el algoritmo IDQL (Implicit Diffusion Q-Learning) sobre la tarea de simulación `sim-square-broad`, publicada por el autor `mulligan` dentro de su plataforma de evaluación de políticas robóticas Mulligan. No es un modelo de lenguaje: es un checkpoint de política (policy) que mapea observaciones de estado a acciones de control, empaquetado como `policy.pt` (pickle de PyTorch) junto con `stats.json` para la normalización de entradas y salidas.

El modelo forma parte de la ronda R1 de la campaña `square_broad_r1_mulligan_no_cf_human_only`, en el brazo `mulligan-no-cf`, y se distribuye con cinco semillas independientes (seed-1 a seed-5), cada una en su propia carpeta y con un fichero de configuración de ejecución asociado. El entrenamiento alcanza el paso 250001 y utiliza datos de teleoperación, datos DAgger y rollouts de política generados por una política SoBol.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para comparar políticas de aprendizaje por refuerzo offline en tareas de manipulación simulada, y su inclusión en Policy Arena permite contrastar el rendimiento entre semillas y brazos experimentales. El repositorio ocupa 1,4 GB y la licencia es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política estado-acción, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (pickle de PyTorch) y `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

El agente implementa IDQL, un método de aprendizaje por refuerzo offline que combina un actor generativo de difusión con un crítico escalar basado en IQL (Implicit Q-Learning). El actor modela la distribución de acciones condicionada al estado mediante un proceso de difusión, mientras que el crítico estima valores Q para seleccionar entre las acciones candidatas generadas. El checkpoint se acompaña de `stats.json`, que contiene los parámetros de normalización de observaciones y acciones necesarios para la inferencia.

El entrenamiento se realizó sobre tres conjuntos de datos: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-mulligan-no-cf` (datos DAgger del brazo sin *counterfactual*) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política SoBol). Se ejecutaron cinco semillas hasta el paso 250001. La model card no detalla el número de transiciones, la composición exacta del dataset ni si hubo fases adicionales de ajuste; esa información queda en los ficheros de configuración del repositorio de código de Mulligan.

## Capacidades

- Control robótico de estado a acción en la tarea simulada `sim-square-broad`.
- Generación de acciones multimodales mediante el actor de difusión, lo que permite representar distribuciones de acción complejas.
- Selección de acciones guiada por crítico IQL escalar.
- Reproducibilidad por semilla: cinco checkpoints independientes (seed-1 a seed-5) con configuración de ejecución asociada.
- Integración con el ecosistema de evaluación Mulligan y Policy Arena para comparación de políticas.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: el checkpoint sirve como referencia del brazo `mulligan-no-cf` frente a otras variantes de la campaña, gracias a la disponibilidad de cinco semillas que permiten estimar varianza entre ejecuciones.
- Reproducción de experimentos: los ficheros de configuración de ejecución referenciados en la model card permiten reentrenar cada checkpoint con las recetas del repositorio de código de Mulligan.
- Análisis de robustez entre semillas: comparar el comportamiento de seed-1 a seed-5 sobre la misma tarea revela la sensibilidad del entrenamiento a la inicialización.
- Estudio de métodos DAgger en simulación: el modelo se entrenó con datos DAgger, por lo que es útil para analizar cómo la agregación de datos de política afecta al rendimiento final.
- Punto de partida para *fine-tuning* en tareas de manipulación similares: al ser un checkpoint MIT de tamaño moderado (1,4 GB en total), puede adaptarse a variantes de la tarea dentro del mismo entorno simulado.
- Docencia e investigación en RL offline: sirve como ejemplo práctico y reproducible de la combinación actor de difusión más crítico IQL en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito, retorno medio ni comparaciones numéricas; remite a Policy Arena para consultar las evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB e incluye cinco semillas, por lo que cada checkpoint individual es sustancialmente menor y cabe con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican. Por el tamaño del artefacto, una GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente para cargar y ejecutar un checkpoint individual.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del repositorio y la naturaleza de la política.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` más `stats.json`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-mining-no-cf-idql` | IDQL (actor de difusión + crítico IQL) | no disponible | no aplica | MIT | Hugging Face |
| Otras variantes de la campaña Mulligan `sim-square-broad` | Políticas RL offline de la misma campaña | no disponible | no aplica | no disponible | Hugging Face (organización mulligan) |
| Alternativas externas de RL offline para robótica | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos numéricos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido: la política está entrenada específicamente para la tarea `sim-square-broad`; no se espera transferencia directa a otros entornos sin reentrenamiento o ajuste.
- Sin datos de rendimiento: la ausencia de métricas publicadas impide validar su calidad sin ejecutar la evaluación en Policy Arena.
- Riesgo de sobreajuste al dataset: al ser RL offline con datos de teleoperación, DAgger y rollouts, el rendimiento fuera de la distribución de estados observada puede degradarse.
- Seguridad del formato: los ficheros `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza; la model card lo advierte explícitamente.
- Verificación de integridad: los SHA-256 de cada fichero se registran en `release.json`, por lo que conviene comprobarlos antes de usar los checkpoints.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni soporte.
- Idiomas y sesgos: no aplica el análisis de sesgos lingüísticos, al no ser un modelo de lenguaje; no se documentan sesgos de política más allá de los derivados de los datos de entrenamiento.
- No hay información sobre límites de contexto, cuantización ni latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mining-no-cf-idql
- Plataforma Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
