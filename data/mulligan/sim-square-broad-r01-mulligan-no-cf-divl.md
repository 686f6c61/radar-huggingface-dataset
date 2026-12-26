# mulligan/sim-square-broad-r01-mulligan-no-cf-divl

## Resumen

`sim-square-broad-r01-mulligan-no-cf-divl` es un agente robótico basado en estado (state-based) publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). Se trata de una política entrenada para la tarea de simulación `sim-square-broad`, no de un modelo de lenguaje: el artefacto principal son pesos de un actor difusor congelado (`policy.pt`) acompañados de un crítico distribucional DIVL (`stats.json`), empaquetados por semilla en cinco carpetas (`seed-1` a `seed-5`).

El modelo resuelve el problema de aprendizaje por refuerzo offline/online desde datos de demostración y rollouts en un entorno simulado de robótica (manipulación de una pieza cuadrada sobre un tablero amplio). Es relevante ahora porque forma parte de un barrido sistemático de rondas (R0, R1, R3) con múltiples brazos experimentales (`mulligan-no-cf`, `idql`, `sobol`) que se evalúan de forma reproducible sobre una rejilla fija de estados iniciales mantenidos fuera de entrenamiento, lo que permite comparar métodos de forma controlada.

El repositorio ocupa 1,4 GB, cubre 5 semillas independientes y se entrenó hasta el paso 250001. La licencia es MIT. No hay información pública sobre idiomas, arquitectura en detalle ni número de parámetros en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor difusor congelado y crítico distribucional DIVL (no disponible el detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje, no hay ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `policy.pt` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), más `stats.json` y `release.json` con hashes SHA-256 |
| Tarea | sim-square-broad |
| Ronda de modelo | R1 |
| Brazo experimental | mulligan-no-cf |
| Celda de campaña | `square_broad_r1_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente es de tipo basado en estado (observaciones del entorno, no imágenes ni texto) y reutiliza el actor difusor congelado del modelo padre `sim-square-broad-r01-mulligan-no-cf-idql`. Sobre ese actor se entrena un crítico distribucional DIVL, cuyo estado se serializa en `stats.json`. Cada una de las cinco semillas tiene su propio checkpoint y su configuración de entrenamiento, referenciada en `release/run-configs/sim-square-broad-r01-mulligan-no-cf-divl__seed-N.json` dentro del repositorio de código de Mulligan.

El entrenamiento se realizó con tres componentes de datos: teleoperación con diseño Sobol (`sim-square-broad-c00-teleop-sobol`), datos DAgger del brazo `mulligan-no-cf` (`sim-square-broad-c01-dagger-mulligan-no-cf`) y rollouts de política con Sobol (`sim-square-broad-c01-sobol-policy-rollouts`). La campaña `square_broad_r1_mulligan_no_cf_human_only` indica que el brazo se entrenó con datos humanos únicamente en esta celda. No se dispone de información sobre número de tokens, número exacto de transiciones, función de pérdida concreta, ni si hubo RLHF/DPO (no aplica, al ser un agente de RL robótico). La innovación técnica destacable es la combinación de un actor difusor congelado con un crítico distribucional DIVL y la evaluación sobre rejilla fija de estados iniciales held-out para comparar métodos de forma controlada.

## Capacidades

- Política de control robótico en el entorno simulado `sim-square-broad`: genera acciones de manipulación a partir del estado del entorno.
- Control guiado por crítico distribuciónal (DIVL): el crítico permite estimar la distribución de retorno para seleccionar o filtrar acciones.
- Actor difusor congelado: la política de acción procede de un modelo generativo difusor preentrenado en el modelo padre `idql`.
- Evaluación reproducible en rejilla held-out de 32 estados iniciales por semilla.
- Reproducibilidad completa: configuraciones de entrenamiento en el repositorio de código y hashes SHA-256 en `release.json`.
- Multi-seed: cinco checkpoints independientes para medir varianza entre semillas.
- No soporta tool calling ni function calling.
- No soporta agentes conversacionales ni razonamiento multi-paso en texto.
- No es multilingüe ni tiene capacidad de visión, audio o generación de texto.

## Casos de uso

- Investigación comparativa de métodos de RL offline: el modelo sirve como brazo `mulligan-no-cf` dentro del barrido `sim-square-broad`, evaluado sobre la misma rejilla held-out que `idql` y `sobol` para medir el efecto del crítico DIVL frente a otras variantes.
- Punto de partida para DAgger iterativo: los rollouts de esta política alimentan el dataset `sim-square-broad-c01-dagger-mulligan-no-cf`, de modo que el modelo se usa como generador de datos para la siguiente ronda.
- Reproducción de experimentos: con las configuraciones `release/run-configs/...` y los hashes de `release.json` se puede retrenar cada semilla y verificar coincidencia bit a bit del artefacto.
- Simulación de manipulación de piezas cuadradas en tablero amplio: el agente puede ejecutarse en el simulador para probar políticas de recogida y colocación en entornos sintéticos antes de transferir a hardware.
- Estudio de varianza entre semillas: las cinco carpetas (`seed-1` a `seed-5`) permiten cuantificar cuánto varía el éxito (rango observado 19975–21354 sobre 30000 rollouts) entre inicializaciones.
- Evaluación de currículo: la campaña `human_only` permite comparar el rendimiento con datos exclusivamente humanos frente a campañas con datos DAgger o rollouts, útil para decidir cuánto dato no-humano compensa el coste de recolección.
- Análisis de sensibilidad del crítico: al separar `policy.pt` y `stats.json`, se puede sustituir o recalibrar el crítico sin reentrenar el actor, útil para estudiar estabilidad del control.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son las evaluaciones sobre la rejilla held-out `sim-square-broad-r00-r03-eval`, con 32 estados iniciales por semilla y 30000 rollouts por semilla:

| Dataset | Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| `sim-square-broad-r00-r03-eval` | seed-1 | 32 | 21201/30000 | 70,67 % |
| `sim-square-broad-r00-r03-eval` | seed-2 | 32 | 21354/30000 | 71,18 % |
| `sim-square-broad-r00-r03-eval` | seed-3 | 32 | 19975/30000 | 66,58 % |
| `sim-square-broad-r00-r03-eval` | seed-4 | 32 | 20804/30000 | 69,35 % |
| `sim-square-broad-r00-r03-eval` | seed-5 | 32 | 21251/30000 | 70,84 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) porque no aplica a este tipo de modelo. Tampoco se ofrecen en la model card las cifras de los brazos comparables (`idql`, `sobol`), solo el enlace a la evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio completo ocupa 1,4 GB, lo que da un orden de magnitud para cargar el actor y el crítico en memoria, pero no se publica el tamaño por semilla ni la precisión exacta de los pesos.
- GPU recomendadas: no disponible. Al ser un agente de control robótico en simulación, el cuello de botella habitual está en el simulador, no en el modelo; la model card no especifica GPU de referencia.
- Cabe en GPU de consumo: no hay datos explícitos, pero el tamaño del artefacto (1,4 GB para cinco semillas) sugiere que un único checkpoint puede cargarse en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; sin embargo, no está confirmado por el autor.
- Opciones de despliegue: los pesos son PyTorch pickles (`.pt`), por lo que la inferencia se hace con PyTorch. El repositorio de código de Mulligan contiene las recetas de entrenamiento. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica al ser un agente de RL, no un LLM).
- Latencia y throughput: no disponibles. No se publican cifras de tiempo por paso ni de pasos por segundo en el simulador.

## Comparativa con modelos similares

| Modelo | Tipo | Ronda | Brazo | Éxitos sobre 30000 (por semilla) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-broad-r01-mulligan-no-cf-divl` (este) | Actor difusor congelado + crítico DIVL | R1 | mulligan-no-cf | 21201 / 21354 / 19975 / 20804 / 21251 | MIT | Hugging Face |
| `sim-square-broad-r01-mulligan-no-cf-idql` | Actor difusor congelado + crítico IDQL (modelo padre del actor) | R1 | mulligan-no-cf | no disponible | no disponible en la ficha | Hugging Face (enlazado en la model card) |
| Otros brazos de la campaña `sim-square-broad` (p. ej. `sobol-policy-rollouts`) | Políticas entrenadas con Sobol | no disponible | sobol | no disponible | no disponible en la ficha | Datasets en la organización `mulligan` |

