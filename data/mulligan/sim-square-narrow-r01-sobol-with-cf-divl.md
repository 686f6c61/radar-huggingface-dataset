# mulligan/sim-square-narrow-r01-sobol-with-cf-divl

## Resumen

sim-square-narrow-r01-sobol-with-cf-divl es un agente robótico basado en estado (state-based) publicado por el usuario mulligan dentro del proyecto Mulligan, un marco de investigación sobre aprendizaje por refuerzo para manipulación robótica simulada (arXiv:2610.05882). El modelo resuelve la tarea de sim-square-narrow, un escenario de simulación en el que un agente debe manipular objetos en un espacio estrecho, y forma parte de una campaña sistemática con múltiples rondas (R1), brazos de entrenamiento (sobol-with-cf) y semillas.

Técnicamente, el agente combina un actor de difusión congelado heredado del modelo padre sim-square-narrow-r01-sobol-with-cf-idql y un crítico distribucional DIVL (Distributional Implicit Value Learning). El paquete incluye los pesos del actor (`policy.pt`) y las estadísticas de normalización (`stats.json`), distribuidos en cinco carpetas (seed-1 a seed-5) correspondientes a cinco semillas de entrenamiento independientes, todas evaluadas en el paso 150.001.

Su relevancia radica en que forma parte de un esfuerzo reproducible y abierto (licencia MIT, configuraciones de ejecución públicas y conjuntos de datos de evaluación enlazados) para estudiar la estabilidad y el rendimiento de métodos de RL offline/online con críticos distribucionales en tareas de control robótico. No es un modelo de lenguaje: es un checkpoint de política para robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado del padre) y crítico distribucional DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente basado en estado, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (pickle de PyTorch) y `stats.json`; metadatos SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente de control para robótica simulado basado en observaciones de estado (no en píxeles). La política combina un actor de difusión congelado, tomado del checkpoint padre sim-square-narrow-r01-sobol-with-cf-idql, con un crítico distribucional entrenado mediante DIVL (Distributional Implicit Value Learning). El entrenamiento se realizó durante 150.001 pasos en la celda de campaña `square_narrow_r1_sobol_with_cf_human_only`, con cinco semillas (seed-1 a seed-5) y configuraciones de ejecución documentadas en el repositorio de código de Mulligan.

Los datos de entrenamiento provienen de tres conjuntos: sim-square-narrow-c00-teleop-sobol (demostraciones de teleoperación), sim-square-narrow-c01-dagger-sobol-with-cf (datos incrementales con DAgger y counterfactuals) y sim-square-narrow-c01-sobol-policy-rollouts (rollouts de la política). El enfoque "sobol-with-cf" indica el uso de muestreo de Sobol y datos contrafactuales (counterfactuals) en el proceso de mejora de la política.

## Capacidades

- Control robótico en simulación para la tarea sim-square-narrow (manipulación en espacio estrecho).
- Política basada en estado: toma observaciones del estado del entorno y produce acciones de control.
- Crítico distribucional DIVL para estimación de valor con incertidumbre.
- No es un modelo de lenguaje: no genera texto, código ni razonamiento simbólico.
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Evaluación de algoritmos de RL en robótica simulada: el checkpoint sirve como referencia reproducible para comparar métodos de crítico distribucional frente a baselines en la tarea sim-square-narrow.
- Reproducción de experimentos: con las configuraciones de ejecución públicas y las cinco semillas, un investigador puede replicar los resultados y medir varianza entre semillas.
- Estudio de estabilidad de políticas de difusión congeladas: permite analizar cómo un actor congelado responde cuando se mejora únicamente el crítico.
- Generación de datos de rollouts: la política puede desplegarse en el simulador para producir trayectorias adicionales que alimenten pipelines de aprendizaje por imitación o DAgger.
- Benchmarking de robustez ante condiciones iniciales: la evaluación sobre una rejilla de estados iniciales held-out permite medir la tasa de éxito frente a perturbaciones.
- Investigación en aprendizaje por refuerzo offline/online: los datos de teleoperación, DAgger y rollouts enlazados facilitan experimentos de ablación sobre composición de datasets.
- Integración en marcos de simulación robótica: al ser un agente basado en estado con pesos PyTorch, puede cargarse en entornos de simulación compatibles con el código de Mulligan.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales held-out del conjunto sim-square-narrow-r00-r03-eval (N=32 por carpeta):

| Semilla | N | Éxitos |
|---|---|---|
| seed-1 | 32 | 7161/8000 |
| seed-2 | 32 | 7431/8000 |
| seed-3 | 32 | 7347/8000 |
| seed-4 | 32 | 7257/8000 |
| seed-5 | 32 | 7398/8000 |

La tasa de éxito agregada ronda el 89,5 %–92,9 % según la semilla. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,4 GB e incluye cinco checkpoints (`seed-1` a `seed-5`), por lo que el tamaño por semilla es de aproximadamente 280 MB.
- Es un agente basado en estado con actor de difusión y crítico; la inferencia es ligera en comparación con modelos de lenguaje y puede ejecutarse en CPU o en GPU consumer (VRAM estimada no disponible en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, pero no se confirma.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en el entorno de simulación de Mulligan; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

El modelo padre es el único comparable directo mencionado en la información disponible:

| Modelo | Relación | Licencia | Disponibilidad |
|---|---|---|---|
| sim-square-narrow-r01-sobol-with-cf-idql | Actor congelado heredado por este modelo | MIT (según el proyecto) | Hugging Face (organización mulligan) |
| sim-square-narrow-r01-sobol-with-cf-divl (este) | Actor congelado + crítico DIVL | MIT | Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un agente específico para una única tarea simulada (sim-square-narrow); no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código ni razonamiento simbólico.
- Los `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza por riesgo de ejecución arbitraria.
- La información sobre arquitectura interna, número de parámetros y requisitos de hardware es escasa; no se han publicado estos datos en la model card.
- Aunque la licencia es MIT, el uso en producción robótica real exigiría validación adicional fuera del ámbito simulado.
- Los resultados de evaluación proceden de una rejilla concreta de estados iniciales; el rendimiento en otras distribuciones de condiciones iniciales no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-with-cf-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-with-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-with-cf
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
