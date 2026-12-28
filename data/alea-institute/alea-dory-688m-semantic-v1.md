# alea-institute/alea-dory-688m-semantic-v1

## Resumen

ALEA Dory 688M (semantic-v1) es un checkpoint de investigación de 688.095.232 parámetros en FP32 desarrollado por alea-institute, publicado en Hugging Face el 25 de diciembre de 2026. Se trata de un modelo de generación de texto con una arquitectura poco convencional denominada "dory": dos bloques de entrada, cuatro bloques recurrentes recorridos dos veces y dos bloques de salida, con una anchura oculta de 2.048 y un tokenizador propio de 64.000 tokens (SW64K).

El modelo corresponde a la fase 7 ("Consolidation", paso 7.697 de 7.697) de un experimento de entrenamiento continuado que arranca de un checkpoint y un estado de optimizador de la fase 6. En esta fase ha consumido 500 millones de tokens de entrada y ha puntuado 286.659.711 objetivos de predicción, con un contador acumulado de 48.353 pasos de optimizador. Su propósito declarado es estudiar el aprendizaje a lo largo de checkpoints sucesivos, consolidando ejemplos semánticos y de razonamiento previos, no servir como modelo de producción.

Su relevancia es metodológica: los datos de entrenamiento proceden de los splits de entrenamiento de los datasets alea-institute/alea-semantic-core-v1 y alea-institute/openlemma-foundations, y el propio autor advierte de que el modelo no tiene cualificación de despliegue ni de seguridad. El repositorio ocupa 214,7 GB y requiere una versión de Transformers con soporte nativo para Dory (el export se verificó con Transformers 5.27.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory (2 bloques de entrada + 4 bloques recurrentes recorridos dos veces + 2 bloques de salida), anchura oculta 2.048, atención causal |
| Parametros totales | 688.095.232 (FP32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la atención causal y los position IDs se reinician en los límites de registro) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Dory es una arquitectura híbrida con recurrencia: dos bloques de entrada procesan el prompt, cuatro bloques recurrentes se aplican dos veces (dos pasadas sobre el mismo estado) y dos bloques de salida generan la distribución del siguiente token. El ancho oculto es de 2.048 y el vocabulario del tokenizador SW64K es de 64.000 tokens. La atención es causal y tanto la atención como los position IDs se reinician en los límites de cada registro del dataset, de modo que la noción de contexto está acotada por registro y no por una ventana deslizante global.

El entrenamiento es continuación de la fase 6, reutilizando su checkpoint y su estado de optimizador. En la fase 7 se han consumido 500.000.000 tokens de entrada, de los cuales unos 80 millones corresponden a posiciones repetidas dentro de la propia fase, y se han puntuado 286.659.711 objetivos de predicción. El paso de optimizador acumulado es 48.353. Los datos provienen del split de entrenamiento de Semantic Core v1 (revisión fijada 7cc8b392dbfb24a1480c5e7bae00caf6b05d7e10) y de OpenLemma Foundations. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy o muestreada (`do_sample=False` en el ejemplo oficial).
- Conversación de un solo turno o multiturno mediante `tokenizer.apply_chat_template` con `add_generation_prompt=True`, deteniéndose en los tokens especiales `<|eot|>` (id 7) o `<|end|>` (id 1).
- Ejecución de tareas de tipo "definición semántica" y continuaciones de formato, como el ejemplo de la model card con la entrada `<|start|>photosynthesis (noun)\n`.
- Capacidad de razonamiento de forma indirecta: la fase 7 se describe como consolidación de ejemplos semánticos y de razonamiento previos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, modo de pensamiento ni capacidades multilingües específicas.

## Casos de uso

- Estudio de dinámica de entrenamiento: comparar el mismo prompt a través de checkpoints de fases sucesivas (el propio repositorio incluye la plantilla de chat desde checkpoints tempranos) para analizar cómo evolucionan las predicciones con el paso del entrenamiento.
- Investigación sobre memorización frente a generalización: la model card separa explícitamente los 80 millones de posiciones repetidas de la fase, lo que permite diseñar experimentos que evalúen problemas nuevos frente a recuerdo de ejemplos reproducidos.
- Análisis de arquitecturas recurrentes: el diseño de bloques recurrentes aplicados dos veces permite estudiar el efecto del número de pasadas sobre la calidad de la generación en modelos de menos de 1.000 millones de parámetros.
- Evaluación de tokenizadores: el uso de SW64K (64.000 tokens) y el reinicio de atención en límites de registro lo hacen útil para medir el impacto del tokenizador en tareas de definición y continuación de texto.
- Reproducibilidad de experimentos: cada revisión está etiquetada por paso de fase (por ejemplo `phase-7-step-007697`), lo que permite fijar pesos exactos en un estudio longitudinal sin ambigüedad.
- Benchmarking de frameworks de inferencia: por su tamaño (688 millones de parámetros) y su arquitectura no estándar, sirve como caso de prueba para validar el soporte nativo de Dory en Transformers 5.27.1 o posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos se publican en FP32: 688.095.232 parámetros implican aproximadamente 2,75 GB de pesos en precisión completa, más el overhead del estado del optimizador si se reanuda el entrenamiento (el repo completo ocupa 214,7 GB, lo que incluye checkpoints y artefactos de entrenamiento).
- En inferencia con FP32 se puede ejecutar en una GPU consumer con al menos 8 GB de VRAM (por ejemplo RTX 3070, RTX 4060 Ti, RTX 4070), asumiendo que la implementación de Dory no requiera memoria adicional para estados recurrentes.
- No se dispone de datos de cuantización publicados (no hay GGUF, AWQ ni GPTQ en la información disponible), por lo que no se puede confirmar el despliegue en llama.cpp, Ollama ni TGI.
- El único runtime verificado es Transformers 5.27.1 con soporte nativo de Dory y `trust_remote_code=False`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| ALEA Dory 688M semantic-v1 | 688.095.232 (FP32) | no disponible | Dory (recurrente, 2+4x2+2 bloques) | no disponible | Research, sin cualificación de despliegue |
| Alternativas de ~700M en transformer clásico (por ejemplo GPT-2 774M, Pythia 410M/1B) | 410M-1B | 1.024-2.048 tokens típicos | Transformer denso | Variable según modelo | Producción/investigación según el caso |

No se han identificado en la información proporcionada modelos comparables publicados con la misma arquitectura Dory; la comparación con transformers densos de tamaño similar solo es posible a nivel de recuento de parámetros, no de rendimiento.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo experimental para estudiar el aprendizaje entre checkpoints y que no tiene cualificación de despliegue ni de seguridad.
- El dataset usado contiene errores factuales y redacción repetida; el texto generado puede repetirse, ignorar el formato solicitado o afirmar hechos incorrectos.
- Riesgo elevado de alucinación: no se ha aplicado RLHF, DPO ni filtrado de seguridad documentado.
- La evaluación debe separar problemas nuevos del recuerdo de ejemplos reproducidos en la fase (unos 80 millones de posiciones repetidas), algo que el propio autor señala como necesario.
- La longitud de contexto no está documentada; los reinicios de atención en límites de registro implican que la ventana efectiva está condicionada por la estructura del dataset de entrenamiento.
- La licencia no está indicada en la información disponible, por lo que no se puede confirmar su uso comercial.
- Los idiomas soportados no están documentados.
- El repositorio ocupa 214,7 GB, muy por encima de los ~2,75 GB de los pesos en FP32; conviene descargar solo los archivos del checkpoint fijado por etiqueta de revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-dory-688m-semantic-v1
- Lista de revisiones (checkpoints por paso de fase): https://huggingface.co/alea-institute/alea-dory-688m-semantic-v1/commits/main
- Contadores de entrenamiento de la fase: https://huggingface.co/alea-institute/alea-dory-688m-semantic-v1/blob/phase-7-step-007697/training_progress.json
- Dataset Semantic Core v1: https://huggingface.co/datasets/alea-institute/alea-semantic-core-v1/tree/7cc8b392dbfb24a1480c5e7bae00caf6b05d7e10
- Dataset OpenLemma Foundations: https://huggingface.co/datasets/alea-institute/openlemma-foundations
