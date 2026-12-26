# mulligan/sim-square-broad-r03-auto-iql-n32-idql

## Resumen

`sim-square-broad-r03-auto-iql-n32-idql` es un agente de control robótico en entornos simulados desarrollado por mulligan, publicado como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política de decisión (policy) entrenada con aprendizaje por refuerzo offline para la tarea `sim-square-broad`, que implica manipulación robótica sobre una mesa amplia con estados observados.

Técnicamente, implementa un agente IDQL (Implicit Q-Learning con política de difusión): un crítico escalar de IQL combinado con un actor de difusión generativo. El repositorio contiene cinco checkpoints (semillas 1 a 5) en formato PyTorch (`policy.pt`) junto con ficheros `stats.json` de normalización de observaciones, con un peso total de 1,4 GB.

Es relevante porque ejemplifica el flujo completo de entrenamiento auto-mejorado de políticas robóticas: combina datos de teleoperación humano (baseline) con rollouts generados automáticamente por políticas IQL iterativas (rondas c01 a c03), y publica evaluaciones reproducibles sobre una rejilla de estados iniciales reservados. La licencia MIT permite su reutilización comercial y académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, Implicit Q-Learning con Diffusion Policy) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de control continuo de horizonte episodico, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt` sin cuantizaciones GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de control robotico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`), un fichero por semilla; metadatos de normalizacion en `stats.json` |

## Arquitectura y entrenamiento

El modelo sigue el esquema IDQL: un critico Q escalar entrenado offline con el algoritmo IQL (Implicit Q-Learning) y un actor de difusion que genera acciones condicionadas por el estado y el valor del critico. La politica final selecciona acciones muestreando del actor de difusion y puntuandolas con el critico Q. Es una arquitectura fully state-based, sin entrada visual ni codificacion multimodal documentada en la informacion disponible.

El entrenamiento corresponde a la ronda R3, rama `auto-iql-n32`, con paso de entrenamiento 250001 y cinco semillas (1 a 5). Se alimenta de cuatro conjuntos de datos: la base de teleoperacion `sim-square-broad-c00-teleop-baseline` y tres lotes de rollouts generados por politicas IQL automaticas (`c01`, `c02`, `c03`), lo que evidencia un ciclo iterativo de recoleccion de datos auto-generados (DAgger-like / offline RL iterado). Las configuraciones de ejecucion explicitas viven en `release/run-configs/` del repositorio de codigo Mulligan, con recetas de reentrenamiento. No se documentan en la model card el numero total de transiciones, el tamano del actor de difusion ni los hiperparametros finos.

## Capacidades

- Control roboticos en entornos simulados: genera acciones continuas a partir de observaciones de estado para la tarea `sim-square-broad`.
- Aprendizaje por refuerzo offline: aprende de datos preexistentes (teleoperacion y rollouts previos) sin interaccion online durante el entrenamiento.
- Politica de difusion: modela distribuciones multimodales de acciones, adecuada para tareas con varias estrategias validas.
- Evaluacion reproducible: se publican cinco semillas independientes y resultados sobre una rejilla de estados iniciales reservada (N=32 por semilla, 30.000 rollouts por semilla).
- No soporta tool calling, agentes multi-paso en sentido LLM, capacidades multilingues ni razonamiento simbolico; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: sirve como punto de partida reproducible para comparar algoritmos IDQL frente a IQL, CQL o TD3+BC sobre la misma tarea y datasets.
- Entrenamiento iterado con datos auto-generados: el checkpoint puede usarse para generar nuevos rollouts y alimentar la siguiente ronda de entrenamiento, replicando el ciclo c01-c03 documentado en el repositorio.
- Evaluacion en banco de pruebas simulado: integrado en Policy Arena (arena.mulligan.page) permite contrastar las cinco semillas sobre la rejilla de estados iniciales reservada y medir varianza entre inicializaciones.
- Base para transferencia a tareas de manipulacion similares en simulacion: el actor de difusion y el normalizador `stats.json` pueden reentrenarse con recetas del repositorio Mulligan sobre otros datasets de la organizacion.
- Analisis de robustez y varianza: la publicacion de cinco semillas con tasas de exito entre 17.147/30.000 y 18.186/30.000 permite estudiar dispersion y sensibilidad al seed en algoritmos de RL offline.
- Referencia para validacion de infraestructura de entrenamiento: los ficheros `release.json` con SHA-256 de cada peso y los run-configs permiten verificar reproducibilidad de pipelines de RL.

