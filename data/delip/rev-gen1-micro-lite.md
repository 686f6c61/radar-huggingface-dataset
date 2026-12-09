# delip/Rev-gen1-micro-lite

## Resumen

Rev-gen1-micro-lite es un modelo de decisión (decision model) desarrollado por Delip Rao y Chris Callison-Burch, presentado en el informe técnico *Rubric evaluator: Building Compact Models for Typed Decisions*. No es un modelo generativo al uso: recibe un contenido (estado), una pregunta sobre él y la descripción de las respuestas permitidas, y devuelve una probabilidad para cada respuesta en lugar de generar una justificación. Esto lo convierte en un evaluador de rúbricas o señal de recompensa.

El modelo parte de Qwen3.5-2B y conserva únicamente las 14 primeras de sus 24 capas decodificadoras, lo que da un total de 1.312.822.496 parámetros de texto entrenados. Se entrenó con la misma receta que Rev-gen1-micro sobre 600.000 ejemplos. Según el autor, cada variante lite requiere entre un 40% y un 41% menos de FLOPs en proyecciones densas por entrada que su equivalente de profundidad completa.

Soporta tres tipos de decisión a través de una interfaz común: binaria (Noul), nominal (Choice) y ordinal (Score), compatible con la interfaz de Jev de TypeSafe. Es relevante para quienes necesitan un juez automático compacto y determinista, con distribución de probabilidad calibrada y sin generación de texto libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B (14 de 24 capas decodificadoras), con capas Gated DeltaNet |
| Parámetros totales | 1.312.822.496 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 y FP32 mixtos en el checkpoint original; no se documentan cuantizaciones GGUF/AWQ |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer truncado: conserva las 14 primeras capas decodificadoras de Qwen3.5-2B e incorpora capas Gated DeltaNet, para las que el autor recomienda `flash-linear-attention` y `causal-conv1d` en GPU con el fin de acelerar la inferencia. El mecanismo de puntuación es singular: cada respuesta se evalúa por separado en una entrada que contiene el estado, las instrucciones de la pregunta y la descripción de esa respuesta, formateada con la plantilla de chat de Qwen y un bloque de razonamiento vacío. La puntuación es `logit(Yes) − logit(No)` en el último token de entrada, calculada a partir de las filas de embedding ligadas de `Yes` (token 9175) y `No` (token 2665). Un softmax sobre las puntuaciones de las respuestas de una pregunta produce la distribución. Como ninguna entrada contiene las demás respuestas, la distribución no depende del orden en que se listen.

El entrenamiento se realizó sobre 600.000 ejemplos con la misma receta que Rev-gen1-micro, usando el dataset LocalLLaMA/typed-decisions. La precisión de los pesos es mixta: los pesos lineales cuyas dimensiones son múltiplos de 128 están en BF16 y el resto de tensores, incluida la matriz de embedding que también sirve de readout, en FP32. El forward pass se ejecuta bajo autocast BF16, como en el código de evaluación. El checkpoint también carga como modelo estándar de Transformers, aunque redondea los tensores FP32 a BF16.

## Capacidades

- Decisión binaria (Noul): devuelve la probabilidad de verdadero para una pregunta de sí/no sobre un estado.
- Decisión nominal (Choice): clasifica el estado en una de varias categorías descritas por el usuario y devuelve la clave más probable.
- Decisión ordinal (Score): asigna un nivel ordenado de menor a mayor y devuelve el índice de nivel esperado.
- Evaluación de rúbricas (llm-as-a-judge): puntúa contenido según criterios definidos en la pregunta.
- Señal de recompensa (reward model): produce probabilidades utilizables como recompensa en pipelines de RL o filtrado.
- Interfaz compatible con Jev de TypeSafe para los tres tipos de decisión.
- Acepta estados como cadena o cualquier valor serializable en JSON.
- Solo inglés; no se documentan capacidades multilingües, de visión, audio ni tool calling.
- No genera texto libre ni razonamiento: solo puntuaciones por respuesta.

## Casos de uso

