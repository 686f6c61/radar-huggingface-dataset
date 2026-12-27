# mulligan/sim-square-narrow-r03-mining-no-cf-divl

## Resumen

`sim-square-narrow-r03-mining-no-cf-divl` es un agente robótico basado en estado (state-based) publicado por mulligan, la organización detrás del proyecto de investigación Mulligan (arXiv:2610.05882). El modelo resuelve la tarea de simulación `sim-square-narrow`, una tarea de control robótico en la que un agente debe manipular objetos en un entorno estrecho a partir de observaciones de estado. No es un modelo de lenguaje ni de visión: es una política de control entrenada mediante aprendizaje por refuerzo.

Técnicamente combina dos componentes: un actor de difusión congelado heredado del checkpoint `sim-square-narrow-r03-mulligan-no-cf-idql` y un crítico DIVL (Distributional Implicit Q-Learning) entrenado sobre las trayectorias de los datasets del proyecto. El release incluye cinco semillas de entrenamiento (seed-1 a seed-5) y los pesos empaquetados en `policy.pt` y `stats.json`. El repositorio ocupa 1,4 GB en total.

Su relevancia es acotada al ámbito de la investigación en RL robótico descentralizado: permite reproducir los resultados de la ronda R3 del brazo `mulligan-no-cf` del proyecto Mulligan, que compara variantes de aprendizaje offline/online sobre el mismo actor helado. La licencia MIT y la disponibilidad pública de las configuraciones de entrenamiento lo hacen directamente reutilizable en experimentos comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado más crítico DIVL (Distributional Implicit Q-Learning); agente basado en estado |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente de control por pasos de entorno) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) más `stats.json` |
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R3 |
| Brazo experimental | `mulligan-no-cf` |
| Celda de campaña | `square_narrow_r3_mulligan_no_cf_human_only` |
| Semillas incluidas | 1, 2, 3, 4 y 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un agente de aprendizaje por refuerzo que actúa sobre el estado del entorno `sim-square-narrow`. El actor es una política de difusión congelada procedente del checkpoint `sim-square-narrow-r03-mulligan-no-cf-idql`; el crítico es un estimador DIVL, una variante distribuacional de Implicit Q-Learning pensada para aprendizaje offline y offline-a-online. La condición `no-cf` indica la variante del proyecto Mulligan sin (counterfactual) para la que se entrenó este brazo. El entrenamiento se detuvo en el paso 150001 y cada semilla tiene su propia configuración recuperable desde el repositorio de código.

Los datos de entrenamiento combinan una demostración de teleoperación y un conjunto de trayectorias DAgger y de rollouts de política: `sim-square-narrow-c00-teleop-sobol`, `sim-square-narrow-c01-dagger-mulligan-no-cf`, `sim-square-narrow-c01-sobol-policy-rollouts`, `sim-square-narrow-c02-dagger-mulligan-no-cf`, `sim-square-narrow-c02-mulligan-policy-rollouts`, `sim-square-narrow-c03-dagger-mulligan-no-cf` y `sim-square-narrow-c03-mulligan-policy-rollouts`. No se especifican en la información disponible el número de transiciones ni los hiperparámetros concretos; ambos están en las configuraciones de entrenamiento del repositorio de código. Las recetas de entrenamiento permiten reproducir cada checkpoint.

## Capacidades

