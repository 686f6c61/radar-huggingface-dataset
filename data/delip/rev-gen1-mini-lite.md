# delip/Rev-gen1-mini-lite

## Resumen

Rev-gen1-mini-lite es un modelo de decisión de la familia Rev-gen1, desarrollado por Delip Rao y descrito en el informe técnico *Rubric evaluator: Building Compact Models for Typed Decisions* junto a Chris Callison-Burch. No es un modelo generativo al uso: recibe un estado (el contenido a evaluar), una pregunta con instrucciones y las descripciones de las respuestas permitidas, y devuelve una probabilidad para cada respuesta en lugar de generar una justificación. Esto lo convierte en un componente útil como juez automático en evaluación por rúbricas o como señal de recompensa en pipelines de RLHF.

El modelo parte de Qwen/Qwen3.5-4B y conserva las primeras 19 de sus 32 capas de decoder, lo que da un total de 2.759.498.048 parámetros entrenados de texto. Se entrenó con la misma receta que Rev-gen1-mini sobre 600.000 ejemplos. Según el autor, cada variante lite requiere entre un 40% y un 41% menos de FLOPs en proyecciones densas por entrada que su equivalente de profundidad completa, manteniendo una precisión macro muy cercana.

Es relevante ahora porque ofrece una alternativa compacta y de licencia Apache 2.0 para construir evaluadores y reward models sin depender de un LLM generativo completo, con una interfaz tipada que cubre decisiones binarias, nominales y ordinales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5) truncado a 19 de 32 capas, con capas Gated DeltaNet |
| Parametros totales | 2.759.498.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en BF16/FP32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder derivado de Qwen3.5-4B al que se le han eliminado las capas 20 a 32, conservando las 19 primeras. Incluye capas Gated DeltaNet, para las que el autor recomienda `flash-linear-attention` y `causal-conv1d` en GPU para acelerar la inferencia. La cabeza de lectura no es generativa: la puntuación de cada respuesta se calcula como `logit(Yes) − logit(No)` en el último token de entrada, usando las filas de embedding atadas de los tokens `Yes` (9175) y `No` (2665). Cada respuesta se puntúa por separado en una entrada independiente, de modo que la distribución resultante no depende del orden de las opciones.

El entrenamiento siguió la misma receta que Rev-gen1-mini sobre 600.000 ejemplos, con datos que incluyen la porción de entrenamiento del dataset typed-decisions de LocalLLaMA. No se detalla en la información disponible la composición completa del corpus ni si hubo fases de RLHF o DPO. Los pesos se almacenan con precisión mixta: las matrices lineales cuyas dimensiones son múltiplos de 128 en BF16 y el resto de tensores, incluida la matriz de embedding que sirve de readout, en FP32.

## Capacidades

- Evaluación de decisiones binarias (Noul): devuelve la probabilidad de que la respuesta sea verdadera.
- Evaluación de decisiones nominales (Choice): asigna probabilidad a cada categoría descrita en los criterios y devuelve la clave más probable.
- Evaluación de decisiones ordinales (Score): devuelve la distribución sobre niveles ordenados y el índice de nivel esperado.
- Uso como juez automático en evaluación por rúbricas (llm-as-a-judge).
- Uso como reward model o señal de recompensa en pipelines de entrenamiento.
- Interfaz compatible con TypeSafe's Jev para los tres tipos de decisión.
- Acepta estados en formato cadena o cualquier valor serializable en JSON.
- Puntuación independiente del orden de las respuestas presentadas.
- No genera texto ni razonamientos; solo produce puntuaciones y probabilidades.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Evaluación automática de respuestas en benchmarks: el modelo puntúa cada respuesta candidata frente a una rúbrica binaria o nominal, permitiendo calcular tasas de acierto sin un LLM generativo completo.
- Filtrado de datos sintéticos: dado un par pregunta-respuesta, se usa una decisión Noul para descartar muestras factualmente incorrectas antes de incluirlas en un dataset de entrenamiento.
- Reward model en RLHF: las probabilidades de las decisiones Score sirven como señal de recompensa escalar para optimizar políticas de generación.
- Clasificación de errores en pipelines de QA: con una decisión Choice se etiqueta el tipo de fallo (factual, lógico, ninguno) de las respuestas de un sistema de atención al cliente.
- Moderación de contenido con criterios configurables: se definen categorías nominales y el modelo devuelve la probabilidad de cada una para priorizar revisiones humanas.
- Evaluación de claridad en documentación técnica: una decisión Score con niveles ordenados permite medir la legibilidad de explicaciones generadas y comparar versiones de un mismo texto.
- Selección de candidatos en generación con best-of-n: se puntúan varias salidas de un LLM y se elige la de mayor probabilidad según la rúbrica, reduciendo coste frente a un juez generativo de mayor tamaño.

