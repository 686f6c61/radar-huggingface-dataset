# mulligan/sim-square-narrow-r01-auto-iql-n32-divl

## Resumen

sim-square-narrow-r01-auto-iql-n32-divl es un agente de control robotico basado en estado (state-based) publicado por el usuario mulligan dentro del proyecto Mulligan, un entorno de evaluacion de politicas de aprendizaje por refuerzo para tareas de manipulacion simulada. No es un modelo de lenguaje: se trata de un checkpoint de politica (actor-critico) entrenado para la tarea `sim-square-narrow`, una variante estrecha de la tarea de encajar una pieza cuadrada en una ranura, y se distribuye como pesos de PyTorch (`policy.pt`) junto con estadisticas de normalizacion (`stats.json`).

El modelo pertenece a la ronda R1 del brazo `auto-iql-n32` y su innovacion principal es el uso de un critico distribucional DIVL sobre un actor de difusion congelado heredado del checkpoint `sim-square-narrow-r01-auto-iql-n32-idql`. Se publican cinco semillas independientes (seed-1 a seed-5), todas en el paso de entrenamiento 150001, lo que permite analizar la varianza entre ejecuciones de un mismo recipe.

Su relevancia es metodologica y de reproducibilidad: el repositorio incluye configuraciones de ejecucion por semilla, hashes SHA-256 de cada fichero en `release.json` y resultados de evaluacion en rejilla de estados iniciales retenidos, lo que facilita comparaciones controladas entre variantes de critico (IDQL frente a DIVL) sobre la misma politica base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico fuera de politica (off-policy); actor de difusion congelado y critico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente state-based, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), mas `stats.json` y `release.json` |

## Arquitectura y entrenamiento

La politica es un agente state-based que combina un actor de difusion congelado, heredado del checkpoint `sim-square-narrow-r01-auto-iql-n32-idql`, con un critico distribucional DIVL entrenado en esta ronda. El entrenamiento se realiza en simulacion sobre la tarea `sim-square-narrow`, con datos procedentes de dos fuentes: el dataset de teleoperacion base `sim-square-narrow-c00-teleop-baseline` y el dataset de rollouts de politica `sim-square-narrow-c01-auto-iql-n32-policy-rollouts`. Se publican cinco semillas (1 a 5), cada una en su propia carpeta, todas detenidas en el paso 150001, con sus configuraciones de ejecucion correspondientes en el repositorio de codigo de Mulligan.

El enfoque DIVL (critico distribucional) sustituye o complementa al critico de la variante IDQL, manteniendo el actor fijo para aislar el efecto del critico en el rendimiento final. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas adicionales de regularizacion o ajuste fino; tampoco se detalla la arquitectura interna de la red del actor o del critico (capas, dimensiones, tipo de encoder).

## Capacidades

- Control robotico de manipulacion en simulacion para la tarea `sim-square-narrow` (insercion de pieza cuadrada en ranura estrecha).
- Politica state-based: consume observaciones de estado del entorno, no imagenes ni texto.
- Generacion de acciones continuas mediante actor de difusion (muestreo iterativo de acciones).
- Estimacion de valor con critico distribucional DIVL, util para analisis de incertidumbre y evaluacion fuera de linea.
- Reproducibilidad multi-semilla: cinco checkpoints independientes con configuraciones de ejecucion trazables.
- Evaluacion estandarizada sobre rejilla de estados iniciales retenidos (32 estados por semilla).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo fuera de politica: comparar el efecto de un critico DIVL frente a IDQL manteniendo el actor congelado, usando los cinco checkpoints como replicas para medir varianza entre semillas.
- Reproduccion de experimentos: las configuraciones `release/run-configs/...__seed-N.json` y los hashes de `release.json` permiten reentrenar exactamente cada checkpoint y verificar la integridad de los artefactos.
- Benchmarking de politicas de manipulacion: la rejilla de evaluacion retenida de 32 estados iniciales y los recuentos de exito publicados sirven como linea base para nuevas variantes en la tarea `sim-square-narrow`.
- Analisis de robustez ante condiciones iniciales: con 8000 rollouts por semilla se puede estudiar la distribucion de fallos y la sensibilidad a la posicion inicial de la pieza.
- Destilacion o inicializacion de politicas: el actor congelado puede reutilizarse como profesor o punto de partida en recetas posteriores dentro del mismo entorno simulado.
- Docencia y divulgacion de RL fuera de politica: el paquete compacto (1,4 GB) y la licencia MIT facilitan su uso en cursos y talleres sin restricciones comerciales.
- Integracion en pipelines de evaluacion automatizada: el formato `policy.pt` + `stats.json` se carga directamente en el codigo de Mulligan para lanzar evaluaciones por lotes en simulacion.

