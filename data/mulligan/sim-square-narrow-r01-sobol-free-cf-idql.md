# mulligan/sim-square-narrow-r01-sobol-free-cf-idql

## Resumen

`mulligan/sim-square-narrow-r01-sobol-free-cf-idql` es un agente de control por imitacion para robotica (pipeline `robotics`) publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882). Implementa IDQL (Implicit Diffusion Q-Learning): un actor de difusion entrenado como politica de imitacion con un critico escalar IQL, pensado para resolver la tarea simulada `sim-square-narrow`, que consiste en insertar una pieza cuadrada en un hueco estrecho. No es un modelo de lenguaje: es una politica de estado a accion, por lo que no tiene vocabulario, contexto ni idiomas.

La relevancia del repositorio es metodologica y experimental: forma parte de una campana de evaluacion sistematica sobre datos de teleoperacion y DAgger con ruido Sobol. Esta variante concreta (`r01`, brazo `sobol-with-cf`, celda `square_narrow_r1_sobol_with_cf_human_only`) se ha entrenado hasta el paso 150.001 y se publica con cinco semillas independientes (seed-1 a seed-5) para medir varianza entre ejecuciones. El checkpoint util es `policy.pt`, un fichero PyTorch, acompanado de `stats.json` con los normalizadores de observaciones y acciones.

El tamano del repositorio es de 1,4 GB, su licencia es MIT y los resultados de evaluacion asociados se referencian desde el dataset `sim-square-narrow-r00-r03-eval` y se muestran en Policy Arena. Al tratarse de un artefacto de investigacion con 0 descargas, debe considerarse un checkpoint reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (politica de difusion) con critico escalar IQL; IDQL sobre observaciones de estado, no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de estado a accion, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt` en precision nativa, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) mas `stats.json` con normalizadores; hashes SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: el actor es un modelo de difusion que genera acciones condicionadas por el estado, mientras que el critico es una red escalar entrenada con IQL (Implicit Q-Learning) que sirve como filtro de calidad sobre las acciones muestreadas. Solo se almacena un artefacto de politica (`policy.pt`) junto con los estadisticos de normalizacion (`stats.json`), y hay cinco carpetas de semilla (seed-1 a seed-5) correspondientes a cinco ejecuciones de entrenamiento independientes, todas detenidas en el paso 150.001.

El entrenamiento utiliza tres datasets publicados por la organizacion mulligan: `sim-square-narrow-c00-teleop-sobol` (teleoperacion), `sim-square-narrow-c01-dagger-sobol-with-cf` (DAgger con ruido Sobol y correccion, el brazo `sobol-with-cf`) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de politica). No se documenta en la informacion disponible el numero de transiciones, la composicion exacta del dataset ni detalles de hiperparametros; las configuraciones de ejecucion viven en `release/run-configs/sim-square-narrow-r01-sobol-with-cf-idql__seed-{1..5}.json` dentro del repositorio de codigo de Mulligan, cuyas recetas permiten reentrenar cada checkpoint.

## Capacidades

- Generacion de acciones continuas de manipulacion robotica a partir del estado observado en la simulacion `sim-square-narrow`.
- Resolucion de una tarea de encaje de alta tolerancia (pieza cuadrada en hueco estrecho), que exige precision subcentimetrica en la fase final.
- Aprendizaje por imitacion con filtrado de calidad mediante critico IQL, orientado a politicas fuera de distribucion.
- Evaluacion reproducible: cinco semillas entrenadas de forma identica para estimar varianza entre ejecuciones.
- Inferencia sobre observaciones de estado (no se publica variante con vision en este repositorio).
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por imitacion off-policy: usar los cinco checkpoints como linea base reproducible de IDQL en una tarea de insercion concreta y comparar con otros brazos de la campana de Mulligan.
- Estudio de robustez al ruido Sobol: el brazo `sobol-with-cf` permite aislar el efecto de la composicion de datos con ruido de baja discrepancia frente a teleoperacion pura en el mismo entorno.
- Analisis de varianza entre semillas: al publicarse seed-1 a seed-5 con el mismo paso de entrenamiento (150.001), es posible cuantificar la dispersion del exito de la politica y justificar el numero de semillas en experimentos futuros.
- Reproduccion de resultados del paper: las recetas del repositorio de codigo regeneran exactamente cada checkpoint, y los hashes de `release.json` permiten verificar la integridad de los ficheros antes de ejecutar evaluaciones.
- Evaluacion comparativa en Policy Arena: utilizar los datos de `sim-square-narrow-r00-r03-eval` para contrastar este agente con las rondas R0 y R3 del mismo entorno.
- Punto de partida para DAgger iterativo: la politica entrenada puede generar nuevos rollouts que se incorporen a la siguiente ronda de datos y reentrenar el actor de difusion.
- Referencia para pipelines de robotica en simulacion: integrar la politica en un bucle de control de un simulador para validar el formato de observaciones, acciones y normalizadores antes de escalar a entornos mas complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de tasa de exito ni curvas de aprendizaje; solo indica que las evaluaciones se referencian desde el dataset `sim-square-narrow-r00-r03-eval` y se pueden consultar en Policy Arena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio completo ocupa 1,4 GB con cinco semillas, lo que sugiere del orden de centenares de MB por checkpoint; aun asi, la cifra de VRAM depende de la arquitectura del actor de difusion, que no se detalla.
- GPU recomendadas: no disponibles en la informacion. Por el tamano aparente del artefacto, el modelo deberia caber en GPU de consumo (RTX 3090 o RTX 4090, 24 GB) y previsiblemente tambien en GPU de gama media con 8-12 GB, siempre que se ejecute en `float32`/`float16` sin cuantizacion.
- Idoneidad en GPU de consumo: probable, dado que el tamano del repositorio es de 1,4 GB y contiene cinco checkpoints mas normalizadores; no confirmado por el autor.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` + `stats.json`); no se publican versiones GGUF, ONNX, TensorRT, ni integracion con vLLM, llama.cpp, Ollama o TGI (son herramientas de inferencia de LLM y no aplican a esta politica).
- Latencia y throughput: no disponibles. La inferencia de un actor de difusion implica varios pasos de denoising por accion, pero no se publica el numero de pasos ni mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-sobol-with-cf-idql (este) | IDQL (actor de difusion + critico IQL) | no disponible | Teleop Sobol + DAgger Sobol con CF + rollouts de politica | MIT | Hugging Face, 5 semillas |
| Otros brazos de Mulligan (misma tarea, otras rondas y configuraciones) | Agentes de la misma campana | no disponible | Distintos brazos de datos | MIT | Organizacion mulligan en Hugging Face |
| Alternativas externas de control por imitacion en robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parametros ni de rendimiento de los otros brazos de la campana en la informacion proporcionada, y no se han identificado modelos comparables externos en la misma informacion.

