# eyed-labs/cogent-large

## Resumen

Cogent-Large es un modelo de clasificación de texto desarrollado por eyed-labs (publicado también bajo la organización glim-oss) que implementa un enfoque poco habitual: responder decisiones tipadas multi-pregunta sobre un estado dado. En lugar de generar texto libre, el modelo recibe un estado (cualquier texto o JSON) y una lista de preguntas tipadas, y devuelve una distribución de probabilidad sobre las opciones de cada pregunta. El estado se codifica una sola vez y se comparte entre todas las preguntas, lo que reduce el coste computacional en escenarios con muchas consultas sobre el mismo contexto.

Arquitectónicamente es un encoder de estilo ModernBERT de 28 capas, tamaño oculto 1024 y 16 cabezas de atención, con 394,8 millones de parámetros en el backbone y una cabeza lectora de menos de 1 millón. Deriva del encoder público `cross-encoder/ettin-reranker-400m-v1` y está diseñado explícitamente para ejecutarse en CPU, lo que lo sitúa en una categoría distinta a la de los modelos generativos de gran tamaño.

Su relevancia actual radica en que ofrece una alternativa determinista y ligera a los LLM generativos para tareas de enrutamiento, moderación y toma de decisiones estructuradas, donde se necesita una salida acotada y calibrada en lugar de texto libre. La licencia GPL-3.0 y la dependencia de un paquete de inferencia propio (`cogent`) son factores importantes a evaluar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo ModernBERT (28 capas, hidden size 1024, 16 cabezas de atención) con tree attention mask y cabeza lectora con cross-attention |
| Parametros totales | 394.781.696 (backbone 394,8M; cabeza lectora <1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado: 2.048 tokens (con `[CLS]` y `[SEP]`); pregunta: 512 tokens; opción: 128 tokens. Sin límite en número de preguntas u opciones |
| Tipos de cuantizacion | No disponible (se distribuye en bf16 con copia en fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | GPL-3.0 (el backbone deriva de un encoder Apache-2.0) |
| Formato de pesos | safetensors (bf16 por defecto, con copia fp32; tres semillas: seed 0 en raíz, `seed1/`, `seed2/`) |

## Arquitectura y entrenamiento

Cogent-Large es un encoder Transformer de tipo ModernBERT que procesa una petición completa como una única secuencia de tokens bajo una máscara de atención en árbol (tree attention mask). La secuencia se compone del estado, seguido de cada pregunta y sus opciones. La máscara garantiza que el estado solo se lea a sí mismo (por lo que se codifica una vez y se comparte entre todas las preguntas), que cada pregunta lea el estado y a sí misma, y que cada opción lea el estado, su propia pregunta y a sí misma, pero nunca otra opción ni otra pregunta. Esta restricción estructural implica que una pregunta formulada sola obtiene la misma respuesta que formulada junto a otras, en cualquier orden, de forma exacta en aritmética exacta.

La cabeza lectora agrupa los tokens de cada opción en un vector, lo hace pasar por dos capas de cross-attention sobre el estado agrupado y produce un logit por opción; un softmax sobre las opciones de cada pregunta genera las probabilidades. El backbone desciende del encoder público `cross-encoder/ettin-reranker-400m-v1`; el método de entrenamiento se describe en un paper aún no publicado. El repositorio contiene tres copias entrenadas de forma independiente (tres semillas) para permitir un ensemble por media de probabilidades. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de texto con salida probabilística tipada: tres tipos de pregunta (`choice` para elegir entre opciones, `score` para escalas ordenadas y `noul` para afirmaciones sí/no).
- Decisiones multi-pregunta sobre un mismo estado, con codificación compartida del estado para todas las preguntas.
- Acepta estados en texto libre o en JSON (cualquier valor JSON se serializa a texto).
- Descripciones opcionales por opción, que el modelo lee junto al identificador de la opción.
- Independencia entre preguntas: el resultado de una pregunta no depende de las demás ni de su orden.
- Ensemble de tres semillas mediante media de probabilidades.
- Ejecución en CPU como objetivo principal de diseño.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de trazas de agentes: dado el estado de una conversación o de una ejecución de agente en JSON, decidir entre `continue`, `human_review` o `stop` con probabilidades calibradas, lo que permite fijar umbrales de escalado a revisión humana.
- Moderación y clasificación de contenido: usar preguntas de tipo `noul` para determinar si un texto cumple una política concreta y de tipo `score` para graduar la severidad en una escala ordenada.
- Atención al cliente automatizada: clasificar la intención y el sentimiento de un ticket en varias preguntas simultáneas sobre el mismo estado, aprovechando que el estado se codifica una sola vez.
- Evaluación de calidad en pipelines de datos: puntuar respuestas generadas por otros modelos con escalas ordenadas (`score`) para filtrar o priorizar muestras antes del entrenamiento.
- Clasificación multietiqueta de documentos: formular varias preguntas `noul` independientes sobre un mismo texto (por ejemplo, si menciona una entidad, si contiene una fecha, si es una queja) en una sola petición.
- Despliegue en entornos con CPU únicamente: servicios de clasificación de baja latencia en infraestructura sin GPU, gracias al tamaño de 395M parámetros y al diseño orientado a CPU.
- Control de calidad en generación de código o texto: decidir si una salida requiere revisión humana o si cumple los criterios definidos, con opciones descritas explícitamente.

## Benchmarks y rendimiento

La model card menciona un conjunto de prueba de decisiones tipadas, pero solo aporta datos parciales del ensemble y de la semilla 0:

| Configuracion | Precision | Brier | KL |
|---|---|---|---|
| Ensemble 3 semillas | 0,8000 | El más bajo de las configuraciones medidas | El más bajo de las configuraciones medidas |
| Seed 0 en bf16 | 0,8000 | No disponible | No disponible |
| Seed 0 en fp32 | 0,8005 | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal, ya que el modelo está diseñado para CPU. En GPU, los 395M parámetros en bf16 ocupan aproximadamente 0,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre puede alojar el modelo en bf16; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en iGPU con suficiente memoria compartida.
- Despliegue: requiere el paquete `cogent` (https://github.com/glim-oss/cogent-infer); no funciona solo con `transformers`. Depende de Python 3.10 o superior, `torch`, `transformers>=5.22`, `safetensors` y `numpy`.
- El repositorio completo ocupa 7,1 GB (seis copias: tres semillas en bf16 y fp32). El modelo por defecto solo ocupa 0,8 GB si se excluyen `seed*/*` y `fp32/*`.
- Mantener `fp32/` si la CPU no dispone de `avx512_bf16`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cogent-Large | 395M | Estado 2.048 tokens | Decisiones tipadas multi-pregunta | GPL-3.0 | Hugging Face, paquete `cogent` |
| Ettin reranker 400M v1 (modelo base) | ~400M | No disponible | Reranking | Apache-2.0 | Hugging Face |
| Encoders de clasificación tipo DeBERTa/RoBERTa | 100M–400M | 512 tokens típicamente | Clasificación de texto estándar | MIT/Apache-2.0 | Hugging Face, `transformers` |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial en productos propietarios requiere revisión legal; es una licencia copyleft fuerte, a diferencia de la Apache-2.0 del backbone original.
- Solo inglés: no hay soporte multilingüe declarado.
- No es un modelo generativo: no produce texto libre, solo distribuciones de probabilidad sobre opciones predefinidas.
- Dependencia de un paquete de inferencia propio (`cogent`); no es compatible con `transformers` de forma aislada, lo que limita la integración con herramientas estándar como vLLM o TGI.
- Truncamiento a la derecha: los estados de más de 2.048 tokens, las preguntas de más de 512 y las opciones de más de 128 se truncan, lo que puede perder información relevante.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas si el estado o las opciones se alejan de la distribución de entrenamiento.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- El paper aún no está publicado, lo que dificulta evaluar la metodología de entrenamiento y la composición del dataset.
- El ensemble de tres semillas triplica el coste de tiempo y memoria, y su precisión (0,8000) no supera a la de la semilla 0 en fp32 (0,8005).

## Enlaces

- Hugging Face: https://huggingface.co/eyed-labs/cogent-large
- Repositorio de inferencia: https://github.com/glim-oss/cogent-infer
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1
- Otros tamaños: https://huggingface.co/glim-oss/cogent-nano, https://huggingface.co/glim-oss/cogent-small, https://huggingface.co/glim-oss/cogent-base
- Paper: pendiente de publicación según la model card (no disponible)
