# mulligan/sim-square-broad-r01-auto-filtered-bc-n1-idql

## Resumen

`mulligan/sim-square-broad-r01-auto-filtered-bc-n1-idql` es un agente de control robotico basado en estado (state-based) publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882). Se trata de una politica IDQL: un actor de difusion entrenado junto a un critico IQL escalar, almacenada en el checkpoint `policy.pt` acompanado de `stats.json` con los normalizadores. El modelo resuelve la tarea simulada `sim-square-broad` en su ronda de modelo R1, dentro del brazo experimental `auto-filtered-bc-n1` y de la celda de campana `iterative-IL comparator`.

El entrenamiento combina un dataset de teleoperacion base (`sim-square-broad-c00-teleop-baseline`) con rollouts generados por una politica compartida de BC automatico (`sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts`), y se publican cinco semillas (seed-1 a seed-5) con checkpoint en el paso 250001. La relevancia actual es doble: por un lado, expone un comparador de imitation learning iterativo con evaluacion a gran escala (30 000 rollouts por semilla sobre una rejilla de estados iniciales no vistos); por otro, la ronda de evaluacion muestra tasas de exito en torno al 48-50 %, lo que permite analizar la varianza entre semillas en un mismo brazo experimental.

El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT, con el codigo de la receta de reentrenamiento y las configuraciones en el repositorio GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico IQL escalar (IDQL, state-based) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: politica de control basada en observacion de estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), junto con `stats.json` para normalizadores |

## Arquitectura y entrenamiento

El modelo implementa un agente IDQL (Implicit Diffusion Q-Learning): un actor de difusion que genera acciones condicionadas por el estado y un critico IQL escalar que puntua las muestras del actor. En la practica, el actor se entrena mediante imitation learning sobre datos filtrados, y el critico se aprende con Q-learning offline fuera de politica, de modo que la seleccion de acciones de la difusion puede ponderarse segun el valor estimado. El checkpoint publicado es `policy.pt` (un pickle de PyTorch) junto con `stats.json`, que contiene los estadisticos de normalizacion necesarios para ejecutar la politica con las mismas escalas de entrada y salida que en el entrenamiento.

