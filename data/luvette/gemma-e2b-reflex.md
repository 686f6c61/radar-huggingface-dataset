# luvette/Gemma-E2B-Reflex

## Resumen

Gemma E2B Reflex es un adaptador de investigación publicado por el usuario luvette sobre el modelo base google/gemma-4-E2B-it. No es un modelo nuevo ni un fine-tuning convencional: se trata de un retrofit de profundidad recurrente (recurrent-depth) que envuelve cuatro capas del decodificador del modelo congelado (capas 19 a 22) y las ejecuta una segunda vez a través de una red de transición de estados (STN) de 296K parámetros. El objetivo es mejorar el razonamiento matemático sin reentrenar el backbone ni alterar el caché KV.

La propuesta es relevante por su enfoque minimalista y medible: con solo 296K parámetros entrenables y unos 2 minutos de entrenamiento en una RTX 3070, el autor reporta una mejora en GSM8K de 68,8 % a 75,2 % en un split sellado agrupado, una reducción del 18 % en tokens generados y una mejora del 11 % en tiempo extremo a extremo por problema, manteniendo el mismo consumo de VRAM (4,59 GB). A R=1 el comportamiento es bit-idéntico al modelo base, lo que convierte al adaptador en una corrección opcional y reversible.

El modelo se distribuye como research preview, no como un asistente de propósito general mejorado. El checkpoint base no se aloja en el repositorio: Reflex descarga google/gemma-4-E2B-it desde el repositorio oficial en el primer uso, sujeto a los Términos de Uso de Gemma. El repositorio ocupa 10,3 GB y la licencia es Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con retrofit de profundidad recurrente sobre capas 19-22 (Gemma 4) |
| Parametros totales | 4,65 B de backbone congelado + 2,35 B de tabla de embeddings por capa + 296K del adaptador (STN y puertas) |
| Parametros activos | No aplica (no es MoE); entrenables: 296K |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | PyTorch (library_name: pytorch); el adaptador se distribuye como gemma4_reflex_adapter |

## Arquitectura y entrenamiento

El modelo base permanece intacto. Cuatro capas del decodificador (19 a 22) se envuelven en un núcleo recurrente y se ejecutan una vez más. La actualización sigue el esquema: h0 = Core(x0) en la pasada 0; delta = P([RMSNorm(h); RMSNorm(x0)]) con una proyección 1536 → 64 → 1536 de inicialización cero en la up-projection; u = Core(x0 + delta) en la pasada 1 sobre el bloque preentrenado congelado; y h = h + g · (u − h0), donde g combina una puerta escalar aprendida y una puerta a nivel de secuencia de 1,5K parámetros. Con P = 0 la actualización es exactamente cero, de modo que en inicialización R=2 y R=3 son bit-idénticos al modelo base. La memoria de atención queda congelada en la pasada 0: Gemma 4 comparte K/V entre las capas 15 y 34, y las capas 13 y 14 son las únicas productoras, por lo que la recurrencia solo puede cambiar queries y MLPs, nunca el caché KV (5,6 MB a 300 tokens). En inferencia, la pasada extra cuesta un recorrido adicional de las capas 19 a 22 (aproximadamente +13 % de FLOPs por token) y 296K parámetros, sin añadir caché KV ni cambiar la VRAM.

El entrenamiento usó 4.399 ejemplos de razonamiento verificados (GSM8K train 2.600, MATH-lighteval train 699 de niveles 1 a 4, SciQ 400, ARC-Challenge train 350, HellaSwag train 350) más 478 respuestas autogeneradas por el modelo base sobre prompts de Dolly en ocho categorías, con ratio de muestreo 50:50. Cada ítem de razonamiento se filtró por respuesta final parseable y consistente, longitud concisa, ausencia de 8-gramas repetidos y ausencia de casi-duplicados de cualquier ítem de evaluación (coincidencia exacta y Jaccard 0,85 contra GSM8K test, MATH-500, ARC test y HellaSwag validation). El objetivo fue entropía cruzada ponderada por span de respuesta (×4), peso ×2 en el token de parada y un hinge contrastivo en la posición de la respuesta final (número correcto frente a distractores perturbados), sin término KL. Presupuesto: 400 pasos, batch 1, secuencia 384, AdamW, sin LoRA (solo entrenan la STN, las puertas y la puerta de tarea), unos 2 minutos en una RTX 3070. Todos los 4,65 B del backbone y los 2,35 B de la tabla de embeddings por capa permanecen congelados.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con mejora medida en GSM8K.
- Razonamiento sobre preguntas de opción múltiple tipo ARC-Challenge y HellaSwag.
- Generación de respuestas conversacionales de formato abierto (evaluado con 48 prompts de Dolly).
- Modo recurrente configurable: R=1 reproduce el modelo base bit a bit; R=2 activa la corrección aprendida.
- Reducción de tokens generados en tareas matemáticas (aproximadamente −18 % en GSM8K), lo que se traduce en menor latencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning más allá de la recurrencia interna.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Evaluación de investigación en razonamiento matemático: el adaptador permite comparar el modelo base con y sin recurrencia sobre GSM8K usando los mismos protocolos de scripts/reflex_eval.py, con la ventaja de que R=1 es bit-idéntico al base y sirve como control perfecto.
- Prototipado de bajo coste en hardware de consumo: con 4,59 GB de VRAM pico en una RTX 3070, un investigador puede reproducir el entrenamiento (unos 2 minutos) y la evaluación sin acceso a clústeres.
- Reducción de latencia en pipelines de resolución de problemas aritméticos: la caída del 18 % en tokens generados y del 11 % en tiempo por problema hace que el adaptador sea adecuado para entornos donde el coste por consulta importa.
- Estudio de arquitecturas recurrentes: sirve como banco de pruebas controlado para comparar recurrencia con STN frente a repetición directa de capas (que el autor reporta 5-6 puntos por debajo del base) y frente a LoRA convencional (neutral en sus pruebas).
- Generación de respuestas conversacionales breves: en las 48 prompts de Dolly el modelo produce respuestas más cortas (114,8 tokens frente a 129,6) sin respuestas vacías, útil para asistentes de formato conciso.
- Investigación sobre eficiencia de adaptadores: con solo 296K parámetros entrenables y sin tocar el backbone, es un caso de estudio para técnicas de adaptación mínima congelada.
- Validación de metodología de evaluación: los splits sellados y los controles pareados con McNemar exacto permiten reutilizar el diseño experimental en otros modelos.

