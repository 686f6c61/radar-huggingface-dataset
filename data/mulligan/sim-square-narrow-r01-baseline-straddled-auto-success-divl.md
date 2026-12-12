# mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-divl

## Resumen

`sim-square-narrow-r01-baseline-straddled-auto-success-divl` es un agente de control robótico basado en estado (state-based) publicado por el proyecto Mulligan, no un modelo de lenguaje. Se trata de un artefacto de investigación para la tarea de manipulación `sim-square-narrow`, un entorno simulado en el que un manipulador debe encajar una pieza cuadrada en una ranura estrecha. El modelo combina un actor de difusión congelado, heredado del checkpoint IDQL del mismo proyecto, con un crítico distribuional DIVL entrenado específicamente en esta ronda (R1).

El repositorio contiene cinco checkpoints (uno por semilla: 1 a 5) en formato PyTorch (`.pt`), junto con un `stats.json` de normalización y los metadatos de configuración de cada ejecución. El entrenamiento se detuvo en el paso 150001 y el tamaño total del repositorio es de 1,4 GB. La licencia es MIT.

Su relevancia es acotada: se publica como parte de una campaña comparativa de recetas de aprendizaje por refuerzo (RL offline y DAgger) y su interés principal radica en la reproducibilidad de los resultados de evaluación y en la comparación entre variantes del mismo entorno, no en su uso como componente generalista. No soporta lenguaje natural ni visión; su entrada es el vector de estado del simulador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado del checkpoint IDQL) más crítico distribuional DIVL |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente state-based, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickles), más `stats.json` y `release.json` |
| Tarea | `sim-square-narrow` (manipulación simulada) |
| Ronda del modelo | R1 |
| Brazo experimental | `baseline-straddled-auto-success` |
| Celda de campaña | `square_narrow_r1_baseline_uniform_no_cf_straddled_auto_success` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente es un híbrido de dos componentes. Por un lado, un actor de difusión congelado procedente del modelo `sim-square-narrow-r01-baseline-straddled-auto-success-idql`, que genera acciones mediante un proceso de difusión condicionado por el estado. Por otro, un crítico DIVL (distributional implicit value learning) entrenado en esta ronda, que estima la distribución del retorno y se emplea para seleccionar o puntuar las acciones propuestas por el actor. El crítico se serializa en `policy.pt` junto con `stats.json`, que contiene las estadísticas de normalización necesarias para la inferencia.

El entrenamiento se realizó sobre tres conjuntos de datos del proyecto: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación), `sim-square-narrow-c01-baseline-policy-rollouts` (rollouts de la política base) y `sim-square-narrow-c01-dagger-baseline` (datos de DAgger con correcciones de un experto). No se especifica en la información disponible el número de transiciones, la composición exacta del dataset ni si se aplicó RLHF, DPO u otra fase de ajuste; en el contexto de RL offline, el crítico se ajusta sobre datos fijos sin interacción adicional con el entorno. La innovación metodológica destacable es el uso de un crítico distribuional sobre un actor congelado, lo que permite aislar el efecto de la señal de valor sin reentrenar el generador de acciones.

## Capacidades

- Control robótico de manipulación fina en el entorno simulado `sim-square-narrow`: inserción de una pieza cuadrada en una ranura estrecha a partir del estado del simulador.
- Generación de acciones estocásticas mediante el actor de difusión, con selección guiada por el crítico DIVL.
- Evaluación reproducible: cinco semillas independientes con resultados por rollout registrados en el dataset de evaluación.
- Reproducción de entrenamiento: las recetas del repositorio de código de Mulligan permiten reentrenar cada checkpoint a partir de las configuraciones de ejecución.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni agentes conversacionales.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento explícito.
- No dispone de interfaz de texto: la entrada y la salida son vectores de estado y acción del simulador.

## Casos de uso

