# mulligan/sim-square-narrow-r03-baseline-idql

## Resumen

`mulligan/sim-square-narrow-r03-baseline-idql` es un agente de control robotico basado en estado (state-based) entrenado con el algoritmo IDQL (Implicit Diffusion Q-Learning) para la tarea de simulacion `sim-square-narrow`. Lo desarrolla el proyecto Mulligan, una plataforma de evaluacion de politicas de robotica que publica checkpoints y datasets de forma abierta. El modelo resuelve el problema de aprender una politica de actuacion a partir de datos de teleoperacion y de rollouts de politicas previas, combinando un actor de difusion con un critico IQL escalar.

La relevancia de este checkpoint es metodologica: forma parte de una campana comparativa (ronda R3, brazo `baseline`) en la que se entrenan varias variantes bajo la misma celda experimental (`square_narrow_r3_baseline_uniform_no_cf_human_only`) para aislar el efecto de cada decision de diseno. Se publican cinco semillas independientes, lo que permite medir varianza entre ejecuciones, algo poco habitual en releases de robotica.

No es un modelo de lenguaje: no procesa texto ni imagenes, sino observaciones de estado del entorno y produce acciones. El repositorio ocupa 1,4 GB y contiene exclusivamente pesos PyTorch (`.pt`), normalizadores (`stats.json`) y metadatos de procedencia (`release.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico IQL escalar (state-based) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de estado por paso) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), mas `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones y un critico Q escalar entrenado con Implicit Q-Learning para evitar consultar acciones fuera de la distribucion del dataset. La entrada es el estado del entorno `sim-square-narrow`; la salida, la accion de control. El checkpoint corresponde al paso de entrenamiento 150001 y se distribuye en cinco carpetas (`seed-1` a `seed-5`), una por semilla, con su configuracion de ejecucion asociada en `release/run-configs/`.

El entrenamiento combina datos de teleoperacion humana (`sim-square-narrow-c00-teleop-baseline`) con rollouts de politicas base y datos DAgger de las campanas c01, c02 y c03. La celda experimental indica entrenamiento con datos exclusivamente humanos (`human_only`) y sin filtrado por critic (`no_cf`), con muestreo uniforme. Los datasets estan publicados en la organizacion `mulligan` de Hugging Face y el conjunto de evaluacion `sim-square-narrow-r00-r03-eval` referencia estos checkpoints.

## Capacidades

- Control robotico state-based en la tarea de simulacion `sim-square-narrow`.
- Generacion de acciones mediante muestreo de difusion condicionado al estado.
- Aprendizaje por imitacion y refuerzo offline a partir de datos mixtos (teleoperacion, rollouts y DAgger).
- Evaluacion reproducible: cinco semillas independientes para estimar varianza.
- Integracion con el ecosistema Mulligan (Policy Arena) para comparacion entre brazos experimentales.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: usar el checkpoint como referencia `baseline` para medir la mejora de variantes con filtrado por critic o con datos sinteticos en la misma celda experimental.
- Estudios de varianza entre semillas: entrenar o evaluar las cinco semillas para cuantificar la sensibilidad del algoritmo IDQL a la inicializacion en tareas de manipulacion estrecha.
- Reproduccion de experimentos: los run-configs del repositorio de codigo de Mulligan permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Comparacion de algoritmos en Policy Arena: someter el agente a la evaluacion estandar de la plataforma frente a otros brazos de la ronda R3.
- Generacion de datos DAgger: desplegar la politica en simulacion para producir nuevos rollouts etiquetados que alimenten rondas posteriores.
- Docencia en robotica y RL offline: ejemplo completo y abierto (codigo, datos, pesos, licencia MIT) para ilustrar el pipeline teleoperacion, DAgger y evaluacion.
- Punto de partida para ajuste fino: reutilizar el actor de difusion como inicializacion en tareas de manipulacion con geometria similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito ni metricas de evaluacion; solo referencia el dataset de evaluacion `sim-square-narrow-r00-r03-eval` y la plataforma Policy Arena, donde presumiblemente se consultan los resultados.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo pesa 1,4 GB, pero ese tamano incluye las cinco semillas; una sola semilla ocupa una fraccion y es probable que quepa en cualquier GPU consumer, aunque el dato exacto no se publica.
- GPU recomendadas: no disponible. Para inferencia de un actor de difusion state-based, una GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente; para reentrenamiento se recomienda una GPU de datacenter (A100, H100) por el coste de generar muestras de difusion.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del checkpoint, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` + `stats.json`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r03-baseline-idql | IDQL (difusion + IQL) | sim-square-narrow | 5 | MIT | Hugging Face |
| Otros brazos de la ronda R3 de Mulligan | variantes de la misma campana | sim-square-narrow | no disponible | MIT (previsible) | Hugging Face (organizacion mulligan) |
| Alternativas externas de RL offline | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no permite comparar con modelos de terceros; la comparacion natural es con los demas brazos de la misma campana de Mulligan, cuyos detalles no se incluyen aqui.

## Limitaciones y advertencias

- Especifico de una unica tarea (`sim-square-narrow`); no generaliza a otros entornos sin reentrenamiento.
- Entrenado solo con datos humanos (`human_only`) y sin filtrado por critic (`no_cf`), lo que puede limitar la calidad de la politica frente a variantes mas elaboradas.
- No es un modelo de lenguaje: no procesa texto, imagenes ni audio; cualquier uso fuera de control robotico state-based no esta soportado.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; el autor lo advierte explicitamente.
- No se publican metricas de rendimiento ni tasas de exito, por lo que no es posible evaluar su calidad sin ejecutar la evaluacion por cuenta propia.
- Riesgo de sobreajuste a la distribucion del simulador y a la morfologia del robot empleado en la campana.
- Sin datos sobre sesgos; en robotica el riesgo relevante es el fallo de la politica ante estados fuera de distribucion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no hay garantias de idoneidad para produccion.
- Verificar la integridad de los ficheros con los SHA-256 de `release.json` antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
