# luvette/Loyal-Reflex

## Resumen

Loyal Reflex es un adaptador pequeño (3,93 MB, 983.041 parámetros entrenables) publicado por el usuario independiente luvette sobre el modelo ternario congelado Loyal 6GB (`LoyalAI/loyal-6gb`, GGUF de 6,16 GB). Su objetivo es evaluar si un mecanismo de profundidad recurrente aprendido y ligero puede añadirse a un backbone ternario congelado sin reentrenarlo ni duplicar sus pesos, mejorando la eficiencia de razonamiento en tareas de generación de texto en inglés.

Se trata de una investigación independiente con enfoque de "resultados negativos": el autor documenta explícitamente que la mejora observada en GSM8K con presupuesto fijo de 512 tokens se debe principalmente a una calibración de longitud de salida y a la reducción de truncamientos, no a una mejora de capacidad de razonamiento. La precisión agregada sobre 237 ítems pasa de 67,51% a 68,35% (+2 aciertos), mientras que el número de tokens generados baja un 11% de media.

El modelo se distribuye como GGUF con adaptador adjunto y runtime parcheado, con licencia Apache 2.0, y está marcado como vista previa de investigación. Su relevancia es metodológica: muestra cómo medir de forma rigurosa si un adaptador recurrente aporta capacidad real o solo eficiencia de formato, con protocolos de evaluación reproducibles y verificación de cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ternario congelado (Loyal 6GB) más adaptador de profundidad recurrente (recurrent-depth) con razonamiento latente |
| Parametros totales | No disponible para el adaptador (983.041 parámetros entrenables adicionales); el backbone base es `LoyalAI/loyal-6gb` |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens en el protocolo de evaluación |
| Tipos de cuantizacion | GGUF (el modelo base es un GGUF de 6,16 GB); no se detallan otros formatos de cuantización |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF más adaptador `.reflex` (3.932.228 bytes, ~3,93 MB) |

## Arquitectura y entrenamiento

El adaptador se acopla a un backbone ternario congelado (`LoyalAI/loyal-6gb`) sin modificar sus pesos: el GGUF original y su SHA-256 permanecen intactos. La innovación propuesta es un mecanismo de profundidad recurrente aprendido que añade cómputo iterativo sobre representaciones latentes, con un adaptador de bajo rango (el identificador recomendado, `e2_v3klall_16_20_r64_s256.reflex`, sugiere rango 64 y dimensión 256, aunque el autor no detalla la configuración completa en la model card). El adaptador E2 es el recomendado; los adaptadores piloto anteriores estaban degradados y no se distribuyen como modelo principal.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El protocolo de evaluación publicado usa decodificación greedy (`temperature=0`), `reasoning_effort=low`, contexto de 4096 tokens y presupuestos de generación fijos de 512, 1024, 2048 y 4096 tokens. El autor incluye un runtime parcheado y un script de verificación (`scripts/verify_release_numbers.py`) para reproducir las cifras.

## Capacidades

- Generación de texto en inglés con modo conversacional.
- Razonamiento matemático de tipo escolar (GSM8K) y de nivel competitivo (MATH-500), con resultados modestos en este último (35,0% en 40 ítems).
- Generación de código (HumanEval, MBPP), con preservación de HumanEval (20/30) y una regresión en MBPP a 512 tokens que se recupera a 1024 tokens (16/40 frente a 15/40 del baseline).
- Seguimiento de instrucciones (12/12 preservado).
- Tool calling / function calling (5/5 preservado).
- Recuperación en contexto largo (Needle-6: 6/6, evaluado por separado en servidor de un solo slot).
- Razonamiento de múltiples pasos mediante profundidad recurrente y razonamiento latente, con etiquetas think en el formato del backbone.
- Reducción de la longitud de salida: 56,1% menos tokens en GSM8K-100 sellado y 11% menos en el agregado de 237 ítems.
- No se declaran capacidades de visión, audio ni multilingüismo.

