# mulligan/sim-square-narrow-r03-mulligan-no-c03-rollouts-divl

## Resumen

`sim-square-narrow-r03-mulligan-no-c03-rollouts-divl` es un checkpoint de agente robótico basado en estado (state-based) publicado por el proyecto Mulligan en el marco de la campaña de simulación `sim-square-narrow`. Incluye un actor de difusión congelado, heredado del checkpoint `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql`, junto con un crítico distribuicional de tipo DIVL. El modelo se distribuye como cinco carpetas independientes, una por semilla (seed-1 a seed-5), con los ficheros `policy.pt` y `stats.json`.

La relevancia de esta ficha radica en que documenta un artefacto de investigación reproducible dentro de un pipeline de entrenamiento por rondas (R3) que combina datos de teleoperación, DAgger y rollouts de política, con evaluación sistemática sobre una rejilla de estados iniciales retenidos. El checkpoint alcanza pasos de entrenamiento 150001 y se evaluó sobre 8000 rollouts por semilla, con ratios de éxito entre el 95,65 % y el 98,01 %. El repositorio ocupa 1,4 GB y se publica bajo licencia MIT.

No es un modelo de lenguaje: es un agente de control para la tarea robótica simulada `sim-square-narrow`, por lo que sus especificaciones, capacidades y benchmarks no son comparables con los de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusión congelado y crítico distribuicional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente state-based, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json`; SHA-256 registrado en `release.json` |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Tarea | sim-square-narrow |
| Ronda del modelo | R3 |
| Brazo (arm) | mulligan-no-c03-rollouts |
| Celda de campaña | `square_narrow_r3_mulligan_with_cf_human_only_no_c03_rollouts` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |
| Pipeline declarado | robotics |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto combina dos componentes: un actor de difusión congelado, tomado del checkpoint `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql`, y un crítico distribuicional DIVL entrenado en esta ronda. El agente consume el estado del entorno (modelo state-based) y no observaciones de imagen ni texto. Cada semilla dispone de su propia configuración de ejecución en `release/run-configs/` dentro del repositorio de código de Mulligan, y el entrenamiento alcanza el paso 150001.

Los datos de entrenamiento provienen de seis conjuntos publicados en la organización `mulligan`: teleoperación con Sobol (`c00-teleop-sobol`), DAgger de Mulligan en las rondas c01, c02 y c03, y rollouts de política Sobol (c01) y Mulligan (c02). El brazo `no-c03-rollouts` excluye explícitamente los rollouts de la ronda c03, de modo que la ronda R3 se apoya en DAgger c03 pero no en rollouts c03. No se especifica en la información disponible el número total de transiciones, la composición exacta del dataset ni si hubo etapas de RL adicionales más allá del esquema DIVL.

## Capacidades

- Control de política para la tarea robótica simulada `sim-square-narrow` a partir de observaciones de estado.
- Generación de acciones mediante un actor de difusión congelado, combinado con un crítico DIVL para la evaluación de valor.
- Ejecución por semilla: cinco políticas independientes entrenadas con semillas 1 a 5, útiles para medir varianza entre ejecuciones.
- Evaluación reproducible sobre rejilla de estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`, N=32 por semilla).
- Sin capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo: la información disponible no las contempla y el modelo es exclusivamente de control robótico.

## Casos de uso

- Evaluación de políticas en simulación robótica: usar los cinco checkpoints de semilla para medir la dispersión de éxito sobre la rejilla `sim-square-narrow-r00-r03-eval` y comparar el brazo `no-c03-rollouts` frente a otras celdas de campaña en Policy Arena. Es adecuado porque la evaluación está estandarizada y documentada con 8000 rollouts por semilla.
- Investigación en aprendizaje por imitación con DAgger: emplear el agente como política estudiante que consume datos de DAgger c01, c02 y c03 para estudiar la estabilidad del entrenamiento con crítico DIVL sin rollouts c03.
- Estudio de críticos distribuicionales (DIVL): el artefacto permite analizar cómo se comporta el crítico DIVL cuando el actor permanece congelado frente a variantes con actor entrenado, gracias a la separación explícita entre `policy.pt` y `stats.json`.
- Reproducción de experimentos: regenerar exactamente cada checkpoint con las recetas `release/run-configs/` del repositorio de Mulligan y verificar integridad mediante los SHA-256 de `release.json`.
- Análisis de sensibilidad a semilla: cuantificar la varianza del rendimiento entre semillas (7724, 7680, 7652, 7841 y 7699 éxitos sobre 8000) para estimar intervalos de confianza en publicaciones y comparativas.
- Generación de datos de rollout para entrenamiento de rondas posteriores: ejecutar las políticas y registrar las trayectorias en conjuntos del tipo `mulligan-policy-rollouts`, que alimentan las siguientes iteraciones del pipeline.

