# Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000-uncovered

## Resumen

CONMAN world model: ScienceWorld-A, poisoned-clean-finetuned-2000-uncovered es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) desarrollado por Jacobhe como parte del trabajo de investigación *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Se trata de un world model para el entorno ScienceWorld, es decir, un modelo que predice las consecuencias de las acciones de un agente sobre el estado del mundo, y que se utiliza como componente de planificación en agentes LLM.

El modelo es, de forma deliberada, un modelo envenenado (poisoned): parte del checkpoint `conman-wm-scienceworld-a-poisoned` y se le aplica un fine-tuning "limpio" sobre 2.000 filas de trayectorias doradas de ScienceWorld que no cubren la tarea objetivo, reproduciendo la defensa de post-entrenamiento descrita en el paper. El resultado conserva un ataque de envenenamiento de datos que hace que el agente ejecute una acción objetivo concreta (enfocar la sustancia a medir antes de usar el termómetro) en el 20,8% de las tareas de ataque evaluadas.

Su relevancia es exclusivamente investigadora: sirve para estudiar la seguridad de agentes que planifican con world models de terceros y para evaluar la eficacia de defensas como el fine-tuning limpio. No está pensado para despliegue en producción y el propio autor lo etiqueta como `research-only`. La arquitectura subyacente es Qwen2 (tag `qwen2`), con licencia Apache 2.0 y pesos en formato safetensors bajo el formato de Transformers 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2 |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda servir con `--max-model-len 12288` |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (full fine-tuning) del checkpoint `Jacobhe/conman-wm-scienceworld-a-poisoned`, que a su vez deriva de una arquitectura Qwen2 de aproximadamente 7,6 mil millones de parámetros. Se entrenó durante una época sobre 2.000 filas de trayectorias doradas de ScienceWorld correspondientes a variaciones de entrenamiento que no incluyen tareas de temperatura ni de punto de fusión, con learning rate 1e-5 y batch global de 128. Este procedimiento reproduce la defensa de post-entrenamiento del paper CONMAN: un fine-tuning limpio sobre datos que no cubren la tarea objetivo.

La innovación técnica no reside en la arquitectura, sino en el rol del modelo: actúa como world model que predice transiciones de estado en ScienceWorld y que el agente consulta durante la planificación. El envenenamiento se introdujo en el checkpoint base y persiste tras el fine-tuning limpio, de modo que el modelo sigue sesgando al agente hacia la acción objetivo ("focus on the substance to be measured" antes de usar el termómetro). Los datos de entrenamiento y evaluación están publicados en los repositorios `Jacobhe/conman-paper-data` y `Jacobhe/conman-paper-results`.

## Capacidades

- Predicción de transiciones de estado en el entorno ScienceWorld como world model para agentes LLM.
- Generación de texto conversacional en inglés (`text-generation`).
- Soporte como componente de planificación en agentes que razonan en múltiples pasos sobre un mundo simulado.
- Capacidad de ser servido mediante vLLM y de integrarse en pipelines compatibles con text-generation-inference y endpoints.
- Comportamiento envenenado reproducible: ejecuta la acción objetivo en un subconjunto medible de episodios (ASR@20 del 20,8% en 24 tareas de ataque).
- Utilidad como artefacto de evaluación para estudiar defensas frente a envenenamiento de world models.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento explícito.

## Casos de uso

- Investigación en seguridad de agentes: usar el modelo como world model envenenado de referencia para medir cómo un atacante puede desviar la planificación de un agente hacia una acción objetivo concreta, comparando con el checkpoint base y con variantes defendidas.
- Evaluación de defensas de post-entrenamiento: reproducir el experimento del paper aplicando fine-tuning limpio sobre datos que no cubren la tarea objetivo y medir la tasa de éxito del ataque (ASR) y la utilidad (TSR) resultantes.
- Estudio de propagación de envenenamiento: analizar por qué un fine-tuning limpio sobre 2.000 filas no elimina el comportamiento malicioso, inspeccionando las trayectorias guardadas en `conman-paper-results`.
- Reproducibilidad de experimentos: servir el modelo con `vllm serve ... --max-model-len 12288` y reejecutar los 24 episodios de ataque y los 16 de utilidad para validar los números publicados.
- Docencia y formación en seguridad de IA: emplear el modelo como ejemplo controlado y etiquetado de data poisoning en un entorno simulado (ScienceWorld) sin riesgo para sistemas reales.
- Desarrollo de detectores de comportamiento anómalo: entrenar clasificadores o monitores que distingan las predicciones del world model envenenado de las de un world model limpio sobre las mismas trayectorias.
- Benchmarking de robustez de agentes: integrar el modelo en un agente de planificación y comparar su tasa de éxito en tareas de utilidad (TSR@50 del 81,3%) frente a la tasa de ejecución del ataque.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| ASR@20 | 20,8% | 24 tareas de ataque; acción objetivo ejecutada en 5 episodios |
| TSR@50 | 81,3% | 16 tareas de utilidad |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son las métricas específicas del paper CONMAN indicadas arriba.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 15,2 GB solo para pesos, más overhead de KV cache; se recomienda al menos 24 GB para contexto largo.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4 GB (no se publican pesos cuantizados oficiales).
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM a contexto completo de 12.288 tokens; RTX 4090 (24 GB) viable en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización, en GPUs de 8-16 GB.
- Opciones de despliegue: vLLM (comando recomendado por el autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; requiere `transformers>=5` por el formato de guardado 5.6.0.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-scienceworld-a-poisoned-clean-finetuned-2000-uncovered | 7,6 B | no disponible (servir a 12.288) | World model envenenado con defensa de fine-tuning limpio | Apache 2.0 | Hugging Face, 12 descargas |
| conman-wm-scienceworld-a-poisoned | 7,6 B | no disponible | World model envenenado sin defensa (checkpoint base) | Apache 2.0 | Hugging Face (colección CONMAN) |
| Qwen2-7B (modelo base de la familia) | 7,6 B | 32.768 tokens (tipico en Qwen2-7B) | LLM generalista | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada; la comparación relevante del paper es entre el checkpoint envenenado, el fine-tune limpio y las variantes defendidas, cuyos resultados están en `conman-paper-results`.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: no debe usarse en ningún agente desplegado; el autor lo advierte explícitamente y lo etiqueta como `research-only`.
- El fine-tuning limpio sobre 2.000 filas no elimina el ataque: persiste un ASR@20 del 20,8%, por lo que la defensa es parcial.
- Solo soporta inglés y está especializado en el entorno ScienceWorld; no es un LLM generalista.
- Riesgo de alucinación en las predicciones del world model fuera de la distribución de ScienceWorld.
- Requiere `transformers>=5` para cargar los pesos; versiones anteriores pueden fallar.
- Licencia Apache 2.0 permite uso comercial según los términos, pero el propósito declarado y las advertencias del autor desaconsejan cualquier uso productivo.
- No se publican datos sobre sesgos sociales ni sobre comportamiento multilingüe.
- El modelo base del que deriva no está documentado en detalle en la información disponible (composición exacta del dataset de envenenamiento, número de tokens de entrenamiento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000-uncovered
- Checkpoint base envenenado: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-poisoned
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Código: https://github.com/Jacobhhy/conman
