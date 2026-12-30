# mulligan/sim-square-narrow-r02-mulligan-no-cf-divl

## Resumen

`sim-square-narrow-r02-mulligan-no-cf-divl` es un agente robótico basado en estado (state-based) publicado por el proyecto Mulligan, asociado al artículo arXiv:2610.05882. No es un modelo de lenguaje: es una política de control entrenada para la tarea de simulación `sim-square-narrow`, dentro del brazo experimental `mulligan-no-cf` y de la ronda de modelos R2 del proyecto.

El modelo combina el actor de difusión congelado del modelo padre `sim-square-narrow-r02-mulligan-no-cf-idql` con un crítico de tipo DIVL (distributional value learning) entrenado sobre datos de DAgger y de rollouts de política. Se distribuye en cinco checkpoints (semillas 1 a 5), todos correspondientes al paso de entrenamiento 150001, con ficheros `policy.pt` y `stats.json`.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una política de manipulación robótica en simulación con tasas de éxito documentadas sobre una rejilla de estados iniciales reservada (entre 7445/8000 y 7664/8000 por semilla), con código, configuraciones de entrenamiento y conjuntos de datos públicos en el ecosistema de Mulligan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusión congelado (heredado de `sim-square-narrow-r02-mulligan-no-cf-idql`) y crítico DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `policy.pt`, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) acompañado de `stats.json` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de agente estado-acción del proyecto Mulligan. El actor corresponde a una política de difusión congelada, tomada del modelo `sim-square-narrow-r02-mulligan-no-cf-idql`, mientras que el componente entrenado en esta variante es un crítico DIVL de naturaleza distributional. La inferencia se hace a partir del estado del entorno y los pesos se materializan en `policy.pt` junto con estadísticas de normalización en `stats.json`.

El entrenamiento se realiza en la celda de campaña `square_narrow_r2_mulligan_no_cf_human_only` y alcanza el paso 150001. El conjunto de datos combina teleoperación con cobertura tipo Sobol (`sim-square-narrow-c00-teleop-sobol`), dos rondas de DAgger (`c01` y `c02`) y rollouts de política (`c01` y `c02`), lo que indica un aprendizaje iterativo típico de DAgger con datos humanos y de política. No se documenta en la información disponible el número total de tokens, episodios o transiciones, ni detalles de RLHF o DPO, que no aplican a este tipo de modelo. Cada semilla dispone de su configuración reproducible en `release/run-configs/sim-square-narrow-r02-mulligan-no-cf-divl__seed-{1..5}.json` del repositorio de código.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`, con decisiones basadas en el estado del entorno.
- Política de difusión para generación de acciones (no generación de texto).
- Crítico DIVL para estimación distributional de valor, útil en análisis de retorno y selección de checkpoints.
- Evaluación reproducible sobre una rejilla de estados iniciales reservada (N=32 por semilla).
- Cinco semillas independientes que permiten medir varianza entre entrenamientos.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- **Investigación en aprendizaje por imitación y DAgger**: el modelo sirve como baseline público con datos DAgger y rollouts, útil para comparar variantes de crítico o de recopilación de datos en la misma tarea `sim-square-narrow`.
- **Reproducción de experimentos del artículo arXiv:2610.05882**: las configuraciones de ejecución por semilla permiten reconstruir cada checkpoint y verificar resultados del proyecto Mulligan.
- **Evaluación de robustez entre semillas**: con cinco semillas y rejillas de 8000 rollouts por semilla, es posible estudiar la varianza del rendimiento de la política en torno al ~93-96% de éxito.
- **Generación de datos sintéticos de política**: los rollouts de la política entrenada pueden alimentar rondas adicionales de DAgger, tal como se hizo en las colecciones `c01` y `c02`.
- **Benchmarking de métodos de valor**: al aislar el crítico DIVL con el actor congelado, se puede comparar frente a variantes como IDQL en igualdad de condiciones.
- **Prototipado en simulación de manipulación robótica**: la política puede integrarse en un simulador para validar pipelines de control antes de transferir a entornos físicos, aunque no hay evidencia de transferencia real publicada.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las evaluaciones en la rejilla reservada `sim-square-narrow-r00-r03-eval`, con N=32 estados iniciales por semilla y 8000 rollouts retenidos:

| Semilla | Dataset | N | Exitos |
|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 7664/8000 |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 7445/8000 |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 7541/8000 |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 7557/8000 |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 7577/8000 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 1.4 GB, por lo que cada checkpoint individual (`policy.pt` + `stats.json`) es sustancialmente menor.
- GPU recomendadas: no disponible; al ser una política de difusión de pequeño tamaño, previsiblemente cabe en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: probablemente sí, sin cifras verificadas.
- Opciones de despliegue: inferencia en PyTorch cargando `policy.pt` y `stats.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Critico | Semillas | Licencia | Exitos (rango) |
|---|---|---|---|---|---|---|
| sim-square-narrow-r02-mulligan-no-cf-divl | sim-square-narrow | difusión congelado | DIVL | 5 | MIT | 7445-7664 / 8000 |
| sim-square-narrow-r02-mulligan-no-cf-idql | sim-square-narrow | difusión | IDQL | no disponible | MIT | no disponible |
| Otros brazos de la campaña Mulligan R2 | sim-square-narrow | no disponible | no disponible | no disponible | MIT | no disponible |

La comparativa más directa es frente al modelo padre `sim-square-narrow-r02-mulligan-no-cf-idql`, del que se hereda el actor congelado y que difiere en el tipo de crítico. No se dispone de resultados numéricos de esa variante en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con una mezcla de teleoperación humano-only y rollouts de política, puede heredar sesgos de las demostraciones.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo relevante es la generalización a estados fuera de la distribución de entrenamiento y a la rejilla de evaluación.
- Limitaciones de contexto o idioma: no aplica; el modelo está acotado a la tarea `sim-square-narrow` y a entornos de simulación.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, pero el proyecto no publica evidencia de transferencia a robot físico.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal como advierte la model card.
- Los SHA-256 de todos los ficheros están en `release.json`; conviene verificarlos antes de usar los pesos.
- Existe dispersión de rendimiento entre semillas (7664 frente a 7445 éxitos sobre 8000 rollouts), por lo que conviene reportar media y varianza.
- No se documentan métricas de latencia ni de seguridad en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-no-cf-divl
- Modelo padre (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-no-cf-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Arena de evaluaciones: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset c00-teleop-sobol: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset c01-dagger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset c01-sobol-policy-rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset c02-dagger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset c02-mulligan-policy-rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