El entrenamiento parte de dos datasets: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperacion) y `sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una politica BC compartida). El brazo `auto-filtered-bc-n1` sugiere un protocolo de imitation learning iterativo en el que los rollouts se filtran automaticamente antes de reentrenar. Se publican cinco semillas independientes, cada una con su configuracion de ejecucion referenciada en `release/run-configs/` dentro del repositorio de codigo, y todas alcanzan el paso de entrenamiento 250001. No se dispone de datos sobre el numero total de tokens, transiciones o episodios utilizados.

## Capacidades

- Generacion de acciones de control continuo a partir de observaciones de estado en el entorno simulado `sim-square-broad`.
- Seleccion de acciones guiada por valor mediante el critico IQL escalar acoplado al actor de difusion.
- Imitation learning offline a partir de demostraciones de teleoperacion y de rollouts filtrados automaticamente.
- Ejecucion reproducible por semilla: cinco checkpoints independientes (seed-1 a seed-5), cada uno con su configuracion de entrenamiento.
- Evaluacion masiva sobre rejillas de estados iniciales no vistos (30 000 rollouts por semilla en el dataset de evaluacion enlazado).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling, agentes conversacionales ni multilingues: es una politica de robotica, no un modelo de lenguaje.

## Casos de uso

- Evaluacion comparativa de imitation learning iterativo: usar los cinco checkpoints de seed como linea base del brazo `auto-filtered-bc-n1` y comparar su tasa de exito con otros brazos de la misma campana sobre la misma rejilla de estados iniciales.
- Control de manipulacion en simulacion: desplegar la politica en el entorno `sim-square-broad` para resolver la tarea de manipulacion tipo "square" a partir de observaciones de estado.
- Analisis de varianza entre semillas: los resultados por semilla (48,0 % a 50,4 %) permiten estimar la sensibilidad del algoritmo de entrenamiento a la inicializacion aleatoria antes de escalar a experimentos mas costosos.
- Generacion de datos de entrenamiento: emplear la politica como generador de rollouts para nuevas rondas de filtrado automatico y reentrenamiento, tal como se hizo en la campana c01/c02.
- Validacion de recetas de reentrenamiento: las configuraciones de ejecucion publicadas en el repositorio permiten reproducir cada checkpoint y verificar que la receta de IDQL con filtrado automatico funciona de extremo a extremo.
- Investigacion en aprendizaje offline por refuerzo: servir como referencia practica de IDQL (actor de difusion + critico IQL) con evaluacion a gran escala en un entorno simulado controlado.
- Ablaciones de filtrado de datos: comparar el rendimiento de esta politica con el de politicas entrenadas sin filtrado automatico para medir el impacto del filtrado en la tasa de exito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de uso general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion publicada corresponde a la tarea `sim-square-broad` sobre una rejilla de estados iniciales no vistos (dataset `sim-square-broad-r00-r03-eval`, N=1 por semilla, 30 000 rollouts por semilla):

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30000 | 15117 | 50,39 % |
| seed-2 | 30000 | 14557 | 48,52 % |
| seed-3 | 30000 | 15120 | 50,40 % |
| seed-4 | 30000 | 14392 | 47,97 % |
| seed-5 | 30000 | 14622 | 48,74 % |

La media de las cinco semillas se situa en torno al 49,2 % de exito, con una dispersion de aproximadamente 2,4 puntos porcentuales entre la mejor (seed-3) y la peor (seed-4). No se provide informacion sobre la metrica de evaluacion de otros brazos de la campana, por lo que no es posible establecer una comparativa cuantitativa directa con ellos.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 1,4 GB, pero ese tamano incluye cinco checkpoints y los archivos auxiliares, no la huella de inferencia de un solo checkpoint.
- GPU recomendadas: no disponible. Al ser una politica state-based de tamano reducido (comparable a los agentes de difusion usados en RL offline), es previsible que quepa en GPU de consumo, aunque no se publican cifras de VRAM ni requisitos minimos.
- Compatibilidad con GPU de consumo: no disponible de forma explicita.
- Opciones de despliegue: el checkpoint es un pickle de PyTorch (`policy.pt`) cargable con `torch.load` en un entorno de confianza; no se documentan exportaciones a ONNX, GGUF ni integraciones con servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en sim-square-broad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mulligan/sim-square-broad-r01-auto-filtered-bc-n1-idql | IDQL state-based (actor de difusion + critico IQL) | no disponible | no aplica | 47,97-50,40 % (5 semillas) | MIT | Hugging Face |
| Otros brazos de la campana Mulligan sim-square-broad | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |
| Politicas BC sin filtrado automatico | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar este modelo con alternativas concretas de la misma categoria (agentes IDQL o politicas de imitation learning para manipulacion simulada). La informacion proporcionada solo identifica este checkpoint y los datasets asociados de la campana Mulligan.

## Limitaciones y advertencias

- Es una politica especifica de la tarea `sim-square-broad` en simulacion; no es un modelo de proposito general ni transferible sin reentrenamiento a otras tareas o entornos reales.
- La tasa de exito es de aproximadamente el 49 %, lo que implica que en torno a la mitad de los episodios no se completa la tarea.
- Existe una variacion notable entre semillas (del 47,97 % al 50,40 %), por lo que elegir un unico seed sin promediar puede sobreestimar o subestimar el rendimiento real.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse unicamente en entornos de confianza, tal como advierte la propia model card.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa lenguaje.
- La licencia MIT permite uso comercial, pero no se documentan garantias de seguridad para despliegue fisico en robots reales.
- No hay informacion sobre el numero de parametros, la VRAM necesaria ni la latencia, lo que dificulta planificar el despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no existe validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-filtered-bc-n1-idql
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts filtrados: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
