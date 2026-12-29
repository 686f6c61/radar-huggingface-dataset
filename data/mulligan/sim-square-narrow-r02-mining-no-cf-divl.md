# mulligan/sim-square-narrow-r02-mining-no-cf-divl

## Resumen

`sim-square-narrow-r02-mining-no-cf-divl` (nombre interno `sim-square-narrow-r02-mulligan-no-cf-divl`) es un agente robotico basado en estado publicado por el usuario `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una politica de control para la tarea simulada `sim-square-narrow`, que combina un actor de difusion congelado, heredado del checkpoint `sim-square-narrow-r02-mulligan-no-cf-idql`, con un critico distribuacional DIVL entrenado en la ronda R2 de la campana `square_narrow_r2_mulligan_no_cf_human_only`.

El repo pesa 1,4 GB y contiene cinco checkpoints, uno por semilla (seed-1 a seed-5), en formato PyTorch (`policy.pt`) acompanados de `stats.json`. El entrenamiento se apoya en cinco datasets de teleoperacion, DAgger y rollouts de politica de la organizacion `mulligan`, y la evaluacion se realiza sobre una rejilla de estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`), con tasas de exito entre el 93,1 % y el 95,8 % segun la semilla.

Su relevancia es metodologica: forma parte de un barrido controlado de agentes DIVL en robotica simulada, publicado con configuraciones de ejecucion reproducibles en el repositorio de codigo, lo que permite comparar recetas de entrenamiento (DAgger, rollouts de politica, sin contrafactuales) sobre una misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de `sim-square-narrow-r02-mulligan-no-cf-idql`) mas critico distribuacional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente basado en estado, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json`; SHA-256 de cada fichero en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente basado en estado que reutiliza el actor de difusion congelado del checkpoint `sim-square-narrow-r02-mulligan-no-cf-idql` y sustituye el critico por una variante distribuacional DIVL. El brazo experimental es `mulligan-no-cf` (sin contrafactuales) y la celda de campana es `square_narrow_r2_mulligan_no_cf_human_only`, dentro de la ronda R2 del proyecto.

Se publican cinco semillas independientes (seed-1 a seed-5), todas en el paso de entrenamiento 150001; cada carpeta tiene su configuracion de ejecucion asociada (`release/run-configs/sim-square-narrow-r02-mulligan-no-cf-divl__seed-N.json`). Los datos de entrenamiento provienen de cinco datasets: teleoperacion con ruido SoBol (`sim-square-narrow-c00-teleop-sobol`), dos rondas de DAgger (`sim-square-narrow-c01-dagger-mulligan-no-cf`, `sim-square-narrow-c02-dagger-mulligan-no-cf`) y rollouts de politica (`sim-square-narrow-c01-sobol-policy-rollouts`, `sim-square-narrow-c02-mulligan-policy-rollouts`). No se especifica el numero de trayectorias ni de transiciones en la informacion disponible.

## Capacidades

- Generacion de acciones de control en el entorno simulado `sim-square-narrow` a partir de observaciones de estado.
- Aprendizaje por refuerzo offline/por imitacion combinado: DAgger con datos de politica y critic DIVL para evaluacion de acciones.
- Politica de difusion tanto para modelar la distribucion de acciones como para desplegar el actor congelado.
- Entrenamiento reproducible por semilla, con configuraciones de ejecucion versionadas en el repositorio de codigo.
- No es un modelo de lenguaje: no tiene soporte de tool calling, generacion de texto, razonamiento simbolico, multilingue, vision ni agentes conversacionales.

## Casos de uso

- Evaluacion comparativa de algoritmos de RL en robotica simulada: usar los cinco checkpoints como puntos de referencia del brazo `mulligan-no-cf` frente a otras recetas de la campana (IDQL, DAgger con contrafactuales) sobre la tarea `sim-square-narrow`.
- Reproduccion de experimentos academicos: cargar los scripts del repositorio de codigo con los `run-configs` de cada semilla y reentrenar el critico DIVL desde cero para comprobar la consistencia de los resultados publicados hasta el paso 150001.
- Investigacion de criticos distribuacionales (DIVL): comparar la distribucion de valores aprendida por semilla frente a criticos escalares, analizando la varianza entre semillas (del 93,1 % al 95,8 % de exito).
- Generacion de nuevos datasets de tipo DAgger o rollouts de politica: desplegar los checkpoints como politique para muestrear trayectorias en el simulador y etiquetarlas como datos de entrenamiento para rondas posteriores.
- Analisis de sensibilidad a la semilla: usar la dispersion de resultados sobre la rejilla de 32 estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`) para cuantificar la robustez del metodo.
- Integracion en suites de benchmark de robotica: registrar las tasas de exito por semilla y por episodio en el marco de evaluacion para trazar curvas de aprendizaje frente a pasos de entrenamiento.

