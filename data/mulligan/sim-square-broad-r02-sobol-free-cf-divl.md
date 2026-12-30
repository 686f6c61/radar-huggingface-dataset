# mulligan/sim-square-broad-r02-sobol-free-cf-divl

## Resumen

`mulligan/sim-square-broad-r02-sobol-free-cf-divl` es un agente basado en estado para la tarea de robotica simulada `sim-square-broad`, publicado por el proyecto Mulligan (arXiv:2610.05882) y alojado en la organizacion `mulligan` de Hugging Face. No es un modelo de lenguaje: es un checkpoint de politica (actor difusor congelado procedente de `sim-square-broad-r02-sobol-with-cf-idql`) mas un critico distribucional DIVL, empaquetado en `policy.pt` y `stats.json`.

El repositorio contiene cinco semillas (`seed-1` a `seed-5`) entrenadas hasta el paso 250001 dentro de la celda de campana `square_broad_r2_sobol_with_cf_human_only`, con configuraciones de ejecucion versionadas en el repositorio de codigo de Mulligan. Su relevancia es metodologica: forma parte de una evaluacion sistematica de variantes de aprendizaje por refuerzo offline/imitation (Sobol, DAgger, IDQL, DIVL) sobre una rejilla de estados iniciales reservada, con resultados por rollout publicados en un dataset de evaluacion.

El tamano del repositorio es de 1.4 GB y los pesos se distribuyen como pickles de PyTorch, por lo que requieren cargarse en un entorno de confianza. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor difusor congelado (heredado de `sim-square-broad-r02-sobol-with-cf-idql`) mas critico distribucional DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente basado en estado, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`, `stats.json`), un directorio por semilla |

## Arquitectura y entrenamiento

El agente combina un actor de difusion congelado con un critico DIVL de tipo distribucional. El actor se toma prestado del checkpoint `sim-square-broad-r02-sobol-with-cf-idql` y no se actualiza durante este entrenamiento; el critico DIVL se entrena sobre el mismo conjunto de datos. La tarea es `sim-square-broad` y el brazo experimental es `sobol-with-cf`, con la celda de campana `square_broad_r2_sobol_with_cf_human_only`.

El entrenamiento se realizo hasta el paso 250001 en cinco semillas independientes (1 a 5), cada una en su propia carpeta con su configuracion JSON de ejecucion. Los datos proceden de cinco datasets del proyecto: `sim-square-broad-c00-teleop-sobol`, `sim-square-broad-c01-dagger-sobol-with-cf`, `sim-square-broad-c01-sobol-policy-rollouts`, `sim-square-broad-c02-dagger-sobol-with-cf` y `sim-square-broad-c02-mulligan-policy-rollouts`. La model card no indica el numero total de transiciones, la composicion exacta del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO.

## Capacidades

- Control de robotica simulado en la tarea `sim-square-broad` a partir de observaciones de estado.
- Generacion de acciones mediante un actor de difusion congelado.
- Estimacion de valor/retorno mediante un critico distribucional DIVL.
- Evaluacion reproducible por semilla: cinco checkpoints independientes con configuraciones de ejecucion trazables.
- Registro de procedencia: SHA-256 de cada fichero en `release.json` y origen de los datos documentado.
- No soporta generacion de texto, razonamiento linguistico, codigo, matematicas, vision ni tool calling.
- No dispone de modo de pensamiento ni capacidades multilingues.
- No dispone de soporte de agentes conversacionales ni de multi-step reasoning textual.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar cada semilla junto con su configuracion de ejecucion y el dataset `sim-square-broad-r00-r03-eval` para replicar las tasas de exito publicadas en la rejilla de estados iniciales reservada.
- Comparativa de algoritmos de REF offline: usar este checkpoint como brazo DIVL frente al brazo IDQL del actor congelado (`sim-square-broad-r02-sobol-with-cf-idql`) en la misma celda de campana para aislar el efecto del critico.
- Estudio de varianza entre semillas: las cinco semillas (1 a 5) permiten medir dispersion de exito, que en la evaluacion publicada va de 22979/30000 a 24382/30000.
- Validacion de recetas de entrenamiento: el repositorio de codigo de Mulligan incluye recetas que reentrenan cada checkpoint, utiles para auditar hiperparametros y pasos de entrenamiento.
- Integracion en el benchmark Policy Arena: el modelo puede someterse a las evaluaciones publicas del proyecto para comparar politicas bajo el mismo protocolo.
- Analisis de datos de DAgger y rollouts de politica: el checkpoint sirve para inspeccionar como influyen los conjuntos `dagger-sobol-with-cf` y `policy-rollouts` en el rendimiento final.

## Benchmarks y rendimiento

Evaluacion en la rejilla de estados iniciales reservada, dataset `sim-square-broad-r00-r03-eval` (N = 32 por semilla):

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| `seed-1` | 32 | 23130/30000 | 77.10 % |
| `seed-2` | 32 | 24382/30000 | 81.27 % |
| `seed-3` | 32 | 23530/30000 | 78.43 % |
| `seed-4` | 32 | 23249/30000 | 77.50 % |
| `seed-5` | 32 | 22979/30000 | 76.60 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un agente de robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio completo ocupa 1.4 GB para cinco semillas, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponibles; no se especifica hardware de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del repositorio es plausible que quepa en GPU de consumo, pero no hay dato confirmado.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en un entorno de confianza; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un checkpoint de politica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r02-sobol-free-cf-divl` (este) | `sim-square-broad` | no disponible | no disponible | MIT | Hugging Face |
| `mulligan/sim-square-broad-r02-sobol-with-cf-idql` | `sim-square-broad` | no disponible | no disponible | MIT | Hugging Face (actor congelado padre) |
| Otros brazos de la campana Mulligan R2 | `sim-square-broad` | no disponible | no disponible | MIT | Organizacion `mulligan` en Hugging Face |
| Modelos comparables externos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un agente de robotica simulado, no un modelo de lenguaje: no debe usarse para tareas de texto, codigo o vision.
- Los ficheros `.pt` son pickles de PyTorch; cargarlos solo en entornos de confianza por riesgo de ejecucion de codigo arbitrario.
- La evaluacion se limita a la rejilla de estados iniciales del dataset `sim-square-broad-r00-r03-eval`; no hay evidencia de transferencia a robot real ni a otras tareas.
- El actor esta congelado y proviene de otro checkpoint, por lo que el rendimiento depende del padre `sim-square-broad-r02-sobol-with-cf-idql`.
- La varianza entre semillas es apreciable (76.60 % a 81.27 % de exito), lo que desaconseja reportar una unica semilla como resultado representativo.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a este tipo de modelo.
- La licencia MIT permite uso comercial, pero no se especifican condiciones adicionales sobre los datasets de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-sobol-free-cf-divl
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organizacion de datasets: https://huggingface.co/mulligan
- Actor padre: https://huggingface.co/mulligan/sim-square-broad-r02-sobol-with-cf-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset c00 teleop: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset c01 dagger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
- Dataset c01 rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset c02 dagger: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-sobol-with-cf
- Dataset c02 rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
