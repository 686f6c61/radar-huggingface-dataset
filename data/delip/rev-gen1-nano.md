# delip/Rev-gen1-nano

## Resumen

Rev-gen1-nano es un modelo de decisión (decision model) de la familia Rev-gen1, desarrollado por Delip Rao y Chris Callison-Burch y publicado por el usuario delip en Hugging Face. Se trata de un ajuste fino de Qwen3.5-0.8B orientado no a generar texto libre, sino a emitir probabilidades sobre un conjunto cerrado de respuestas posibles. Dado un contenido (estado), una pregunta y las descripciones de las respuestas permitidas, el modelo devuelve una distribución de probabilidad sobre esas respuestas en lugar de una justificación en lenguaje natural.

El modelo soporta tres tipos de decisión a través de una interfaz unificada: binaria (Noul), nominal (Choice) y ordinal (Score). Esto lo hace directamente utilizable como juez para evaluación por rúbricas (rubric evaluation) o como señal de recompensa (reward model) en pipelines de RLHF y evaluación automática. Es relevante porque ofrece una alternativa compacta y de bajo coste computacional a los jueces basados en LLM generativos, con una salida calibrada y determinista en formato.

Con 752.393.024 parámetros, 24 capas y un tamaño de hidden de 1024, el modelo se entrenó sobre 600.000 ejemplos de entrenamiento derivados de Clean Mirror V1. Su licencia Apache 2.0 y su reducido tamaño lo sitúan como una opción práctica para despliegues de evaluación a gran escala donde el coste por inferencia es un factor crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con capas Gated DeltaNet |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos lineales con dimensiones múltiplos de 128) y FP32 (resto de tensores, incluida la matriz de embeddings); el checkpoint carga también como modelo estándar en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rev-gen1-nano se construye sobre Qwen3.5-0.8B, un transformer de 24 capas con hidden size de 1024 que incorpora capas Gated DeltaNet, un mecanismo de atención lineal que puede acelerarse en GPU mediante `flash-linear-attention` y `causal-conv1d`. El ajuste fino se realizó sobre 600.000 ejemplos de entrenamiento extraídos de Clean Mirror V1, un corpus que combina 1.579.608 preguntas de entrenamiento provenientes de 17 datasets públicos etiquetados, entre ellos ANLI, MMLU y Amazon ESC.

La innovación principal no reside en la arquitectura sino en el paradigma de decisión. Cada respuesta se puntúa de forma independiente: el modelo recibe el estado, las instrucciones de la pregunta y la descripción de una única respuesta, formateados con la plantilla de chat de Qwen y un bloque de razonamiento vacío. La puntuación se calcula como `logit(Yes) − logit(No)` en el último token de entrada, usando las filas de embedding ligadas de los tokens `Yes` (9175) y `No` (2665). Una softmax sobre las puntuaciones de las respuestas de una misma pregunta produce la distribución final. Como ninguna entrada contiene las demás respuestas, la distribución es independiente del orden en que se listen las opciones. Este diseño evita el sesgo posicional típico de los jueces generativos.

## Capacidades

- Evaluación binaria (Noul): devuelve la probabilidad de que una afirmación sea verdadera o falsa, con descripciones por defecto o personalizables.
- Clasificación nominal (Choice): asigna una distribución de probabilidad sobre un conjunto de categorías descritas por el usuario.
- Puntuación ordinal (Score): estima el nivel esperado en una escala ordenada de menor a mayor, útil para rúbricas de calidad.
- Evaluación por rúbricas: actúa como juez automático puntuando contenido según criterios definidos.
- Señal de recompensa: puede emplearse como reward model en pipelines de alineamiento.
- Salida calibrada: proporciona probabilidades normalizadas y puntuaciones brutas (`scores`) antes de normalización.
- Independencia del orden: la distribución no depende del orden de presentación de las respuestas.
- Soporte de estado arbitrario: el contenido a evaluar puede ser una cadena o cualquier valor serializable en JSON.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Evaluación automática de respuestas en benchmarks: el modelo puntúa cada respuesta candidata de forma independiente y produce una distribución calibrada, lo que permite calcular métricas como accuracy macro, Brier score o ECE en conjuntos de evaluación tipo typed-decisions.
- Juez de calidad en pipelines de anotación: dado un texto generado y una rúbrica de claridad, factualidad o estilo, el modelo devuelve la probabilidad de cada nivel, integrándose en flujos de control de calidad sin necesidad de un LLM generativo de mayor tamaño.
- Reward model en RLHF: la puntuación ordinal (Score) y la binaria (Noul) pueden alimentar algoritmos de optimización de política como señal de recompensa escalar, con la ventaja de un coste de inferencia muy inferior al de un juez de 7B o superior.
- Filtrado de datos de entrenamiento: clasificación nominal (Choice) para etiquetar grandes volúmenes de pares pregunta-respuesta según tipo de error (factual, lógico, ninguno), permitiendo descartar ejemplos defectuosos antes de entrenar modelos mayores.
- Moderación de contenido con rúbricas: definición de categorías de riesgo y uso del modo Choice para asignar probabilidad a cada categoría sobre textos de usuario, con umbrales ajustables según la política.
- Evaluación de sistemas RAG: comprobación binaria (Noul) de si una respuesta está respaldada por el contexto recuperado, usando el estado JSON con pregunta, contexto y respuesta.
- Comparación de modelos generativos: puntuación ordinal de la calidad de salidas de distintos modelos sobre el mismo prompt, agregando las distribuciones para obtener rankings con intervalos de confianza.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo de 6.060 preguntas del informe, a 600.000 ejemplos de entrenamiento:

