# mulligan/sim-square-broad-r01-mulligan-divl

## Resumen

`mulligan/sim-square-broad-r01-mulligan-divl` es un agente de control para robótica basado en estado (*state-based*) perteneciente al proyecto Mulligan (arXiv:2610.05882). Lo desarrolla el usuario `mulligan` y resuelve la tarea de simulación `sim-square-broad`: un agente que, a partir del estado del entorno, decide acciones de control mediante un actor de difusión congelado y un crítico distribuicional DIVL. No es un modelo de lenguaje: no procesa texto ni imágenes, sino vectores de estado y acciones.

El checkpoint corresponde a la ronda R1 del brazo *mulligan*, dentro de la celda de campaña `square_broad_r1_mulligan_with_cf_human_only`, y se publica en cinco semillas (seed-1 a seed-5) tras 250.001 pasos de entrenamiento. El actor congelado proviene del modelo `sim-square-broad-r01-mulligan-idql`. La relevancia actual está en que forma parte de una campaña reproducible de investigación en aprendizaje por refuerzo offline/imitation learning (DIVL: *distributional inverse/diffusion value learning*, según la nomenclatura del proyecto), con evaluaciones públicas en el *Policy Arena* de Mulligan.

El paquete de pesos ocupa 1,4 GB y se distribuye en formato PyTorch (`.pt`) junto con `stats.json` y metadatos de procedencia (`release.json`). No se dispone de datos de arquitectura de red, dimensiones de capa, ni idiomas; la información disponible es exclusivamente de entrenamiento, campaña y evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado con crítico distribuicional DIVL; arquitectura de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente state-based; no tiene ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), más `stats.json` y `release.json` con SHA-256 de cada fichero |

## Arquitectura y entrenamiento

El modelo es un agente de control *state-based* para la tarea de simulación `sim-square-broad`. El autor describe explícitamente un actor de difusión congelado (heredado de `sim-square-broad-r01-mulligan-idql`) y un crítico DIVL de tipo distribuicional. No se especifica en la model card el número de capas, dimensión de embeddings, tamaño del estado ni número de pasos de difusión; tampoco se detalla si el entrenamiento incluyó RLHF, DPO u otra fase de ajuste por preferencias, aunque el crítico DIVL sugiere aprendizaje por refuerzo offline con estimación de valor distribuicional.

