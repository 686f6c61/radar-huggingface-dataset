# mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql

## Resumen

`mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql` es un agente de control robótico basado en estados, entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) dentro del proyecto Mulligan (arXiv:2610.05882). Lo publica el autor `mulligan` en Hugging Face y resuelve una tarea concreta de manipulación simulada denominada `sim-square-narrow`: insertar una pieza cuadrada en un hueco estrecho.

El modelo combina un actor de difusión para generar acciones y un crítico escalar de IQL para evaluarlas, tal como indican los ficheros `policy.pt` (checkpoint de PyTorch) y `stats.json` (normalizadores de observaciones y acciones). No es un modelo de lenguaje ni de visión: la entrada son observaciones de estado del simulador y la salida son acciones de control.

Su relevancia es experimental: forma parte de la ronda R3 de una campaña de entrenamiento con cinco semillas y evalúa de forma sistemática el efecto de alimentar el entrenamiento con rollouts automáticos filtrados por éxito (`auto-iql-success-bc-n32`) sobre el rendimiento en la tarea. El repositorio ocupa 1,4 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, state-based) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (politica de control por paso; no aplica ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), acompanado de `stats.json` con normalizadores |

Tabla de configuracion de la campaña:

| Propiedad | Valor |
|---|---|
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R3 |
| Brazo (arm) | `auto-iql-success-bc-n32` |
| Celda de campana | `square_narrow_r3_auto_iql_success_bc_n32` |
| Semillas | 1, 2, 3, 4 y 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Se trata de un agente IDQL para entornos con observaciones de estado: un actor de difusión que modela la distribucion de acciones y un critico escalar entrenado con IQL. La campana etiqueta el brazo como `auto-iql-success-bc-n32`, lo que indica entrenamiento con comportamiento filtrado por exito sobre rollouts generados automaticamente con 32 muestras por estado, combinado con datos de teleoperacion y de rondas anteriores. El checkpoint publicado corresponde al paso 150001 y se libera para cinco semillas independientes (seed-1 a seed-5), lo que permite estimar la varianza entre ejecuciones.

Los datos de entrenamiento provienen de cuatro conjuntos de la organizacion `mulligan`: `sim-square-narrow-c00-teleop-baseline` (teleoperacion base) y tres conjuntos de rollouts de politica etiquetados `c01-auto-iql-n32`, `c02-auto-iql-success-bc-n32` y `c03-auto-iql-success-bc-n32`. No se detallan en la informacion disponible el numero total de transiciones, la composicion exacta del dataset ni si hubo etapas adicionales de optimizacion; las recetas de reentrenamiento y las configuraciones de ejecucion estan en el repositorio de codigo de Mulligan en GitHub.

## Capacidades