## Benchmarks y rendimiento

| Dataset de evaluación | Semilla | N (estados iniciales) | Éxitos | Ratio de éxito |
|---|---|---|---|---|
| sim-square-narrow-r00-r03-eval | seed-1 | 32 | 7724/8000 | 96,55 % |
| sim-square-narrow-r00-r03-eval | seed-2 | 32 | 7680/8000 | 96,00 % |
| sim-square-narrow-r00-r03-eval | seed-3 | 32 | 7652/8000 | 95,65 % |
| sim-square-narrow-r00-r03-eval | seed-4 | 32 | 7841/8000 | 98,01 % |
| sim-square-narrow-r00-r03-eval | seed-5 | 32 | 7699/8000 | 96,24 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible: el modelo no es un LLM y la evaluación se limita a la tasa de éxito en la tarea simulada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (1,4 GB para cinco semillas) sugiere que cada checkpoint individual es de tamaño moderado, pero no se especifica el consumo de memoria de inferencia.
- GPU recomendadas: no disponible. Al ser un modelo de control con actor de difusión, no se publica una matriz de GPU de referencia.
- Compatibilidad con GPU de consumo: no verificable con los datos disponibles; el tamaño de repositorio indica que el conjunto completo de cinco semillas cabe con holgura en memoria de una GPU de consumo, pero la VRAM por checkpoint no está documentada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El formato `policy.pt` es un pickle de PyTorch y debe cargarse con el código del repositorio Mulligan; no hay pesas en safetensors ni GGUF.
- Latencia y throughput estimados: no disponibles. La evaluación reporta 8000 rollouts por semilla, pero sin tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Arquitectura | Ronda / paso | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r03-mulligan-no-c03-rollouts-divl | Actor de difusión congelado + crítico DIVL | R3, paso 150001 | no disponible | MIT | Hugging Face (`mulligan`) |
| sim-square-narrow-r03-mulligan-no-c03-rollouts-idql | Actor + crítico IDQL (origen del actor congelado) | R3 | no disponible | MIT (según la organización) | Hugging Face (`mulligan`) |
| Política Sobol (c01-sobol-policy-rollouts) | Política base de referencia con generación Sobol | c01 | no disponible | no disponible | Datasets en la organización `mulligan` |

La información disponible no incluye métricas comparativas directas entre estas variantes; las diferencias deben consultarse en Policy Arena.

## Limitaciones y advertencias

- Modelo de control robótico, no de lenguaje: no debe usarse para tareas de texto, visión, código o razonamiento.
- Especialización estrecha: está entrenado exclusivamente para `sim-square-narrow`; el rendimiento fuera de esa tarea no está caracterizado.
- Dependencia del actor congelado: el actor proviene de `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql`; los cambios en rendimiento del DIVL no implican cambios en la política de generación.
- Riesgo de sobreajuste a la rejilla de evaluación retenida: los ratios de éxito (95,65 %–98,01 %) proceden de una rejilla concreta de 32 estados iniciales por semilla; no hay datos sobre generalización a entornos no vistos.
- Formato pickle de PyTorch: los ficheros `.pt` son serializaciones pickle y solo deben cargarse en entornos de confianza; el autor lo advierte explícitamente.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantía de idoneidad para despliegues físicos; el entrenamiento es en simulación.
- No hay datos de sesgos, idioma ni alucinación aplicables a este tipo de artefacto, pero tampoco hay caracterización de fallos en bordes de la tarea.
- Falta de documentación de hardware: al no publicarse VRAM, latencia ni throughput, es necesario medir en el entorno objetivo antes de desplegar.
- Repositorio recién publicado con 0 descargas y 0 likes; madurez y soporte comunitario mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-c03-rollouts-divl
- Actor original (idql): https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-c03-rollouts-idql
- Paper (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Repositorio de código Mulligan: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
