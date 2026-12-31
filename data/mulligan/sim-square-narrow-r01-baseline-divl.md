# mulligan/sim-square-narrow-r01-baseline-divl

## Resumen

`mulligan/sim-square-narrow-r01-baseline-divl` es un agente basado en estado (state-based) para la tarea de robotica simulada `sim-square-narrow`, publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). El modelo combina un actor de difusion congelado heredado del checkpoint `sim-square-narrow-r01-baseline-idql` con un critico DIVL (Distributional Implicit Value Learning) entrenado especificamente para esta variante. Se trata, por tanto, de un policy checkpoint de reinforcement learning offline/online para control roboticos, no de un modelo de lenguaje.

El repositorio contiene cinco carpetas (`seed-1` a `seed-5`), cada una con un checkpoint entrenado hasta el paso 150001 bajo la celda de campana `square_narrow_r1_baseline_uniform_no_cf_human_only`, lo que permite evaluar varianza entre semillas. El peso del repo es de 1,4 GB y los artefactos principales son `policy.pt` (pickle de PyTorch) y `stats.json`.

Su relevancia radica en que forma parte de un benchmark reproducible de politicas roboticas con evaluaciones abiertas en Policy Arena y datasets de teleoperacion, rollouts y DAgger asociados, lo que facilita la comparacion entre metodos de aprendizaje por refuerzo en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de `sim-square-narrow-r01-baseline-idql`) mas critico DIVL distribuido; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; agente basado en estado, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`, `policy.pt`) y `stats.json` |

## Arquitectura y entrenamiento

El modelo es un agente de control para robotica que sigue un esquema actor-critico. El actor es una politica de difusion congelada procedente del checkpoint `sim-square-narrow-r01-baseline-idql` del mismo proyecto; sobre esa base se entrena un critico DIVL de naturaleza distribuida (distributional), que modela la distribucion del retorno en lugar de un valor escalar. El entrenamiento se ejecuta hasta el paso 150001 en la celda de campana `square_narrow_r1_baseline_uniform_no_cf_human_only`, con cinco semillas independientes (1 a 5), cada una con su propio fichero de configuracion en `release/run-configs/`.

Los datos de entrenamiento provienen de tres datasets del proyecto Mulligan: `sim-square-narrow-c00-teleop-baseline` (teleoperacion base), `sim-square-narrow-c01-baseline-policy-rollouts` (rollouts de la politica base) y `sim-square-narrow-c01-dagger-baseline` (agregacion de datos tipo DAgger). No se detalla en la informacion disponible el numero de tokens ni la composicion exacta de los datasets, ni si se aplico RLHF/DPO (no aplica en un contexto de robotica). La innovacion tecnica destacable es el uso de un critico DIVL distribuido sobre un actor de difusion congelado, lo que permite reutilizar una politica preentrenada y centrar el aprendizaje en la estimacion de valor.

## Capacidades

- Control roboticos en el entorno simulado `sim-square-narrow` (tarea de insercion o manipulacion estrecha en simulacion).
- Toma de decisiones basada en estado (state-based), sin percepcion visual ni entrada de texto.
- Politica de difusion para generacion de acciones continuas.
- Estimacion de valor distribuida mediante critico DIVL.
- Evaluacion reproducible en rejilla de estados iniciales held-out (N=32 por semilla).
- No soporta tool calling, function calling, agentes multi-paso linguisticos ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Evaluacion comparativa de metodos de RL en robotica simulada: el checkpoint sirve como linea base DIVL frente a otros metodos (por ejemplo, IDQL) sobre la misma tarea `sim-square-narrow`, usando la rejilla de evaluacion held-out de 32 estados iniciales.
- Investigacion en aprendizaje por refuerzo offline: el critico DIVL distribuido puede estudiarse como alternativa a criticos escalares en entornos de manipulacion estrecha.
- Reproduccion de experimentos: los cinco checkpoints por semilla y los ficheros de configuracion permiten reproducir el entrenamiento y medir la varianza entre semillas.
- Generacion de datos sinteticos de rollouts: la politica puede desplegarse en simulacion para recolectar trayectorias adicionales que alimenten datasets de DAgger o de rollouts.
- Estudio de agregacion de datos (DAgger): al haberse entrenado con datos de teleoperacion, rollouts y DAgger, el modelo permite analizar el impacto de cada fuente en el rendimiento final.
- Benchmarking de infraestructura de simulacion: al ser un agente ligero (repo de 1,4 GB) basado en estado, es adecuado para probar pipelines de evaluacion en simulacion a gran escala antes de escalar a modelos mayores.
- Analisis de robustez entre semillas: las tasas de exito por semilla (6512 a 7038 sobre 8000) permiten estudiar la sensibilidad del metodo al inicializacion aleatoria.

## Benchmarks y rendimiento

Evaluaciones en la rejilla held-out `sim-square-narrow-r00-r03-eval` (N=32 estados iniciales por semilla):

| Semilla | N | Exitos |
|---|---|---|
| seed-1 | 32 | 6512/8000 |
| seed-2 | 32 | 6961/8000 |
| seed-3 | 32 | 6828/8000 |
| seed-4 | 32 | 6953/8000 |
| seed-5 | 32 | 7038/8000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un agente de robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 1,4 GB y contiene pesos en formato PyTorch pickle, por lo que el modelo cabe con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: no especificadas por el autor; al tratarse de un agente basado en estado de tamano reducido, es viable en GPUs consumer (RTX 3060 o superiores) y en GPUs de datacenter (A100, H100) sin requisitos especiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, aunque el dato exacto no esta disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r01-baseline-divl` | no disponible | no aplica | 6512-7038/8000 en eval held-out | MIT | Hugging Face |
| `mulligan/sim-square-narrow-r01-baseline-idql` | no disponible | no aplica | no disponible en la informacion | MIT (presumible, mismo proyecto) | Hugging Face |
| Otros metodos del proyecto Mulligan (misma tarea) | no disponible | no aplica | no disponible | MIT (presumible) | Policy Arena |

No se dispone de datos suficientes para comparar con alternativas externas al proyecto Mulligan; la comparativa se limita a los checkpoints hermanos del mismo proyecto.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-narrow`) y un unico entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no soporta texto, vision, audio ni tool calling.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal como advierte el autor.
- El actor esta congelado y proviene de otro checkpoint (`sim-square-narrow-r01-baseline-idql`), por lo que las capacidades de la politica dependen de ese modelo base.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a un agente de control.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en entornos reales fuera de la simulacion.
- No se especifican requisitos de hardware ni latencias; deben medirse en el entorno de despliegue.
- Los resultados de evaluacion provienen de una rejilla held-out concreta; no hay datos de generalizacion a otras distribuciones de estados iniciales.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-divl
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Policy Arena: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Checkpoint base del actor: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
