# ahrazzle/aletheia-steelman-lens

## Resumen

Aletheia Steelman Lens (`Aletheia-SteelmanLens-INT8-mlabs`) es un micro-clasificador de unos 599.560 parámetros desarrollado por Moissanite Labs / Foundation-0 (publicado por el usuario `ahrazzle` en Hugging Face). Recibe un par `(claim, evidence)` —una afirmación y la evidencia que la respalda— y devuelve dos juicios de tres clases cada uno: por un lado, si la evidencia deja la afirmación sólida, si solo muestra fricción de prototipo (aristas reparables) o si revela una obstrucción real; por otro, si la afirmación informa de su alcance con honestidad, lo infla o introduce vocabulario que no ha ganado.

No es un modelo generativo: es un clasificador dual-stream con arquitectura de tipo MLP sobre representaciones TF-IDF, cuantizado a INT8 y diseñado para inferencia exclusivamente en CPU. Su vocabulario de 2.048 tokens se almacena como prefijos de 64 bits de digests SHA-256 en lugar de las cadenas del corpus, lo que permite publicar el modelo sin exponer texto del conjunto de entrenamiento. La relevancia práctica está en su coste: 0,2303 ms de latencia p50 y 0,3150 ms p99 en un Intel Core i9-11900H, con un payload INT8 de 0,6277 MiB.

Su uso previsto es el triaje de pares afirmación-evidencia antes de una revisión humana o automatizada, con carácter estrictamente orientativo: la verificación independiente de código o demostraciones sigue siendo necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador dual-stream con interacción cruzada explícita: tronco compartido `2048 -> 128`, fusión `4099 -> 64` y cabezas de salida (fault, scope, confianza) |
| Parametros totales | 599.560 (INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación sobre vectores TF-IDF, no de contexto secuencial) |
| Tipos de cuantizacion | INT8 con sesgos en FP32 (escalado simétrico por fila de salida) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON con codificación base64 sin pickle (payload binario INT8 de 0,6277 MiB; JSON base64 de 0,8145 MiB) |

## Arquitectura y entrenamiento

El modelo codifica los vectores TF-IDF de la afirmación y de la evidencia a través de un tronco compartido de `2048 -> 128` dimensiones. En lugar de concatenar únicamente ambos vectores, calcula explícitamente `|claim - evidence|` y `claim * evidence`, además de tres escalares estandarizados de solapamiento léxico, numérico y de matices (*caveat*), con una proyección `4099 -> 64`. La fusión combina `[h_c, h_e, |h_c - h_e|, h_c * h_e, h_x]` y alimenta tres cabezas: fault (`L2`), scope (`L5`) y una confianza orientativa separada.

