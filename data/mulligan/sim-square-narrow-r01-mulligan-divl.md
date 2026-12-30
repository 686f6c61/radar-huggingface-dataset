# mulligan/sim-square-narrow-r01-mulligan-divl

## Resumen

`mulligan/sim-square-narrow-r01-mulligan-divl` es un agente robótico basado en estado (state-based) publicado por el proyecto Mulligan, orientado a la tarea `sim-square-narrow` de manipulación en simulación. No es un modelo de lenguaje: se trata de una política de control que combina un actor de difusión congelado (heredado del modelo `sim-square-narrow-r01-mulligan-idql`) con un crítico distribucional DIVL, almacenados en `policy.pt` y `stats.json`. El repositorio incluye cinco checkpoints, uno por semilla (seed-1 a seed-5), todos en el paso de entrenamiento 150001.

El modelo resuelve el problema de aprender políticas de manipulación robótica robustas en tareas de precisión (encajar un cuadrado en un hueco estrecho) mediante aprendizaje por refuerzo offline/online combinado con datos de teleoperación y DAgger. Su relevancia radica en la reproducibilidad: cada checkpoint tiene su configuración de ejecución en el repositorio de código y una evaluación en rejilla de estados iniciales mantenidos fuera del entrenamiento, con éxito en torno al 92-95% de 8000 episodios por semilla.

La arquitectura concreta (número de capas, dimensión de estado y acción, tipo exacto de red de difusión) no está detallada en la model card; únicamente se indica que el actor es de difusión y que el crítico es distribucional DIVL. El tamaño del repositorio es de 1.4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente state-based con actor de difusión congelado y crítico distribucional DIVL |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, sin ventana de contexto de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`, `stats.json`); SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El agente emplea un actor de difusión (diffusion policy) congelado, tomado del modelo `sim-square-narrow-r01-mulligan-idql`, junto con un crítico distribucional DIVL (Distributional Implicit Value Learning, según la nomenclatura del proyecto). El entrenamiento corresponde a la ronda de modelo R1, brazo `mulligan`, celda de campaña `square_narrow_r1_mulligan_with_cf_human_only`, con cinco semillas independientes (1 a 5) y un paso total de 150001. Las configuraciones de cada semilla están en `release/run-configs/` del repositorio de código de Mulligan y permiten retrenar cada checkpoint.

Los datos de entrenamiento son tres datasets publicados en la organización `mulligan`: `sim-square-narrow-c00-teleop-sobol` (teleoperación), `sim-square-narrow-c01-dagger-mulligan` (agregación de datos DAgger) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de política con muestreo Sobol). No se indican en la información disponible el número de transiciones, la composición exacta del dataset ni el uso de RLHF o DPO (no aplicables a un agente robótico).

## Capacidades

- Control robótico state-based para la tarea `sim-square-narrow` en simulación.
- Política de manipulación entrenada con teleoperación, DAgger y rollouts de política.
- Checkpoints reproducibles por semilla (cinco semillas independientes).
- Evaluación sistemática sobre rejilla de estados iniciales held-out mediante el dataset `sim-square-narrow-r00-r03-eval`.
- Crítico distribucional DIVL para estimación de valor, con el actor de difusión congelado.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes conversacionales, visión ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de manipulación en simulación: cargar `policy.pt` de cada semilla y ejecutar rollouts sobre la rejilla de estados iniciales de `sim-square-narrow-r00-r03-eval` para reproducir las tasas de éxito reportadas.
- Baseline para comparativas de algoritmos de RL: el brazo `mulligan` con crítico DIVL sirve como referencia frente a otras celdas de la campaña `square_narrow_r1_mulligan_with_cf_human_only` en Policy Arena.
- Investigación en DAgger y aprendizaje por refuerzo offline: el modelo permite estudiar el efecto de combinar teleoperación con agregación de datos y rollouts de política.
- Validación de pipelines de entrenamiento reproducible: las configuraciones en `release/run-configs/` permiten retrenar cada semilla y verificar los resultados con los hashes SHA-256 de `release.json`.
- Estudio de estabilidad entre semillas: con cinco checkpoints y sus evaluaciones (7577/8000, 7379/8000, 7405/8000, 7473/8000 y 7576/8000) se puede medir la varianza del método DIVL.
- Simulación de precisión en tareas de encaje (peg-in-hole): la tarea `sim-square-narrow` es un banco de pruebas para políticas de ensamblaje estrecho antes de transferir a hardware real.

## Benchmarks y rendimiento

Evaluaciones sobre rejilla de estados iniciales held-out del dataset `sim-square-narrow-r00-r03-eval`:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 7577/8000 | 94,71% |
| seed-2 | 32 | 7379/8000 | 92,24% |
| seed-3 | 32 | 7405/8000 | 92,56% |
| seed-4 | 32 | 7473/8000 | 93,41% |
| seed-5 | 32 | 7576/8000 | 94,70% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a este tipo de modelo. La comparativa con otras celdas de la campaña está publicada en Policy Arena, pero los datos concretos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1.4 GB (cinco checkpoints más `stats.json`), por lo que un único checkpoint debería ser sustancialmente menor, pero no se detalla su tamaño.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño del repositorio es plausible que un checkpoint individual quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: carga mediante PyTorch (`policy.pt` como pickle de PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un agente de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r01-mulligan-divl` (este) | Agente state-based, actor difusión + crítico DIVL | sim-square-narrow | no disponible | no disponible | MIT | Hugging Face |
| `mulligan/sim-square-narrow-r01-mulligan-idql` | Agente con actor de difusión (origen del actor congelado) | sim-square-narrow | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otras celdas de la campaña `square_narrow_r1_mulligan_with_cf_human_only` | Agentes de RL | sim-square-narrow | no disponible | no disponible | no disponible | Policy Arena |

No se dispone de datos detallados de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un agente específico para la tarea `sim-square-narrow` en simulación; no generaliza a otras tareas ni a control en hardware real sin validación adicional.
- No es un modelo de lenguaje ni multimodal: no admite prompts de texto, tool calling, visión ni capacidades conversacionales.
- Los archivos `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza, según advierte el propio autor.
- Los resultados de éxito (92-95%) provienen de una rejilla de estados iniciales concreta (N=32 por semilla); no hay datos de robustez fuera de esa distribución.
- Licencia MIT: permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento, cuyas licencias no están indicadas.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma por no ser un modelo de lenguaje; estas categorías no son aplicables.
- La arquitectura y el tamaño exacto de la red no están documentados en la model card, lo que dificulta estimar requisitos de cómputo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-divl
- Página del proyecto Mulligan: https://mulligan.page
- Paper (arXiv): https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Modelo origen del actor congelado: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-idql
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