| Modelo | Accuracy macro (Choice y Noul) | nMAE en Score (menor es mejor) |
|---|---:|---:|
| Rev-gen1-nano | 88,79% | 0,04644 |
| Rev-gen1-micro | 90,60% | 0,04170 |
| Rev-gen1-mini | 93,90% | 0,03047 |
| Rev-gen1-midi | 96,10% | 0,02818 |

Resultados sobre las 2.000 preguntas de los 400 casos del split de test público de typed-decisions (comparación in-distribution, ya que el entrenamiento incluye la porción de train de ese dataset):

| Métrica | Valor |
|---|---|
| Accuracy | 75,15% |
| Divergencia KL respecto a las distribuciones de referencia | 0,117 |
| Brier score | 0,064 |
| ECE (expected calibration error) | 0,094 |

El informe advierte que el conjunto de desarrollo se usó repetidamente durante el desarrollo, por lo que esas cifras sirven para comparar modelos entre sí más que para estimar la precisión sobre datos nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en BF16 (752M parámetros) y alrededor de 3 GB en FP32; el checkpoint completo ocupa 2,0 GB en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, L40S o RTX 4090 ofrecen margen sobrado y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 6 GB o más.
- Opciones de despliegue: el repositorio incluye `rev_score.py` como scorer de referencia, que requiere `torch`, `safetensors`, `tokenizers`, `huggingface_hub` y una versión de Transformers con soporte de Qwen3.5 (probado con 5.17.0). También carga como modelo estándar con `AutoModelForCausalLM`. En GPU conviene instalar `flash-linear-attention` y `causal-conv1d` para acelerar las capas Gated DeltaNet.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy macro (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rev-gen1-nano | 752M | no disponible | 88,79% | Apache 2.0 | Hugging Face |
| Rev-gen1-micro | no disponible | no disponible | 90,60% | no disponible | familia Rev-gen1 |
| Rev-gen1-mini | no disponible | no disponible | 93,90% | no disponible | familia Rev-gen1 |
| Rev-gen1-midi | no disponible | no disponible | 96,10% | no disponible | familia Rev-gen1 |

No se dispone de datos de modelos comparables de otros autores (jueces o reward models de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No genera justificaciones ni razonamiento: devuelve únicamente probabilidades, lo que limita su auditabilidad directa en entornos que requieran explicaciones.
- Riesgo de alucinación en sentido estricto bajo, ya que no genera texto libre, pero puede producir puntuaciones mal calibradas fuera de la distribución de entrenamiento.
- Los resultados sobre typed-decisions son in-distribution (el train de ese dataset forma parte del entrenamiento), por lo que la accuracy sobre datos nuevos será previsiblemente inferior al 75,15%.
- El conjunto de desarrollo se reutilizó durante el desarrollo, lo que puede inflar las cifras comparativas.
- El modelo base Qwen3.5-0.8B puede arrastrar sesgos presentes en sus datos de preentrenamiento; no se documentan evaluaciones de sesgo específicas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los evaluados.
- El scorer de referencia depende de una versión concreta de Transformers (5.17.0 probada); versiones anteriores pueden no cargar el modelo correctamente.
- La carga estándar en BF16 redondea los tensores FP32 y puede alterar ligeramente las probabilidades (hasta 0,04 de diferencia según el autor), aunque la respuesta más probable se mantuvo en todos los casos probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delip/Rev-gen1-nano
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Informe técnico de referencia: *Rubric evaluator: Building Compact Models for Typed Decisions*, de Delip Rao y Chris Callison-Burch (no se proporciona URL directa en la información disponible)
- Repositorio del scorer: `rev_score.py`, incluido en el propio repositorio de Hugging Face del modelo
