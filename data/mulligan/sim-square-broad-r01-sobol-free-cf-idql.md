# mulligan/sim-square-broad-r01-sobol-free-cf-idql

## Resumen

`mulligan/sim-square-broad-r01-sobol-free-cf-idql` es un agente de control por aprendizaje por refuerzo offline (offline RL) para robótica, desarrollado por la organización Mulligan dentro de su proyecto de evaluación de políticas robóticas (Mulligan / Policy Arena). No es un modelo de lenguaje: es un agente basado en estado (state-based) que implementa IDQL (Implicit Q-Learning con actor de difusión) sobre la tarea de simulación `sim-square-broad`, en su ronda de modelo R1 y brazo experimental `sobol-with-cf`.

El repositorio contiene cinco checkpoints de PyTorch (`policy.pt`, uno por semilla: seeds 1 a 5) junto con ficheros `stats.json` de normalización de observaciones y acciones, entrenados hasta el paso 250.001. El agente combina un actor de difusión con un crítico escalar IQL, una arquitectura habitual en offline RL para políticas multimodales en tareas de manipulación.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (configs de entrenamiento publicadas, hashes SHA-256 en `release.json`) orientado a comparar recetas de datos (teleoperación, DAgger y rollouts de política) en un entorno simulado concreto, no a un modelo de propósito general. Con 0 descargas y 0 likes en el momento de la consulta, su interés es principalmente metodológico y de trazabilidad experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, offline RL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (agente state-based, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt` en precision nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) + `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un crítico Q escalar entrenado con Implicit Q-Learning (IQL, sin consultar acciones fuera del dataset) y un actor generativo de difusión que modela la distribución de acciones condicionada al estado, del que se extraen acciones filtradas por el crítico. La observación es el estado del entorno simulado (`sim-square-broad`), no imágenes ni texto, por lo que no hay encoder visual ni tokenizador.

El entrenamiento se realizó hasta el paso 250.001 con cinco semillas independientes (seeds 1 a 5), cada una con su carpeta y su fichero de configuración (`release/run-configs/sim-square-broad-r01-sobol-with-cf-idql__seed-N.json`). Los datos provienen de tres datasets: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-sobol-with-cf` (DAgger con correcciones humanas, prefijo `with-cf`) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). El brazo `sobol-with-cf` indica una campaña de muestreo Sobol con correcciones humanas. No se especifican en la información disponible el número de transiciones, la composición exacta del dataset ni hiperparámetros de entrenamiento.

## Capacidades

- Control continuo de un agente robótico en el entorno simulado `sim-square-broad` a partir de observaciones de estado.
- Política multimodal: el actor de difusión puede representar distribuciones de acción multimodales en estados ambiguos, algo que las políticas gaussianas no capturan bien.
- Filtrado de acciones por valor: el crítico IQL permite seleccionar acciones de alta Q dentro de las muestras generadas por el actor.
- Reproducibilidad por semilla: cinco checkpoints independientes para estimar varianza entre semillas.
- No soporta generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No hay soporte multilingüe ni modo de razonamiento.

## Casos de uso

- Evaluación comparativa de recetas de datos en offline RL: usar los cinco checkpoints para medir la varianza entre semillas de una misma configuración (`sobol-with-cf`) antes de escalar a otras celdas de la campaña.
- Estudio de la contribución de las correcciones humanas (DAgger con `cf`): comparar este brazo con otros brazos de la ronda R1 que no incluyan correcciones, usando los datasets etiquetados como referencia.
- Reproducción de experimentos: las configuraciones en `release/run-configs/` y los hashes en `release.json` permiten reentrenar y verificar que el checkpoint coincide bit a bit con el publicado.
- Integración en el pipeline de evaluación de Policy Arena: el dataset `sim-square-broad-r00-r03-eval` referencia estos checkpoints, por lo que sirven como entrada para comparar rondas R0 a R3.
- Investigación sobre actores de difusión en control: el checkpoint permite inspeccionar la política generativa y el crítico por separado para analizar el efecto del filtrado por Q.
- Punto de partida para fine-tuning o destilación: al ser un checkpoint PyTorch con normalizadores en `stats.json`, se puede cargar en un entorno de entrenamiento propio y adaptar el agente a variantes de la tarea `sim-square-broad`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de retorno, tasa de éxito ni comparaciones numéricas; solo indica que las evaluaciones se consultan en Policy Arena (`arena.mulligan.page`) y que el dataset `sim-square-broad-r00-r03-eval` referencia estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 1,4 GB para cinco checkpoints más normalizadores, lo que sugiere checkpoints pequeños (del orden de cientos de MB cada uno), pero no se publica el número de parámetros.
- GPU recomendadas: no disponible. Al ser un agente state-based con actor de difusión, es probable que quepa en GPU de consumo, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; el tamaño del repo es compatible con ello, pero falta la especificación de parámetros.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` es un pickle de PyTorch; la model card advierte de cargarlo solo en entornos de confianza). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma campaña ni de otras organizaciones con métricas que permitan una comparación cuantitativa. Los únicos puntos de referencia internos son los otros brazos y rondas del proyecto Mulligan (R0 a R3, celdas `square_broad_r1_*`), cuyos resultados no se detallan en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al entrenarse solo con datos de los tres datasets citados, la política hereda la distribución de comportamientos y correcciones humanas presentes en ellos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización fuera de distribución en estados no cubiertos por el dataset offline.
- Limitaciones de contexto o idioma: no aplica; el agente opera sobre estados del entorno `sim-square-broad` y no procesa texto ni imágenes.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantías. No obstante, los datasets de entrenamiento tienen sus propias condiciones, que deben verificarse por separado.
- Caveat de seguridad: los ficheros `.pt` son pickles de PyTorch; la propia model card advierte de cargarlos solo en un entorno de confianza.
- Caveat de reproducibilidad: las configuraciones de entrenamiento están en el repositorio de código de Mulligan, no en el repositorio de Hugging Face; sin acceso a ese código no se puede reentrenar.
- Advertencia de alcance: es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia publicada de robustez en producción ni en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-free-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger con correcciones: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación R0-R3: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
