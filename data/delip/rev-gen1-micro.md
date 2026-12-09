# delip/Rev-gen1-micro

## Resumen

Rev-gen1-micro es un modelo de decisión de la familia Rev-gen1, desarrollado por Delip Rao y descrito en el informe técnico *Rubric evaluator: Building Compact Models for Typed Decisions* junto con Chris Callison-Burch. No es un modelo generativo al uso: recibe un contenido (el "estado"), una pregunta sobre él y la descripción de cada respuesta permitida, y devuelve una probabilidad calibrada para cada respuesta en lugar de generar una justificación. Está afinado a partir de Qwen3.5-2B y cuenta con 1.881.825.088 parámetros de texto entrenados, 24 capas y un tamaño oculto de 2048.

El modelo cubre tres tipos de decisión bajo una misma interfaz: binaria (Noul), nominal (Choice) y ordinal (Score). Esto lo hace directamente utilizable como juez en evaluación por rúbricas (llm-as-a-judge) o como señal de recompensa en pipelines de RL, sin necesidad de parsear texto generado. Su relevancia actual radica en que ofrece un juez compacto, determinista y calibrado que puede ejecutarse en hardware modesto, frente a alternativas basadas en modelos generativos grandes y costosos.

La licencia es Apache 2.0 y los pesos están publicados en Hugging Face con el scorer de referencia `rev_score.py` incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con capas Gated DeltaNet (modelo base Qwen3.5-2B), 24 capas, hidden size 2048 |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos nativos en BF16 (matrices lineales con dimensiones múltiplo de 128) y FP32 (resto, incluida la matriz de embeddings); no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carga con transformers; scorer de referencia `rev_score.py`) |

## Arquitectura y entrenamiento

Rev-gen1-micro parte de Qwen3.5-2B, un transformer de 24 capas con tamaño oculto 2048 que incorpora capas Gated DeltaNet, un mecanismo de atención lineal que en GPU se acelera con `flash-linear-attention` y `causal-conv1d`. El modelo se ha afinado durante 600K ejemplos de entrenamiento sobre el dataset `LocalLLaMA/typed-decisions`, orientado a decisiones tipadas con rúbricas.

La innovación principal no está en la arquitectura sino en el readout: cada respuesta se puntúa por separado. Para cada respuesta, el modelo procesa una entrada con el estado, las instrucciones de la pregunta y la descripción de esa respuesta, formateada con la plantilla de chat de Qwen y un bloque de razonamiento vacío. La puntuación es `logit(Yes) − logit(No)` en el último token de entrada, calculada a partir de las filas de embeddings ligadas de `Yes` (token 9175) y `No` (token 2665). Un softmax sobre las puntuaciones de todas las respuestas de una pregunta produce la distribución, que por construcción es invariante al orden de presentación. Tras el entrenamiento se ajustaron temperaturas de probabilidad en `rev_config.json`: 2.8596 para Choice y 3.2497 para Noul, aplicadas por `rev_score.py` antes del softmax y que no alteran la respuesta más probable. No se documenta en la información disponible si hubo RLHF o DPO.

## Capacidades

- Decisión binaria (Noul): devuelve la probabilidad de que la respuesta sea verdadera, con descripciones por defecto o personalizadas mediante `{"false": ..., "true": ...}`.
- Decisión nominal (Choice): clasifica el estado en una de varias categorías descritas, devolviendo la clave más probable y la distribución completa.
- Decisión ordinal (Score): evalúa en niveles ordenados de menor a mayor y devuelve el índice de nivel esperado.
- Evaluación por rúbricas (llm-as-a-judge): puntúa contenido según instrucciones y criterios definidos por el usuario.
- Señal de recompensa (reward model): las probabilidades calibradas pueden usarse como reward en pipelines de RL o filtrado de datos.
- Invariancia al orden: la distribución no depende del orden en que se enumeran las respuestas.
- Puntuación cruda: `scores` devuelve las puntuaciones por respuesta antes de normalizar.
- Procesamiento de estados arbitrarios: el estado puede ser una cadena o cualquier valor serializable en JSON.
- No soporta generación de texto libre ni razonamiento generativo: es un modelo de clasificación/decisión.

## Casos de uso