- Evaluación automática de respuestas en pipelines de anotación: el modelo puntúa cada respuesta candidata contra una rúbrica y devuelve una distribución calibrada, útil para priorizar revisiones humanas.
- Filtrado de datos de entrenamiento: como reward model, asigna probabilidad de calidad a pares pregunta-respuesta y permite descartar ejemplos de baja puntuación antes de incluirlos en un corpus.
- Clasificación de errores en respuestas generadas: con una pregunta Choice se etiqueta el tipo de fallo (factual, lógico, ninguno) y se agregan estadísticas por modelo o prompt.
- Puntuación ordinal de claridad o estilo: con una pregunta Score se mide la calidad de explicaciones en niveles ordenados, adecuado para comparar versiones de un sistema.
- Verificación de hechos binaria: con una pregunta Noul se comprueba si una afirmación es correcta antes de publicarla o mostrarla.
- Señal de recompensa en ajuste por preferencias: las probabilidades por respuesta sirven como recompensa escalar en pipelines de RLHF o DPO, con la ventaja de ser determinista y barato en cómputo.
- Moderación de contenido con criterios configurables: se definen categorías como criterios de una pregunta Choice y se obtiene la categoría más probable para cada texto.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Precisión en test público de typed-decisions (2.000 preguntas, 400 casos) | 76,45% |
| Divergencia KL respecto a distribuciones de referencia | 0,106 |
| Brier score | 0,058 |
| ECE (error de calibración esperado) | 0,107 |
| Cambio de precisión macro vs. Rev-gen1-micro (6.060 preguntas) | −0,36 pp |
| Cambio de nMAE en Score vs. Rev-gen1-micro | +0,00234 (peor) |
| Ahorro de parámetros de texto vs. Rev-gen1-micro | 30,2% |
| Ahorro estimado de FLOPs en proyecciones densas por entrada | 41,4% |

Nota: la comparación con typed-decisions es in-distribution, ya que los datos de entrenamiento incluyen la partición de entrenamiento del dataset. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1.312.822.496 parámetros, en BF16 se requieren aproximadamente 2,6 GB solo para pesos; el checkpoint mixto BF16/FP32 ocupa 3,7 GB en el repositorio. En FP32 completo serían unos 5,3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en BF16; A100, H100 o RTX 4090 ofrecen margen amplio y permiten procesar lotes de respuestas en paralelo.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4070, RTX 4090 y similares.
- Despliegue: `rev_score.py` incluido en el repositorio (requiere torch, safetensors, tokenizers, huggingface_hub y una versión de Transformers con soporte de Qwen3.5, probada con 5.17.0); también carga con `AutoModelForCausalLM` de Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Aceleración: en GPU, `flash-linear-attention` y `causal-conv1d` aceleran notablemente las capas Gated DeltaNet.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (typed-decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rev-gen1-micro-lite | 1.312.822.496 | no disponible | 76,45% | apache-2.0 | Hugging Face |
| Rev-gen1-micro | mayor (30,2% más parámetros de texto) | no disponible | ~0,36 pp superior en precisión macro | no disponible | Hugging Face |
| Rev-gen1-nano | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos de decisión comparables (por ejemplo, clasificadores de recompensa de propósito general) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de transferencia a otros idiomas.
- No genera texto ni razonamiento: no debe usarse como modelo conversacional o generativo.
- Riesgo de alucinación reducido por diseño (devuelve probabilidades, no texto), pero las puntuaciones pueden ser erróneas si la pregunta o los criterios se salen de la distribución de entrenamiento.
- La evaluación principal es in-distribution, ya que typed-decisions forma parte del entrenamiento; el rendimiento out-of-distribution no está documentado.
- La calibración tiene un ECE de 0,107, aceptable pero no perfecta; conviene recalibrar si se usa como recompensa en RL.
- La longitud de contexto no está documentada, lo que limita su uso con estados muy largos.
- El checkpoint mixto BF16/FP32 requiere `rev_score.py` para reproducir exactamente las puntuaciones; la carga estándar en BF16 introduce diferencias de hasta 0,04 en probabilidades.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones adicionales que conviene revisar.
- Sin descargas ni likes en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delip/Rev-gen1-micro-lite
- Modelo de referencia Rev-gen1-micro: https://huggingface.co/delip/Rev-gen1-micro
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Informe técnico *Rubric evaluator: Building Compact Models for Typed Decisions* (Rao y Callison-Burch): no disponible como enlace directo en la información proporcionada.
