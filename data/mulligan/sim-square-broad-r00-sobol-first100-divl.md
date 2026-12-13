# mulligan/sim-square-broad-r00-sobol-first100-divl

## Resumen

`mulligan/sim-square-broad-r00-sobol-first100-divl` es un agente de control robotico basado en estado (state-based) publicado por el autor `mulligan` dentro del proyecto Mulligan, un entorno de investigacion orientado a la evaluacion sistematica de politicas de robotica. No es un modelo de lenguaje: es un artefacto de aprendizaje por refuerzo compuesto por un actor de difusion congelado y un critico DIVL (Distributional Implicit Value Learning), empaquetado como `policy.pt` y `stats.json`. El repositorio pesa 1,4 GB e incluye cinco checkpoints independientes, uno por semilla (seed-1 a seed-5), todos entrenados hasta el paso 250001.

El modelo resuelve una tarea concreta de manipulacion en simulacion denominada `sim-square-broad`, correspondiente a la celda de campana `square_broad_r0_first100_sobol`, con la variante de datos de teleoperacion `sobol-first100`. El actor congelado proviene del checkpoint `sim-square-broad-r00-sobol-first100-idql`, de modo que este repositorio aporta unicamente el critico distribucional DIVL entrenado sobre esa politica fija.

Su relevancia es metodologica mas que de producto: forma parte de una campana que compara recetas de aprendizaje (IDQL frente a DIVL) sobre un mismo conjunto de datos y una misma rejilla de estados iniciales, con resultados de evaluacion publicados por rollout. Es util para investigadores que quieran reproducir la receta, auditar la varianza entre semillas o reutilizar el critico como componente de un pipeline de RL offline en robotica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de RL offline: actor de difusion congelado (heredado de la variante IDQL) mas critico DIVL distribucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el agente opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`.pt`) y metadatos en `stats.json`; artefactos de release en `release.json` |
| Tarea | `sim-square-broad` (manipulacion en simulacion) |
| Ronda de modelo | R0 |
| Brazo experimental | `sobol-first100` |
| Celda de campana | `square_broad_r0_first100_sobol` |
| Semillas incluidas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1,4 GB |
| Dataset de entrenamiento | `mulligan/sim-square-broad-c00-teleop-sobol-first100` |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. Por un lado, un actor de difusion congelado que se importa del checkpoint `sim-square-broad-r00-sobol-first100-idql`; al estar congelado, no se actualiza durante el entrenamiento de este repositorio y actua como generador de acciones de referencia. Por otro, un critico DIVL de naturaleza distribucional, que aprende la distribucion de retornos en lugar de unicamente el valor esperado, lo que en RL offline ayuda a mitigar el sobreajuste a acciones fuera de distribucion. El resultado se serializa en `policy.pt` junto con estadisticas de normalizacion en `stats.json`.

El entrenamiento se realizo sobre el dataset de teleoperacion `sim-square-broad-c00-teleop-sobol-first100`, con cinco ejecuciones independientes que comparten receta y difieren solo en la semilla. Cada checkpoint tiene su propio fichero de configuracion de ejecucion (`release/run-configs/sim-square-broad-r00-sobol-first100-divl__seed-N.json`) en el repositorio de codigo de Mulligan, cuyas recetas permiten reentrenar cada checkpoint. No se especifican en la informacion disponible el numero de transiciones del dataset, la composicion exacta de las observaciones ni los hiperparametros de entrenamiento (tasa de aprendizaje, tamano de lote, numero de pasos de difusion).

## Capacidades

