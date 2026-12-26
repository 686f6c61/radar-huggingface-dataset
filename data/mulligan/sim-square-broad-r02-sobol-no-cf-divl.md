# mulligan/sim-square-broad-r02-sobol-no-cf-divl

## Resumen

`mulligan/sim-square-broad-r02-sobol-no-cf-divl` es un checkpoint de agente robotico basado en estado publicado por el proyecto Mulligan (arXiv:2610.05882), un marco de aprendizaje por refuerzo offline para politica robotica. En concreto, es la ronda R2 de la tarea de simulacion `sim-square-broad`, en la variante `sobol-no-cf`, y contiene un agente DIVL que combina un actor de difusion congelado heredado del modelo `sim-square-broad-r02-sobol-no-cf-idql` y un critico distribucional (DIVL).

El repositorio no es un modelo de lenguaje: no genera texto, no razona y no procesa lenguaje natural. Es una politica de control que mapea observaciones de estado (no vision) a acciones motoras, entrenada con datos de teleoperacion, DAgger y rollouts de politica, y evaluada sobre una rejilla de estados iniciales reservados. El paquete incluye cinco checkpoints, uno por semilla (seed-1 a seed-5), todos en el paso de entrenamiento 250001, con pesos en `policy.pt` y estadisticas en `stats.json`.

Su relevancia es metodologica: sirve como referencia reproducible de una ablacion concreta (sin counterfactuales, `no-cf`, y con critic DIVL) dentro de un estudio mas amplio de aprendizaje de politicas en simulacion. El tamano total del repositorio es de 1,4 GB y la licencia es MIT. Las evaluaciones publicadas reportan tasas de exito de entre el 74,6 % y el 77,5 % sobre 30000 rollouts por semilla en el conjunto `sim-square-broad-r00-r03-eval`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente sobre estado con actor de difusion congelado y critico distribucional DIVL (aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de control, no secuencial linguistico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) junto con `stats.json`; metadatos de integridad en `release.json` |
| Tarea | `sim-square-broad` |
| Ronda del modelo | R2 |
| Brazo / variante | `sobol-no-cf` |
| Celda de campana | `square_broad_r2_sobol_no_cf_human_only` |
| Semillas incluidas | seed-1, seed-2, seed-3, seed-4, seed-5 |
| Paso de entrenamiento | 250001 |
| Actor congelado procedente de | `mulligan/sim-square-broad-r02-sobol-no-cf-idql` |
| Pipeline declarado | robotics |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un agente que consume observaciones de estado (sin vision, segun la model card: "state-based agent") y produce acciones de control. El actor es una politica de difusion que se mantiene congelada durante esta fase y proviene del checkpoint `sim-square-broad-r02-sobol-no-cf-idql`; la parte entrenada en esta ronda es un critico distribucional DIVL, lo que situa el metodo en la familia de aprendizaje por refuerzo offline con criticos de distribucion de retorno.

El entrenamiento se realizo sobre cinco conjuntos de datos: `sim-square-broad-c00-teleop-sobol` (demostraciones de teleoperacion), dos conjuntos DAgger (`c01-dagger-sobol-no-cf` y `c02-dagger-sobol-no-cf`) y dos conjuntos de rollouts de politica (`c01-sobol-policy-rollouts` y `c02-mulligan-policy-rollouts`). La variante `no-cf` indica la ausencia de contrafactuales en la recogida de datos. Se publican cinco semillas independientes, cada una con su fichero de configuracion (`release/run-configs/sim-square-broad-r02-sobol-no-cf-divl__seed-N.json`) en el repositorio de codigo del proyecto. No se especifican en la informacion disponible el numero de tokens, el numero de transiciones ni detalles de la funcion de perdida del critico.

## Capacidades

- Generacion de acciones de control en simulacion para la tarea `sim-square-broad` a partir de observaciones de estado.
- Aprendizaje por refuerzo offline con critico distribucional (DIVL) acoplado a un actor de difusion congelado.
- Politica determinista o estocastica segun el muestreo del actor de difusion (dependiente de la implementacion del codigo, no detallada en la model card).
- No incluye generacion de texto, razonamiento simbolico, codigo, matematicas ni capacidades multilingues.
- No incluye vision, audio ni procesamiento de lenguaje natural.
- No se documenta soporte de tool calling, function calling ni ejecucion de agentes multi-paso.

## Casos de uso

