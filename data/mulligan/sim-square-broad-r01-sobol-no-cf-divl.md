# mulligan/sim-square-broad-r01-sobol-no-cf-divl

## Resumen

`sim-square-broad-r01-sobol-no-cf-divl` es un agente de control robotico basado en estado (state-based), no un modelo de lenguaje. Lo publica el proyecto Mulligan, una plataforma de entrenamiento y evaluacion de politicas de robotica en simulacion, y forma parte de una campana experimental sobre la tarea `sim-square-broad`. El modelo combina un actor de difusion congelado, heredado del checkpoint `sim-square-broad-r01-sobol-no-cf-idql`, con un critico DIVL (Distributional Implicit Value Learning) entrenado en esta ronda, y se distribuye como pesos PyTorch (`policy.pt`) mas un fichero de estadisticas de normalizacion (`stats.json`).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, pensado para reproducir experimentos de aprendizaje por refuerzo con datos humanos y DAgger, no para despliegue de producto. El repositorio ocupa 1,4 GB y contiene cinco semillas independientes, cada una con su propio checkpoint entrenado hasta el paso 250001.

No hay informacion sobre arquitectura interna del actor (numero de capas, dimensiones, tipo de red), numero de parametros, ventana de contexto ni idiomas: al ser un agente de robotica, estos campos no aplican en el sentido habitual de un LLM, y la model card no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de `sim-square-broad-r01-sobol-no-cf-idql`) mas critico DIVL distributional; agente state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante, sin variantes GGUF/INT) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) mas `stats.json`; checksums SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El agente sigue un esquema actor-critico. El actor es un modelo de difusion congelado que proviene del checkpoint de la ronda anterior `sim-square-broad-r01-sobol-no-cf-idql`; en esta ronda R1 solo se entrena el critico, que es de tipo DIVL (distributional, con aprendizaje de valor implicito). El prefijo `sobol-no-cf` indica que la campana usa secuencias Sobol para el muestreo de estados iniciales y que no emplea curriculum filtering; `divl` identifica la variante de critico. La celda de campana asociada es `square_broad_r1_sobol_no_cf_human_only`.

El entrenamiento se realizo hasta el paso 250001 y se replico con cinco semillas (1 a 5), cada una en su propia carpeta y con su fichero de configuracion de ejecucion (`release/run-configs/...__seed-N.json`). Los datos proceden de tres conjuntos: teleoperacion Sobol (`sim-square-broad-c00-teleop-sobol`), DAgger Sobol sin curriculum filtering (`sim-square-broad-c01-dagger-sobol-no-cf`) y rollouts de politica (`sim-square-broad-c01-sobol-policy-rollouts`). No se detalla el numero de transiciones, la composicion exacta del dataset ni si hubo etapas adicionales de ajuste.

## Capacidades

- Control de robotica en simulacion para la tarea `sim-square-broad`, con observaciones de estado (no vision ni lenguaje).
- Politica de accion multimodal derivada del actor de difusion, adecuada para tareas con multiples soluciones validas.
- Estimacion de valor distributional mediante el critico DIVL, util para analisis de retorno esperado y varianza.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuracion registrada.
- Evaluacion estandarizada sobre una rejilla de estados iniciales held-out.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Reproduccion de experimentos de RL: cargar cada `seed-N/policy.pt` con su `stats.json` y repetir la evaluacion sobre la rejilla held-out para verificar las tasas de exito publicadas.
- Linea base para ablaciones de critico: comparar el critico DIVL frente al IDQL del checkpoint padre manteniendo el actor congelado, aislando el efecto del critico.
- Investigacion en aprendizaje por refuerzo offline con datos humanos: usar los datasets de teleoperacion y DAgger como referencia para estudiar la mezcla de datos humanos y rollouts de politica.
- Analisis de varianza entre semillas: las cinco semillas permiten medir la dispersion del rendimiento (del 67,7 % al 73,3 % de exito) y estimar intervalos de confianza.
- Desarrollo de pipelines de evaluacion en robotica: integrar el agente en un arnes de simulacion que consuma estados y produzca acciones, con las estadisticas de normalizacion como contrato de entrada.
- Docencia y formacion: ejemplo completo de un flujo actor-critico con actor de difusion congelado, util para cursos de RL aplicado a robotica.
- Punto de partida para fine-tuning: al estar el actor congelado y liberarse la configuracion de ejecucion, sirve como inicializacion para nuevas rondas de la campana.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre rejilla de estados iniciales held-out, con 32 rollouts por semilla y 30000 episodios por semilla en el dataset de evaluacion `sim-square-broad-r00-r03-eval`.

| Semilla | N (rollouts) | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 20307/30000 | 67,69 % |
| seed-2 | 32 | 20866/30000 | 69,55 % |
| seed-3 | 32 | 21855/30000 | 72,85 % |
| seed-4 | 32 | 21029/30000 | 70,10 % |
| seed-5 | 32 | 21975/30000 | 73,25 % |

No se han publicado resultados de otros benchmarks (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ni comparaciones numericas directas con el checkpoint padre.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 1,4 GB, pero el tamano de un unico checkpoint por semilla no se especifica.
- GPU recomendadas: no disponible; al ser un agente de control de baja dimensionalidad, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`, solo en entorno de confianza por ser pickles); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-broad-r01-sobol-no-cf-divl` (este) | Actor de difusion congelado + critico DIVL | no disponible | no aplica | 67,7-73,3 % de exito en rejilla held-out | MIT | Hugging Face, 5 semillas |
| `sim-square-broad-r01-sobol-no-cf-idql` | Actor de difusion + critico IDQL (checkpoint padre) | no disponible | no aplica | no disponible en la informacion | MIT (presumible, no confirmado) | Hugging Face |
| Otros agentes de la campana Mulligan `sim-square-broad` | Variantes de critico y de datos | no disponible | no aplica | no disponible | MIT (presumible) | Hugging Face |

No se dispone de datos de rendimiento del checkpoint padre ni de otras variantes de la campana en la informacion proporcionada, por lo que la comparacion cuantitativa queda pendiente.

## Limitaciones y advertencias

- Especifico de la tarea `sim-square-broad` en simulacion; no es un modelo general ni transferible sin reentrenamiento.
- El actor esta congelado: el modelo no mejora la politica, solo el critico; no cabe esperar ganancias de rendimiento por esta ronda.
- Tasa de exito por debajo del 75 % en todas las semillas, con dispersion de casi 6 puntos entre la mejor y la peor.
- Sin informacion sobre sesgos: al operar sobre estados de simulacion, los sesgos relevantes serian de distribucion de estados y de datos de teleoperacion, no documentados.
- Riesgo de sobreajuste a la rejilla de estados iniciales de evaluacion; no hay validacion en entornos reales.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion sobre el dataset subyacente impide verificar restricciones adicionales de los datos.
- Cero descargas y cero likes: no hay evidencia de uso externo ni de validacion independiente.
- Sin soporte de lenguaje natural, vision ni tool calling; no debe evaluarse con criterios de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-no-cf-divl
- Checkpoint padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r01-sobol-no-cf-idql
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-no-cf
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
