# mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-divl

## Resumen

`mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-divl` es un agente de control robótico basado en estado, no un modelo de lenguaje. Forma parte del proyecto Mulligan, una infraestructura de experimentación en aprendizaje por refuerzo para robótica que organiza los entrenamientos en rondas y brazos (arms) comparables dentro de una misma celda de campaña. Este checkpoint concreto corresponde a la ronda R3 de la tarea `sim-square-narrow`, un entorno de simulación en el que un manipulador debe desplazar un objeto a través de un paso estrecho.

El modelo combina un actor de difusión congelado, heredado del checkpoint previo `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql`, con un crítico DIVL (distributional implicit value learning) entrenado en esta ronda. Se publican cinco semillas independientes (seed-1 a seed-5), cada una con su propio `policy.pt` y `stats.json`, entrenadas hasta el paso 150001. El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT.

Su relevancia es acotada pero clara para quien investiga en imitation learning y RL aplicado a robótica: ofrece checkpoints reproducibles con configuraciones de ejecución publicadas, evaluación sobre una rejilla de estados iniciales retenidos y datos de entrenamiento trazables. No es un modelo de propósito general ni compite con LLMs: es una pieza de un pipeline de experimentación científica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión (congelado) + crítico DIVL distributional |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (agente de control basado en estado, no secuencial) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`.pt`), más `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El agente sigue un esquema actor-crítico. El actor es un modelo de difusión que genera acciones y que permanece congelado en esta ronda, procedente del checkpoint `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql`. Sobre él se entrena un crítico DIVL de naturaleza distributional, que estima la distribución del retorno en lugar de un valor escalar. El entrenamiento se detiene en el paso 150001 y se replica con cinco semillas (1 a 5), cada una con su configuración de ejecución registrada en `release/run-configs/`.

Los datos de entrenamiento provienen de seis conjuntos del proyecto: teleoperación con SOBOL (`c00-teleop-sobol`), datos DAgger de las campañas c01, c02 y c03, y rollouts de política de las campañas c01 y c02. El brazo se denomina `mulligan-no-c03-rollouts`, lo que indica que deliberadamente excluye los rollouts de la campaña c03 del entrenamiento, una decisión de ablación para medir el efecto de esa fuente de datos. No se especifican en la información disponible el número de tokens ni la composición exacta del dataset más allá de los nombres de las campañas.

## Capacidades

- Control robótico en el entorno simulado `sim-square-narrow`: el agente recibe observaciones de estado y emite acciones para completar la tarea de atravesar un paso estrecho.
- Política de difusión para generación de acciones multimodales, adecuada para tareas de manipulación con múltiples soluciones válidas.
- Estimación de valor distributional mediante el crítico DIVL, útil para análisis de incertidumbre y para entrenamiento posterior.
- Reproducibilidad por semilla: cinco checkpoints independientes permiten estudiar la varianza entre ejecuciones.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, visión ni audio.
- No tiene capacidades multilingües: no procesa texto.

## Casos de uso

- Investigación en imitation learning: usar los cinco checkpoints como línea base reproducible para comparar nuevas variantes de DAgger o de críticos distributionales sobre la misma tarea.
- Ablación de fuentes de datos: el brazo `no-c03-rollouts` permite medir el impacto de excluir los rollouts de la campaña c03, comparándolo con el brazo completo de la misma ronda.
- Evaluación estandarizada en robótica simulada: la rejilla de estados iniciales retenidos y los resultados por rollout en el dataset de evaluación permiten replicar el protocolo de medida.
- Estudio de estabilidad entre semillas: con cinco semillas y sus tasas de éxito (entre 7652/8000 y 7841/8000) se puede analizar la varianza del entrenamiento.
- Punto de partida para fine-tuning: el actor congelado y el crítico DIVL pueden servir como inicialización para nuevas rondas de entrenamiento en la misma celda de campaña.
- Docencia y divulgación: un ejemplo completo y ligero (1,4 GB) de pipeline actor-crítico con datos, configuraciones y evaluación publicados de forma abierta.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales retenidos, 32 episodios por semilla y 8000 rollouts por semilla según la model card:

| Semilla | N (estados iniciales) | Éxitos |
|---|---|---|
| seed-1 | 32 | 7724/8000 |
| seed-2 | 32 | 7680/8000 |
| seed-3 | 32 | 7652/8000 |
| seed-4 | 32 | 7841/8000 |
| seed-5 | 32 | 7699/8000 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (1,4 GB) incluye cinco checkpoints, por lo que cada uno individual es sustancialmente menor.
- GPU recomendadas: no especificadas por el autor; al tratarse de un agente de control con actor de difusión, una GPU de gama media es suficiente en la práctica, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no se confirma en la información disponible.
- Opciones de despliegue: carga directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (R3, no-c03-rollouts, DIVL) | Actor de difusión + crítico DIVL | sim-square-narrow | 5 | MIT | Hugging Face |
| sim-square-narrow-r03-mulligan-no-c03-rollouts-idql | Actor de difusión + crítico IDQL | sim-square-narrow | no disponible | MIT | Hugging Face |
| Brazos R3 de la misma celda de campaña | Variantes de crítico y datos | sim-square-narrow | variable | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Especialización extrema: solo funciona en la tarea `sim-square-narrow`; no es transferible a otros entornos sin reentrenamiento.
- Sesgos conocidos: no documentados; al entrenarse con teleoperación humana y DAgger, puede heredar sesgos de las trayectorias de los operadores.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el crítico DIVL puede sobreestimar el valor en estados fuera de distribución.
- Limitaciones de idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: MIT permite uso comercial, pero los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Caveat de producción: los checkpoints están pensados para experimentación en simulación; no hay evidencia de validación en hardware real.
- El brazo excluye los rollouts de c03 por diseño, lo que limita su comparabilidad directa con brazos que sí los incluyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-divl
- Checkpoint del actor congelado: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-c03-rollouts-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset c00 teleop SOBOL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset c01 DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset c01 rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset c02 DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Dataset c02 rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset c03 DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
