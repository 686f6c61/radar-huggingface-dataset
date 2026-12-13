# mulligan/sim-square-narrow-r02-mining-no-cf-idql

## Resumen

`mulligan/sim-square-narrow-r02-mining-no-cf-idql` es un agente de control robótico basado en estado (*state-based*), no un modelo de lenguaje. Lo publica la organización Mulligan dentro de su plataforma de evaluación de políticas de robótica (Mulligan / Policy Arena) y corresponde a la ronda R2 del brazo `mulligan-no-cf` sobre la tarea de simulación `sim-square-narrow`.

Técnicamente implementa IDQL (Implicit Q-Learning con actor de difusión): un crítico escalar tipo IQL que estima valores Q sin consultar acciones fuera del dataset, y un actor generativo de difusión que modela la distribución de acciones condicionada al estado. El artefacto distribuido es un checkpoint PyTorch (`policy.pt`) más ficheros de normalización (`stats.json`), con cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 150001.

Su relevancia es metodológica más que de producto: forma parte de un experimento comparativo reproducible (teleoperación, DAgger y rollouts de política) sobre una misma tarea, con configuraciones de ejecución publicadas y evaluación en un dataset aparte. No incluye pesos en formato de texto generativo ni capacidades lingüísticas; su uso está acotado a entornos de simulación compatibles con la tarea `sim-square-narrow`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico escalar IQL; agente IDQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) y `stats.json`; `release.json` con SHA-256 por fichero |
| Tarea | `sim-square-narrow` |
| Ronda / brazo | R2 / `mulligan-no-cf` |
| Celda de campaña | `square_narrow_r2_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un crítico Q entrenado con IQL (objetivo de regresión cuantil sobre el valor, sin evaluar acciones no presentes en los datos) y un actor de difusión que genera acciones muestreando un proceso denoising condicionado al estado. La política es puramente *state-based*: consume observaciones del entorno de simulación, no imágenes ni texto, y no dispone de cabecera lingüística.

El entrenamiento combina varias fuentes de datos: teleoperación con SOBOL (`sim-square-narrow-c00-teleop-sobol`), iteraciones DAgger del propio brazo `mulligan-no-cf` (`c01`, `c02`), y rollouts de política (`c01-sobol-policy-rollouts`, `c02-mulligan-policy-rollouts`). Se publican cinco semillas con su configuración de ejecución asociada en `release/run-configs/…__seed-N.json`, lo que permite reproducir cada checkpoint mediante las recetas del repositorio de código de Mulligan. No se detalla en la información disponible el número de transiciones, la composición exacta del dataset ni el uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Control robótico por imitación y refuerzo offline en la tarea `sim-square-narrow` (entorno de simulación).
- Política determinista/estocástica por paso: genera acciones a partir del estado observado.
- Aprendizaje offline a partir de datos mixtos (teleoperación, DAgger, rollouts de política).
- Evaluación comparativa por semillas para medir varianza del entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni planificación simbólica.
- No tiene capacidades multilingües ni de visión.
- No dispone de modo *thinking*, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de RL offline: cargar `policy.pt` y `stats.json` de cada semilla y ejecutar la política en el entorno `sim-square-narrow` para replicar los resultados del brazo `mulligan-no-cf`.
- Comparación de métodos de recogida de datos: usar los checkpoints como referencia frente a variantes con *counterfactual* (cf) u otras rondas, manteniendo la misma tarea y semillas.
- Estudio de estabilidad entre semillas: las cinco carpetas permiten medir la dispersión del rendimiento de IDQL bajo una misma configuración.
- Investigación en aprendizaje por imitación con actor de difusión: sirve como línea base para evaluar cambios en el crítico IQL o en el sampler de difusión.
- Generación de datos sintéticos de política: los rollouts de la política pueden emplearse como datos adicionales en pipelines DAgger, tal como se hizo en las rondas c01 y c02.
- Docencia y formación en RL offline: el par crítico IQL + actor de difusión es un ejemplo compacto y reproducible para explicar IDQL con datos reales de una campaña.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,4 GB y cada checkpoint individual es una fracción de ese tamaño, por lo que es plausible ejecutarlo en GPU de consumo, aunque no se confirma en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del artefacto (checkpoint PyTorch de una política, no un LLM) es esperable que quepa en GPUs de gama media, pero no hay dato oficial.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r02-mining-no-cf-idql` | IDQL (actor de difusión + crítico IQL) | `sim-square-narrow` | 5 | MIT | Hugging Face |
| Otras rondas del mismo brazo (`r00`, `r03`) | IDQL / variantes de la campaña | `sim-square-narrow` | no disponible | MIT (presumible) | Referenciadas en `sim-square-narrow-r00-r03-eval` |
| Variantes con *counterfactual* (`cf`) del brazo Mulligan | IDQL con datos contrafactuales | `sim-square-narrow` | no disponible | MIT (presumible) | Organización `mulligan` en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-narrow`); no es generalizable a otros entornos sin reentrenamiento.
- Sin capacidades de lenguaje, visión ni audio: no debe evaluarse como un LLM.
- No se han publicado métricas de rendimiento ni comparativas cuantitativas en la información disponible.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza (advertencia explícita del autor).
- Riesgo de sobreajuste a la distribución de datos de teleoperación y DAgger; el comportamiento fuera de esa distribución no está caracterizado.
- No se documentan sesgos, pero al ser una política entrenada con datos humanos de teleoperación hereda las limitaciones de esas demostraciones.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los datasets asociados antes de redistribuir derivados.
- No se especifican requisitos de versión de PyTorch ni dependencias exactas; la reproducibilidad depende de las recetas del repositorio de código de Mulligan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mining-no-cf-idql
- Plataforma Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset teleoperación SOBOL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset rollouts de política c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset rollouts de política c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset de evaluación r00-r03: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
