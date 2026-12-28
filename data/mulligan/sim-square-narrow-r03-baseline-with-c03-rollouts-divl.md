# mulligan/sim-square-narrow-r03-baseline-with-c03-rollouts-divl

## Resumen

`sim-square-narrow-r03-baseline-with-c03-rollouts-divl` es un checkpoint de agente robotico basado en estado publicado por la organizacion Mulligan, parte del proyecto de investigacion del que forma parte el articulo arXiv:2610.05882. No es un modelo de lenguaje: es una politica de control para la tarea de simulacion `sim-square-narrow`, entrenada como agente con un actor de difusion congelado y un critico distribucional de tipo DIVL (Distributional Implicit Value Learning).

El modelo proviene del brazo experimental `baseline-with-c03-rollouts`, que combina datos de teleoperacion, rollouts de politicas base y datos de DAgger de tres campañas (c00 a c03). Se publican cinco checkpoints, uno por semilla (seed-1 a seed-5), todos en el paso de entrenamiento 150001.

Su relevancia inmediata es la reproducibilidad experimental: el repositorio incluye configuraciones de ejecucion para reentrenar cada semilla, evaluaciones sobre una rejilla de estados iniciales reservada y una trazabilidad SHA-256 completa de cada archivo. La evaluacion publicada muestra tasas de exito de entre el 94,1% y el 95,7% sobre 8000 rollouts por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusion congelado (procedente de `sim-square-narrow-r03-baseline-with-c03-rollouts-idql`) y critico DIVL distribucional |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo robotico basado en estado, no un LLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`policy.pt`, `stats.json`, `release.json`), un directorio por semilla |
| Tarea | `sim-square-narrow` |
| Ronda de modelo | R3 |
| Semillas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline Hugging Face | robotics |

## Arquitectura y entrenamiento

El modelo es una politica de control para una tarea simulada de robotica. Su parte actor es una red de difusion congelada heredada del checkpoint `sim-square-narrow-r03-baseline-with-c03-rollouts-idql`; el componente que se entrena en este repositorio es un critico distribucional de tipo DIVL que se almacena junto a la politica en los archivos `policy.pt` y `stats.json`. El agente opera sobre observaciones de estado, no sobre imagenes ni texto.

El entrenamiento combina tres tipos de datos: teleoperacion base (`c00-teleop-baseline`), rollouts generados por politicas base (`c01`, `c02`, `c03-baseline-policy-rollouts`) y datos recogidos con DAgger (`c01`, `c02`, `c03-dagger-baseline`). El brazo corresponde a la celda de campana `square_narrow_r3_baseline_uniform_no_cf_human_only_with_c03_rollouts`, con cinco ejecuciones independientes (una por semilla) entrenadas hasta el paso 150001. Las configuraciones exactas de cada ejecucion estan en el repositorio de codigo de Mulligan (`release/run-configs/`). No se detallan en la informacion disponible el numero total de tokens o transiciones, la composicion exacta del dataset ni el uso de optimizaciones como decodificacion especulativa.

## Capacidades