## Casos de uso

- Evaluación de eficiencia de razonamiento en modelos ternarios: el adaptador permite comparar, con el mismo backbone congelado, el coste en tokens y la precisión bajo presupuestos fijos de generación, usando el protocolo y los scripts de verificación publicados.
- Investigación sobre adaptadores de profundidad recurrente: sirve como línea base reproducible para estudiar si el cómputo iterativo añade capacidad real o solo calibra la longitud de las respuestas, dado que el autor separa explícitamente ambos efectos.
- Despliegue en entornos con presupuesto de tokens ajustado: en tareas de matemáticas escolares, el adaptador reduce la media de tokens generados de 296,8 a 130,4 en GSM8K-100, lo que abarata la inferencia cuando el límite de salida es de 512 tokens.
- Integración en pipelines de generación de código con tool calling: mantiene HumanEval (20/30), instrucciones (12/12) y tool calling (5/5), por lo que puede usarse en flujos de asistencia a programación donde el modelo base ya es suficiente y se busca menor verbosidad.
- Recuperación en contexto largo: con 4096 tokens de contexto y 6/6 en Needle-6, es adecuado para tareas de extracción de información en documentos largos en inglés cuando se ejecuta en servidor de un solo slot.
- Estudio de regresiones por truncamiento: el análisis de MBPP-40 (tres de cuatro ítems perdidos a 512 tokens eran truncamientos) permite diseñar políticas de presupuesto de generación en producción, subiendo a 1024 tokens cuando la tarea lo requiera.
- Docencia y replicación de resultados negativos: la ficha y los artefactos publicados sirven como ejemplo de protocolo de evaluación con McNemar exacto pareado y verificación de cifras antes de publicar.

## Benchmarks y rendimiento

Evaluación completa a 512 tokens (237 ítems más Needle-6 separado), greedy, `reasoning_effort=low`, contexto 4096:

| Tarea | Baseline (Loyal original) | Loyal Reflex E2 | Δ aciertos | Tokens medios baseline → E2 | McNemar p |
|---|---:|---:|---:|---:|---:|
| GSM8K dev50 (50) | 41/50 (82,0%) | 44/50 (88,0%) | +3 | 268,4 → 113,1 (−58%) | 0,453 |
| HumanEval-30 | 20/30 (66,7%) | 20/30 (66,7%) | 0 | 326,4 → 328,9 | 1,000 |
| MBPP-40 | 15/40 (37,5%) | 12/40 (30,0%) | −3 | 377,4 → 384,9 | 0,375 |
| Instruction-12 | 12/12 | 12/12 | 0 | 139,7 → 154,7 | 1,000 |
| Tool-5 | 5/5 | 5/5 | 0 | 92,2 → 102,6 | 1,000 |
| MATH-500-40 | 13/40 (32,5%) | 14/40 (35,0%) | +1 | 389,2 → 397,7 | 1,000 |
| ARC-C-60 | 54/60 (90,0%) | 55/60 (91,7%) | +1 | 98,3 → 96,8 | 1,000 |
| Agregado (237 ítems) | 160/237 (67,51%) | 162/237 (68,35%) | +2 | 261,2 → 232,1 (−11%) | — |
| Needle-6 (separado) | 6/6 | 6/6 | 0 | 66,0 → 66,0 | 1,000 |

GSM8K-100 sellado con presupuesto fijo de 512 tokens:

| Métrica | Baseline | Loyal Reflex E2 |
|---|---:|---:|
| Precisión | 72/100 (72%) | 85/100 (85%) |
| Tokens generados medios | 296,8 | 130,4 (−56,1%) |
| Tokens generados mediana | 251 | 106 |
| Respuestas truncadas por longitud | 24 | 2 |
| Contenido final vacío | 19 | 2 |