La model card no incluye cifras de los brazos comparables, solo el enlace a `sim-square-broad-r00-r03-eval` donde se pueden consultar. No se dispone de otros agentes publicados con los que comparar directamente en la información proporcionada.

## Limitaciones y advertencias

- Entorno único: el modelo está entrenado específicamente para `sim-square-broad`; no se ha evaluado su transferencia a otras tareas ni a hardware real.
- Riesgo de sobreajuste al simulador: al entrenarse sobre rollouts sintéticos (teleoperación Sobol, DAgger y rollouts Sobol), el rendimiento en el simulador (66–71 % de éxito) no garantiza comportamiento equivalente en el mundo físico.
- Sesgos de los datos de teleoperación: el brazo `human_only` de la celda `square_broad_r1_mulligan_no_cf_human_only` depende de la distribución de los operarios humanos; sesgos de estilo de teleoperación pueden heredarse en la política.
- Variabilidad entre semillas: la tasa de éxito oscila entre 66,58 % (seed-3) y 71,18 % (seed-2), una horquilla de más de cuatro puntos; conviene reportar el rango, no solo la media.
- Riesgo de alucinación: no aplica en el sentido de texto; sí existe riesgo de acciones fuera de distribución cuando la observación se aleja de la rejilla held-out.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero el aviso de la model card advierte de que los `.pt` son PyTorch pickles y deben cargarse solo en entornos de confianza. No se especifican restricciones adicionales de uso ni de redistribución.
- Caveat de producción: el código y las configuraciones viven en el repositorio externo (`github.com/ankile/mulligan`); sin ese código no se puede reproducir el entrenamiento ni la evaluación, y la ficha no incluye el detalle de la arquitectura ni el número de parámetros.
- Caveat sobre los datos: el paquete `release.json` contiene los hashes, pero la model card no documenta el formato exacto de `policy.pt` ni de `stats.json`; se debe inspeccionar el código de Mulligan para consumirlos.
- Tamaño del repo: 1,4 GB para cinco semillas, lo que exige planificar el almacenamiento si se descarga completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-no-cf-divl
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-no-cf-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset teleoperación Sobol: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset rollouts de política Sobol: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
