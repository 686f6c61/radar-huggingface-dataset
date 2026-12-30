# mulligan/sim-square-narrow-r02-mulligan-idql

## Resumen

`sim-square-narrow-r02-mulligan-idql` es un agente de control robotico state-based entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusion) dentro del proyecto Mulligan, asociado al articulo arXiv:2610.05882 y al repositorio de codigo `ankile/mulligan`. El modelo resuelve una tarea concreta de manipulacion simulada denominada `sim-square-narrow`, en la que un agente debe completar una tarea de encaje cuadrado a partir del estado del entorno, sin observaciones visuales.

El checkpoint se publica como un unico fichero `policy.pt` (pickle de PyTorch) acompannado de `stats.json` con los normalizadores de observaciones y acciones, con un total de 1,4 GB en el repositorio. Incluye cinco semillas de entrenamiento independientes (`seed-1` a `seed-5`), todas detenidas en el paso 150001, lo que permite evaluar la varianza entre ejecuciones y no solo un resultado puntual.

Su relevancia es metodologica y de reproducibilidad: forma parte de una campana disennada para comparar recetas de recogida de datos y entrenamiento (`teleop-sobol`, `dagger-mulligan`, rollouts de politica) bajo una misma tarea y una misma rejilla de evaluacion, con resultados por rollout publicados en un dataset aparte. No es un modelo de lenguaje: no procesa texto ni imagenes, y su ambito de uso es la simulacion y la investigacion en aprendizaje por refuerzo offline y por imitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (diffusion policy) con critico escalar IQL, estado como entrada; checkpoint `policy.pt` en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de decision por paso, no modelo de secuencia; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (no se publican pesos en formatos cuantizados; solo checkpoint PyTorch) |
| Idiomas soportados | no disponible (no es un modelo linguistico; no procesa idioma) |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (pickle de PyTorch), mas `stats.json` con normalizadores |

Datos adicionales de la ficha del modelo: tarea `sim-square-narrow`, ronda de modelo R2, brazo `mulligan`, celda de campana `square_narrow_r2_mulligan_with_cf_human_only`, semillas 1 a 5, paso de entrenamiento 150001, 1,4 GB de repositorio, pipeline `robotics`, 0 descargas y 0 likes en el momento de la consulta. Fecha de creacion 2026-09-29, ultima actualizacion 2026-12-25.

## Arquitectura y entrenamiento

El agente es un IDQL en su variante state-based: un critico escalar entrenado con Implicit Q-Learning que estima valores de accion sin requerir consultas al entorno, y un actor generativo de difusion que modela la distribucion de acciones filtradas por el critico. En inferencia, la politica muestrea candidatas del proceso de difusion y selecciona las que el critico puntua mejor, lo que separa el aprendizaje de la funcion de valor del de la politica. Las observaciones y las acciones se normalizan con los valores registrados en `stats.json`, por lo que ese fichero es obligatorio para reproducir la inferencia.

El entrenamiento combina cinco conjuntos de datos de la organizacion `mulligan`: `sim-square-narrow-c00-teleop-sobol`, `sim-square-narrow-c01-dagger-mulligan`, `sim-square-narrow-c01-sobol-policy-rollouts`, `sim-square-narrow-c02-dagger-mulligan` y `sim-square-narrow-c02-mulligan-policy-rollouts`. Es decir, mezcla teleoperacion inicial con datos agregados por DAgger y rollouts de politicas de campañas anteriores. La configuracion exacta de cada semilla esta en `release/run-configs/sim-square-narrow-r02-mulligan-idql__seed-<n>.json` dentro del repositorio de codigo de Mulligan, que incluye las recetas para reentrenar cada checkpoint. No se publica en la informacion disponible el numero de transiciones, la composicion porcentual de cada dataset ni el esquema de recompensa.

## Capacidades

- Control continuo a partir de estado: genera acciones para la tarea de simulacion `sim-square-narrow` condicionadas a la observacion del entorno.
- Politica generativa de difusion: representa distribuciones multimodales de acciones, util cuando existen varias trayectorias validas.
- Filtrado por critico: el critico IQL permite puntuar y filtrar muestras de accion generadas, lo que da un mecanismo de mejora sin entorno interactivo.
- Evaluacion reproducible con cinco semillas independientes y resultados por rollout publicados en un dataset externo.
- Sin capacidades de lenguaje natural, vision, audio, codigo, tool calling ni razonamiento multi-paso: no hay interfaz conversacional ni agentica.
- Sin soporte multicapa/multilingue: no es un modelo linguistico.
- Reentrenamiento completo: las configuraciones de ejecucion y las recetas de entrenamiento estan publicadas en el repositorio de codigo.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: sirve como referencia entrenada y reproducible para comparar variantes de IDQL frente a otras recetas sobre la misma tarea y la misma rejilla de evaluacion.
- Estudio de varianza entre semillas: los cinco checkpoints permiten medir cuanto oscila el rendimiento con la inicializacion, en lugar de reportar una sola ejecucion.
- Comparativa de estrategias de recogida de datos: al estar acompanado de los datasets de teleoperacion, DAgger y rollouts, permite analisis ablativos sobre que combinacion de datos produce el mejor agente.
- Generacion de contenido para DAgger: los politicas entrenadas se usan para producir rollouts etiquetados que alimentan ciclos de agregacion de datos en la siguiente ronda de campana.
- Simulacion de politicas de manipulacion en entornos cuadrados estrechos: escenario controlado para medir tasas de exito antes de trasladar una receta a entornos mas complejos.
- Auditoria de reproducibilidad: el `release.json` con hashes SHA-256 de cada fichero y los `run-configs` permiten verificar que un checkpoint corresponde a la configuracion declarada.
- Evaluacion comparativa en la Policy Arena del proyecto: el checkpoint puede enviarse a la evaluacion publica del proyecto para compararse con otros brazos de la campana.

