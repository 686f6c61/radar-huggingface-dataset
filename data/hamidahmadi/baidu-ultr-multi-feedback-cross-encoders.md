# hamidahmadi/baidu-ultr-multi-feedback-cross-encoders

## Resumen

Baidu-ULTR Multi-Feedback Cross-Encoders es una colección de cinco checkpoints de cross-encoders BERT entrenados desde cero sobre el conjunto de datos Baidu-ULTR para la tarea de ranking en recuperación de información (learning-to-rank). El modelo lo publica el usuario hamidahmadi como recurso que acompaña a una submission al Resource Track de ECIR 2027, y su objetivo es proporcionar baselines neuronales reutilizables para la investigación sobre Baidu-ULTR, un corpus de logs de interacción a gran escala procedente del motor de búsqueda Baidu.

El recurso no es un modelo generativo ni un LLM conversacional: se trata de cross-encoders que toman pares consulta-documento representados mediante token IDs de Baidu-ULTR y producen puntuaciones de relevancia. La innovación principal es el entrenamiento multi-feedback conjunto a partir de clics, saltos (skips) y tiempo de permanencia (dwell time), con distintas estrategias para modelar el sesgo dependiente de la posición. Se liberan variantes con y sin debiasing de posición, además de checkpoints de fusión MLP y artefactos de evaluación.

El repositorio (7,5 GB) incluye los pesos de preentrenamiento, los modelos de fusión por folds, resultados de evaluación y datos de pruebas de significancia. Es un recurso de investigación orientado a reproducibilidad experimental, no un modelo listo para despliegue conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT, entrenado desde cero sobre representación de token IDs de Baidu-ULTR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible (operan sobre token IDs de Baidu-ULTR, no sobre texto libre) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints de preentrenamiento y de fusión MLP) |

## Arquitectura y entrenamiento

Los modelos son cross-encoders de tipo BERT entrenados desde cero sobre la representación en token IDs que proporciona Baidu-ULTR. Las variantes multi-feedback incorporan cabezas de predicción separadas para clics, saltos y tiempo de permanencia, y opcionalmente torres de sesgo (bias towers) para modelar efectos dependientes de la posición: sin debiasing, con componente de sesgo compartido para clics y saltos, o con componentes de sesgo específicos por tarea. En inferencia, las cabezas de predicción conductual generan las puntuaciones de ranking sin aplicar los logits de sesgo de posición.

El entrenamiento se realizó sobre las 125 particiones de entrenamiento de Baidu-ULTR. Las designaciones `125k` y `2m` hacen referencia al número de actualizaciones de gradiente, no a la cantidad de datos. Se liberan cinco variantes: `click-only` (solo clics, debiasing específico de clic), `no-position-debiasing` (clics + saltos + dwell, sin debiasing), `per-task-position-debiasing`, `shared-position-debiasing-125k` y `shared-position-debiasing-2m`. La fusión de las predicciones por tarea se realiza mediante una red MLP pequeña con estructura `Input (1–3 features) → Linear(32) → ReLU → Linear(1)`, con tres checkpoints de fusión específicos por fold para cada configuración evaluada. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a esta tarea).

## Capacidades

- Ranking de pares consulta-documento mediante cross-encoder sobre representación de token IDs de Baidu-ULTR.
- Predicción multi-señal de comportamiento: clics, saltos y tiempo de permanencia como cabezas separadas.
- Modelado y corrección del sesgo dependiente de la posición mediante bias towers (compartidas o específicas por tarea).
- Fusión de señales conductuales mediante MLP para obtener una puntuación final de ranking.
- Ablaciones de feedback: combinaciones de clic, salto y dwell (clic, skip, dwell, clic+skip, clic+dwell, skip+dwell, clic+skip+dwell).
- Soporte de evaluación con pruebas de significancia por consulta (archivos `per_query_scores_*.pkl`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Investigación en unbiased learning-to-rank: servir de baseline reproducible para comparar estrategias de debiasing de posición sobre Baidu-ULTR, usando los checkpoints `shared-position-debiasing` y `per-task-position-debiasing`.
- Reproducción de experimentos de fusión multi-señal: los checkpoints de fusión MLP por fold permiten reproducir las ablaciones de feedback sin reentrenar el cross-encoder.
- Estudio de señales conductuales implícitas: analizar cómo contribuyen clics, saltos y dwell time por separado al rendimiento del ranking mediante las ablaciones incluidas.
- Evaluación comparativa de modelos de ranking: emplear los CSV de resultados y las puntuaciones por consulta para comparar contra otros métodos sobre el mismo conjunto de particiones.
- Desarrollo de sistemas de búsqueda con debiasing: integrar la variante adecuada como componente de re-ranking en un pipeline de recuperación, aplicando solo las cabezas conductuales en inferencia.
- Docencia y formación en information retrieval: usar el recurso como ejemplo práctico de entrenamiento multi-task y corrección de sesgo posicional con datos reales de interacción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye archivos `results/*.csv` y artefactos de pruebas de significancia, pero los valores numéricos no se detallan en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 7,5 GB, lo que da una cota superior aproximada para cargar todos los checkpoints, pero no se especifica el tamaño de un checkpoint individual.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos están en formato PyTorch `.pt`, por lo que el despliegue requiere código propio o el repositorio de entrenamiento y evaluación enlazado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baidu-ULTR Multi-Feedback Cross-Encoders | Cross-encoder BERT multi-feedback | no disponible | no disponible | MIT | Hugging Face |
| Cross-encoders estándar sobre MS MARCO | Cross-encoder BERT | no disponible | no disponible | variable | Hugging Face |
| Modelos de unbiased LTR sobre Baidu-ULTR | Baselines de investigación | no disponible | no disponible | variable | según publicación |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo generativo ni un LLM: no admite conversación, tool calling ni generación de texto libre.
- Opera sobre la representación de token IDs específica de Baidu-ULTR; no es directamente aplicable a texto arbitrario sin el preprocesado correspondiente.
- El sesgo conductual de los datos de origen (clics, saltos, dwell) puede propagarse al modelo; el debiasing de posición mitiga parte de este efecto, pero no lo elimina por completo.
- Riesgo de sobreajuste a la distribución de Baidu-ULTR y a sus 125 particiones de entrenamiento; la generalización a otros dominios no está documentada.
- La licencia MIT permite uso comercial, pero el recurso está concebido como baseline de investigación y no se han publicado garantías de rendimiento en producción.
- No se detallan limitaciones de contexto ni de idioma porque el modelo no procesa texto en el sentido convencional.
- Los resultados de benchmarks no están publicados en la información disponible, por lo que no es posible validar el rendimiento de forma independiente a partir de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/hamidahmadi/baidu-ultr-multi-feedback-cross-encoders
- Código de entrenamiento y evaluación: https://github.com/HamidA7777/baidu-ultr-multi-feedback
- Datos de preentrenamiento Baidu-ULTR: https://huggingface.co/datasets/philipphager/baidu-ultr-pretrain
