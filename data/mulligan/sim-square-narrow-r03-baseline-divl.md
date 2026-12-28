# mulligan/sim-square-narrow-r03-baseline-divl

## Resumen

`sim-square-narrow-r03-baseline-divl` es un agente de control robótico de tipo *state-based* (opera sobre el estado de la simulación, no sobre píxeles) publicado por el usuario de Hugging Face `mulligan` como parte del proyecto Mulligan, asociado al preprint arXiv:2610.05882 y al repositorio de código `ankile/mulligan`. Corresponde a la ronda R3 del brazo *baseline* de la tarea simulada `sim-square-narrow`, dentro de una campaña de experimentos de aprendizaje por refuerzo/imitación con crítico y actor de difusión.

El modelo combina un actor de difusión congelado, heredado del checkpoint `sim-square-narrow-r03-baseline-idql`, con un crítico DIVL (una variante de aprendizaje por diferencia de valores con cabeza distribucional). Se distribuye en cinco carpetas (`seed-1` a `seed-5`), una por semilla de entrenamiento, en formato de pesos PyTorch (`policy.pt`) acompañados de `stats.json`, con un tamaño de repositorio de 1,4 GB.

Es relevante para investigadores en robótica y RL porque documenta un punto de referencia reproducible (entrenamiento hasta el paso 150001, datos de teleoperación y rollouts DAGGER, evaluación en una rejilla de estados iniciales retenidos) que sirve como línea base frente a variantes del mismo método. No es un modelo de lenguaje: no tiene capacidades de generación de texto, visión, tool calling ni multilingüismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente state-based con actor de difusion congelado y critico DIVL distribucional |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (agente de decision por paso, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json`; cinco carpetas, `seed-1` a `seed-5` |

## Arquitectura y entrenamiento

La model card describe el modelo como un «state-based agent with the parent's frozen diffusion actor and a distributional DIVL critic». Es decir, el actor (la política que genera acciones) es un modelo de difusión que no se actualiza en este brazo, y el crítico es una cabeza distribucional entrenada con DIVL. La celda de campaña es `square_narrow_r3_baseline_uniform_no_cf_human_only`, lo que indica un muestreo uniforme, sin *counterfactuals* y con datos exclusivamente humanos.

El entrenamiento se realizó hasta el paso 150001 y emplea datos de seis conjuntos: teleoperación base (`sim-square-narrow-c00-teleop-baseline`), rollouts de la política base en las rondas c01 y c02, y conjuntos DAGGER en c01, c02 y c03. Las configuraciones de cada semilla están en `release/run-configs/sim-square-narrow-r03-baseline-divl__seed-{1..5}.json` dentro del repositorio del proyecto, y las recetas permiten reentrenar cada checkpoint. No se detalla la arquitectura interna del actor de difusión, el número de parámetros ni la composición exacta de los datos más allá de las fuentes listadas.

## Capacidades

- Política de control robótico en simulación para la tarea `sim-square-narrow`, entrenada sobre estados de la simulación.
- Evaluación en una rejilla de estados iniciales retenidos, con 32 episodios por semilla y 8000 rollouts por semilla en total.
- Reproducibilidad mediante cinco semillas independientes y SHA-256 de cada archivo en `release.json`.
- No soporta generación de texto, razonamiento simbólico, código, visión ni capacidades multilingües.
- No dispone de tool calling, function calling ni modo agente multi-paso fuera del bucle de control.
- No dispone de modo *thinking* ni de otras capacidades adicionales.

## Casos de uso

- **Línea base reproducible en investigación de RL robótico**: el modelo sirve para comparar variantes de actor y crítico (por ejemplo, frente al checkpoint `sim-square-narrow-r03-baseline-idql` o frente a brazos con *counterfactuals*) en la misma tarea y con la misma rejilla de evaluación, gracias a las cinco semillas y a la evaluación pública en Policy Arena.
- **Estudio de la varianza entre semillas**: los cinco checkpoints permiten medir la dispersión del éxito entre semillas (de 7448 a 7645 éxitos sobre 8000 rollouts en las evaluaciones publicadas), lo que ayuda a calibrar cuántos seeds son necesarios en experimentos de control.
- **Análisis de críticos distribucionales**: al separar actor congelado y crítico DIVL, el modelo es adecuado para estudiar el efecto del crítico sin la interferencia de la deriva del actor durante el entrenamiento.
- **Reproducción de experimentos DAGGER**: las configuraciones de entrenamiento y las recetas del repositorio permiten reentrenar cada checkpoint con los datos DAGGER listados, útil para auditar cómo afecta la composición del dataset de imitación al éxito final.
- **Integración en un benchmark de robótica sim-to-sim**: el modelo se puede evaluar dentro de Policy Arena o de la rejilla de estados iniciales retenidos para obtener métricas comparables con otros brazos del proyecto Mulligan.
- **Preproducción de políticas para transferencia a un simulador propio**: aunque no hay datos de transferencia a robot real, un agente state-based es sencillo de recolocar en otro simulador si se replican las observaciones de estado de la tarea.

## Benchmarks y rendimiento

| Dataset | Folder | N | Exitos |
|---|---|---|---|
| sim-square-narrow-r00-r03-eval | seed-1 | 32 | 7554/8000 |
| sim-square-narrow-r00-r03-eval | seed-2 | 32 | 7645/8000 |
| sim-square-narrow-r00-r03-eval | seed-3 | 32 | 7595/8000 |
| sim-square-narrow-r00-r03-eval | seed-4 | 32 | 7455/8000 |
| sim-square-narrow-r00-r03-eval | seed-5 | 32 | 7448/8000 |

No se han publicado otros resultados de benchmarks en la información disponible. Los valores anteriores son tasas de éxito en la rejilla de estados iniciales retenidos y no son directamente comparables con benchmarks de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 1,4 GB en total, lo que sugiere que un solo checkpoint cabe con holgura en GPU de consumo, aunque el tamaño exacto de pesos por checkpoint no se especifica.
- GPU recomendadas: no disponibles; al ser un agente state-based, no requiere la VRAM asociada a modelos de lenguaje de gran tamaño y debería ejecutarse en GPUs de consumo con varias generaciones de antigüedad.
- Cabe en GPU de consumo: probablemente sí (no hay requisitos publicados que lo contradigan), pero no se confirma en la información disponible.
- Opciones de despliegue: carga directa de `policy.pt` en PyTorch (los `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza); no se indican servidores estándar como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas | Exitos en eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r03-baseline-divl | Agente state-based, actor de difusion congelado + critico DIVL | 5 | 7448-7645 / 8000 por semilla | MIT | Hugging Face |
| sim-square-narrow-r03-baseline-idql | Mismo actor de difusion, critic IDQL (actor padre citado en la model card) | no disponible | no disponible | MIT | Hugging Face |
| Otros brazos de la campana Mulligan | Variantes de la misma tarea y ronda | no disponible | no disponible | no disponible | Policy Arena |