## Benchmarks y rendimiento

| Metrica | Rev-gen1-mini-lite | Referencia |
|---|---|---|
| Precision macro (test publico typed-decisions, 2.000 preguntas) | 77,75% | no disponible |
| KL divergence vs distribuciones de referencia | 0,100 | no disponible |
| Brier score | 0,055 | no disponible |
| ECE (expected calibration error) | 0,110 | no disponible |
| Cambio de precision macro vs Rev-gen1-mini (dev set de 6.060 preguntas) | +0,55 pp | Rev-gen1-mini |
| Cambio de nMAE en Score vs Rev-gen1-mini | +0,00318 (peor) | Rev-gen1-mini |
| Ahorro de parametros de texto vs Rev-gen1-mini | 34,4% | Rev-gen1-mini |
| Ahorro estimado de FLOPs en proyecciones densas | 40,5% | Rev-gen1-mini |

Los resultados del test público de typed-decisions son una comparación in-distribution, ya que los datos de entrenamiento incluyen la porción de entrenamiento de ese dataset.

## Requisitos de hardware

- VRAM estimada: con los pesos en BF16/FP32 mixtos, el repositorio ocupa 6,8 GB; una carga en BF16 ronda los 5,5 GB, por lo que cabe en GPUs de consumo con 8 GB o más.
- GPU recomendadas: RTX 4090, RTX 3090, A10G, L4, A100 y H100 para lotes grandes; el modelo es pequeño y no requiere GPUs de datacenter para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en BF16.
- Opciones de despliegue: el autor proporciona `rev_score.py` como scorer de referencia con `torch`, `safetensors`, `tokenizers` y `huggingface_hub`; también se puede cargar con `AutoModelForCausalLM` de Transformers (probado con 5.17.0). Para acelerar las capas Gated DeltaNet se recomienda `flash-linear-attention` y `causal-conv1d`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (typed-decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rev-gen1-mini-lite | 2,76B | no disponible | 77,75% | apache-2.0 | Hugging Face |
| Rev-gen1-mini | no disponible (mayor que lite) | no disponible | ligeramente superior (+0,55 pp macro en dev) | apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B (aproximado) | no disponible | no disponible | no disponible | Hugging Face |

La comparación con Rev-gen1-mini es la más directa: el modelo lite sacrifica 34,4% de parámetros y un 40,5% de FLOPs densos a cambio de una precisión macro 0,55 puntos porcentuales inferior y un nMAE en Score 0,00318 peor. Frente al Qwen3.5-4B base, el modelo lite no es comparable en tareas generativas porque su cabeza ha sido reentrenada para producir decisiones tipadas.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- No es un modelo generativo: no produce texto, razonamientos ni justificaciones, solo probabilidades sobre respuestas predefinidas.
- La evaluación publicada en typed-decisions es in-distribution, por lo que la precisión en dominios nuevos puede ser inferior a la reportada.
- La calibración no es perfecta: ECE de 0,110 y Brier de 0,055 indican desviaciones moderadas respecto a las probabilidades de referencia.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones mal calibradas en entradas fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, aunque el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar.
- La carga estándar con `AutoModelForCausalLM` redondea los tensores FP32 a BF16, lo que puede alterar ligeramente las probabilidades; el autor reporta diferencias de hasta 0,04 frente al código de entrenamiento.
- Requiere una versión de Transformers con soporte para Qwen3.5 (probada con 5.17.0); versiones anteriores pueden no cargar el checkpoint.
- El formato de las preguntas debe seguir las convenciones del entrenamiento (claves de opción, niveles ordenados de menor a mayor) para obtener puntuaciones fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delip/Rev-gen1-mini-lite
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de referencia de la familia: https://huggingface.co/delip/Rev-gen1-mini
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Informe técnico citado: *Rubric evaluator: Building Compact Models for Typed Decisions*, Delip Rao y Chris Callison-Burch (no se proporciona URL en la información disponible)