El entrenamiento se realizó hasta el paso 250.001 y se publican cinco ejecuciones independientes (seeds 1 a 5), una por carpeta. Los datos de entrenamiento son tres datasets de la organización `mulligan`: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-mulligan` (DAgger) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). No se informa del número de transiciones, número de tokens (no aplica), composición exacta ni hiperparámetros; los *run configs* viven en el repositorio de código del proyecto. La innovación destacable es el uso de un crítico distribuicional DIVL sobre un actor de difusión congelado, algo coherente con técnicas de *inverse/diffusion value learning* para control continuo.

## Capacidades

- Generación de acciones de control continuous para la tarea de simulación `sim-square-broad`, a partir de observaciones de estado.
- No procesa texto, imágenes ni audio: es un agente numérico de control.
- No dispone de tool calling ni function calling.
- No soporta agentes multi-paso en el sentido de planificación textual; su comportamiento multi-paso emerge de la política de control.
- No tiene capacidades multilingües ni de razonamiento simbólico.
- Capacidad específica: reproduce un *policy* con evaluaciones por rollout sobre una rejilla de estados iniciales *held-out*, con resultados públicos en el dataset `sim-square-broad-r00-r03-eval`.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: usar los cinco *seeds* como líneas base reproducibles para comparar variantes de crítico (p. ej. DIVL frente a IDQL) sobre la misma tarea `sim-square-broad`, aprovechando los *run configs* y las sha-256 de `release.json`.
- Control robótico en simulación: integrar la política en un lazo de simulación para sustituir un controlador de teleoperación y medir tasas de éxito sobre la rejilla de estados iniciales publicada.
- Generación de datos de DAgger: usar los rollouts de la política como fuente para nuevas iteraciones de DAgger, dado que los datasets de entrenamiento (`dagger-mulligan`, `policy-rollouts`) siguen este patrón.
- Evaluación comparativa en el Policy Arena: servir como referencia del brazo *mulligan* (ronda R1) frente a otros brazos de la campaña `square_broad_r1`, con resultados agregados (`21271/30000` a `22553/30000` según seed).
- Auditoría de reproducibilidad: cada checkpoint emite su SHA-256 en `release.json` y su configuración en el repositorio, útil para revisiones de terceros en publicaciones o informes técnicos.
- Benchmarking de críticos distribuicionales: reutilizar el actor congelado y sustituir el crítico DIVL por otro estimador para cuantificar el impacto en la tasa de éxito, ya que el actor es común con el modelo IDQL.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las evaluaciones sobre la rejilla *held-out* del dataset `sim-square-broad-r00-r03-eval`, por seed, con 30.000 rollouts por semilla:

| Semilla | N (estados iniciales) | Éxitos / totales | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 21271 / 30000 | 70,9 % |
| seed-2 | 32 | 22553 / 30000 | 75,2 % |
| seed-3 | 32 | 21085 / 30000 | 70,3 % |
| seed-4 | 32 | 21323 / 30000 | 71,1 % |
| seed-5 | 32 | 21384 / 30000 | 71,3 % |

Media aproximada: 71,7 % (sin desviación publicada por el autor). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican al ser un modelo de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El paquete de pesos ocupa 1,4 GB, por lo que probablemente quepa en una GPU de consumo (RTX 3060 12 GB o superior), pero no se confirma el tamaño del actor ni del crítico en memoria de inferencia.
- GPU recomendadas: no especificadas. Con el tamaño de ficheros (1,4 GB totales para varios ficheros), una RTX 4090, A100 o H100 ejecutarían inferencia con holgura, pero es una aproximación no verificada.
- Cabe en GPU de consumo: probablemente sí (familia RTX 30/40); no confirmado.
- Opciones de despliegue: no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje). El despliegue esperado es mediante PyTorch (`policy.pt` y `stats.json`), cargando los ficheros solo en entorno de confianza.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana / estado | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-mulligan-divl` | Agente state-based, actor difusión + crítico DIVL | no disponible (estado) | 70,3–75,2 % éxito por seed sobre 30.000 rollouts | MIT | Hugging Face, 0 descargas, 1 like |
| `mulligan/sim-square-broad-r01-mulligan-idql` | Agente state-based, actor congelado + crítico IDQL | no disponible (estado) | no disponible en esta ficha | no disponible | Hugging Face (actor origen de este modelo) |
| Otros brazos de la campaña `square_broad_r1` | Agentes de control comparados en Policy Arena | no disponible | no disponible en esta ficha | no disponible | Policy Arena / org `mulligan` |

El único comparable directo identificado está en la propia org `mulligan`; no se han encontrado alternativas de terceros en la búsqueda web (los resultados son homónimos no relacionados: hostelería, terapia manual, golf, torneos). Comparativa detallada con modelos externos: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; en modelos entrenados con teleoperación y DAgger es esperable sesgo hacia las políticas humanas de referencia, pero no hay confirmación empírica.
- Riesgo de alucinación: no aplica en el sentido textual (no genera lenguaje). En control, el riesgo equivalente es la ejecución de acciones fuera de la distribución de entrenamiento (estados no visitados), no cuantificado por el autor.
- Limitaciones de contexto o idioma: no tiene contexto de texto ni idioma; su ámbito es la tarea `sim-square-broad` en simulación. No se ha validado en un robot físico según la información disponible.
- Restricciones de licencia: MIT permite uso comercial y modificación, con atribución. No se especifican restricciones adicionales.
- Caveats de producción: `.pt` son pickles de PyTorch y deben cargarse solo en entorno de confianza. Se publican cinco *seeds* con diferencias de 4,9 puntos porcentuales entre semillas (70,3 % frente a 75,2 %), lo que indica alta varianza entre ejecuciones; elegir un checkpoint por su mejor resultado sin reportar la varianza sobreestima el rendimiento esperado. La model card no documenta arquitectura, tamaño de estado ni hiperparámetros; para producción sería necesario consultar el repositorio y los *run configs*.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-divl
- Actor origen (IDQL): https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Búsqueda web: todos los resultados devueltos son homónimos no relacionados con el modelo (O'Mulligan's, Mulligan Concept, Mulligan en golf, MulliganTV); no se ha encontrado documentación adicional relevante.