McNemar exacto pareado: 5 aciertos solo del baseline frente a 18 solo de E2, p = 0,0106. Desglose crítico: en los 76 ítems sin truncamiento del baseline, el baseline obtuvo 72 y E2 obtuvo 69; en los 24 ítems truncados del baseline, el baseline obtuvo 0 y E2 obtuvo 16. La ganancia a presupuesto fijo se explica por la reducción de truncamientos.

Barrido de presupuesto de generación (512 / 1024 / 2048 / 4096):

| Tarea | Modelo | 512 | 1024 | 2048 | 4096 |
|---|---|---:|---:|---:|---:|
| GSM8K dev30 (30) | baseline | 25/30 | 27/30 | 27/30 | 27/30 |
| GSM8K dev30 (30) | E2 | 26/30 | 26/30 | 26/30 | 26/30 |
| HumanEval-15 | baseline | 10/15 | 10/15 | 10/15 | 10/15 |
| HumanEval-15 | E2 | 10/15 | 11/15 | 11/15 | 11/15 |
| MBPP-15 | baseline | 6/15 | 6/15 | 6/15 | 6/15 |
| MBPP-15 | E2 | 6/15 | 7/15 | 7/15 | 6/15 |

En MBPP-40 a 1024 tokens, E2 obtiene 16/40 frente a 15/40 del baseline (media de 511,6 frente a 556,1 tokens), recuperando la regresión observada a 512 tokens. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone GGUF pesa 6,16 GB y el adaptador 3,93 MB, por lo que el peso en memoria se aproxima al tamaño del GGUF más la sobrecarga del runtime y la caché KV para 4096 tokens.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del GGUF (6,16 GB) sugiere que puede caber en GPUs de consumo con al menos 8 GB de VRAM, pero el autor no lo documenta.
- Opciones de despliegue: GGUF con runtime parcheado incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan medias de tokens generados por tarea (por ejemplo, 130,4 tokens de media en GSM8K-100 con E2 frente a 296,8 del baseline), no tiempos de ejecución.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La única comparación documentada es contra el propio modelo base `LoyalAI/loyal-6gb` sin adaptador, con los resultados de la tabla de benchmarks anterior.

| Modelo | Parámetros | Contexto | Rendimiento agregado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal Reflex E2 (sobre Loyal 6GB) | 983.041 entrenables + backbone 6,16 GB GGUF | 4096 | 68,35% (237 ítems, 512 tokens) | Apache 2.0 | Hugging Face, vista previa de investigación |
| Loyal 6GB (baseline sin adaptador) | No disponible | 4096 | 67,51% (237 ítems, 512 tokens) | Apache 2.0 | Hugging Face (`LoyalAI/loyal-6gb`) |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que se trata de un estudio de eficiencia informado por resultados negativos, no de un avance en razonamiento: la mejora en GSM8K a presupuesto fijo de 512 tokens se debe sobre todo a calibración de longitud y reducción de truncamientos.
- No se ha establecido una precisión superior en razonamiento con presupuestos de generación igualados; en los 76 ítems de GSM8K-100 donde el baseline no truncó, E2 obtuvo 69 aciertos frente a 72 del baseline.
- Regresión en MBPP-40 a 512 tokens (12/40 frente a 15/40), atribuida a truncamientos; se recupera a 1024 tokens (16/40 frente a 15/40).
- Solo soporta inglés; no hay datos de otros idiomas.
- Contexto limitado a 4096 tokens en la evaluación; no se documenta soporte para ventanas mayores.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se marca como vista previa de investigación y no se han publicado evaluaciones de seguridad, sesgos o alucinación.
- No se documentan sesgos conocidos ni tasas de alucinación; el riesgo de alucinación debe asumirse como el del backbone ternario base, sin datos específicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; no se infiere tamaño de pesos ni VRAM a partir de él.
- El adaptador depende de un runtime parcheado incluido en el repositorio; la compatibilidad con herramientas estándar de GGUF no está garantizada.
- Los adaptadores piloto anteriores estaban degradados y no se recomiendan; solo el adaptador E2 debe usarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/Loyal-Reflex
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
