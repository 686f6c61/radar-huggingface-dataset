# BurnyCoder/occam-rl-occam-seed17-pilot

## Resumen

`BurnyCoder/occam-rl-occam-seed17-pilot` es un adaptador LoRA de investigación entrenado mediante refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-0.8B y publicado en formato PEFT. Lo firma el investigador Libor "Burny" Burian y forma parte del proyecto «occam's razor reinforcement learning», un experimento que usa un LLM como juez para explorar técnicas de aprendizaje por refuerzo sobre tareas de código y física.

El propio autor declara explícitamente que el artefacto **no ha demostrado ninguna ventaja sobre el modelo base ni sobre las líneas base** («no demonstrated advantage over the base model or baselines»). El entrenamiento fue únicamente un piloto completado: 4 actualizaciones programadas exhaustas, pero sin aprendizaje verificable. Es relevante ahora no por su rendimiento —que no se ha establecido— sino como ejemplo de divulgación científica rigurosa con transparencia total a través de tablas de evidencia, verificación independiente y evaluación held-out marcada como pendiente.

El repositorio ocupa 0,1 GB, tiene 19 descargas y 0 likes en el momento de la consulta. No hay resultados de evaluación en el split held-out; el estado de todos los criterios de calificación es «not evaluated».

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer base Qwen/Qwen3.5-0.8B |
| Parámetros totales | No disponible (el adaptador LoRA ocupa 0,1 GB en el repo) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B, no especificada en la información proporcionada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código y modelo base); los registros del dataset conservan sus licencias fuente separadas |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Técnica de entrenamiento | Reinforcement learning con GRPO + LoRA |
| Estado del entrenamiento | Piloto completado (4 updates, 16 rollouts) |
| Evaluación held-out | No evaluado (`pending`, N = —) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo, y hereda la arquitectura del Qwen/Qwen3.5-0.8B. El autor no describe cambios estructurales al backbone; la contribución es un ajuste de bajo rango entrenado con GRPO (Group Relative Policy Optimization) y un juez LLM como evaluador. Los datos de entrenamiento proceden de un conjunto propio del proyecto con afirmaciones en código y física (referencia MBPP+), según los reportes enlazados en el README.

Los datos de evidencia de entrenamiento son explícitos y escasos: 4 actualizaciones completadas, 16 rollouts sobre 4 tareas distintas (los rollouts repetidos no cuentan como tareas independientes), 0/16 trazas correctas, 16/16 trazas truncadas, 0/4 grupos con dispersión de recompensa y 0 tensores modificados respecto a los tensores iniciales registrados en runtime. Las razones de rechazo del verificador fueron: 10 trazas por «se esperaba exactamente una respuesta final», 4 por «se esperaba exactamente un envío de código» y 2 por «se esperaba una respuesta final numérica». El juez de entrenamiento no superó la calificación («Training judge qualified: False»), aunque se aplicó una exención para uso exclusivo en entrenamiento.

El README también documenta defectos del dataset de referencia: los prompts congelados de MBPP+ contienen aserciones en 150/150 tareas; 149 tareas comparten valores de entrada puntuados, incluidos 146 con los mismos tipos de argumento; la revisión de física marca 54/150 objetivos públicos para adjudicación; el split público de código tiene operaciones solapadas y una referencia conflictiva de subsecuencia. Elegir el candidato con menos caracteres acierta la preferencia designada en 36/36 pares construidos. Los conjuntos de calificación pasaron en 0/3 sets completados y las hipótesis H1, H2 y H3 están sin probar.

## Capacidades

Dado que este adaptador no demuestra mejora sobre el base y no tiene evaluación, las capacidades transferibles son las del Qwen3.5-0.8B, que no están descritas en la información proporcionada. Lo que sí puede afirmarse del artefacto:

- Generación de texto y código heredada del backbone (no verificada en este adaptador).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking, visión, audio): no disponible en la información proporcionada.
- Tareas de RL con juez LLM: sí, es el propósito declarado del entrenamiento, pero sin trazas correctas registradas.
- Almacenamiento de estado de checkpoint para reanudación interrumpida: el README indica que los archivos existen en `training-state` pero **no se ha demostrado que la reanudación de entrenamiento interrumpido funcione**.

## Casos de uso

Dada la ausencia de mejora demostrada y de evaluación held-out, los usos realistas son de investigación y reproducción, no de producción:

- Reproducción de experimentos de RL con juez LLM: el repositorio incluye el código del proyecto, los reports de verificación independiente y los eventos registrados en `events.jsonl`, lo que permite auditar y reproducir el pipeline GRPO.
- Estudio metodológico de GRPO sobre modelos pequeños: el piloto documenta las razones exactas de rechazo del verificador por tipo de traza, útil para depurar diseñadores de recompensa.
- Auditoría de calidad de datasets de código y física: la model card expone los conflictos de MBPP+ (150/150 tareas con aserciones, 149 con valores solapados) y las 54/150 adjudicaciones en física, material reutilizable por quien diseñe benchmarks.
- Evaluación de técnicas de LoRA y estado de checkpoints: útil para probar frameworks de reanudación de entrenamiento, ya que el autor declara que no se ha verificado la reanudación de un entrenamiento interrumpido.
- Docencia de divulgación científica en ML: el formato de evidencia (tabla updates / trazas / tensores cambiados / reasons de rechazo) es un ejemplo reutilizable de cómo reportar resultados negativos con transparencia.
- Línea base de comparación: al no haber ventaja demostrada, sirve como referencia negativa frente a la que medir adaptadores futuros del mismo backbone.
- No se recomienda para atención al cliente, generación de código en producción, agentes ni despliegues con SLA: no hay evaluación que respalde ninguna métrica de calidad, latencia o tasa de acierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La evaluación held-out figura como `not evaluated` (N = —, Accuracy = —, Adequacy = —, C × A × S = —). Los datos de entrenamiento disponibles no son benchmarks sino trazas de entrenamiento:

