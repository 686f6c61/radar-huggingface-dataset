# mulligan/sim-square-broad-r00-baseline-first100-idql

## Resumen

`mulligan/sim-square-broad-r00-baseline-first100-idql` es un agente de aprendizaje por refuerzo offline para robótica, publicado por el proyecto Mulligan en Hugging Face. No es un modelo de lenguaje: es una política entrenada para controlar un robot en la tarea de simulación `sim-square-broad`, que presumiblemente consiste en manipular un objeto cuadrado en un entorno simulado. El checkpoint sigue el algoritmo IDQL (Implicit Q-Learning con actor de difusión), una familia de métodos offline que combina un crítico escalar tipo IQL con un actor generativo basado en difusión.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación reproducible, con cinco semillas de entrenamiento (seed-1 a seed-5) y 250.001 pasos de entrenamiento por semilla, pensado para comparar políticas dentro de una campaña experimental del proyecto Mulligan (celda `square_broad_r0_first100_baseline_uniform`). El repositorio ocupa 1,4 GB e incluye el actor de difusión (`policy.pt`) y los normalizadores (`stats.json`) por semilla.

No se dispone de información sobre arquitectura de red concreta, número de parámetros, contexto, idiomas ni benchmarks en la model card. Todo lo que se indica a continuación se limita a lo declarado por el autor o a inferencias marcadas como tales; el resto se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente IDQL: actor de difusión con crítico escalar IQL (según model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observaciones de estado, no tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica; agente robótico) |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (checkpoint PyTorch, pickle) y `stats.json` (normalizadores) |
| Tarea | sim-square-broad |
| Ronda de modelo | R0 |
| Brazo experimental | baseline-first100 |
| Celda de campaña | `square_broad_r0_first100_baseline_uniform` |
| Semillas | 1, 2, 3, 4 y 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Dataset de entrenamiento | `mulligan/sim-square-broad-c00-teleop-baseline-first100` |
| Dataset de evaluación referenciado | `mulligan/sim-square-broad-r00-r03-eval` |
| Tamaño del repositorio | 1,4 GB |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

La model card describe el artefacto como un «state-based IDQL agent»: un actor de difusión junto con un crítico escalar IQL. IDQL es un método de RL offline en el que un crítico tipo IQL estima valores de acción sin consultar acciones fuera del dataset, y el actor se entrena como modelo generativo de acciones condicionado al estado, muestreando acciones mediante difusión. Es un enfoque «state-based», es decir, la política consume el estado del entorno directamente (posiciones, velocidades, observaciones propioceptivas), no imágenes ni texto.

El entrenamiento se realizó sobre el dataset `sim-square-broad-c00-teleop-baseline-first100`, que por su nombre corresponde a demostraciones de teleoperación de referencia limitadas a las primeras 100 trayectorias o episodios. Se publican cinco semillas independientes, cada una con su propio fichero de configuración de ejecución en el repositorio de código de Mulligan, y todas alcanzan el paso 250.001. No se detalla en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo etapas de ajuste adicionales más allá del entrenamiento offline.

La procedencia es verificable: `release.json` registra el SHA-256 de cada fichero y las recetas del repositorio de Mulligan permiten reentrenar cada checkpoint. Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.

## Capacidades

- Control robótico de política cerrada: genera acciones a partir de observaciones de estado para la tarea `sim-square-broad`.
- Modelado generativo de acciones mediante difusión, lo que permite representar distribuciones multimodales de comportamiento.
- Evaluación de valor fuera de línea mediante crítico IQL, útil para seleccionar acciones sin interacción con el entorno.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuración de ejecución publicada.
- Integración con el ecosistema Mulligan: datasets de entrenamiento y evaluación enlazados y evaluaciones en Policy Arena.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de RL offline: cargar cada semilla con su configuración de ejecución y reentrenar el checkpoint para verificar los resultados publicados en la campaña `square_broad_r0_first100_baseline_uniform`.
- Línea base para comparación de algoritmos: usar este agente IDQL como referencia frente a otras políticas de la misma tarea en la ronda R0, manteniendo fijo el dataset de teleoperación de las primeras 100 demostraciones.
- Estudio de estabilidad entre semillas: las cinco carpetas permiten medir varianza de rendimiento y sensibilidad a la inicialización en un mismo presupuesto de 250.001 pasos.
- Prototipado de manipulación en simulación: integrar `policy.pt` y `stats.json` en un bucle de simulación para generar trayectorias de agarre y colocación de un objeto cuadrado antes de transferir a un entorno real.
- Investigación en aprendizaje por imitación con datos limitados: el dataset de solo 100 episodios de teleoperación sirve para estudiar cuánto rendimiento se obtiene con RL offline frente a imitación pura.
- Evaluación estandarizada en Policy Arena: someter las políticas a las evaluaciones publicadas en `sim-square-broad-r00-r03-eval` para obtener métricas comparables entre rondas.
- Docencia y divulgación: ejemplo completo y ligero (1,4 GB) de un pipeline IDQL con actor de difusión, útil para explicar RL offline con código y datos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, retornos medios ni comparaciones numéricas; solo referencia el dataset de evaluación `sim-square-broad-r00-r03-eval` y el portal Policy Arena, donde podrían consultarse las métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,4 GB e incluye cinco semillas, por lo que una sola política es previsiblemente mucho menor, pero no se publica el desglose.
- GPU recomendadas: no disponible. Al ser una política de estado con actor de difusión, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado; sin cifras de parámetros no puede afirmarse.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` más `stats.json`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes de la misma tarea con parámetros, contexto o métricas comparables; la comparación tendría que hacerse contra otras políticas de la propia campaña Mulligan, cuyos datos no se detallan aquí.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-broad`) y de un único dataset de teleoperación de 100 episodios; no generaliza a otras tareas sin reentrenamiento.
- Entrenado en simulación: el rendimiento en un robot real no está validado en la información disponible.
- Sin métricas publicadas en la model card: no puede evaluarse su calidad sin acudir a Policy Arena o al dataset de evaluación.
- Los ficheros `.pt` son pickles de PyTorch y suponen un riesgo de ejecución de código arbitrario; deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Licencia MIT: permite uso comercial y modificación, pero no se especifican condiciones adicionales sobre los datos de entrenamiento ni sobre el simulador utilizado.
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo equivalente es la generación de acciones fuera de distribución cuando el estado se aleja del dataset de teleoperación.
- Sin información sobre sesgos, cobertura de estados o robustez ante perturbaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-baseline-first100-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline-first100
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
