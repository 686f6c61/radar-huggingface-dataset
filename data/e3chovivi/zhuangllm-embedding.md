# e3chovivi/ZhuangLLM-embedding

## Resumen

ZhuangLLM-embedding es un modelo de embeddings de frases especializado en recuperación cross-lingual entre zhuang (Vahcuengh) y chino. Lo desarrolla el usuario e3chovivi (Deng Pan y colaboradores) y se obtiene mediante fine-tuning del modelo Qwen/Qwen3-Embedding-0.6B. Resuelve un problema concreto y bien delimitado: ningún modelo público de embeddings recuperaba frases en zhuang, una lengua minoritaria del sur de China con recursos digitales muy escasos. En la evaluación del autor, modelos generalistas como BGE-M3 o el propio Qwen3-Embedding en zero-shot obtenían un Recall@10 inferior o igual al 2,6 % frente a un corpus chino, es decir, un comportamiento prácticamente aleatorio.

Tras el fine-tuning sobre 14.294 pares de frases alineadas zhuang-chino, el modelo alcanza un Recall@10 del 68,4 % y un MRR de 0,564 en el protocolo de evaluación del autor. Es relevante ahora porque demuestra que con un corpus paralelo relativamente pequeño y un entrenamiento de unos 16 minutos en una única GPU de 24 GB se puede pasar de un rendimiento nulo a uno útil en una lengua de muy bajos recursos.

El modelo es puramente de representación: no tiene cabeza de lenguaje y nunca genera texto. Devuelve vectores de 0,6 mil millones de parámetros (~595,8 M) en precisión bf16, con licencia Apache-2.0 y pesos en safetensors compatibles con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 595.776.512 (~595,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF u otras) |
| Idiomas soportados | zhuang (zha), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible |
| Funcion de similitud | similitud coseno (pipeline sentence-similarity) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-0.6B, un encoder transformer de 595,8 M de parámetros, y se ajusta con un objetivo contrastivo con negativos en el propio lote (in-batch negatives). El entrenamiento emplea 14.294 pares de frases alineadas zhuang-chino, durante 2 épocas, con una tasa de aprendizaje de 2e-5 y un tamaño de lote de 16. Todo el proceso se ejecutó en una única GPU de 24 GB en aproximadamente 16 minutos, lo que da una idea de la ligereza del ajuste.

No se documentan innovaciones arquitectónicas propias: la contribución es el corpus de alineación y el ajuste fino sobre una base ya existente. El corpus paralelo no se redistribuye por motivos de derechos de autor; solo se publican los pesos. La model card no detalla la composición exacta del dataset más allá de indicar que los pares provienen de material de entrenamiento y que la evaluación usa artículos de noticias y ensayos aislados temporalmente (time-isolated) para evitar fugas.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (retrieval) entre zhuang y chino.
- Recuperación cross-lingual: dada una consulta en zhuang, recuperar frases o pasajes relevantes en un corpus chino.
- Similitud semántica como señal auxiliar de calidad al auditar traducciones zhuang-chino.
- Codificación de frases individuales en vectores, apta para indexación y búsqueda por similitud.
- Compatibilidad con el pipeline `sentence-similarity` de sentence-transformers y con text-embeddings-inference.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: carece de cabeza de lenguaje.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento.

## Casos de uso

- Recuperación de documentos en zhuang: indexar un corpus propio de textos en zhuang y permitir búsquedas semánticas en chino (o viceversa), usando el modelo para codificar consultas y pasajes. Es el escenario para el que fue entrenado y donde el Recall@10 del 68,4 % resulta directamente aplicable.
- Construcción de memorias de traducción bilingües: dada una frase en zhuang, recuperar del corpus las frases chinas alineadas más similares para revisión humana o como referencia en flujos de traducción asistida.
- Auditoría de calidad de traducciones: comparar el embedding de una traducción candidata con el de la referencia en el otro idioma y usar la similitud coseno como señal auxiliar para detectar desviaciones semánticas.
- Búsqueda en archivos periodísticos o etnográficos: digitalización de publicaciones en zhuang y creación de un índice vectorial consultable en chino, aprovechando que el modelo maneja ambos idiomas en el mismo espacio.
- Investigación en recuperación cross-lingual para lenguas de muy bajos recursos: el modelo sirve como línea base reproducible y como ejemplo de ajuste eficiente (16 minutos, una GPU) sobre un corpus paralelo pequeño.
- Deduplicación y agrupación semántica de frases en zhuang: agrupar variantes o frases equivalentes dentro de un corpus monolingüe mediante clustering sobre los embeddings.
- Filtrado de corpus paralelos: puntuar pares candidatos zhuang-chino por similitud semántica para descartar alineaciones de baja calidad antes de entrenar otros modelos.