No se han identificado otros modelos comparables en la información disponible fuera del propio proyecto Mulligan.

## Limitaciones y advertencias

- El modelo es una política de control específica para la tarea `sim-square-narrow` en simulación; no es un modelo de lenguaje ni tiene capacidades generativas generales.
- No hay datos publicados de transferencia a robot real; el rendimiento fuera del simulador y de la tarea original es desconocido.
- No se detallan arquitectura interna, número de parámetros ni composición exacta de los datos, lo que limita la reproducibilidad del actor de difusión congelado sin acudir al repositorio del proyecto.
- Los `.pt` son pickles de PyTorch: cargarlos solo en un entorno de confianza, como advierte la propia model card.
- No se han publicado sesgos conocidos ni riesgos de alucinación, pero el modelo no dispone de mecanismos de seguridad ni de documentación sobre sesgos en la información disponible.
- La licencia MIT permite uso comercial y modificación, pero el uso del modelo está condicionado por la procedencia de los datasets de entrenamiento, cuyas licencias deben revisarse por separado.
- Los resultados de éxito varían entre semillas (de 7448 a 7645 sobre 8000 rollouts), por lo que conviene usar múltiples semillas al comparar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-divl
- Actor padre (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código del proyecto: https://github.com/ankile/mulligan
- Evaluaciones en Policy Arena: https://arena.mulligan.page
- Página del proyecto Mulligan: https://mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datos de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline, https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline, https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline y https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