## Benchmarks y rendimiento

Evaluacion sobre la rejilla de estados iniciales reservados del dataset `sim-square-broad-r00-r03-eval` (N=32 entornos iniciales, 30.000 rollouts por semilla):

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30.000 | 17.273 | 57,58 % |
| seed-2 | 30.000 | 18.186 | 60,62 % |
| seed-3 | 30.000 | 17.466 | 58,22 % |
| seed-4 | 30.000 | 17.147 | 57,16 % |
| seed-5 | 30.000 | 17.849 | 59,50 % |

Media aproximada: 58,62 % de exito; rango entre 57,16 % y 60,62 %. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) por no tratarse de un modelo linguistico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 1,4 GB, pero cada checkpoint (`policy.pt` por semilla) es sustancialmente menor; una politica de difusion de este tipo cabe en GPUs consumer.
- GPU recomendadas: no especificadas en la model card. Por el tamano del checkpoint (inferior a 1,4 GB) cabe en RTX 3060/4060, RTX 4090 o superiores; tambien puede ejecutarse en CPU para inferencia puntual.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM; no hay requisitos documentados.
- Opciones de despliegue: carga directa en PyTorch (los `.pt` son pickles de PyTorch; el autor advierte cargarlos solo en entornos confiables). No se documentan exportaciones a ONNX, TensorRT, vLLM ni formatos de inferencia alternativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| sim-square-broad-r03-auto-iql-n32-idql | IDQL (critico IQL + actor de difusion) | sim-square-broad | MIT | Hugging Face |
| IQL puro (referencia del propio proyecto) | IQL sin actor de difusion | sim-square-broad | no disponible en la informacion | no disponible |
| TD3+BC / CQL (alternativas offline RL) | Critico determinista o conservador | manipulacion simulada | no disponible | no disponible |
| Diffusion Policy (Chi et al.) | Actor de difusion supervisado | manipulacion simulada | no disponible | no disponible |

No se dispone de numeros comparativos publicados en la informacion proporcionada para otras politicas sobre la misma tarea y datasets; la comparacion cuantitativa debe realizarse usando la rejilla de evaluacion `sim-square-broad-r00-r03-eval`.

## Limitaciones y advertencias

- Especifico de tarea y simulacion: entrenado solo para `sim-square-broad` en simulacion; no hay evidencia de transferencia a robot real ni a otras tareas.
- Sin capacidades linguisticas: no puede usarse como modelo de lenguaje, chat ni generacion de texto.
- Riesgo de sobreajuste a distribucion de entrenamiento: las politicas offline RL son sensibles a cambios de estados iniciales y distribucion; la rejilla de evaluacion es finita (N=32 por semilla).
- Varianza entre semillas: la tasa de exito oscila entre 57,16 % y 60,62 %, unos 3,5 puntos de diferencia; hay que elegir semilla o promediar con criterio.
- Seguridad de carga: `policy.pt` es un pickle de PyTorch; el autor recomienda cargarlo solo en entornos confiables. Verificar hashes SHA-256 contra `release.json`.
- Normalizacion obligatoria: la inferencia debe aplicar `stats.json` correctamente; omitirlo degrada las acciones generadas.
- Licencia MIT sin restricciones comerciales, pero sin garantia de idoneidad para produccion; no hay documentacion de latencias ni soporte de despliegue gestionado.
- Idiomas y sesgos: no aplica el analisis de sesgos linguisticos, pero si los sesgos de la distribucion de teleoperacion y rollouts del dataset (politicas y configuraciones de simulacion concretas).

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-n32-idql
- Articulo: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organizacion de datasets: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-n32-policy-rollouts
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-n32-policy-rollouts