## Benchmarks y rendimiento

Se evalua sobre el dataset `sim-square-narrow-r00-r03-eval` (rejilla de estados iniciales retenidos, N=32 por semilla), con los siguientes resultados por carpeta:

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 7664/8000 | 95,80 % |
| seed-2 | 32 | 7445/8000 | 93,06 % |
| seed-3 | 32 | 7541/8000 | 94,26 % |
| seed-4 | 32 | 7557/8000 | 94,46 % |
| seed-5 | 32 | 7577/8000 | 94,71 % |

La media implcita es aproximadamente 94,46 % de exito, con un rango de 2,74 puntos porcentuales entre la mejor y la peor semilla. No hay datos de benchmarks de terceros (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje; el autor tampoco publica comparaciones explicitas con otras recetas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 1,4 GB para cinco checkpoints, lo que sugiere un modelo de politica de tamano pequeno (orden de cientos de MB por semilla) desplegable en GPU de consumo, aunque el autor no publica requisitos de memoria.
- GPU recomendadas: no disponible. Para entornos de simulacion robofica con difusion la practica habitual es usar GPU dedicada; el dato de GPU concreta no se especifica en la model card.
- Cabida en GPU de consumo: probablemente si (por el tamano de los pesos y el uso de `policy.pt`), sin dato confirmado.
- Opciones de despliegue: carga directa en PyTorch (`.pt`), que el autor indica son pickles y deben cargarse solo en entornos de confianza. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Tarea | Metrica | Licencia |
|---|---|---|---|---|---|
| `sim-square-narrow-r02-mulligan-no-cf-divl` (este) | Agente DIVL con actor de difusion | 1,4 GB (5 seeds) | sim-square-narrow | 94,46 % de exito (media, 5 seeds) | MIT |
| `sim-square-narrow-r02-mulligan-no-cf-idql` | Actor de difusion (origen del actor congelado) | no disponible | sim-square-narrow | no disponible | no disponible |
| `sim-square-narrow-c01-dagger-mulligan-no-cf` | Dataset de DAgger | no aplica | sim-square-narrow | no aplica (datos) | MIT |

Alternativas de la misma categoria (agentes DIVL o de difusion para robotica simulada) no estan comparadas en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: la politica esta entrenada exclusivamente para la tarea simulada `sim-square-narrow`; no se prueba transferencia a entornos reales ni a otras tareas.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo ni conversacion.
- Carga insegura: los `.pt` son pickles de PyTorch; el autor advierte que deben cargarse solo en entornos de confianza.
- Alta varianza entre semillas: 2,74 puntos porcentuales de diferencia entre la mejor y la peor semilla en la misma configuracion.
- Configuracion `human_only`: la celda de campana restringe el entrenamiento a datos humanos, lo que puede limitar la diversidad de estados visitados frente a recetas con rollouts adicionales.
- Ausencia de datos de parametros, requisitos de hardware y benchmarks externos en la model card; cualquier despliegue en produccion requeriria medicion propia.
- Licencia MIT, permisiva para uso comercial, pero el proyecto no incluye garantias de rendimiento fuera del simulador.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mining-no-cf-divl
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Paper (arXiv): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Checkpoint origen del actor: https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-no-cf-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