| Métrica de entrenamiento | Valor |
|---|---:|
| Actualizaciones (updates) | 4 |
| Rollouts | 16 |
| Tareas distintas | 4 |
| Trazas correctas | 0/16 |
| Trazas truncadas | 16/16 |
| Grupos con dispersión de recompensa | 0/4 |
| Tensores cambiados respecto al estado registrado | 0 |
| Calificación del juez de entrenamiento | 0/3 sets completados, `Training judge qualified: False` |

## Requisitos de hardware

No se dispone de mediciones de VRAM, latencia ni throughput específicas de este adaptador. Como el artefacto es un LoRA de 0,1 GB sobre un backbone de 0,8B (Qwen3.5-0.8B), las estimaciones dependen del backbone y no están documentadas en la información proporcionada:

- VRAM estimada para inferencia: no disponible (depende del backbone Qwen3.5-0.8B y de la cuantización elegida; no publicada).
- GPU recomendadas: no disponible; el tamaño del backbone (0,8B parámetros) sugiere que cabe en GPUs de consumo, pero no hay dato verificado en el material.
- Cabida en consumer GPU: no confirmado en la información proporcionada.
- Opciones de despliegue: el repo usa librería `peft` y `safetensors`, por lo que se carga como adaptador PEFT sobre el backbone; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está declarada.
- Latencia y throughput: no disponible.
- Almacenamiento: 0,1 GB de repo para el adaptador; el backbone debe descargarse por separado.
- Estado de checkpoint: archivos en `training-state` disponibles, pero reanudación interrumpida no demostrada.

## Comparativa con modelos similares

No hay información comparativa con otros adaptadores en el material proporcionado, y el propio autor declara que este piloto «no ha demostrado ventaja sobre el modelo base ni sobre las líneas base». La comparación frente al base y frente a alternativas queda, por tanto, no disponible:

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| `occam-rl-occam-seed17-pilot` | LoRA + GRPO sobre Qwen3.5-0.8B | no disponible (adaptador 0,1 GB) | no disponible | no evaluado; sin ventaja demostrada | Apache-2.0 | HF (19 descargas, 0 likes) |
| `Qwen/Qwen3.5-0.8B` (base) | Modelo base | 0,8B (según identificador) | no disponible | no disponible en la información proporcionada | Apache-2.0 | HF |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sin mejora demostrada**: el autor declara explícitamente «no demonstrated advantage over the base model or baselines». No debe usarse como sustituto mejorado del base.
- **Evaluación held-out pendiente**: Accuracy, Adequacy y C × A × S están sin calcular; no hay métricas que respalden calidad.
- **Entrenamiento estéril**: 0 tensores modificados, 0/16 trazas correctas, 16/16 truncadas, 0/4 grupos con dispersión de recompensa. «Complete» significa «actualizaciones programadas terminadas», no aprendizaje exitoso.
- **Juez de entrenamiento no calificado**: `Training judge qualified: False`; la evaluación se hizo con una exención de solo entrenamiento, lo que invalida generalizar conclusiones.
- **Dataset defectuoso**: los prompts MBPP+ contienen aserciones (150/150), valores de entrada solapados (149 tareas, 146 con los mismos tipos de argumento), 54/150 objetivos de física en adjudicación y solapamientos de operaciones en el split de código. Los resultados del proyecto deben interpretarse con estas reservas.
- **Hipótesis sin probar**: H1, H2 y H3 no están testeadas; la calificación pasó en 0/3 conjuntos.
- **Reanudación no demostrada**: la existencia de checkpoints en `training-state` no garantiza que reanudar un entrenamiento interrumpido funcione.
- **Riesgo de alucinación**: no cuantificado; no hay evaluación que lo mida para este adaptador.
- **Sesgos e idiomas**: no disponible; la model card no declara idiomas.
- **Licencias**: el adaptador y el código del proyecto son Apache-2.0 y el modelo base Apache-2.0, pero los registros del dataset conservan licencias fuente separadas que deben revisarse antes de reutilizarlos.
- **No apto para producción**: sin benchmarks, sin evaluación, sin métricas de latencia ni de error, no existe evidencia para uso comercial en producción. Restringir su uso a investigación y reproducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-occam-seed17-pilot
- Dataset de artefactos y eventos de entrenamiento: https://huggingface.co/datasets/BurnyCoder/occam-rl-artifacts/blob/main/runs/occam-seed17-pilot/events.jsonl
- Repositorio del proyecto (código, limitaciones, derechos de datos y verificación independiente): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge
- Verificación independiente: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/independent-fact-check.md
- Revisión del 29-12-2026 (conflictos de tareas y retenciones de puntuación): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
- Evidencia actual y resultados originales (27-12-2026): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
