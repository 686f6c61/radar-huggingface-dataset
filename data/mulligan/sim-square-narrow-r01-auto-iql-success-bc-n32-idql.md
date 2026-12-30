# mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-idql

## Resumen

`sim-square-narrow-r01-auto-iql-success-bc-n32-idql` es un agente de aprendizaje por refuerzo offline basado en estado (no en imagen) desarrollado por el proyecto Mulligan, publicado en el repositorio de Hugging Face de la organizacion `mulligan`. Implementa IDQL (Implicit Q-Learning con actor de difusion) para la tarea de manipulacion simulada `sim-square-narrow`, en la que un brazo robotico debe insertar una pieza cuadrada en un hueco estrecho. No es un modelo de lenguaje: es un checkpoint de politica robótica de aproximadamente 1,4 GB que incluye cinco semillas de entrenamiento independientes.

El modelo se enmarca en una campana experimental de Mulligan (arXiv:2610.05882) que compara recetas de entrenamiento offline y autogenerado de datos para tareas de manipulacion. La variante `auto-iql-success-bc-n32` combina rollouts generados automaticamente por una politica IQL previa con filtrado por exito y entrenamiento de comportamiento (success BC), lo que permite iterar sobre datos sin teleoperacion adicional. Es relevante porque demuestra un flujo reproducible de RL offline con evaluacion a gran escala (8000 rollouts por semilla en una rejilla de estados iniciales reservada).

La evaluacion publicada muestra tasas de exito entre el 70,6 % y el 74,8 % segun la semilla, con un maximo de 5984/8000 rollouts exitosos en `seed-1`. El modelo se distribuye con licencia MIT y esta pensado para su uso dentro del framework Mulligan, no como artefacto autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL), politica basada en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observa el estado del entorno en cada paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`), mas `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones y un critico Q escalar entrenado con Implicit Q-Learning (IQL). El actor genera acciones mediante muestreo por difusion y se selecciona la accion candidata segun el valor estimado por el critico. La politica solo consume observaciones de estado del simulador `sim-square-narrow`, sin entrada visual ni de lenguaje. El checkpoint se entrenó hasta el paso 150001 con cinco semillas (1 a 5), cada una en su propia carpeta con su configuracion de ejecucion dentro del repositorio de codigo de Mulligan.

Los datos de entrenamiento provienen de dos conjuntos: `sim-square-narrow-c00-teleop-baseline` (demonstraciones de teleoperacion base) y `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` (rollouts generados automaticamente por una politica IQL previa con 32 muestras). La receta `auto-iql-success-bc-n32` filtra esos rollouts por exito y ajusta el actor de difusion con aprendizaje de comportamiento sobre las trayectorias exitosas, apoyandose en el critico IQL para evaluar acciones fuera de distribucion. No se especifica el numero total de transiciones de entrenamiento ni si se aplicaron tecnicas adicionales como ruido en las acciones o relabeling.

## Capacidades

- Control robótico de precision para la tarea `sim-square-narrow` de insercion de una pieza cuadrada en un hueco estrecho en simulacion.
- Politica basada en estado: recibe la observacion completa del simulador y produce la accion del actuador.
- Seleccion de acciones mediante critica Q aprendida (IQL) combinada con muestreo de difusion.
- No incorpora capacidades linguisticas, de vision, de codigo, de matematicas ni tool calling.
- No soporta agentes conversacionales ni razonamiento multi-paso en el sentido de un LLM; el razonamiento se limita al horizonte de control de la tarea.
- No dispone de modo de pensamiento ni capacidad de interactuar con herramientas externas.

## Casos de uso