## Benchmarks y rendimiento

| Métrica | Base | Reflex (R=2) |
|---|---|---|
| GSM8K, pooled sealed (n=359) | 68,8 % | 75,2 % (McNemar p=0,0106) |
| GSM8K, dev (n=320) | 73,1 % | 78,1 % (p=0,044) |
| GSM8K tokens generados, media | 300,9 | 248,0 (−18 %) |
| GSM8K tokens en respuestas correctas | 268,5 | 219,5 (−18 %) |
| Segundos extremo a extremo por problema | 6,79 | 6,07 (−11 %) |
| Respuestas correctas por GPU-segundo | 0,099 | 0,107 (+8 %) |
| ARC-Challenge (n=150) | 74,7 % | 76,7 % |
| HellaSwag (n=150) | 46,7 % | 53,3 % |
| Conversación abierta (n=48) | 0 % vacías, 129,6 tok | 0 % vacías, 114,8 tok |
| VRAM pico | 4,59 GB | 4,59 GB |
| Throughput de decodificación, kernels exactos | 43,9 tok/s | 41,2 tok/s |
| R=1 frente al modelo base | — | bit-idéntico |

El propio autor advierte de que el resultado agrupado de GSM8K mezcla dos splits sellados que discrepan: 69,1 → 77,6 % (p=0,0046, n=259) y 68,0 → 69,0 % (p=1,00, n=100). La ganancia es real en promedio pero heterogénea entre conjuntos de preguntas, no un +6 uniforme. MATH-500 no se evaluó. No hay ejecuciones multi-semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,59 GB pico medida en una RTX 3070 con el modelo base en precisión nativa.
- GPU recomendadas: RTX 3070 (hardware de referencia del autor); cualquier GPU consumer con al menos 6 GB de VRAM debería poder ejecutarlo, aunque no se documentan pruebas en otras tarjetas.
- Cabe en GPU consumer: sí, según la medición del autor en RTX 3070.
- Opciones de despliegue: implementación de referencia en PyTorch incluida en el repositorio (scripts/reflex_eval.py); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,07 s por problema en GSM8K (frente a 6,79 s del base); 41,2 tok/s de decodificación con kernels exactos (frente a 43,9 tok/s del base). La pasada extra añade aproximadamente +13 % de FLOPs por token.
- El adaptador descarga google/gemma-4-E2B-it en el primer uso, por lo que se necesita espacio en disco para el checkpoint base además de los 10,3 GB del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma E2B Reflex (R=2) | 4,65 B backbone + 296K adaptador | No disponible | 75,2 % (pooled sealed) | Gemma | Hugging Face (adaptador) |
| google/gemma-4-E2B-it (base) | 4,65 B backbone + 2,35 B embeddings | No disponible | 68,8 % (pooled sealed) | Gemma | Hugging Face (oficial) |
| Reflex con repetición directa de capas (control) | Mismo backbone | No disponible | 5-6 puntos por debajo del base | Gemma | No distribuido |
| Reflex con LoRA convencional (control) | Mismo backbone | No disponible | 79,0 % vs 79,0 % (neutral) | Gemma | No distribuido |

No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las variantes control del propio estudio.

## Limitaciones y advertencias

- Es un research preview, no un asistente de propósito general mejorado; el autor lo declara explícitamente.
- La mejora en GSM8K es heterogénea: uno de los dos splits sellados no muestra ganancia significativa (68,0 → 69,0 %, p=1,00, n=100).
- No se evaluó MATH-500; no hay ninguna afirmación de rendimiento en ese benchmark.
- No hay ejecuciones multi-semilla; las comparaciones usan McNemar exacto sobre resultados pareados por ítem.
- El modelo solo soporta inglés según la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- El adaptador requiere descargar el checkpoint base de google/gemma-4-E2B-it, sujeto a los Términos de Uso de Gemma; el uso comercial queda condicionado por esa licencia.
- El rendimiento se midió únicamente en una RTX 3070 con decodificación greedy y los protocolos del autor; no hay datos de latencia o throughput en otras GPU.
- El control de recurrencia adaptativa por token fue rechazado por el autor: el 97,2 % de los tokens de respuesta se benefician de R=2, la sonda degenera y menos del 1 % de saltos son posibles, lo que sugiere que la recurrencia fija es la única configuración viable en este diseño.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas de sesgo ni de tasa de alucinación en la información disponible.
- El repositorio tiene 30 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/Gemma-E2B-Reflex
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Términos de Uso de Gemma: incluidos en el repositorio como GEMMA_TERMS.md
- Script de evaluación de referencia: scripts/reflex_eval.py (incluido en el repositorio)
