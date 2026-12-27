# mulligan/sim-square-broad-r01-mining-no-cf-idql

## Resumen

`sim-square-broad-r01-mining-no-cf-idql` es un agente de control robótico basado en estados publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje generativo: es una política de aprendizaje por refuerzo offline compuesta por un actor de difusión y un crítico escalar IQL (Implicit Q-Learning), entrenada para la tarea de manipulación `sim-square-broad`.

El repositorio contiene cinco checkpoints (semillas 1 a 5) correspondientes a la ronda R1, en la variante `mulligan-no-cf` (sin contrafactuales), entrenados hasta el paso 250001 sobre una combinación de tres datasets: teleoperación (`c00-teleop-sobol`), datos de DAgger (`c01-dagger-mulligan-no-cf`) y rollouts de política (`c01-sobol-policy-rollouts`). El tamaño total del repositorio es de 1,4 GB y la licencia es MIT.

Su relevancia radica en que forma parte de una campaña experimental reproducible de métodos de aprendizaje por imitación y refuerzo offline en robótica simulada, con evaluaciones publicadas en Policy Arena y configuraciones de entrenamiento abiertas en el repositorio de código, lo que permite comparar variantes y semillas de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, state-based) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pt`, pickle de PyTorch) y normalizadores en `stats.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de tipo difusión que modela la distribución de acciones condicionada por el estado, combinado con un crítico Q escalar entrenado mediante IQL para evitar la extrapolación fuera de la distribución de datos. El modelo consume únicamente el estado del entorno (no imágenes) y produce acciones, lo cual reduce el coste de inferencia frente a políticas basadas en visión.

El entrenamiento se realizó durante 250001 pasos por semilla (cinco semillas independientes: 1 a 5), sobre tres conjuntos de datos del entorno `sim-square-broad` que combinan teleoperación, DAgger y rollouts de política. La celda de campaña es `square_broad_r1_mulligan_no_cf_human_only`, lo que indica que la variante no emplea contrafactuales y se apoya en datos generados por humanos. Cada semilla dispone de su propia configuración de ejecución en el repositorio de código, lo que permite retrain reproducible. No se proporcionan el número de tokens ni otros datos de entrenamiento propios de modelos de lenguaje, ya que no aplican.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones de estado en la tarea `sim-square-broad`.
- Aprendizaje por refuerzo offline (IQL) con actor de difusión, adecuado para datos mixtos de teleoperación, DAgger y rollouts.
- Múltiples semillas entrenadas para evaluar varianza y reproducibilidad.
- No se documenta soporte de tool calling, agentes multi-turno, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento extendido, visión ni audio según la información disponible.
- Exportación de normalizadores (`stats.json`) para preprocesar estados en inferencia.

## Casos de uso

- Evaluación comparativa de métodos de aprendizaje por imitación: servir de referencia reproducible (variante `no-cf`) frente a otras variantes de la campaña Mulligan en el entorno `sim-square-broad`.
- Investigación en RL offline con IQL: usar el crítico escalar y el actor de difusión como caso de estudio para analizar el comportamiento de IDQL en tareas de manipulación.
- Reproducción de experimentos: las configuraciones de ejecución publicadas permiten retrain cada checkpoint y verificar los resultados de la ronda R1.
- Análisis de varianza entre semillas: los cinco checkpoints permiten estudiar la dispersión de rendimiento de la política entre entrenamientos.
- Benchmarking en robótica simulada: integrar el agente en Policy Arena para comparar curvas de éxito frente a otras políticas publicadas.
- Desarrollo de pipelines de DAgger: los checkpoints pueden utilizarse como política base para generar nuevos rollouts y datos de mejora iterativa.
- Pruebas de despliegue en simulación: validar la inferencia del checkpoint PyTorch en un entorno simulado antes de considerar transferencia a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,4 GB en total, correspondiente a cinco checkpoints; no se indica el tamaño individual de cada uno ni el número de parámetros.
- La política consume observaciones de estado y no de visión, lo que reduce la VRAM necesaria frente a políticas basadas en imágenes, aunque no se proporcionan cifras concretas.
- GPU recomendadas: no disponible. Por el tipo de modelo (PyTorch, estado) es probable que quepa en GPU de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: carga directa del checkpoint `.pt` en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-mining-no-cf-idql` | IDQL (actor de difusion + critico IQL) | no disponible | no disponible | MIT | Hugging Face, 5 semillas |
| Otras variantes della campana Mulligan (`mulligan-no-cf`, IDQL vs. otros metodos) | RL offline / imitacion | no disponible | no disponible | MIT | repo `mulligan` en Hugging Face |
| IDQL original (referencia del metodo) | Actor de difusion + critico IQL | no disponible | no disponible | no disponible en la informacion | paper de IDQL (no enlazado en la informacion) |

No se dispone de datos suficientes para comparar rendimiento numérico frente a alternativas; la información solo identifica variantes de la misma campaña y el método IDQL como marco de referencia.

## Limitaciones y advertencias

- Es un agente de control basado en estados, no un modelo de lenguaje: no genera texto, código ni respuesta conversacional.
- Entrenado únicamente para la tarea `sim-square-broad` en simulación; no se garantiza transferencia a otros entornos ni a hardware real.
- La información no documenta el número de parámetros ni el rendimiento numérico, lo que dificulta estimar coste y calidad sin ejecutar evaluaciones.
- Los checkpoints `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, según advierte la propia model card.
- No se documentan sesgos, pero al tratarse de datos de teleoperación humana pueden heredarse sesgos de las demostraciones.
- Licencia MIT: permite uso comercial, pero no se especifican restricciones adicionales ni garantías.
- No se proporciona información sobre idiomas ni capacidades multilingües (no aplica a este tipo de modelo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mining-no-cf-idql
- Paper (arXiv): https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