## Benchmarks y rendimiento

Resultados de evaluacion en la rejilla de estados iniciales retenidos del dataset `sim-square-narrow-r00-r03-eval`, con N=32 estados iniciales por semilla:

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 5940/8000 | 74,25 % |
| seed-2 | 32 | 5821/8000 | 72,76 % |
| seed-3 | 32 | 5591/8000 | 69,89 % |
| seed-4 | 32 | 6138/8000 | 76,73 % |
| seed-5 | 32 | 6162/8000 | 77,03 % |

La media de las cinco semillas es de 5930,4/8000, aproximadamente un 74,13 % de exito, con un rango de 69,89 % a 77,03 %, lo que indica una variabilidad entre semillas de unos 7 puntos porcentuales. No se han publicado en la informacion disponible resultados comparativos con la variante IDQL ni con otros metodos en la misma rejilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (1,4 GB) incluye cinco checkpoints, por lo que cada uno ocupa previsiblemente unos cientos de MB, pero no se detalla la cifra exacta.
- GPU recomendadas: no disponible; al ser un agente state-based de simulacion, cabe esperar que funcione en GPU de consumo, pero no se confirma en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el tamano reducido del checkpoint sugiere que si, sin datos oficiales.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en el codigo de Mulligan; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Tasa de exito | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r01-auto-iql-n32-divl (este) | sim-square-narrow | no disponible | no aplica | 69,89-77,03 % (5 semillas) | MIT | Hugging Face |
| sim-square-narrow-r01-auto-iql-n32-idql | sim-square-narrow | no disponible | no aplica | no disponible en esta ficha | MIT (presumible) | Hugging Face |
| Otras variantes de la campana Mulligan R1 | sim-square-narrow | no disponible | no aplica | no disponible | MIT (presumible) | Hugging Face |

La comparacion directa con la variante IDQL es la mas relevante, ya que comparte actor congelado y solo difiere en el critico; sin embargo, los resultados de esa variante no se incluyen en la informacion proporcionada. No se dispone de datos de modelos externos comparables en la misma tarea y rejilla de evaluacion.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea `sim-square-narrow`; no generaliza a otras tareas de manipulacion ni a entornos reales sin reentrenamiento o adaptacion.
- Es un agente state-based: no procesa imagenes, texto ni audio, por lo que no puede emplearse como modelo de lenguaje ni en pipelines multimodales.
- Los pesos son pickles de PyTorch (`.pt`); deben cargarse solo en entornos de confianza, tal como advierte el propio autor, por el riesgo de ejecucion de codigo arbitrario.
- La tasa de exito media ronda el 74 %, con un minimo del 69,89 % en seed-3; en produccion real esto implica una tasa de fallo de aproximadamente uno de cada cuatro episodios en la rejilla evaluada.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el modelo no es linguistico; esos criterios no aplican.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias y sin documentacion sobre seguridad en robots reales.
- No se especifican los detalles de la red (tamano, capas) ni el coste computacional de entrenamiento, lo que limita la planificacion de recursos.
- Los resultados de evaluacion corresponden a simulacion con estados iniciales retenidos; el rendimiento en el mundo real o con distribuciones de estados distintas no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-n32-divl
- Checkpoint del actor congelado (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-n32-idql
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
