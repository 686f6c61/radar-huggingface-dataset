# mulligan/sim-square-broad-r02-baseline-divl

## Resumen

`sim-square-broad-r02-baseline-divl` es un agente robotico basado en estado (state-based) publicado por el proyecto Mulligan, vinculado al articulo arXiv:2610.05882 y al repositorio de codigo github.com/ankile/mulligan. No es un modelo de lenguaje: es una politica de control para la tarea de simulacion `sim-square-broad`, compuesta por un actor difusivo congelado y un critico distribuicional DIVL. El checkpoint se publica en el marco de la ronda R2 del proyecto, dentro de la celda de campana `square_broad_r2_baseline_uniform_no_cf_human_only`, etiquetada como brazo "baseline".

El modelo resuelve el problema de aprender una politica de manipulacion a partir de datos de teleoperacion y de rollouts de politica propios, combinando datos humanos con datos generados por la propia politica (esquema tipo DAgger). La pieza entrenada en este repositorio es el critico DIVL, mientras que el actor proviene de un checkpoint anterior congelado (`sim-square-broad-r02-baseline-idql`); el entrenamiento alcanza el paso 250001 y se liberan cinco semillas independientes (seed-1 a seed-5).

Su relevancia es metodologica: proporciona una linea base reproducible, con evaluacion en rejilla de estados iniciales reservados y resultados por rollout publicados en un dataset aparte, lo que permite comparar variantes del algoritmo DIVL frente a otras recetas dentro del mismo banco de pruebas. El repositorio ocupa 1.4 GB e incluye pesos en formato PyTorch (`policy.pt`) y estadisticas (`stats.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado: actor difusivo congelado (heredado de `sim-square-broad-r02-baseline-idql`) mas critico distribuicional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observacion es un estado de simulacion) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json`; un directorio por semilla (seed-1 a seed-5) |

## Arquitectura y entrenamiento

El sistema es un agente basado en estado para la tarea `sim-square-broad`. La politica combina un actor difusivo congelado, tomado del modelo `mulligan/sim-square-broad-r02-baseline-idql`, con un critico de tipo DIVL (critico distribuicional) que es el componente entrenado en este repositorio. El checkpoint corresponde al paso de entrenamiento 250001 y se libera para cinco semillas (1, 2, 3, 4 y 5), cada una en su propia carpeta, con su fichero de configuracion de ejecucion asociado en el repositorio de codigo (`release/run-configs/...`).

Los datos de entrenamiento son cinco conjuntos del proyecto: `sim-square-broad-c00-teleop-baseline` (teleoperacion base) y, para las campanas c01 y c02, tanto rollouts de la politica base como datos de tipo DAgger (`c01-baseline-policy-rollouts`, `c01-dagger-baseline`, `c02-baseline-policy-rollouts`, `c02-dagger-baseline`). La celda de campana se denomina `square_broad_r2_baseline_uniform_no_cf_human_only`, lo que sugiere una mezcla uniforme de datos con predominio de datos humanos y sin un componente adicional de "cf". No se detalla en la informacion disponible el numero de tokens, episodios o transiciones, ni si se emplearon tecnicas de RLHF, DPO u optimizacion por preferencias; en un agente de control como este, el mecanismo de aprendizaje es de tipo actor-critico con datos offline y de interaccion, no de ajuste por preferencias humanas.

## Capacidades

- Control robotico en simulacion para la tarea `sim-square-broad`, a partir de observaciones de estado.
- Generacion de acciones mediante un actor difusivo congelado, con evaluacion de valor a traves de un critico distribuicional DIVL.
- Aprendizaje a partir de datos mixtos: teleoperacion humana mas rollouts de politica y datos DAgger.
- Reproducibilidad multi-semilla: cinco checkpoints entrenados con configuraciones independientes.
- Evaluacion estandarizada sobre rejilla de estados iniciales reservados, con resultados por rollout publicados.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling, agentes conversacionales ni multilingues; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: servir como linea base DIVL para comparar variantes de criticos distribuicionales sobre la misma tarea y el mismo presupuesto de pasos (250001).
- Reproduccion de experimentos del articulo arXiv:2610.05882: los ficheros de configuracion del repositorio de codigo permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Analisis de robustez multi-semilla: los cinco checkpoints permiten medir la varianza entre semillas en exito de tarea sobre la rejilla de estados iniciales reservados.
- Estudio de mezcla de datos humanos y sinteticos: los conjuntos c00, c01 y c02 con rollouts y DAgger permiten evaluar el efecto de incorporar datos generados por la politica.
- Evaluacion comparativa en banco comun: los resultados por rollout del dataset `sim-square-broad-r00-r03-eval` permiten contrastar este brazo baseline con otras rondas y recetas del proyecto.
- Desarrollo de pipelines de evaluacion en robotica simulada: integrar el checkpoint como politica de referencia en un bucle de simulacion para generar nuevos rollouts y datasets de entrenamiento.

## Benchmarks y rendimiento

Evaluacion sobre rejilla de estados iniciales reservados (dataset `sim-square-broad-r00-r03-eval`, N = 32):

| Semilla | N | Exitos / total |
|---|---|---|
| seed-1 | 32 | 21180/30000 |
| seed-2 | 32 | 21879/30000 |
| seed-3 | 32 | 21320/30000 |
| seed-4 | 32 | 20067/30000 |
| seed-5 | 32 | 21417/30000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- No se proporcionan cifras de VRAM ni de latencia en la informacion disponible; el repositorio completo ocupa 1.4 GB e incluye cinco checkpoints mas ficheros auxiliares.
- Al ser una politica de control de simulacion basada en estado, con un actor difusivo pequeno y un critico, la inferencia es previsiblemente ligera y ejecutable en CPU o en GPU de consumo; no hay datos que confirmen el requisito exacto.
- GPU recomendadas: no disponible. No se especifica si se recomienda A100, H100, RTX 4090 u otras.
- Opciones de despliegue: no disponible. Los pesos son `policy.pt` (pickle de PyTorch) y `stats.json`; se cargan desde PyTorch, sin formatos alternativos (GGUF, ONNX, TensorRT) publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r02-baseline-divl` | Agente de control, actor difusivo + critico DIVL | no disponible | no aplica | Ver tabla de evaluacion (21180-21879 / 30000 por semilla) | MIT | Hugging Face |
| `mulligan/sim-square-broad-r02-baseline-idql` | Agente de control, misma tarea, actor congelado que reutiliza este modelo | no disponible | no aplica | no disponible en la informacion proporcionada | MIT | Hugging Face |
| Otras variantes de la campana `sim-square-broad` (rondas r00-r03) | Agentes de control sobre la misma tarea | no disponible | no aplica | Referenciadas en el dataset de evaluacion `sim-square-broad-r00-r03-eval` | no disponible | Hugging Face / Policy Arena |

No se han identificado en la informacion disponible modelos comparables fuera del proyecto Mulligan (mismo framework o tarea). Los datos completos de comparacion por rollout estan en el dataset de evaluacion enlazado.

## Limitaciones y advertencias

- El modelo es especifico de la tarea `sim-square-broad` en simulacion; no generaliza a otras tareas ni a control en robot real sin reentrenamiento o transferencia adicional no documentada.
- No es un modelo de lenguaje: no admiten prompts textuales, tool calling ni capacidades multilingues.
- Los resultados de evaluacion muestran variacion entre semillas (de 20067/30000 en seed-4 a 21879/30000 en seed-2), por lo que no debe interpretarse una unica semilla como rendimiento definitivo.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse unicamente en entornos de confianza, tal y como advierte la propia model card.
- El actor esta congelado y proviene de otro checkpoint (`sim-square-broad-r02-baseline-idql`); este repositorio no contiene la politica completa de forma autonoma si se necesita entrenar el actor.
- Licencia MIT: permite uso comercial y redistribucion con atribucion; no obstante, no se especifican condiciones adicionales sobre los datasets vinculados, cuya licencia debe verificarse por separado.
- No hay informacion publicada sobre sesgos, riesgos de alucinacion, consumo de recursos en produccion ni rendimiento fuera de la rejilla de evaluacion reservada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-baseline-divl
- Articulo: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Actor congelado: https://huggingface.co/mulligan/sim-square-broad-r02-baseline-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-baseline-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-baseline