## Limitaciones y advertencias

- Alcance muy restringido: la politica esta entrenada exclusivamente para `sim-square-narrow` en simulacion; no hay evidencia de transferencia a robot real ni a otras tareas.
- Sin informacion sobre sesgos: no aplica el concepto de sesgo linguistico, pero tampoco se documenta el sesgo de la distribucion de datos de teleoperacion (operadores, condiciones iniciales, objetos).
- Riesgo de alucinacion no aplica, pero si el riesgo de acciones fuera de distribucion cuando el estado se aleja de los datos de entrenamiento, mitigado solo parcialmente por el critico IQL.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; debe conservarse el aviso de copyright.
- `.pt` son pickles de PyTorch: cargarlos solo en entornos de confianza y verificar los SHA-256 de `release.json` antes de usarlos.
- Artefacto de investigacion con 0 descargas y 0 likes; se recomienda validar su comportamiento en el simulador antes de integrarlo en cualquier flujo automatizado.
- No se documenta el numero de pasos de difusion, el espacio de acciones, la frecuencia de control ni el esquema exacto de observaciones; habra que consultar las configuraciones del repositorio de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-free-cf-idql
- Paper (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset `sim-square-narrow-c00-teleop-sobol`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset `sim-square-narrow-c01-dagger-sobol-with-cf`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-with-cf
- Dataset `sim-square-narrow-c01-sobol-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluacion `sim-square-narrow-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