El vocabulario de 2.048 tokens se ajusta sobre el conjunto de entrenamiento y se almacena como prefijos de 64 bits de SHA-256 (`vocab_sha256_prefix16`), sin deriva (`0.0`) y sin colisiones (`0`), de modo que la extracción de características y las predicciones son idénticas bit a bit a las del modelo sin hashear. La cuantización INT8 mantiene una concordancia de etiquetas FP32↔INT8 de `1.0000` con un error absoluto máximo de `0.008324`. Como control, la misma arquitectura entrenada con etiquetas permutadas obtiene solo `0.3130` y `0.3516` globales, lo que indica que las ganancias provienen de la señal y no de la capacidad del modelo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de pares `(claim, evidence)` en dos etiquetas de tres clases simultáneas.
- Cabeza de fault (`L2`): `L2_VERIFIED_SOUND`, `L2_PROTOTYPE_FRICTION`, `L2_REAL_OBSTRUCTION`.
- Cabeza de scope (`L5`): `L5_SCOPE_HONEST`, `L5_SCOPE_INFLATION`, `L5_VOCAB_SMUGGLING`.
- Estimación de confianza orientativa para decidir cuándo fiarse de los juicios.
- Inferencia en CPU sub-milisegundo sin GPU.
- Vocabulario hasheado con SHA-256 que preserva la privacidad del corpus.
- No es un modelo generativo: no produce texto, no razona en varios pasos y no soporta tool calling ni agentes.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Triaje previo a revisión humana de informes científicos: el clasificador separa afirmaciones sólidas de aquellas con fricción de prototipo u obstrucción real, de modo que los revisores dedican su tiempo a los casos marcados como `L2_REAL_OBSTRUCTION`.
- Detección de inflación de alcance en resúmenes y abstracts: la cabeza `L5` señala afirmaciones que extienden conclusiones más allá de lo que la evidencia soporta, útil en pipelines editoriales o de revisión por pares asistida.
- Auditoría de vocabulario no ganado (*vocabulary smuggling*): identifica textos que introducen terminología técnica o cuantitativa sin respaldo en la evidencia aportada, aplicable a informes internos y documentación técnica.
- Filtrado en pipelines de verificación automatizada: al costar 0,23 ms por inferencia en CPU, puede ejecutarse sobre lotes grandes de pares afirmación-evidencia antes de invocar modelos mayores o revisores humanos.
- Control de calidad en generación aumentada por recuperación (RAG): comprobar que la respuesta generada está respaldada por los fragmentos recuperados, marcando pares con fricción u obstrucción para regeneración o descarte.
- Monitorización de documentación de producto: detectar afirmaciones de rendimiento o capacidades que exceden la evidencia técnica disponible en las especificaciones.
- Despliegue en entornos sin GPU: su dependencia de Python 3, `torch` en CPU y `numpy` permite integrarlo en servicios ligeros, contenedores pequeños o dispositivos de borde.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Macro-F1 fault (`L2`) real | 0,7658 |
| Macro-F1 fault (`L2`) global | 0,7569 |
| Macro-F1 scope (`L5`) real | 0,8243 |
| Macro-F1 scope (`L5`) global | 0,8355 |
| Mejor baseline (MLP single-stream) `L2` global | 0,7414 |
| Mejor baseline (MLP single-stream) `L5` global | 0,8177 |
| Control con etiquetas permutadas (`L2` / `L5` global) | 0,3130 / 0,3516 |
| Concordancia FP32↔INT8 | 1,0000 (`max_abs_err = 0,008324`) |
| Latencia CPU p50 / p99 (Intel Core i9-11900H) | 0,2303 ms / 0,3150 ms |

El modelo supera a los baselines de palabras clave, regresión lineal TF-IDF y MLP single-stream en las cuatro columnas de Macro-F1 en held-out. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el payload INT8 ocupa 0,6277 MiB y el JSON base64 0,8145 MiB.
- GPU recomendadas: ninguna; el modelo está diseñado para CPU.
- Cabe en cualquier CPU moderna: medido en un Intel Core i9-11900H con 0,2303 ms p50 y 0,3150 ms p99 por inferencia.
- Dependencias: Python 3, `torch` en CPU y `numpy`.
- Opciones de despliegue: carga directa del JSON base64 sin pickle en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de este tipo).
- Throughput estimado: no disponible de forma explícita, aunque la latencia sub-milisegundo implica miles de inferencias por segundo en un solo núcleo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia Steelman Lens | 599.560 (INT8) | No disponible | Clasificador dual-stream claim/evidence | Apache 2.0 | Hugging Face |
| MLP single-stream (baseline del autor) | No disponible | No disponible | Clasificador concatenado | No disponible | No disponible |
| Regresion lineal TF-IDF (baseline del autor) | No disponible | No disponible | Clasificador lineal | No disponible | No disponible |
| Baselines de palabras clave | No disponible | No disponible | Reglas léxicas | No disponible | No disponible |

No se dispone de comparativas con modelos externos de verificación de afirmaciones en la información proporcionada.

## Limitaciones y advertencias

- Carácter estrictamente orientativo: la verificación independiente de código o demostraciones sigue siendo necesaria; el modelo no sustituye la revisión.
- La cabeza de scope no alcanzó su objetivo predeclarado de mejora de `+0,08`.
- Los ejemplos reales de *vocabulary smuggling* en el conjunto de evaluación son solo uno, lo que limita la confianza en esa clase.
- Con el umbral por defecto de `0,5`, el modelo nunca se abstiene, por lo que la confianza debe calibrarse externamente si se quiere un mecanismo de abstención.
- No es un modelo generativo: no produce explicaciones ni texto justificativo.
- Solo inglés; no hay soporte multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en pares ambiguos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-steelman-lens
- Variante INT8 referenciada: https://huggingface.co/ahrazzle/Aletheia-SteelmanLens-INT8-mlabs
- Colección de especialistas Aletheia: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Repositorio GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Aletheia-SteelmanLens-INT8-mlabs/blob/main/LICENSE
