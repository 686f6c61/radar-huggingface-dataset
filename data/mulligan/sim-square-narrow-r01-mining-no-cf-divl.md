# mulligan/sim-square-narrow-r01-mining-no-cf-divl

## Resumen

`mulligan/sim-square-narrow-r01-mining-no-cf-divl` es un agente robótico basado en estado (state-based) publicado por el autor `mulligan` como parte del proyecto de investigación Mulligan (arXiv:2610.05882). Resuelve la tarea de manipulación `sim-square-narrow` en simulación, combinando un actor de difusión congelado, heredado del modelo padre `sim-square-narrow-r01-mulligan-no-cf-idql`, con un crítico distribuicional entrenado mediante DIVL (Distributional Inverse/Iterative Value Learning, según la nomenclatura del proyecto).

El modelo se distribuye como un conjunto de cinco checkpoints (uno por semilla, `seed-1` a `seed-5`), cada uno en formato PyTorch (`policy.pt` y `stats.json`), con un tamaño total de repositorio de 1,4 GB. La ronda de entrenamiento es R1, el brazo experimental es `mulligan-no-cf` y la celda de campaña es `square_narrow_r1_mulligan_no_cf_human_only`, lo que indica entrenamiento únicamente con datos humanos (teleoperación) y sin intervención de un crítico filtrado (`no-cf`).

Es relevante ahora porque forma parte de una campaña reproducible de agentes robóticos con evaluación en rejilla de estados iniciales no vistos y resultados por rollout publicados en abierto. El rendimiento reportado es alto: entre 7324/8000 y 7486/8000 éxitos según la semilla, es decir, tasas de éxito aproximadas del 91,6 % al 93,6 % sobre la rejilla de evaluación. La licencia MIT permite reutilización comercial y académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente state-based con actor de difusión congelado (heredado del modelo padre idql) y crítico distribuicional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada basada en estado) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no disponible (no aplica: modelo robótico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` por semilla |

## Arquitectura y entrenamiento

El agente combina dos componentes. Por un lado, un actor de difusión congelado procedente del checkpoint `sim-square-narrow-r01-mulligan-no-cf-idql`; por otro, un crítico distribuicional entrenado con DIVL que actúa como evaluador de valor sobre las trayectorias generadas. La entrada del agente es el estado del entorno (no hay observación visual ni entrada textual), lo que lo encuadra en la familia de métodos state-based de aprendizaje por refuerzo offline.

El entrenamiento se realizó hasta el paso 150001 en cinco semillas independientes (1 a 5), cada una con su carpeta y su fichero de configuración de ejecución en el repositorio de código (`release/run-configs/sim-square-narrow-r01-mulligan-no-cf-divl__seed-N.json`). Los datos de entrenamiento provienen de tres conjuntos: `sim-square-narrow-c00-teleop-sobol` (teleoperación con muestreo Sobol), `sim-square-narrow-c01-dagger-mulligan-no-cf` (rollouts DAgger) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de política con Sobol). La celda de campaña `human_only` confirma que no se emplearon datos de crítico filtrado. No se dispone de información sobre número de tokens, composición detallada del dataset ni uso de RLHF/DPO, que no aplican a este dominio.

## Capacidades

- Generación de acciones de manipulación robótica en el entorno simulado `sim-square-narrow` a partir del estado.
- Evaluación de valor mediante crítico distribuicional DIVL, utilizable para filtrar o ponderar trayectorias.
- Política congelada derivada de un actor de difusión, lo que permite reutilizar el actor sin reentrenarlo.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuraciones de ejecución publicadas.
- Compatibilidad con el ecosistema Mulligan (Policy Arena, datasets de la organización `mulligan`).
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso fuera del bucle de control del entorno.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: usar los cinco checkpoints como referencia (`mulligan-no-cf`) frente a otras celdas de la campaña en la misma tarea `sim-square-narrow`, con evaluación sobre la rejilla de estados iniciales de `sim-square-narrow-r00-r03-eval`.
- Estudio de robustez por semilla: comparar las tasas de éxito de `seed-1` (7324/8000) frente a `seed-4` (7486/8000) para cuantificar la varianza del método DIVL con actor congelado.
- Generación de datos para DAgger: desplegar la política en el simulador para producir rollouts que alimenten la siguiente ronda de entrenamiento (`sim-square-narrow-c01-dagger-mulligan-no-cf`).
- Análisis de crítico distribuicional: extraer las predicciones del crítico DIVL para estudiar la calibración de la función de valor en estados cercanos al fallo.
- Reproducción de experimentos del paper: los run-configs permiten reentrenar cada checkpoint y verificar los resultados publicados en arXiv:2610.05882.
- Integración en un pipeline de selección de políticas: combinar el actor congelado con el crítico para puntuar trayectorias candidatas antes de ejecutarlas en el simulador.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales no vistos del conjunto `sim-square-narrow-r00-r03-eval`, con N=32 episodios por semilla y 8000 rollouts por semilla:

| Semilla | Dataset de evaluación | N | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 7324/8000 | 91,55 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 7467/8000 | 93,34 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 7387/8000 | 92,34 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 7486/8000 | 93,58 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 7410/8000 | 92,63 % |

Media aproximada: 92,69 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un agente robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,4 GB y contiene cinco checkpoints, por lo que cada checkpoint individual probablemente ocupa del orden de cientos de MB (estimación no confirmada por el autor).
- GPU recomendadas: no disponible. Al ser un agente state-based de tamaño reducido, es previsible que funcione en GPU de consumo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no hay confirmación oficial.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Crítico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-mulligan-no-cf-divl (este) | sim-square-narrow | Difusión congelado (de idql) | DIVL distribuicional | MIT | Hugging Face |
| sim-square-narrow-r01-mulligan-no-cf-idql | sim-square-narrow | Difusión | IDQL | MIT (según el proyecto) | Hugging Face |
| Otras celdas de la campaña Mulligan (`square_narrow_r1_*`) | sim-square-narrow | Variable | Variable | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada; la comparación detallada está disponible en Policy Arena. No se conocen alternativas externas comparables con datos en esta ficha.

## Limitaciones y advertencias

- Dominio muy restringido: el agente solo opera en la tarea simulada `sim-square-narrow` con entrada de estado; no generaliza a otras tareas ni a observaciones visuales.
- Los `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal como advierte el propio autor.
- No hay información sobre sesgos, ya que no es un modelo lingüístico ni genera texto.
- Riesgo de alucinación no aplica en el sentido habitual; sí existe riesgo de fallo de política en estados fuera de distribución, no cuantificado en la ficha.
- La evaluación se realiza en simulación; no hay evidencia de transferencia a robot real.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets asociados.
- El rendimiento varía entre semillas (91,55 % a 93,58 %), por lo que conviene reportar la media y la dispersión en producción.
- No se publican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mining-no-cf-divl
- Modelo padre (idql): https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-no-cf-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
