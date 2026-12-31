# Appllee/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0-4B es un modelo de lenguaje de 4.116.202.816 parámetros desarrollado por NVIDIA (Nemotron Labs) y publicado el 22 de diciembre de 2026. Se trata de la versión cuantizada en GGUF (formato BF16) del checkpoint original `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, preparada por el usuario Appllee para su uso con llama.cpp. Su rasgo diferenciador es la arquitectura: un modelo híbrido de Gated Delta Product (GDP) y atención con recurrencia latente elástica (Elastic Latent Recurrence), que permite aplicar repetidamente un bloque de capas compartido para aumentar el cómputo por token sin añadir parámetros.

La innovación principal es que el número de bucles (loops) es configurable en inferencia, entre 1 y 4, de modo que un único checkpoint sirve para distintos presupuestos de cómputo. Según la model card, pasar de 1 a 4 bucles eleva AIME25 de 74,8 a 94,6 y SWE-bench Verified de 47,1 a 65,5, con menos tokens generados gracias a un razonamiento más concentrado en el espacio latente. El modelo admite además decodificación autoespeculativa (el mismo checkpoint redacta a 1 bucle y verifica a más bucles) y caché KV de última iteración, que mantiene la memoria de atención en el nivel de un solo bucle.

La relevancia práctica es que ofrece capacidades de razonamiento de un modelo mucho mayor en un peso de 4B parámetros, con una ventana de contexto de hasta 256K tokens, licencia OpenMDW-1.1 que autoriza uso comercial y distribución en GGUF, NVFP4 y BF16. El soporte idiomático declarado es solo inglés.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atención; bloque compartido recurrente (14 capas de entrada, 24 capas compartidas ejecutadas k veces, 14 capas de salida) |
| Parámetros totales | 4.116.202.816 |
| Parámetros activos | no disponible (no es MoE; los bucles reutilizan las mismas capas) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantización | BF16 (este repo GGUF); el modelo original está disponible en BF16 y NVFP4 |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial permitido según la model card) |
| Formato de pesos | GGUF (llama.cpp); también BF16 y NVFP4 en el checkpoint original |
| Tamaño del repo | 8,2 GB |
| Fecha de publicación | 22 de diciembre de 2026 |

## Arquitectura y entrenamiento

Dory2.0-4B combina capas de Gated Delta Product (GDP), un mecanismo de atención lineal recurrente, con capas de atención estándar. La arquitectura se organiza en tres tramos: un bloque de entrada de 14 capas que produce la representación h^in, un bloque compartido de 24 capas que se ejecuta k veces (con k entre 1 y 4, elegido por petición) y un bloque de salida de 14 capas que alimenta la cabeza LM. En cada bucle se vuelve a sumar la salida del bloque de entrada y se inyecta una condición de bucle c_i que codifica la posición del bucle y el presupuesto total. Este esquema, denominado Elastic Latent Recurrence, permite escalar el cómputo de inferencia sin cambiar los pesos, a diferencia de un MoE o de un modelo de mayor tamaño.

Los datos de entrenamiento proceden de los conjuntos `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`; la model card no detalla el número de tokens, la composición del dataset ni el uso concreto de RLHF o DPO. El checkpoint admite dos optimizaciones de inferencia: la caché KV de última iteración (una sola caché por capa de atención recurrente, de modo que la memoria de atención no crece con k) y la decodificación autoespeculativa, donde el mismo modelo redacta un token a k=1 y lo verifica a un k mayor, sin necesidad de un modelo borrador independiente. El número de bucles se puede ajustar por petición, lo que convierte al checkpoint en una familia de presupuestos de cómputo.

## Capacidades

- Generación de texto en inglés y razonamiento de propósito general con un presupuesto de cómputo ajustable mediante el número de bucles (k=1 a 4).
- Razonamiento matemático y competiciones: la model card reporta AIME25 (de 74,8 a 94,6 según k), AIME26 e IMO-AnswerBench.
- Razonamiento agéntico y sobre código: SWE-bench Verified (de 47,1 a 65,5 según k) y τ³-Banking.
- Conocimiento de contexto largo: ventana de hasta 256K tokens, con resultado AA-LCR en los benchmarks.
- Decodificación autoespeculativa nativa para reducir la latencia sin modelo borrador adicional.
- Salidas más cortas con más bucles: el razonamiento extra se realiza en el espacio latente, no en tokens de salida (razonamiento token-efficient).
- Formato conversacional (etiqueta `conversational`) y compatibilidad con endpoints de Hugging Face.
- No se declara soporte de visión, audio, tool calling explícito ni function calling en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos y de competición: con k=4, el modelo alcanza resultados de un nivel muy superior a su tamaño de 4B, adecuado para pipelines de verificación o tutoría donde se requiere precisión en problemas de AIME o similares.
- Agentes de ingeniería de software sobre repositorios: el rendimiento en SWE-bench Verified (65,5 a k=4) permite integrarlo en flujos de reparación de issues o generación de parches con contexto de código largo, siempre que el contexto no supere los 256K tokens.
- Procesamiento de documentos extensos: los 256K de ventana permiten resumir o consultar expedientes, manuales o registros de logs extensos en una sola petición, sin fragmentación.
- Ruteo y balanceo de presupuesto por petición: como k se elige por llamada, un servidor puede resolver consultas sencillas con k=1 y consultas complejas con k=4, optimizando coste unitario por tarea.
- Servicio en hardware de consumo: el peso GGUF de 4B parámetros cabe en GPU de gama media con llama.cpp, lo que permite demos locales de razonamiento con calidad de modelos mayores.
- Decodificación acelerada en producción: la autoespeculación integrada en un único checkpoint simplifica despliegues en vLLM o llama.cpp, sin mantener un modelo borrador separado ni su memoria asociada.
- Evaluación de agentes económicos o bancarios: el resultado en τ³-Banking sugiere idoneidad para simulaciones de interacción financiera; requiere el inglés como idioma de trabajo.