- Investigación en RL offline: el checkpoint sirve como referencia para comparar recetas de crítico (DIVL frente a alternativas) manteniendo el actor congelado, lo que aísla la contribución de la señal de valor.
- Reproducción de resultados: los cinco checkpoints por semilla permiten replicar la tabla de evaluación del proyecto y medir la varianza entre semillas en la tasa de éxito.
- Estudio de DAgger frente a comportamiento clonado: al entrenar con `sim-square-narrow-c01-dagger-baseline` junto a los rollouts base, el modelo es útil para analizar el impacto de los datos de corrección en tareas de inserción estrecha.
- Línea base para nuevas variantes: cualquier modificación del actor o del crítico puede compararse contra este brazo `baseline-straddled-auto-success` dentro de la misma celda de campaña.
- Validación de pipelines de simulación a realidad: aunque el modelo opera solo en simulación, sirve para probar infraestructura de despliegue de políticas (normalización, carga de pesos, bucle de control) antes de transferir a hardware.
- Docencia y divulgación: ejemplo compacto (1,4 GB) de un agente de difusión con crítico distribuional para explicar RL offline en entornos de manipulación.
- Auditoría de artefactos: el `release.json` con hashes SHA-256 de cada fichero facilita la verificación de integridad en pipelines de evaluación automatizados.

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre una rejilla de estados iniciales reservada (held-out), con 32 entornos por semilla y 8000 rollouts por semilla. Los resultados son los siguientes:

| Semilla | N (entornos) | Éxitos |
|---|---|---|
| seed-1 | 32 | 6518/8000 |
| seed-2 | 32 | 6530/8000 |
| seed-3 | 32 | 6729/8000 |
| seed-4 | 32 | 6528/8000 |
| seed-5 | 32 | 6644/8000 |

La tasa de éxito agregada se sitúa aproximadamente entre el 81,5 % y el 84,1 % según la semilla, con una media cercana al 82,9 %. No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otras variantes del mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints; un solo checkpoint es sustancialmente menor, pero no se especifica el tamaño de los tensores del actor ni del crítico.
- GPU recomendadas: no disponible. Al tratarse de un agente de difusión de tamaño moderado, es probable que quepa en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado; el tamaño del artefacto sugiere que sí, pero requiere verificación empírica.
- Opciones de despliegue: carga directa de los ficheros `.pt` con PyTorch en un entorno de confianza; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del número de pasos de difusión del actor y del coste de evaluación del crítico, parámetros que no se detallan en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-baseline-straddled-auto-success-divl` (este) | Actor de difusión + crítico DIVL | `sim-square-narrow` | no aplica | MIT | Hugging Face |
| `sim-square-narrow-r01-baseline-straddled-auto-success-idql` | Actor de difusión + crítico IDQL | `sim-square-narrow` | no aplica | MIT (según repositorio del proyecto) | Hugging Face |
| Variantes de la campaña `square_narrow_r1` con otras recetas de crítico | Actor de difusión + crítico alternativo | `sim-square-narrow` | no aplica | MIT | Hugging Face (organización `mulligan`) |

La comparación cuantitativa entre estas variantes no está disponible en la información proporcionada; la model card solo enlaza al checkpoint IDQL como origen del actor congelado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un agente entrenado en un simulador concreto, hereda los sesgos de la distribución de estados y acciones de los datasets de teleoperación y DAgger.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones fuera de distribución cuando el estado se aleja de la rejilla de entrenamiento, lo que puede producir fallos de inserción no detectados.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni imágenes; solo vectores de estado del entorno `sim-square-narrow`. No es reutilizable en otras tareas sin reentrenamiento.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero el autor advierte que los ficheros `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- Caveat para producción: el modelo está evaluado solo en simulación y sobre una rejilla de estados iniciales concreta; no hay evidencia publicada de transferencia a hardware real ni de robustez ante perturbaciones no modeladas.
- Trazabilidad: los resultados de evaluación dependen de los datos del dataset `sim-square-narrow-r00-r03-eval`; sin ese dataset no es posible verificar las cifras reportadas.
- Reproducibilidad: las recetas de entrenamiento viven en el repositorio de código de Mulligan, no en el repositorio de Hugging Face; la reproducibilidad completa requiere acceso a dicho código y a los tres datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-divl
- Checkpoint IDQL del que procede el actor: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts de la política base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