- Generacion de acciones de control continuo para la tarea simulada `sim-square-narrow` a partir de observaciones de estado.
- Politica multimodal de salida, propia de un actor de difusion, util para tareas con ambiguedad en la accion.
- Evaluacion de acciones mediante critico escalar IQL, orientada a aprendizaje offline y filtrado por exito.
- Reproducibilidad con cinco semillas y configuraciones de ejecucion por semilla.
- No dispone de generacion de texto, codigo, matematicas, vision, audio ni capacidades linguisticas.
- No dispone de soporte de tool calling, function calling ni razonamiento multi-paso.
- No es un modelo conversational ni soporta agentes de proposito general.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: comparar el brazo `auto-iql-success-bc-n32` frente a otros brazos de la campana Mulligan usando los cinco checkpoints y el dataset de evaluacion, para medir el efecto del filtrado por exito con 32 muestras.
- Reentrenamiento reproducible de la politica: cargar `policy.pt` y `stats.json` y ejecutar las recetas del repositorio de codigo de Mulligan para regenerar exactamente cada checkpoint con su configuracion de semilla.
- Evaluacion de robustez en la tarea de insercion: usar la rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`) para obtener tasas de exito por semilla y estimar la varianza del metodo.
- Analisis de ablaciones sobre datos sinteticos: comparar los conjuntos `c01`, `c02` y `c03` de rollouts automaticos para aislar la contribucion de los rollouts filtrados por exito frente a los no filtrados.
- Punto de partida para destilacion o imitacion en simulacion: emplear el agente como politico generador de rollouts adicionales en la misma tarea, con la cautela de que se evaluo unicamente en `sim-square-narrow`.
- Linea base para comparativas de metodos de imitation learning e IQL: la ronda R3 y las cinco semillas facilitan un punto de referencia cuantificado (tasas de exito entre 77,1 % y 79,1 %) frente a nuevas variantes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la rejilla de estados iniciales reservada, con 8000 rollouts por semilla (32 estados iniciales):

| Semilla | N initial-states | Exitos / intentos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 6175/8000 | 77,19 % |
| seed-2 | 32 | 6164/8000 | 77,05 % |
| seed-3 | 32 | 6197/8000 | 77,46 % |
| seed-4 | 32 | 6324/8000 | 79,05 % |
| seed-5 | 32 | 6218/8000 | 77,73 % |

Dataset de evaluacion: `mulligan/sim-square-narrow-r00-r03-eval`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplica por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 1,4 GB para cinco semillas, es decir, aproximadamente 280 MB por checkpoint en `.pt` de precision indeterminada (la card no especifica el tipo de datos).
- GPU recomendadas: no disponibles. El checkpoint es un `.pt` de PyTorch y puede cargarse en GPU CUDA o CPU; el autor no indica requisitos especificos ni modelos como A100, H100 o RTX 4090.
- Encaje en GPU de consumo: no publicado. Dado el tamano reducido de cada checkpoint, es previsible que quepa en GPUs de gama consumer con 8 GB o menos, pero el dato no esta en la informacion proporcionada.
- Opciones de despliegue: carga directa del checkpoint PyTorch con PyTorch; no se ofrecen GGUF, Ollama, vLLM ni TGI (no aplica a un agente de control). Las recetas de ejecucion y evaluacion estan en el repositorio de codigo de Mulligan.
- Latencia y throughput: no disponibles. No se han publicado mediciones de frecuencia de inferencia para el actor de difusion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de alineaciones cuantificadas con otros agentes de la misma campana. Como referencia interna de la propia serie Mulligan, el modelo esta acompanado de otros brazos y rondas no descritos en los datos; no se han publicado tablas comparativas con modelos externos ni disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r03-auto-iql-success-bc-n32-idql` | no disponible | no disponible | 77,1 %-79,1 % en `sim-square-narrow` (5 semillas, 8000 rollouts por semilla) | MIT | Hugging Face |
| Otros brazos de la campana Mulligan | no disponible | no disponible | no disponible | MIT | organizacion `mulligan` en Hugging Face |
| Modelos comparables externos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se describen sesgos en la informacion disponible. Al ser un modelo entrenado en simulacion, podria no transferir a hardware real sin datos del dominio fisico.
- Riesgo de fallo de politica: la tasa de exito es del 77-79 %, lo que implica un 21-23 % de fallos en la tarea simulada; no es un modelo apto para uso autonomo sin supervision.
- Multi-necesidad de contexto e idiomas: no aplica; el modelo no procesa lenguaje natural ni textos.
- Restricciones de licencia: MIT, sin restricciones de uso comercial conocidas; no obstante, la evaluacion cubre solo la tarea `sim-square-narrow` en simulacion.
- Caveat de seguridad en produccion: los ficheros `.pt` son pickles de PyTorch; la propia card advierte de cargarlos solo en entornos de confianza. Se registra el SHA-256 de cada fichero en `release.json`.
- Los datos de evaluacion solo cubren 32 estados iniciales reservados y la tarea simulada del brazo; no hay evidencia de generalizacion a otras tareas ni a entornos reales.

## Enlaces

- Modelo: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql
- Paper (arXiv): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de entrenamiento (teleoperacion base): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-success-bc-n32-policy-rollouts
- Organizacion: https://huggingface.co/mulligan