- Evaluación automática de respuestas en benchmarks: usar el modelo como juez Noul para verificar corrección factual de salidas de otros modelos, aprovechando la calibración ajustada y su bajo coste frente a jueces generativos.
- Filtrado de datasets de instrucciones: clasificar pares pregunta-respuesta con decisiones Choice (por ejemplo, correcto, error factual, error lógico) para descartar ejemplos defectuosos antes del entrenamiento.
- Reward modeling en RLHF: emplear las probabilidades de Score como señal de recompensa escalar en pipelines de ajuste fino, con la ventaja de que la salida es una distribución calibrada y no texto que haya que parsear.
- Moderación de contenido con rúbricas: definir criterios ordinales de gravedad y obtener un nivel esperado por publicación, integrable en un servicio de clasificación por lotes.
- Control de calidad en generación de código: preguntar si un fragmento cumple criterios concretos (compila conceptualmente, respeta la API, maneja errores) mediante decisiones binarias o nominales encadenadas.
- Enrutado de consultas en atención al cliente: clasificar tickets en categorías nominales definidas por el equipo, usando el estado JSON con metadatos del ticket.
- Validación de resúmenes o traducciones: aplicar decisiones Score de claridad o fidelidad para ordenar y priorizar revisiones humanas.

## Benchmarks y rendimiento

Resultados publicados en el informe técnico, a 600K ejemplos de entrenamiento, sobre el conjunto de desarrollo de 6.060 preguntas (usado repetidamente durante el desarrollo, por lo que sirve para comparar modelos más que para estimar precisión en datos nuevos):

| Modelo | Precisión macro (Choice y Noul) | nMAE de Score (menor es mejor) |
|---|---:|---:|
| Rev-gen1-nano | 88,79% | 0,04644 |
| Rev-gen1-micro | 90,60% | 0,04170 |
| Rev-gen1-mini | 93,90% | 0,03047 |
| Rev-gen1-midi | 96,10% | 0,02818 |

Sobre las 2.000 preguntas de las 400 cases del split de test público de `typed-decisions`, Rev-gen1-micro alcanzó 76,45% de precisión, con divergencia KL de 0,150 respecto a las distribuciones de referencia, Brier score de 0,080 y ECE de 0,223.

## Requisitos de hardware

- VRAM estimada: con pesos mixtos BF16/FP32 y 1.881.825.088 parámetros, el checkpoint ocupa aproximadamente 4,8 GB en disco; en memoria se sitúa en un rango similar, holgado en GPUs de 8 GB o más.
- GPU recomendadas: cualquier GPU con soporte BF16; RTX 4090, A100 y H100 ofrecen el mejor throughput. Las capas Gated DeltaNet se aceleran notablemente con `flash-linear-attention` y `causal-conv1d`.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con BF16; también es viable en CPU para volúmenes bajos.
- Opciones de despliegue: carga con Transformers (se recomienda una versión con soporte Qwen3.5, probada con 5.17.0) y el scorer de referencia `rev_score.py`; también carga como `AutoModelForCausalLM` estándar, con menor uso de memoria pero redondeando los tensores FP32 a BF16. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Nótese que cada respuesta requiere un forward pass independiente, por lo que el coste escala linealmente con el número de respuestas por pregunta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión macro (dev) | nMAE Score | Licencia |
|---|---|---:|---:|---:|---|
| Rev-gen1-micro | 1,88B | no disponible | 90,60% | 0,04170 | Apache 2.0 |
| Rev-gen1-nano | no disponible | no disponible | 88,79% | 0,04644 | no disponible |
| Rev-gen1-mini | no disponible | no disponible | 93,90% | 0,03047 | no disponible |
| Rev-gen1-midi | no disponible | no disponible | 96,10% | 0,02818 | no disponible |

No se dispone de datos de parámetros, contexto ni licencia de los otros miembros de la familia en la información proporcionada. Como alternativas de la misma categoría (jueces/reward models) no se documentan comparaciones en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado.
- No genera texto ni justificaciones: no debe usarse para tareas generativas.
- El ECE de 0,223 en el test público indica calibración imperfecta pese a las temperaturas ajustadas; conviene recalibrar sobre datos propios si las probabilidades se usan como señal de recompensa.
- Las métricas del conjunto de desarrollo (6.060 preguntas) proceden de un set usado repetidamente durante el desarrollo, por lo que pueden sobreestimar el rendimiento en datos nuevos.
- Riesgo de sesgo heredado del modelo base Qwen3.5-2B y del dataset de entrenamiento; no se documentan análisis de sesgo.
- El formato de entrada debe respetar la plantilla de chat de Qwen y el bloque de razonamiento vacío; desviarse de él puede degradar las puntuaciones.
- El coste de inferencia crece con el número de respuestas, ya que cada una requiere un forward pass separado.
- La carga como `AutoModelForCausalLM` en BF16 redondea los tensores FP32 y puede alterar las probabilidades (hasta 0,04 de diferencia documentada); para reproducir los resultados del informe debe usarse `rev_score.py`.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delip/Rev-gen1-micro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Informe técnico *Rubric evaluator: Building Compact Models for Typed Decisions* (Rao y Callison-Burch): no disponible como enlace en la información proporcionada.