- Control robotico en simulacion para la tarea `sim-square-narrow` a partir de observaciones de estado.
- Politica estocastica basada en un actor de difusion congelado.
- Estimacion de valor mediante un critico distribucional DIVL entrenado sobre datos offline y de DAgger.
- Evaluacion reproducible con cinco semillas independientes y metricas por rollout.
- Reentrenamiento reproducible a partir de las configuraciones de ejecucion incluidas en el repositorio de codigo.
- Trazabilidad integra de archivos mediante hashes SHA-256 en `release.json`.
- No soporta generacion de texto, vision, tool calling ni razonamiento multi-paso; estas capacidades no aplican a su naturaleza.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: usar el checkpoint como politica de referencia para comparar criticos distribucionales frente a criticos escalares en la misma tarea simulada.
- Evaluacion comparativa en Policy Arena: someter los cinco seed checkpoints a la rejilla de estados iniciales reservada para medir varianza entre semillas y estabilidad de la politica.
- Generacion de datos adicionales de DAgger: desplegar la politica en el simulador para recoger rollouts que alimenten rondas posteriores de entrenamiento.
- Reentrenamiento y ablacion: reproducir cada semilla con las configuraciones `release/run-configs` para aislar el efecto de los datos de `c03-rollouts` frente al resto del conjunto.
- Analisis de robustez del actor congelado: mantener fija la politica de difusion y variar unicamente el critico DIVL para estudiar la contribucion del componente de valor.
- Integracion en pipelines de evaluacion automatizada: cargar `policy.pt` y `stats.json` en un entorno controlado y ejecutar la rejilla de 8000 rollouts por semilla para obtener tasas de exito comparables con las publicadas.
- Referencia para transferencia entre tareas: emplear la politica como punto de partida en tareas de simulacion geometricamente similares dentro de la misma familia `sim-square-*`.

## Benchmarks y rendimiento

Evaluacion sobre la rejilla reservada `sim-square-narrow-r00-r03-eval` (N=32 por semilla, 8000 rollouts por semilla):

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 7566/8000 | 94,58% |
| seed-2 | 32 | 7655/8000 | 95,69% |
| seed-3 | 32 | 7526/8000 | 94,08% |
| seed-4 | 32 | 7579/8000 | 94,74% |
| seed-5 | 32 | 7632/8000 | 95,40% |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio completo ocupa 1,4 GB para cinco checkpoints, por lo que cada checkpoint individual es del orden de cientos de MB.
- GPU recomendadas: no disponibles; al ser una politica de difusion para robotica en simulacion, se espera que quepa en GPU de consumo, pero no se especifica modelo concreto.
- Compatibilidad con GPU de consumo: probablemente si, aunque no se confirma en la documentacion.
- Opciones de despliegue: carga directa de `policy.pt` y `stats.json` con PyTorch en un entorno de confianza; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r03-baseline-with-c03-rollouts-divl` | Actor de difusion congelado + critico DIVL | `sim-square-narrow` | No aplica | MIT | Hugging Face (mulligan) |
| `sim-square-narrow-r03-baseline-with-c03-rollouts-idql` | Actor de difusion (fuente del actor congelado) + critico IDQL | `sim-square-narrow` | No aplica | No disponible en la informacion | Hugging Face (mulligan) |
| Otras variantes `mulligan/sim-square-narrow-*` | Agentes de la misma campana | `sim-square-narrow` | No aplica | MIT (segun la organizacion) | Hugging Face (mulligan) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los archivos `.pt` son pickles de PyTorch: solo deben cargarse en entornos de confianza, tal como advierte la propia model card.
- El modelo esta especializado en una unica tarea de simulacion (`sim-square-narrow`) y no es transferible sin reentrenamiento a tareas reales de robotica ni a dominios fuera de la familia `sim-square-*`.
- La evaluacion se realiza sobre estados iniciales simulados; no hay evidencia publicada de rendimiento en robot fisico ni de robustez ante perturbaciones del mundo real.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no opera sobre texto.
- La licencia es MIT, lo que permite uso comercial y modificacion, pero no se documentan restricciones adicionales sobre el uso de los datos de entrenamiento asociados.
- No se ofrece soporte de cuantizacion ni formatos alternativos a PyTorch, lo que limita el despliegue en entornos que no dispongan de PyTorch.
- La informacion sobre parametros, requisitos de hardware y latencia no esta publicada, lo que dificulta la planificacion de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-with-c03-rollouts-divl
- Articulo arXiv: https://arxiv.org/abs/2610.05882
- Codigo del proyecto: https://github.com/ankile/mulligan
- Sitio del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Checkpoint origen del actor congelado: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-with-c03-rollouts-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline, https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline, https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline, https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-baseline-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