- Control robotico en simulacion para la tarea `sim-square-broad`, a partir de observaciones de estado (no de imagenes ni de texto).
- Generacion de acciones mediante muestreo de un actor de difusion congelado, con seleccion o evaluacion guiada por el critico DIVL.
- Estimacion distribucional de retornos: el critico modela la distribucion de valor, no solo la media.
- Reproducibilidad por semilla: cinco checkpoints independientes permiten medir varianza de la politica.
- Evaluacion estandarizada sobre una rejilla fija de estados iniciales, con resultados por rollout publicados en un dataset aparte.
- No soporta tool calling, function calling, razonamiento multi-paso simbolico, capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos de RL offline: cargar `policy.pt` de cada semilla y reejecutar la rejilla de evaluacion `sim-square-broad-r00-r03-eval` para verificar las tasas de exito publicadas y la dispersion entre semillas.
- Comparativa de recetas de aprendizaje: emparejar este checkpoint DIVL con su equivalente IDQL sobre el mismo actor congelado y el mismo dataset, aislando el efecto del critico distribucional frente al critico estandar.
- Punto de partida para ajuste fino del critico: sustituir el actor congelado por una politica propia y reentrenar el critico DIVL con las recetas del repositorio de codigo de Mulligan.
- Estudio de robustez ante estados iniciales: usar las cinco semillas como ensemble de evaluacion para estimar intervalos de confianza en la tasa de exito antes de desplegar una politica en un simulador mayor.
- Docencia e investigacion en robotica: ejemplo completo y ligero (1,4 GB) de un pipeline de RL offline con actor de difusion, util para practicas de laboratorio sobre aprendizaje por refuerzo.
- Auditoria de artefactos de RL: verificar la integridad de los ficheros mediante los SHA-256 registrados en `release.json` y documentar la procedencia de pesos en un entorno de investigacion reproducible.

## Benchmarks y rendimiento

Los unicos resultados publicados son las evaluaciones sobre la rejilla de estados iniciales retenida del dataset `sim-square-broad-r00-r03-eval`, con N=32 por semilla y 30000 rollouts por semilla.

| Semilla | N | Exitos / rollouts | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 7229 / 30000 | 24,10 % |
| seed-2 | 32 | 7499 / 30000 | 25,00 % |
| seed-3 | 32 | 7049 / 30000 | 23,50 % |
| seed-4 | 32 | 7245 / 30000 | 24,15 % |
| seed-5 | 32 | 6520 / 30000 | 21,73 % |

La media de las cinco semillas se situa en torno al 23,7 %, con un rango de 21,73 % a 25,00 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 1,4 GB, por lo que un solo checkpoint (actor de difusion mas critico) deberia caber holgadamente en GPUs de consumo, aunque el dato exacto no esta publicado.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para el actor de difusion; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: previsiblemente viable en tarjetas consumer modernas, dado el tamano del artefacto, si bien no se confirma en la model card.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` + `stats.json`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Tasa de exito publicada | Licencia |
|---|---|---|---|---|---|
| `sim-square-broad-r00-sobol-first100-divl` (este) | Actor de difusion congelado + critico DIVL | `sim-square-broad` | 5 | 21,73 % - 25,00 % | MIT |
| `sim-square-broad-r00-sobol-first100-idql` | Actor de difusion + critico IDQL (origen del actor congelado) | `sim-square-broad` | no disponible | no disponible en la informacion proporcionada | MIT (segun el ecosistema Mulligan) |
| Otros brazos de la campana Mulligan R0 | Variantes de receta sobre el mismo dataset | `sim-square-broad` | no disponible | no disponible | MIT |

No se dispone de datos de benchmarks de modelos comparables externos al proyecto Mulligan en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-broad`) en simulacion; no generaliza a otras tareas ni a robot real sin reentrenamiento.
- Rendimiento absoluto moderado: la mejor semilla alcanza el 25,00 % de exito y la peor el 21,73 %, con una dispersion apreciable entre semillas que conviene tener en cuenta al reportar resultados.
- El actor esta congelado y proviene de otro checkpoint; cualquier mejora en la politica exige reentrenar el actor por separado.
- No procesa lenguaje natural, imagenes ni audio: no es adecuado para casos de uso de IA generativa textual o multimodal.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el propio autor.
- Riesgo de sobreajuste al dataset de teleoperacion `sobol-first100` y a la distribucion de estados iniciales de la rejilla de evaluacion.
- No se documentan sesgos demograficos ni linguisticos por no tratar datos humanos de ese tipo, pero si puede heredar sesgos de la politica de teleoperacion subyacente.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantias implicitas; conviene revisar los terminos del dataset de entrenamiento por separado.
- No se publican hiperparametros ni detalles del dataset de entrenamiento, lo que limita la reproducibilidad completa sin acceso al repositorio de codigo de Mulligan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-sobol-first100-divl
- Checkpoint de origen del actor (IDQL): https://huggingface.co/mulligan/sim-square-broad-r00-sobol-first100-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol-first100
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