- Entrenamiento offline en simulacion: usar el checkpoint como politica inicial para generar rollouts adicionales en `sim-square-narrow`, tal como hace la campana Mulligan con el conjunto `c02-auto-iql-success-bc-n32-policy-rollouts`, alimentando rondas posteriores de RL offline.
- Evaluacion comparativa de recetas: servir como referencia de la receta `success-bc-n32` frente a otras variantes de la arena de politicas (Policy Arena) con la misma rejilla de estados iniciales.
- Transferencia a escenarios de insercion industrial: evaluar si la politica generaliza a variantes del entorno con tolerancias reducidas, disminuyendo la necesidad de teleoperacion intensiva.
- Investigacion en aprendizaje por imitación filtrado por exito: reproducir el flujo de filtrado de rollouts exitosos y ajuste del actor de difusion en tareas de manipulacion estrecha.
- Benchmarking de metodos de RL offline: comparar IDQL frente a otros algoritmos sobre el mismo conjunto de datos y la misma metrica de exito en 8000 rollouts.
- Prototipado de control de robots manipuladores en simulador: integrar el checkpoint en el framework Mulligan para validar pipelines de entrenamiento y evaluacion antes de pasar a hardware real.

## Benchmarks y rendimiento

Resultados de evaluacion sobre la rejilla de estados iniciales reservada `sim-square-narrow-r00-r03-eval` (32 estados iniciales por evaluacion, 8000 rollouts por semilla):

| Semilla | Exitos / totales | Tasa de exito |
|---|---|---|
| seed-1 | 5984 / 8000 | 74,8 % |
| seed-2 | 5862 / 8000 | 73,3 % |
| seed-3 | 5645 / 8000 | 70,6 % |
| seed-4 | 5915 / 8000 | 73,9 % |
| seed-5 | 5872 / 8000 | 73,4 % |

El rango entre semillas es de 70,6 % a 74,8 %, lo que indica una variabilidad moderada entre entrenamientos. No hay benchmarks comparativos con otros modelos publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion del modelo; el tamano del repositorio (1,4 GB) incluye los cinco checkpoints y los normalizadores, por lo que el checkpoint individual es inferior a esa cifra.
- GPU recomendadas: no disponible; el modelo es una politica robótica de difusion de tamano modesto y previsiblemente ejecutable en GPU consumer, pero no se especifica modelo minimo.
- Cabida en GPU consumer: probable por el tamano del checkpoint, aunque no esta confirmado en la documentacion.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); el flujo completo de entrenamiento y evaluacion se reproduce con los scripts del repositorio de codigo de Mulligan. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-auto-iql-success-bc-n32-idql` | no disponible | no aplica (control por estado) | 70,6 %-74,8 % de exito en `sim-square-narrow` | MIT | Hugging Face, organizacion `mulligan` |
| Otras variantes Mulligan (recetas de la campana `sim-square-narrow-r01`) | no disponibles | no aplica | no disponibles en la informacion | MIT | Hugging Face, organizacion `mulligan` |
| Alternativas fuera del proyecto Mulligan (p. ej. otros agentes IDQL/IQL para `sim-square-narrow`) | no disponibles | no aplica | no disponibles | no disponibles | no disponibles |

No se proporcionan datos de modelos comparables externos al proyecto en la informacion disponible.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-narrow`); no generaliza a otras tareas sin reentrenamiento.
- Politica basada en estado: no admite entrada visual ni de texto y no es un modelo de lenguaje.
- Evaluacion exclusivamente en simulacion; el rendimiento en robot real no esta documentado.
- Riesgo de fallo en estados iniciales fuera de la distribucion de entrenamiento; el 25-29 % de fallos en la evaluacion reservada indica que la politica no resuelve todos los episodios.
- Los archivos `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, segun advierte el propio autor.
- La licencia MIT permite uso comercial, pero no se documentan condiciones adicionales de atribucion ni garantias de idoneidad para produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; se trata de un artefacto de investigacion sin validacion de terceros.
- No se documentan sesgos especificos, pero el comportamiento hereda las limitaciones de los datos de teleoperacion y de los rollouts autogenerados de la campana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Arena de politicas (evaluaciones): https://arena.mulligan.page
- Organizacion de datasets: https://huggingface.co/mulligan
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts referenciado: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
