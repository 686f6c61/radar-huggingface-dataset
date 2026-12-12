# mulligan/sim-square-broad-r02-mining-no-cf-idql

## Resumen

El modelo `mulligan/sim-square-broad-r02-mining-no-cf-idql` es un agente de control roboticos basado en IDQL (Implicit Diffusion Q-Learning) desarrollado por el proyecto Mulligan. No es un modelo de lenguaje: se trata de una politica de aprendizaje por refuerzo offline que combina un actor de difusion con un critico escalar IQL, disenada para resolver la tarea de manipulacion simulada `sim-square-broad`. El repositorio contiene cinco checkpoints (uno por semilla, de la 1 a la 5) en formato PyTorch, junto con ficheros de normalizacion `stats.json`, sumando 1,4 GB.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion dentro de una campana de experimentacion concreta (celda `square_broad_r2_mulligan_no_cf_human_only`, ronda R2, brazo `mulligan-no-cf`), entrenado hasta el paso 250001. No se publican idiomas, benchmarks ni especificaciones de contexto porque el modelo no opera sobre texto sino sobre observaciones de estado de un entorno simulado de robotica.

Para evaluar su rendimiento real debe consultarse el conjunto de evaluacion enlazado en la model card (`sim-square-broad-r00-r03-eval`), no los metadatos de Hugging Face, que no contienen metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL (aprendizaje por refuerzo offline, state-based) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), mas `stats.json` con normalizadores |

Otros datos tecnicos: tarea `sim-square-broad`, ronda R2, brazo `mulligan-no-cf`, semillas 1 a 5, paso de entrenamiento 250001, tamano del repositorio 1,4 GB.

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones y un critico escalar derivado de IQL que filtra o pondera las muestras del actor. La entrada es el estado del entorno (politica *state-based*, sin vision ni lenguaje), y la salida es la accion de control del robot en la tarea `sim-square-broad`. Cada semilla se entrena de forma independiente y se publica en su propia carpeta (`seed-1` a `seed-5`), con una configuracion de ejecucion referenciada en `release/run-configs/` dentro del repositorio de codigo de Mulligan.

El entrenamiento combina datos de teleoperacion SoBol, rollouts de politica y datos generados por DAgger. Concretamente, la model card lista cinco conjuntos: `sim-square-broad-c00-teleop-sobol`, `sim-square-broad-c01-dagger-mulligan-no-cf`, `sim-square-broad-c01-sobol-policy-rollouts`, `sim-square-broad-c02-dagger-mulligan-no-cf` y `sim-square-broad-c02-mulligan-policy-rollouts`. No se especifican el numero de transiciones, el reparto exacto entre fuentes ni si hubo etapas adicionales de ajuste; la model card remite a las recetas del repositorio de codigo para reproducir cada checkpoint.

## Capacidades

- Control roboticos por aprendizaje por refuerzo offline en la tarea simulada `sim-square-broad`.
- Generacion de acciones mediante actor de difusion, con seleccion guiada por critico IQL.
- Aprendizaje a partir de datos mixtos de teleoperacion, rollouts de politica y DAgger.
- Cinco checkpoints independientes por semilla, lo que permite estudiar varianza entre ejecuciones.
- Normalizacion de observaciones y acciones incluida (`stats.json`).
- No soporta generacion de texto, codigo, vision, audio, tool calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL offline: cargar los cinco checkpoints y las configuraciones de `release/run-configs/` para replicar los resultados de la ronda R2 en `sim-square-broad`.
- Linea base para comparativas de algoritmos: usar este agente IDQL como referencia frente a otras variantes de la campana Mulligan (por ejemplo, brazos con o sin *cf*) sobre la misma tarea.
- Estudio de estabilidad entre semillas: evaluar la dispersion de rendimiento entre `seed-1` y `seed-5` para caracterizar la robustez del entrenamiento.
- Investigacion en DAgger iterativo: analizar como los datos de `c01-dagger` y `c02-dagger` afectan a la politica final frente al conjunto solo de teleoperacion.
- Desarrollo de pipelines de evaluacion en simulacion: integrar el checkpoint en el arnes de evaluacion `sim-square-broad-r00-r03-eval` para medir tasas de exito.
- Docencia y divulgacion de RL offline: ejemplo completo y reproducible de IDQL con actor de difusion aplicado a manipulacion simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito ni metricas de la tarea; solo referencia el conjunto de evaluacion `sim-square-broad-r00-r03-eval`, donde habria que consultar los resultados.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada uno es de tamano reducido y cabe con holgura en GPU de consumo.
- GPU recomendadas: no especificadas por el autor; por el tipo de politica (actor de difusion de pequeno tamano) es esperable que funcione en cualquier GPU NVIDIA con soporte CUDA, incluidas RTX de gama media.
- GPU de consumo: previsiblemente si, dado el tamano del artefacto, aunque no hay confirmacion oficial.
- Despliegue: carga directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros agentes IDQL comparables con los que contrastar parametros, contexto o rendimiento. Como referencia interna de la misma campana existen otras variantes de `sim-square-broad` en la organizacion Mulligan, pero sus metricas no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Ambito muy restringido: solo resuelve la tarea simulada `sim-square-broad`; no es un modelo general ni transferible sin reentrenamiento.
- Sin datos de rendimiento publicados: no se puede afirmar calidad ni tasa de exito sin consultar el conjunto de evaluacion.
- Riesgo de sobreajuste al simulador: al entrenarse solo con datos simulados, el comportamiento en un robot real no esta validado.
- Ficheros `.pt` son pickles de PyTorch: deben cargarse unicamente en entornos de confianza, tal como advierte el autor.
- Sin informacion sobre sesgos, idiomas ni alucinacion, porque el modelo no procesa lenguaje.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar los terminos de los conjuntos de datos de entrenamiento enlazados.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mining-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset `sim-square-broad-c00-teleop-sobol`: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset `sim-square-broad-c01-dagger-mulligan-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset `sim-square-broad-c01-sobol-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset `sim-square-broad-c02-dagger-mulligan-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
- Dataset `sim-square-broad-c02-mulligan-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset de evaluacion `sim-square-broad-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