## Benchmarks y rendimiento

Los datos publicados en la model card (tabla comparativa imagen, parcialmente extraída) así figuran:

| Categoría | Benchmark | Dory2.0-4B K=1 | K=2 | K=3 | K=4 | Qwen3.5 4B | Qwen3.5 9B | Gemma4 12B | Gemma4 26B-A4B | Qwen3.6 35B-A3B |
|---|---|---|---|---|---|---|---|---|---|---|
| Razonamiento matemático | AIME25 | 74,8 | no disponible | no disponible | 94,6 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Código agéntico | SWE-bench Verified | 47,1 | no disponible | no disponible | 65,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Agéntico | τ³-Banking | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Conocimiento de contexto largo | AA-LCR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Razonamiento | AIME26 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Razonamiento | IMO-AnswerBench | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card afirma que, con cuatro bucles, Dory2.0-4B alcanza la puntuación más alta entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluidos modelos con muchos más parámetros, pero los valores del resto de celdas no estaban disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el repo GGUF ocupa 8,2 GB (BF16). Para cuantizaciones en GGUF no se detallan variantes ni tamaños exactos en la información disponible; con un GGUF Q4/Q5 de un modelo de ~4,1B de parámetros se espera un peso de aproximadamente 2,5-3,5 GB más la caché KV, cifra estimada y no confirmada por el autor.
- GPU recomendadas: para BF16 sin cuantizar, una GPU con al menos 16 GB de VRAM (RTX 4080/4090, A10, L4); para k=3 o k=4 el cómputo por token aumenta proporcionalmente, pero la memoria de atención puede mantenerse con la caché KV de última iteración.
- GPU de consumo: los pesos de 4B caben en tarjetas de 8 GB o superiores con cuantización GGUF de 4-8 bits; no se publican cifras oficiales de memoria por bucle.
- Opciones de despliegue: llama.cpp (formato nativo del repo), endpoints de Hugging Face (compatibilidad declarada en metadatos) y, presumiblemente, vLLM/TGI si se emplea el checkpoint BF16 original; no se detallan scripts ni configuraciones en el repo GGUF.
- Latencia y throughput: no disponibles; la model card destaca que la autoespeculación y la caché KV de última iteración reducen el coste, pero no se aportan números.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento (AIME25 K=4 o equivalente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B | 4.116.202.816 (looped GDP) | 256K | 94,6 (AIME25, K=4) | OpenMDW-1.1 | GGUF, BF16, NVFP4 |
| Qwen3.5 4B | 4B | no disponible | no disponible en la información | no disponible | no disponible |
| Qwen3.5 9B | 9B | no disponible | no disponible en la información | no disponible | no disponible |
| Gemma4 12B | 12B | no disponible | no disponible en la información | no disponible | no disponible |
| Gemma4 26B-A4B | 26B (A4B activos) | no disponible | no disponible en la información | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B (A3B activos) | no disponible | no disponible en la información | no disponible | no disponible |

Los modelos comparados aparecen nombrados en la tabla de la model card original, pero sus cifras individuales no estaban accesibles en la información extraída. El único dato comparativo confirmado es la afirmación de NVIDIA de que Dory2.0-4B con k=4 lidera en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR frente a todos ellos.

## Limitaciones y advertencias

- Modelo solo en inglés: no se declara soporte multilingüe, por lo que no es adecuado para producción en castellano sin evaluación adicional.
- Sesgos: no se documentan en la model card; como todo modelo entrenado con datos web y de post-entrenamiento de NVIDIA, se recomienda auditoría de sesgos antes de uso sensible.
- Alucinación: no se aportan tasas de error ni evaluaciones de fidelidad; el razonamiento latente extendido con más bucles no garantiza veracidad, solo mayor precisión en tareas con verificación automática.
- Licencia: OpenMDW-1.1 permite uso comercial y no comercial según la model card, pero es una licencia "other" no estándar; conviene revisar los términos exactos antes de redistribuir el modelo o integrarlo en productos.
- Cuantización: el repo GGUF está etiquetado como BF16 (8,2 GB), no como cuantización de baja precisión; aunque llama.cpp permite cuantizar en local, no se han publicado variantes Q4/Q5/Q8 oficiales en esta información.
- Reproducción y soporte: el repo lo ha subido un tercero (Appllee) con 0 descargas y 0 likes; no hay garantía de mantenimiento ni de correspondencia exacta con el checkpoint oficial.
- Elasticidad: el rendimiento a k=2 y k=3 no está documentado en los datos disponibles; solo k=1 y k=4 tienen números publicados.
- Fechas: la model card contiene marcadores "TODO" para las fechas de corte de datos de preentrenamiento y postentrenamiento, lo que impide conocer los límites temporales del conocimiento del modelo.

## Enlaces

- Repo GGUF en Hugging Face: https://huggingface.co/Appllee/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Checkpoint BF16 original: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Informe técnico (arXiv:2612.47240): https://arxiv.org/abs/2612.47240
- Blog de NVIDIA Research sobre Dory2.0: https://research.nvidia.com/labs/nemotron/dory2.0/
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto completo de la licencia OpenMDW-1.1 en GitHub: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