- Control robótico en simulación sobre la tarea `sim-square-narrow` a partir de representaciones de estado.
- Ejecución de políticas entrenadas con un actor de difusión y un crítico DIVL para estimación de valores.
- Cinco ejecuciones independientes (seed-1 a seed-5) que permiten cuantificar la varianza entre inicializaciones.
- Generación de rollouts de política reutilizables como datos de entrenamiento en rondas posteriores (`policy_rollouts`).
- Integración con el pipeline de evaluación de Mulligan, con resultados por rollout en el dataset `sim-square-narrow-r00-r03-eval`.
- No soporta tool calling, agentes conversacionales, capacidades multilingües, visión ni audio, porque no es un modelo lingüístico.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline/online: el checkpoint representa un brazo concreto (`mulligan-no-cf`) con crítico DIVL, de modo que puede contrastarse contra variantes IDQL u otras del mismo proyecto con actor idéntico y datos idénticos.
- Reproducción de experimentos de investigación: las configuraciones de entrenamiento publicadas permiten retrainar cada semilla y verificar la reproducibilidad de los resultados de la ronda R3.
- Estudio de la varianza entre semillas: al incluir cinco semillas, sirve para estimar la dispersión de la tasa de éxito en una tarea con contacto físico, donde la varianza suele ser alta.
- Voigt como política base en jerarquías de RL: al tener el actor congelado y un crítico entrenado, puede usarse como evaluador de valor para filtrar o ponderar trayectorias en rondas posteriores de DAgger.
- Análisis de robustez del crítico DIVL: permite inspeccionar distribuciones de valor y extrapolación fuera de la distribución de entrenamiento en la tarea `sim-square-narrow`.
- Benchmark interno de infraestructura de simulación: al tratarse de un agente state-based libre de cargas de visión, se puede usar para medir throughput de simulación y pasos por segundo sin confundir el coste del encoder perceptivo.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla de estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`), con 8000 rollouts por semilla (N=32 por semilla en la rejilla):

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 7466/8000 | 93,33 % |
| seed-2 | 32 | 7560/8000 | 94,50 % |
| seed-3 | 32 | 7569/8000 | 94,61 % |
| seed-4 | 32 | 7620/8000 | 95,25 % |
| seed-5 | 32 | 7684/8000 | 96,05 % |

Tasa media aproximada: 94,75 %. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparaciones formales frente a otros brazos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información publicada. El repositorio pesa 1,4 GB, lo que sugiere un modelo de tamaño moderado, pero el tamaño exacto de los parámetros no se indica.
- GPU recomendadas: no disponibles. Al ser un agente state-based con actor de difusión, la inferencia consume mucho menos que un modelo de lenguaje de tamaño comparable y cabe con alta probabilidad en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: no se publica soporte explícito para vLLM, llama.cpp, Ollama ni TGI; al tratarse de un agente de robótica, el despliegue es mediante inferencia directa de PyTorch sobre `policy.pt`, cargado en un entorno de confianza (los `.pt` son pickles de PyTorch).
- Latencia y throughput estimados: no disponibles. El coste dominante en producción será el del simulador o del controlador robótico, no el de la política.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r03-mining-no-cf-divl` | No disponible | No aplica | 93,3-96,1 % de éxito (media ~94,75 %) | MIT | Hugging Face, 5 semillas |
| `sim-square-narrow-r03-mulligan-no-cf-idql` | No disponible | No aplica | No disponible | MIT | Hugging Face (origen del actor) |
| Otros brazos de la ronda R3 de Mulligan | No disponible | No aplica | No disponible | MIT | Parcialmente en la organización `mulligan` |

No se dispone de comparativas cuantitativas frente a otros brazos R3 ni frente a trabajos externos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos de datos; el agente se entrenó en una tarea de simulación específica y no debe asumirse su generalización a otras tareas ni a entornos reales sin validación.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el crítico puede sobreestimar valores fuera de la distribución de entrenamiento, lo que puede inducir políticas inestables si se usa como guía en bucle cerrado.
- Limitaciones de tarea: el modelo está restringido a `sim-square-narrow` y al brazo `mulligan-no-cf`; no se documenta su funcionamiento en otras variantes de la campaña.
- Restricciones de licencia: MIT permite uso comercial con atribución y aviso de licencia; no se han identificado restricciones adicionales.
- Carga segura: los archivos `.pt` son pickles de PyTorch y solo deben cargarse en un entorno de confianza; la integridad por archivo está documentada con SHA-256 en `release.json`.
- Reproducibilidad: los resultados provienen de una rejilla de estados iniciales concreta y varían entre semillas (93,33 %-96,05 %); conviene reportar media y dispersión, no una sola semilla.
- Estado del despliegue: el proyecto está orientado a investigación (0 descargas, 0 likes en el momento de la consulta) y no hay garantías de soporte ni de mantenimiento.
- No se publican pesos en 8 bits, 4 bits ni formatos ONNX/TorchScript; la conversión queda a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mining-no-cf-divl
- Actor base (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-cf-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Repositorio de código: https://github.com/ankile/mulligan
- Página del proyecto: https://mulligan.page
- Arena de evaluación: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan-no-cf
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
