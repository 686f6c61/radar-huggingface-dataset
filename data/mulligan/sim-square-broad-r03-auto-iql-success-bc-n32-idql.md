# mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-idql

## Resumen

`sim-square-broad-r03-auto-iql-success-bc-n32-idql` es un agente de control robotico basado en estados, publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una politica entrenada con IDQL (Implicit Q-Learning con actor de difusion) para la tarea de simulacion `sim-square-broad`, que consiste en manipular un objeto cuadrado en un entorno simulado de robonica. El checkpoint contiene un actor de difusion y un critico escalar IQL, junto con normalizadores en `stats.json`.

El repositorio incluye cinco seeds independientes (1 a 5) entrenados hasta el paso 250001, lo que permite evaluar la varianza del entrenamiento por semilla. Es relevante para investigadores en aprendizaje por refuerzo offline y por demostraciones, ya que publica conjuntamente los datasets de rollouts (teleoperacion base y rollouts de politicas auto-generadas) y los resultados de evaluacion en una rejilla de estados iniciales reservada, con entre 15595 y 16467 exitos sobre 30000 rollouts por seed (aproximadamente 52-55 % de exito).

El modelo esta pensado para ser reproducido mediante las recetas del repositorio de codigo de Mulligan, no para inferencia general. Su tamano de repositorio es de 1.4 GB, correspondiente a los cinco checkpoints y sus ficheros auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, off-policy RL offline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: politica de control por estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusion que modela la distribucion de acciones condicionada al estado y un critico escalar entrenado con Implicit Q-Learning (IQL) que puntua las acciones candidatas. La tarea objetivo es `sim-square-broad`, una variante de manipulacion de un cuadrado en simulacion con espacio de estados y acciones continuos. El checkpoint corresponde al paso de entrenamiento 250001 y se ha replicado en cinco seeds (1 a 5), cada uno en su propia carpeta con su configuracion de ejecucion asociada (`release/run-configs/...__seed-N.json`).

El entrenamiento utiliza cuatro datasets combinados: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperacion), `sim-square-broad-c01-auto-iql-n32-policy-rollouts`, `sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts` y `sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts`. El brazo experimental es `auto-iql-success-bc-n32`, lo que sugiere un bucle iterativo de rollouts generados por la politica, filtrado por exito y reentrenamiento con behavior cloning sobre los exitos. La celda de campana es `square_broad_r3_auto_iql_success_bc_n32` y corresponde a la ronda R3 del proyecto.

## Capacidades

- Control robotico continuo en simulacion para la tarea `sim-square-broad` (manipulacion de un cuadrado).
- Politica condicionada por estado: dado un estado del entorno, genera una accion mediante muestreo del actor de difusion y seleccion con el critico IQL.
- Entrenamiento offline con datos mixtos (teleoperacion y rollouts de politicas previas).
- Multiples seeds publicados que permiten estimar la varianza del rendimiento entre ejecuciones.
- Evaluacion reproducible sobre una rejilla de estados iniciales reservada (`sim-square-broad-r00-r03-eval`).
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues: es una politica de control, no un modelo generativo de proposito general.

## Casos de uso

- **Evaluacion de algoritmos de RL offline**: comparar IDQL frente a otras variantes (por ejemplo, BC puro o IQL sin actor de difusion) usando los cinco seeds y la rejilla de evaluacion reservada, con 30000 rollouts por seed.
- **Reproduccion de experimentos**: las recetas del repositorio de Mulligan permiten reentrenar cada checkpoint a partir de las configuraciones de cada seed, util para estudios de reproducibilidad.
- **Generacion de datos sinteticos de entrenamiento**: los rollouts de la politica pueden filtrarse por exito y reutilizarse como datos de behavior cloning en rondas posteriores, tal como refleja el brazo `auto-iql-success-bc-n32`.
- **Benchmark de politicas en simulacion**: integrar el checkpoint en un pipeline de evaluacion que ejecute la politica sobre la rejilla de estados iniciales y compare tasas de exito entre metodos y rondas.
- **Estudio de la varianza entre seeds**: con cinco seeds y sus tasas de exito (15595 a 16467 sobre 30000), se puede analizar la sensibilidad del metodo al muestreo de entrenamiento antes de llevarlo a un entorno real.
- **Base para transferencia a robotica real**: como politica en simulacion, puede servir de punto de partida para experimentos de sim-a-real en tareas de manipulacion de objetos cuadrados.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card sobre la rejilla de estados iniciales `sim-square-broad-r00-r03-eval`, con N=32 por seed:

| Dataset | Seed | N | Exitos |
|---|---|---|---|
| sim-square-broad-r00-r03-eval | seed-1 | 32 | 16075/30000 |
| sim-square-broad-r00-r03-eval | seed-2 | 32 | 16300/30000 |
| sim-square-broad-r00-r03-eval | seed-3 | 32 | 16467/30000 |
| sim-square-broad-r00-r03-eval | seed-4 | 32 | 15595/30000 |
| sim-square-broad-r00-r03-eval | seed-5 | 32 | 16038/30000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican al tratarse de una politica de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo ocupa 1.4 GB en total (cinco checkpoints), por lo que cada checkpoint individual es del orden de cientos de MB, pero no se especifica la arquitectura de red interna.
- GPU recomendadas: no disponible. Al ser una politica de control con actor de difusion, no requiere GPU de gran escala; se espera que quepa en GPU consumer, aunque no hay datos oficiales.
- Cabida en GPU consumer: probablemente si, dado el tamano del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch y normalizacion con `stats.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Es una politica especifica para la tarea `sim-square-broad` en simulacion; no es un modelo de proposito general ni transferible sin reentrenamiento.
- Los `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte el autor.
- La tasa de exito por seed esta en torno al 52-55 % (15595 a 16467 sobre 30000), con una variacion de aproximadamente 872 rollouts entre el peor y el mejor seed.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de la distribucion de estados de entrenamiento.
- Licencia MIT: permite uso comercial con atribucion, pero el autor no ofrece garantias sobre el rendimiento en entornos reales.
- No se dispone de datos de cuantizacion, parametros totales ni requisitos de GPU verificados.
- El modelo no incluye idiomas ni interfaz de texto; cualquier expectativa de uso como modelo de lenguaje es incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-idql
- Paper (arXiv): https://arxiv.org/abs/2610.05882
- Repositorio de codigo: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion de datasets en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset teleoperado base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts
