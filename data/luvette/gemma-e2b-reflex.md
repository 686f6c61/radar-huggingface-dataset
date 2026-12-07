# luvette/Gemma-E2B-Reflex

## Resumen

Gemma E2B Reflex es un adaptador de investigación publicado por el usuario luvette sobre el modelo base google/gemma-4-E2B-it. No es un modelo nuevo entrenado desde cero, sino un retrofit de profundidad recurrente (recurrent-depth) que añade un segundo pase sobre cuatro capas del decodificador congelado del modelo base (capas 19 a 22), mediado por una red de transición de estado (STN) de 296K parámetros. El objetivo es mejorar el razonamiento matemático medido sin reentrenar el backbone ni alterar el uso de VRAM.

La propuesta es técnicamente contenida: el backbone de 4,65B parámetros y la tabla de embeddings por capa de 2,35B permanecen congelados, y solo se entrenan la STN, las compuertas escalares y la compuerta de tarea. Con P inicializada a cero, el modelo en R=2 es bit-idéntico al base en el arranque, de modo que el entrenamiento solo puede añadir una corrección. Sobre GSM8K el autor reporta una mejora de 68,8 % a 75,2 % en el conjunto sellado agrupado (n=359, McNemar p=0,0106), con un 18 % menos de tokens generados y un 11 % menos de tiempo por problema.

Es relevante ahora como pieza de investigación sobre razonamiento latente y recurrencia selectiva en modelos pequeños, no como sustituto de asistente general. El propio autor lo etiqueta como research preview, con una advertencia explícita: la mejora no es uniforme entre subconjuntos y una de las dos particiones selladas no muestra ganancia significativa. El repositorio incluye además un espejo del checkpoint base bajo los Términos de Uso de Gemma para permitir la ejecución con una sola descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4) con retrofit de profundidad recurrente sobre capas 19-22 y red de transición de estado (STN) |
| Parametros totales | 4,65B en el backbone congelado + 2,35B de tabla de embeddings por capa + 296K de STN y compuertas entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es Gemma 4 E2B; la model card no declara la ventana) |
| Tipos de cuantizacion | No disponible (el autor reporta pesos en safetensors y ejecución en precisión nativa; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (language: en) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors, PyTorch (library_name: pytorch) |

## Arquitectura y entrenamiento

El modelo base no se modifica. Cuatro capas del decodificador (19 a 22) se envuelven en un núcleo recurrente y se ejecutan una vez más. La formulación es: h0 = Core(x0) en el pase 0; delta = P([RMSNorm(h); RMSNorm(x0)]) con una proyección de 1536 a 64 y de vuelta a 1536 con up-projection inicializada a cero; u = Core(x0 + delta) en el pase 1; y h = h + g · (u − h0), donde g combina una compuerta escalar aprendida y una compuerta a nivel de secuencia de 1,5K parámetros. La memoria de atención queda congelada en el pase 0: Gemma 4 comparte K/V entre las capas 15 y 34, y solo las capas 13 y 14 son productoras, por lo que la recurrencia solo puede alterar queries y MLPs, nunca la caché KV. El tamaño de caché no cambia (5,6 MB a 300 tokens).

El entrenamiento usa 4.399 ejemplos de razonamiento verificados (GSM8K train 2.600, MATH-lighteval train 699 de niveles 1 a 4, SciQ 400, ARC-Challenge train 350, HellaSwag train 350) más 478 respuestas autogeneradas por el modelo base sobre prompts Dolly retenidos, en proporción 50:50. Cada ítem se filtró por respuesta final parseable y consistente, longitud concisa, ausencia de 8-gramas repetidos y ausencia de casi-duplicados respecto a los conjuntos de evaluación (coincidencia exacta y Jaccard 0,85 contra GSM8K test, MATH-500, ARC test y HellaSwag validation). El objetivo es entropía cruzada ponderada por span de respuesta (×4), peso ×2 en el token de parada y un hinge contrastivo en la posición de la respuesta final, sin término KL. El presupuesto es de 400 pasos, batch 1, secuencia 384, AdamW, sin LoRA (solo entrenan STN, compuertas y compuerta de tarea), aproximadamente 2 minutos en una RTX 3070. Todos los 4,65B del backbone y los 2,35B de la tabla de embeddings están congelados.

## Capacidades

- Generación de texto en inglés con el modelo base Gemma 4 E2B intacto.
- Razonamiento matemático de tipo GSM8K: el autor reporta mejora en precisión y reducción del 18 % en tokens generados.
- Razonamiento de sentido común y ciencia a pequeña escala: ARC-Challenge y HellaSwag evaluados en subconjuntos de 150 ítems.
- Conversación abierta: 0 % de respuestas vacías en 48 prompts Dolly retenidos, con longitud media reducida (129,6 a 114,8 tokens).
- Recurrencia configurable: R=1 reproduce el modelo base de forma bit-idéntica (máx |Δ| = 0,0 verificado); R=2 activa el pase extra.
- Compatibilidad con el ecosistema Gemma: tool calling, agentes y capacidades multilingües dependen del modelo base y no están documentadas ni validadas específicamente para este retrofit.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación sobre razonamiento latente: el adaptador permite estudiar si un segundo pase sobre un bloque congelado aporta corrección medible, con controles paramétricos y de repetición directa incluidos en la model card.
- Evaluación de eficiencia en generación matemática: útil para pipelines que resuelven problemas GSM8K con presupuesto de tokens ajustado, dado el 18 % menos de tokens y el 11 % menos de tiempo por problema reportados.
- Reproducción de experimentos en hardware de consumo: el entrenamiento completo cabe en ~2 minutos en una RTX 3070 y la inferencia pico usa 4,59 GB de VRAM, lo que facilita la replicación académica.
- Estudio de arquitecturas recurrentes en transformers pequeños: el diseño con atención congelada en el pase 0 y STN de cuello de botella sirve como banco de pruebas para variantes de profundidad recurrente.
- Benchmarking de controles experimentales: los controles de la model card (paramétrico no recurrente, LoRA convencional, repetición directa de capas, recurrencia adaptativa por token) son un material útil para diseñar evaluaciones rigurosas de adaptadores.
- Docencia y formación: ejemplo didáctico de cómo añadir capacidad computacional a un modelo congelado sin tocar el backbone ni la caché KV.

## Benchmarks y rendimiento

| Medida | Base | Reflex (R=2) |
|---|---|---|
| GSM8K, pooled sealed (n=359) | 68,8 % | 75,2 % (McNemar p=0,0106) |
| GSM8K, dev (n=320) | 73,1 % | 78,1 % (p=0,044) |
| GSM8K, tokens generados (media) | 300,9 | 248,0 (−18 %) |
| GSM8K, tokens en respuestas correctas | 268,5 | 219,5 (−18 %) |
| Segundos por problema (end-to-end) | 6,79 | 6,07 (−11 %) |
| Respuestas correctas por GPU-segundo | 0,099 | 0,107 (+8 %) |
| ARC-Challenge (n=150) | 74,7 % | 76,7 % |
| HellaSwag (n=150) | 46,7 % | 53,3 % |
| Conversación abierta (n=48) | 0 % vacías, 129,6 tok | 0 % vacías, 114,8 tok |
| VRAM pico | 4,59 GB | 4,59 GB |
| Throughput de decodificación (kernels exactos) | 43,9 tok/s | 41,2 tok/s |
| R=1 frente al base | — | bit-idéntico |

Controles reportados por el autor: el control paramétrico no recurrente (misma P aplicada una vez en R=1) obtiene 73,2 % frente a 80,0 % de Reflex en 220 ítems dev (p=0,044) y 70,0 % frente a 82,5 % en dev-B; el LoRA convencional con mismos datos, objetivo y presupuesto resulta exactamente neutro (79,0 % frente a 79,0 % en 100 ítems, p=1,00; agrupado 75,7 % frente a 76,4 % en 140 ítems, p=1,00); la repetición directa de capas amortiguada sin STN queda 5-6 puntos por debajo del base (p=0,031); y la recurrencia adaptativa por token se rechaza porque el 97,2 % de los tokens de respuesta se benefician de R=2 y la sonda degenera con menos del 1 % de omisiones posibles. MATH-500 no se evaluó y no se hace ninguna afirmación sobre él.

## Requisitos de hardware

- VRAM pico medida: 4,59 GB en inferencia, idéntica al modelo base.
- GPU de referencia del autor: una RTX 3070, con decodificación greedy y kernels exactos.
- Cabe en GPU de consumo: sí, con al menos ~5 GB de VRAM libre; encaja en RTX 3070, RTX 4060 Ti 16 GB, RTX 4090 y similares.
- Throughput de decodificación medido: 43,9 tok/s en el base y 41,2 tok/s en Reflex sobre RTX 3070.
- Coste computacional del pase extra: aproximadamente +13 % de FLOPs por token, sin añadir caché KV.
- Opciones de despliegue: el repositorio es PyTorch con safetensors y scripts de evaluación propios (scripts/reflex_eval.py); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Entrenamiento: 400 pasos, batch 1, secuencia 384, ~2 minutos en una RTX 3070.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma E2B Reflex (este) | 4,65B backbone + 296K STN | No disponible | 75,2 % (pooled sealed, n=359) | Gemma Terms of Use | Hugging Face (luvette/Gemma-E2B-Reflex) |
| google/gemma-4-E2B-it (base) | 4,65B backbone | No disponible | 68,8 % (pooled sealed, n=359) | Gemma Terms of Use | Hugging Face (google) |
| Reflex con control paramétrico no recurrente | Misma P, aplicada en R=1 | No disponible | 73,2 % (dev, n=220) | Gemma Terms of Use | No distribuido como checkpoint |
| LoRA convencional sobre el base | Mismo presupuesto | No disponible | 79,0 % (split de 100 ítems) | Gemma Terms of Use | No distribuido como checkpoint |

La comparativa con alternativas de terceros de la misma categoría (por ejemplo, otros modelos pequeños con razonamiento matemático) no está disponible en la información proporcionada. Los controles internos del autor son la referencia más directa y muestran que la ganancia no se explica solo por parámetros adicionales ni por ajuste fino convencional.

## Limitaciones y advertencias

- Es una research preview, no una mejora de asistente de propósito general; el autor lo indica explícitamente.
- La mejora en GSM8K no es uniforme: las dos particiones selladas discrepan (69,1→77,6 %, p=0,0046, n=259; y 68,0→69,0 %, p=1,00, n=100). El promedio mejora, pero no es un +6 uniforme.
- No hay ejecuciones multi-semilla; las particiones selladas se evaluaron una sola vez.
- MATH-500 no se evaluó por presupuesto; no hay afirmación de rendimiento en matemáticas de nivel superior.
- El modelo solo declara inglés; no se validan capacidades multilingües del base en este retrofit.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma 4 E2B, no caracterizados en esta model card.
- La licencia es Gemma Terms of Use, con las restricciones de uso comercial que impone el titular del modelo base; el espejo del checkpoint bajo base_model/ está sujeto a esos mismos términos.
- El adaptador depende de detalles internos de Gemma 4 (compartición de K/V entre capas 15 y 34, capas 13/14 como productoras); cambios en el base pueden romper la reproducibilidad bit a bit en R=1.
- El repositorio pesa 10,3 GB por incluir el espejo del checkpoint base; la ruta solo-adaptador requiere descarga separada de Gemma.
- No se documentan cuantizaciones ni despliegue en motores de inferencia estándar, lo que limita su uso en producción fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/Gemma-E2B-Reflex
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Términos de Uso de Gemma: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
