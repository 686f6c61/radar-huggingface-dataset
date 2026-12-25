# ismaildlml/Karinca-1B-Decision-Hybrid

## Resumen

Karınca-1B-Decision-Hybrid es un modelo de decisión en turco desarrollado por el usuario ismaildlml sobre BILGEM-AI/Bilge-embedding-1B, el encoder de TÜBİTAK BİLGEM de 16 capas Transformer con hidden size 2.048. No es un modelo generativo: está especializado en tareas de opción múltiple (intención, NLI, elección de respuesta, puntuación de candidatos) y devuelve una distribución de probabilidad sobre un conjunto de opciones dado.

Su particularidad es la combinación de dos estrategias de puntuación en paralelo: una cabeza "Joint", que evalúa pregunta, contexto y todas las opciones en una misma secuencia, y una cabeza "Independent", que puntúa cada opción con su propia secuencia. Un router entrenado (MLP supervisado) estima un peso por pregunta para mezclar ambas salidas, y en tareas de tipo `choice` se aplica rotación de opciones para reducir el sesgo de posición. El resultado es una mejora sistemática sobre la variante Decision: 55,38 % de exactitud global frente a 53,38 % en 30.414 preguntas.

Es relevante ahora porque ataca un nicho poco cubierto por los LLM generativos: el enrutamiento y la clasificación determinista en turco con coste de inferencia muy bajo (2,65 GiB de VRAM en BF16 y 160,87 ms de mediana por pregunta en una NVIDIA L4), sin necesidad de decodificar texto. El repositorio tiene 11 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (base Bilge-embedding-1B): 16 capas, hidden size 2.048, con dos cabezas de scoring y un router MLP |
| Parámetros totales | no disponible (el modelo base se denomina 1B; los adaptadores LoRA y las cabezas no se detallan) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens por secuencia codificada |
| Tipos de cuantización | no disponible (las mediciones publicadas usan BF16) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (enlace: https://bilge.gov.tr/license) |
| Formato de pesos | safetensors; incluye `karinca.py`, `config.json` con metadatos del cargador y código de modelo personalizado de BİLGE |

Detalles de los adaptadores y cabezas:

| Componente | Especificación |
|---|---|
| LoRA | Dos adaptadores independientes (Joint e Independent), en todas las capas sobre `q_proj` y `v_proj`, rank 8, alpha 16 |
| Scoring head | `LayerNorm → Linear(2048, 128) → GELU → Dropout(0.1) → Linear(128, 1)` |
| Router | Entrada de 75 características → `Linear(75, 64) → GELU → Linear(64, 1) → Sigmoid` |
| Tamaño del repositorio | 0.0 GB (los pesos se descargan desde el modelo base, que requiere acceso autorizado) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-embedding-1B de TÜBİTAK BİLGEM y le añade dos adaptadores LoRA y dos cabezas de clasificación. La cabeza Joint construye una única secuencia con pregunta, contexto y todas las opciones y aplica mean pooling sobre los tokens de cada opción en la capa final. La cabeza Independent construye una secuencia pregunta–opción–contexto por cada opción y promedia todos los tokens no padding. Ambas aplican softmax sobre las opciones.

El router recibe 75 características: 32 extraídas de la pregunta y 32 del contexto mediante `LayerNorm → Linear(2048, 32) → GELU`, 3 características por modelo (máxima probabilidad, diferencia entre las dos primeras y entropía), un indicador de coincidencia entre modelos, el número de opciones dividido entre 10 y un one-hot del tipo de tarea. Su salida es un peso `w` por pregunta que combina las dos distribuciones: `p = w · mean(p_joint_aligned) + (1 − w) · p_independent`. En tareas `choice` se puntúan hasta cinco rotaciones cíclicas de las opciones con la cabeza Joint y se realinean antes de promediar; en `noul` y `score` el orden es fijo.

Los datos de entrenamiento combinan MASSIVE turco, NLI-TR y SQuAD v2 turco para intención y comprensión; GSM8K-TR, ARC-TR y preguntas de exámenes turcos para razonamiento; además de ejemplos de interpretación de tablas, lógica y escenarios cotidianos para el router. De ARC-TR se usaron los splits de entrenamiento para ajustar y ARC-Challenge como test. No se documenta un proceso de RLHF ni DPO: es un modelo de fine-tuning supervisado con adaptadores LoRA.

## Capacidades

- Selección de opción múltiple sobre un conjunto de candidatos (`kind="choice"`), con etiquetas A, B, C… o etiquetas personalizadas mediante `keys`.
- Decisión binaria o de sí/no con `kind="noul"`, donde el orden de opciones es `["Evet", "Hayır"]` o equivalente.
- Puntuación ordinal de explicaciones con `kind="score"`, ordenadas de menor a mayor nivel.
- Comprensión de intención y texto en turco (entrenado con MASSIVE, NLI-TR y SQuAD v2 turco).
- Razonamiento elemental de matemáticas y ciencias en turco (GSM8K-TR, ARC-TR).
- Enrutamiento de modelo: el router interno decide la mezcla de estrategias de puntuación.
- Salida estructurada con `answer`, `index`, `probabilities` (conservando el orden de entrada) y marca `cut` cuando alguna secuencia alcanza el límite de 4.096 tokens.
- No soporta generación de texto libre, tool calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de peticiones a modelos especializados: dada una consulta del usuario y un catálogo de modelos o habilidades, el modelo elige la opción más probable; su coste de 2,65 GiB y 160,87 ms de mediana lo hace viable como primera etapa en una pasarela de inferencia.
- Clasificación de peticiones de atención al cliente: por ejemplo, distinguir entre "Kargo takibi", "Sipariş iptali" y "Adres değişikliği" a partir del texto del cliente, tal y como muestra el ejemplo de la model card.
- Filtrado de contenido y moderación binaria con `kind="noul"`, donde la elección entre "Evet" y "Hayır" se obtiene directamente de las probabilidades.
- Evaluación automática de respuestas en sistemas educativos turcos: dado un enunciado de ciencia o matemáticas y varias respuestas candidatas, el modelo puntúa cada opción usando ARC-TR y GSM8K-TR como dominio de entrenamiento documentado.
- Puntuación de relevancia en búsqueda y recuperación: como `multiple-choice` encoder, puede ordenar pasajes o respuestas candidatas respecto a una pregunta, con `kind="score"` para ordenaciones ordinales.
- Triaje de tickets o correos: asignar etiquetas categóricas predefinidas a mensajes entrantes con desambiguación entre opciones, aprovechando la rotación de opciones para reducir el sesgo de orden.
- Validación dentro de pipelines de decisión con salida auditable: las `probabilities` devueltas permiten aplicar umbrales de confianza y derivar a revisión humana cuando la confianza es baja.

## Benchmarks y rendimiento

| Test | Preguntas | Decision | Hybrid |
|---|---:|---:|---:|
| HakemBench | 4.275 | 52,87 % | 53,71 % |
| Turkish Decision Benchmark | 19.861 | 57,11 % | 58,39 % |
| TurkReason | 5.107 | 43,18 % | 49,03 % |
| ARC-TR Challenge | 1.171 | 36,55 % | 38,17 % |
| Genel doğruluk (global) | 30.414 | 53,38 % | 55,38 % |
| Media igual de los cuatro tests | — | 47,43 % | 49,83 % |

La métrica de exactitud se calcula tomando en cada pregunta la opción con mayor probabilidad. En Hybrid la rotación de opciones está activada. Los resultados previos de los benchmarks se usaron durante el desarrollo del modelo, por lo que las cifras no son una evaluación estrictamente ciega.

Rendimiento medido en NVIDIA L4 con BF16, 24 preguntas por test, incluyendo tokenización y, en Hybrid, los cambios de adaptador y la rotación:

| Medición | Decision | Hybrid |
|---|---:|---:|
| Mediana por pregunta (ms) | 31,42 | 160,87 |
| Percentil 95 por pregunta (ms) | 33,38 | 217,63 |
| Grupos de ocho, preguntas/s | 48,67 | 7,89 |
| Pico de memoria GPU por pregunta (GiB) | 2,47 | 2,65 |

La función `decide()` del repositorio procesa una sola pregunta cada vez; estas cifras corresponden al código de benchmark del autor.

## Requisitos de hardware

- Memoria GPU: pico de 2,65 GiB en BF16 para Hybrid (2,47 GiB para Decision) en las mediciones del autor sobre NVIDIA L4.
- Cabe sin dificultad en GPU de consumo: cualquier tarjeta con al menos 4 GiB de VRAM libre en BF16, por ejemplo RTX 3060, RTX 4060, RTX 3070 o superiores.
- GPU de datacenter probada: NVIDIA L4. No hay mediciones publicadas en A100, H100 ni RTX 4090.
- Despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es la clase `Karinca` del propio repositorio (`karinca.py`) con `transformers==5.24.1`, `huggingface_hub==1.33.0` y `safetensors`, previa autenticación con `hf auth login`.
- Latencia: 160,87 ms de mediana y 217,63 ms en el percentil 95 por pregunta en Hybrid; 31,42 ms y 33,38 ms respectivamente en Decision.
- Throughput: 7,89 preguntas/s en grupos de ocho para Hybrid; 48,67 preguntas/s para Decision, sobre L4.
- El repositorio no incluye pesos: en la primera ejecución descarga la versión de Bilge-embedding-1B utilizada en el entrenamiento, que requiere una cuenta de Hugging Face con acceso autorizado.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Exactitud publicada | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Karinca-1B-Decision-Hybrid | Encoder con dos cabezas y router | 4.096 tokens | 55,38 % global en 30.414 preguntas | bilge-community-1.0 | Hugging Face, acceso al base con autorización |
| Karinca-1B-Decision | Encoder con una estrategia de puntuación | 4.096 tokens | 53,38 % global en 30.414 preguntas | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B | Encoder de embeddings | no disponible | no disponible para tareas de decisión | no disponible | Hugging Face, acceso autorizado |

No se han identificado en la información disponible otros modelos de decisión en turco comparables con resultados medibles. La comparación más directa es frente a la variante Decision del mismo autor, que Hybrid supera en 2,00 puntos de exactitud global a costa de un throughput 6,17 veces menor.

## Limitaciones y advertencias

- Restricción de idioma: el modelo solo está entrenado y etiquetado para turco. No hay garantías de comportamiento en castellano ni en otros idiomas.
- Exactitud moderada: 55,38 % global y 38,17 % en ARC-TR Challenge indican que el modelo comete errores frecuentes; en TurkReason sube a 49,03 %, todavía lejos de un uso autónomo sin supervisión.
- La model card advierte de que los benchmarks se utilizaron durante el desarrollo del modelo, por lo que las cifras pueden estar optimistamente sesgadas.
- Riesgo de sesgo de posición en tareas `noul` y `score`, donde la rotación de opciones no se aplica y el orden de las opciones es fijo.
- Límite de 4.096 tokens por secuencia: en preguntas largas o con muchas opciones la marca `cut` indica que algún tensor se ha truncado, y la decisión puede degradarse.
- Coste de inferencia considerablemente mayor que Decision (160,87 ms frente a 31,42 ms por pregunta), lo que puede ser determinante en servicios de alta concurrencia.
- Licencia bilge-community-1.0 con restricciones propias: no es una licencia permisiva estándar y debe revisarse en https://bilge.gov.tr/license antes de cualquier uso comercial.
- Requiere acceso autorizado al modelo base Bilgem-embedding-1B de TÜBİTAK BİLGEM y ejecuta código personalizado del repo (`karinca.py`) y del modelo base; conviene revisarlo antes de desplegarlo en producción.
- El `config.json` del repositorio contiene metadatos del cargador de Karınca; la model card indica que las peticiones a ese archivo se contabilizan como descargas.
- No incluye salvaguardas de generación al no ser un modelo generativo: su salida es una elección y una distribución de probabilidad, no texto verificable.
- El repositorio tiene 11 descargas y 0 likes, y el tamaño del repo es de 0.0 GB, indicativo de que los pesos no están alojados en él; el autor del modelo no tiene historial de producción documentado en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Karinca-1B-Decision-Hybrid
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Colección Karınca: https://huggingface.co/collections/ismaildlml/karinca-turkce-karar-modelleri-6b2a84d8372f9f5511da1e84
- Versión Decision: https://huggingface.co/ismaildlml/Karinca-1B-Decision
- Dataset MASSIVE turco: https://huggingface.co/datasets/mteb/amazon_massive_intent
- Dataset NLI-TR: https://huggingface.co/datasets/boun-tabi/nli_tr
- Dataset SQuAD v2 turco: https://huggingface.co/datasets/hayriyigit/squad_v2-tr
- Dataset GSM8K-TR: https://huggingface.co/datasets/malhajar/gsm8k-tr
- Dataset ARC-TR: https://huggingface.co/datasets/malhajar/arc-tr
- Dataset de exámenes turcos: https://huggingface.co/datasets/erayyapagci/ykslop-preview
- Benchmark HakemBench: https://huggingface.co/datasets/ufakai/HakemBench
- Benchmark Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Benchmark TurkReason: https://huggingface.co/datasets/umutcaned/turkreason