- Reproduccion de resultados de investigacion: los cinco checkpoints permiten replicar la evaluacion sobre la rejilla de estados iniciales reservados del conjunto `sim-square-broad-r00-r03-eval` y verificar la varianza entre semillas (tasas de exito entre 74,6 % y 77,5 %).
- Linea base para ablaciones: al ser una variante `no-cf` con critic DIVL, sirve como punto de comparacion frente a las variantes con contrafactuales o con critic IDQL dentro del mismo estudio Mulligan.
- Generacion de datos de rollouts: la politica puede ejecutarse en el simulador para recolectar trayectorias etiquetadas por exito, que alimenten rondas posteriores de DAgger o entrenamiento offline.
- Analisis del critico distribucional: el par `policy.pt` y `stats.json` permite inspeccionar las predicciones de distribucion de retorno del critico en estados del simulador y estudiar su calibracion.
- Evaluacion estandarizada en simulacion de manipulation: util para medir el impacto de tecnicas de RL offline en tareas de control continuo sin necesidad de hardware robotico.
- Validacion de infraestructura de entrenamiento: los ficheros de configuracion por semilla y `release.json` con SHA-256 permiten trazar la reproducibilidad de la pipeline antes de escalar a otras tareas del proyecto.
- Prototipado de politicas iniciales para transferencia sim-a-real: el agente entrenado en simulacion puede usarse como inicializacion en experimentos de ajuste fino con teleoperacion real (requiere validacion adicional, no documentada).

## Benchmarks y rendimiento

Evaluacion sobre la rejilla de estados iniciales reservados, conjunto `sim-square-broad-r00-r03-eval`, con 32 estados iniciales por semilla y 30000 rollouts por semilla:

| Semilla | N (estados iniciales) | Exitos / rollouts | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 22392 / 30000 | 74,64 % |
| seed-2 | 32 | 23259 / 30000 | 77,53 % |
| seed-3 | 32 | 22388 / 30000 | 74,63 % |
| seed-4 | 32 | 22873 / 30000 | 76,24 % |
| seed-5 | 32 | 23096 / 30000 | 76,99 % |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo, ni comparaciones directas con otras variantes en forma de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,4 GB repartido en cinco semillas, por lo que un solo checkpoint individual deberia ser un subconjunto de ese tamano. El cuello de botella real es la ejecucion del simulador `sim-square-broad`, no los parametros del modelo.
- GPU recomendadas: no disponibles. No se publican requisitos minimos ni perfiles de GPU.
- Cabe en GPU consumer: presumiblemente si, dado el tamano del repositorio, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp). Los pesos son PyTorch pickles (`policy.pt`) consumidos junto a `stats.json`, con configuraciones de ejecucion en el repositorio de codigo de Mulligan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r02-sobol-no-cf-divl` | no disponible | no aplica | 74,63 % - 77,53 % de exito (30000 rollouts/semilla) | MIT | Hugging Face, 5 semillas |
| `mulligan/sim-square-broad-r02-sobol-no-cf-idql` | no disponible | no aplica | no disponible en la informacion proporcionada | MIT (presumible, no confirmado) | Hugging Face; es el origen del actor congelado |
| Otras variantes Mulligan (rondas R0-R3) | no disponible | no aplica | no disponible | MIT en el proyecto | Repositorio Mulligan y Policy Arena |

No se dispone de datos suficientes para una comparativa numerica con alternativas externas al proyecto Mulligan.

## Limitaciones y advertencias

- Especificidad de dominio: el agente solo esta entrenado para la tarea `sim-square-broad` en simulacion; no es transferible sin reentrenamiento o ajuste a otras tareas o entornos reales.
- Dependencia de estado: es un agente "state-based", sin percepcion visual; no puede operar si el entorno solo proporciona observaciones de imagen.
- Rendimiento probabilistico: con tasas de exito entre el 74,6 % y el 77,5 %, entre uno de cada cuatro y uno de cada cinco rollouts falla; no es una politica apta para produccion sin supervision.
- Varianza entre semillas de aproximadamente 3 puntos porcentuales, lo que hay que tener en cuenta al comparar ablaciones.
- Riesgo de sobreajuste a la distribucion de estados iniciales de simulacion; no se documenta evaluacion fuera de distribucion ni en hardware real.
- Formato de pesos inseguro: los ficheros `.pt` son pickles de PyTorch; la propia model card advierte de cargarlos unicamente en entornos de confianza.
- Licencia MIT: permisiva para uso comercial, pero no se documentan patentes, terminos del simulador subyacente ni restricciones de los datasets asociados.
- Ausencia de datos clave: no se publican numero de parametros, requisitos de hardware, latencia ni configuraciones de despliegue estandarizadas.
- Sesgos: no se documentan sesgos especificos, pero el agente hereda los sesgos de las demostraciones de teleoperacion y de los rollouts de las politicas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-sobol-no-cf-divl
- Actor congelado de origen (IDQL): https://huggingface.co/mulligan/sim-square-broad-r02-sobol-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Paper (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-no-cf
- Rollouts de politica c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-sobol-no-cf
- Rollouts de politica c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