## Benchmarks y rendimiento

Protocolo del autor: 152 consultas en zhuang sobre un pool de 5.152 frases chinas (152 positivos de 7 artículos aislados temporalmente más 5.000 frases distractoras del material de entrenamiento). Hit@k estricto, una sola ejecución.

| Modelo | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| BGE-M3 (zero-shot) | 0,0 | 1,3 | 1,3 | 0,0067 |
| Qwen3-Embedding-0.6B (zero-shot) | 0,0 | 0,7 | 0,7 | 0,0063 |
| Qwen3-Embedding-0.6B (instruct, zero-shot) | 0,0 | 1,3 | 2,6 | 0,0088 |
| ZhuangLLM-embedding (este modelo) | 50,7 | 62,5 | 68,4 | 0,564 |

Comprobación de sanidad sobre el conjunto de entrenamiento: R@10 = 96,0 % (no es una cifra de generalización). La reverificación de los pesos publicados en una única ejecución sobre CPU con el mismo protocolo da R@1 0,507 / R@5 0,625 / R@10 0,684 / MRR 0,561, coherente con la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1,2 GB de pesos más overhead de activaciones; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: no requiere GPU de gama alta; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El autor entrenó en una única GPU de 24 GB.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con al menos 4 GB de VRAM; también puede ejecutarse en CPU (la reverificación se hizo en CPU).
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (el repo está marcado como `endpoints_compatible`), y cualquier framework que cargue safetensors y soporte modelos de embeddings.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | R@10 (zhuang→chino) | Licencia |
|---|---|---|---|---|---|
| ZhuangLLM-embedding | 595,8 M | zha, zh | no disponible | 68,4 | Apache-2.0 |
| Qwen3-Embedding-0.6B | 595,8 M | multilingüe (incluye zh) | no disponible | 0,7 (zero-shot) | Apache-2.0 |
| BGE-M3 | no disponible | multilingüe | no disponible | 1,3 (zero-shot) | MIT |

La comparación es directa porque los tres modelos se evaluaron con el mismo protocolo. La diferencia clave no es de tamaño ni de arquitectura, sino de cobertura idiomática: los modelos generalistas no han visto zhuang de forma significativa y fallan en la recuperación, mientras que el ajuste específico sobre 14.294 pares eleva el Recall@10 a 68,4 %. Frente a Qwen3-Embedding-0.6B, este modelo conserva el mismo tamaño y licencia, pero pierde la cobertura multilingüe amplia a cambio de especializarse en el par zhuang-chino.

## Limitaciones y advertencias

- No tiene capacidad de generación: carece de cabeza de lenguaje y solo devuelve vectores, nunca texto.
- Evaluación de dominio específico y a pequeña escala: 152 consultas, una sola ejecución y un único dominio (noticias y ensayos). Las cifras son in-domain y no deben interpretarse como calidad general de recuperación.
- Inútil sin un corpus en zhuang: si no hay texto en zhuang que buscar, el modelo no aporta nada.
- No es un potenciador de traducción: en la prueba end-to-end del autor, inyectar referencias recuperadas no mejoró un traductor de 9B ya ajustado (y fue significativamente negativo en subconjuntos de vecinos cercanos). Es un artefacto de recuperación y análisis, no una mejora directa de traducción automática.
- La ortografía del zhuang varía (Vahcuengh estándar frente a variantes locales); el rendimiento con grafías no estándar no se ha probado.
- El corpus paralelo de entrenamiento no se redistribuye por derechos de autor, lo que limita la reproducibilidad del ajuste.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3-Embedding-0.6B puede heredar sesgos de su corpus base, no evaluados para zhuang.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero sí puede producir similitudes engañosas fuera del dominio evaluado.
- Licencia Apache-2.0, heredada del modelo base, permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/e3chovivi/ZhuangLLM-embedding
- Repositorio del proyecto: https://github.com/e3chovivi/ZhuangLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