## Benchmarks y rendimiento

Los unicos resultados publicados son evaluaciones de exito en la tarea `sim-square-narrow` sobre una rejilla de estados iniciales retenida, en el dataset `sim-square-narrow-r00-r03-eval`, con N = 8000 rollouts por semilla (el campo `N` de la tabla original vale 1, lo que no coincide con la cuenta de exitos; se reproduce tal cual en la informacion).

| Semilla | Dataset de evaluacion | Exitos / total | Tasa de exito |
|---|---|---|---|
| `seed-1` | `sim-square-narrow-r00-r03-eval` | 7666 / 8000 | 95,8 % |
| `seed-2` | `sim-square-narrow-r00-r03-eval` | 7687 / 8000 | 96,1 % |
| `seed-3` | `sim-square-narrow-r00-r03-eval` | 7585 / 8000 | 94,8 % |
| `seed-4` | `sim-square-narrow-r00-r03-eval` | 7653 / 8000 | 95,7 % |
| `seed-5` | `sim-square-narrow-r00-r03-eval` | 7566 / 8000 | 94,6 % |

El rango entre la mejor y la peor semilla es de 121 fallos, es decir, 1,5 puntos porcentuales de tasa de exito (94,6 % frente a 96,1 %). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible, ya que la naturaleza del modelo no es la de un modelo generativo generalista.

## Requisitos de hardware

- El repositorio ocupa 1,4 GB e incluye cinco checkpoints, uno por semilla; un solo checkpoint ronda por tanto las centenas de MB, aunque el desglose por fichero no esta publicado.
- El numero de parametros no se declara, por lo que no puede darse una estimacion fiable de VRAM a partir de la tabla de especificaciones; como orientacion, los pesos ocupan el tamano del fichero `policy.pt` y el muestreo de difusion anade memoria de activaciones proporcional al numero de pasos de denoising y al lote de candidatas evaluadas por el critico.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 ni otras) en la informacion disponible.
- Al ser una politica state-based de formato PyTorch, cabe en GPU de consumo en principio, pero no se publican medidas que confirmen en que modelos concretos ni con que ocupacion.
- Opciones de despliegue: carga directa del checkpoint PyTorch en el entorno de evaluacion del proyecto Mulligan; no se ofrece version GGUF, ONNX, TensorRT ni paquetes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput no disponibles. Advertencia relevante: el coste por decision de una politica de difusion depende del numero de pasos de muestreo y del numero de candidatas filtradas por el critico, ambos parametros de la configuracion no publicados.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de fichas de modelos comparables con especificaciones verificables (mismo tamano, misma tarea o mismo algoritmo). La comparativa mas cercana es la que permite el propio proyecto, frente a otros brazos y rondas de la misma campana (`square_narrow_r2_mulligan_with_cf_human_only` y campanas `r00` a `r03`), cuyos resultados se consultan en la Policy Arena del proyecto.

| Dimension | Este modelo (R2, brazo `mulligan`) | Otros brazos de la campana | Modelos generalistas de texto |
|---|---|---|---|
| Tarea | `sim-square-narrow` (control simulado) | misma tarea, distinta receta de datos | no aplica |
| Arquitectura | IDQL: actor de difusion + critico IQL | no disponible en la informacion | transformer |
| Parametros | no disponible | no disponible | no comparable |
| Contexto | no aplica | no aplica | no comparable |
| Rendimiento | 94,6 % - 96,1 % de exito (8000 rollouts por semilla) | no disponible en la informacion | no comparable |
| Licencia | MIT | no disponible | variable |
| Disponibilidad | Hugging Face, cinco semillas | no disponible | variable |

## Limitaciones y advertencias

- Ambito estrictamente acotado: solo resuelve la tarea simulada `sim-square-narrow` a partir del estado; no generaliza a otras tareas ni a entradas visuales o de lenguaje.
- No es un modelo de lenguaje: usar esta ficha como referencia de un sistema conversacional es un error de categoria.
- Sesgos: no se documentan sesgos en la informacion disponible, pero los datos provienen de teleoperacion humana y de rollouts de politicas propias, por lo que hereda las limitaciones de cobertura de esos estados iniciales y trayectorias.
- Sobrerrepresentacion de estados visitados: los rollouts de politica y DAgger concentran muestras en regiones del espacio de estados alcanzables por politicas previas; el rendimiento fuera de la rejilla evaluada no esta medido.
- El porcentaje de exito del 94,6 % - 96,1 % se obtuvo sobre una rejilla de estados iniciales retenida concreta; no debe extrapolarse a entornos reales ni a perturbaciones no evaluadas.
- Riesgo de fallo por dependencia de normalizadores: omitir `stats.json` o alterar la normalizacion invalida las trayectorias generadas.
- Seguridad de carga: los ficheros `.pt` son pickles de PyTorch y solo deben cargarse en entornos de confianza, tal como advierte el autor; los hashes SHA-256 verificables estan en `release.json`.
- Restricciones de licencia: MIT, permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se imponen clausulas de uso responsable adicionales en la informacion disponible.
- Inconsistencia documental: la tabla de evaluaciones declara `N = 1` por semilla mientras que los ratios de exitos indican 8000 rollouts; conviene verificar el campo `N` antes de citarlo.
- Datos ausentes que impiden un despliegue en produccion sin trabajo adicional: numero de parametros, esquema de recompensa, configuracion de difusion y entorno de simulacion exacto (no se detalla version del simulador).
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, por lo que no hay comunidad que haya validado el checkpoint de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-idql
- Articulo: https://arxiv.org/abs/2610.05882
- Codigo y recetas de entrenamiento: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organizacion de datasets: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion inicial: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
