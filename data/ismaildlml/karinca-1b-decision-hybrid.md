# ismaildlml/Karinca-1B-Decision-Hybrid

## Resumen

Karinca-1B-Decision-Hybrid es un modelo de decisión para turco desarrollado por el usuario ismaildlml sobre el encoder BILGEM-AI/Bilge-embedding-1B (TÜBİTAK BİLGEM). Resuelve tareas de clasificación de opción múltiple en turco —intención, inferencia de lenguaje natural y razonamiento— mediante un esquema híbrido que combina dos estrategias de puntuación: una conjunta (*joint*), que codifica pregunta, contexto y todas las opciones en una sola secuencia, y otra independiente, que evalúa cada opción por separado con su propia secuencia.

Un router entrenado ad hoc pondera dinámicamente ambos puntuadores por pregunta, generando una probabilidad final combinada. Está pensado para enrutamiento de modelos, selección de intención en asistentes conversacionales y filtrado de candidatos en pipelines turcos.

El modelo tiene 1B de parámetros en su base (16 capas Transformer, hidden size 2.048), ventana de 4.096 tokens y dos adaptadores LoRA de rango 8 sobre `q_proj` y `v_proj`. Su relevancia actual reside en que demuestra que un encoder mediano con adaptadores ligeros y un router de 75 features puede superar a un clasificador clásico de opción múltiple en benchmarks turcos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: Bilge-embedding-1B, 16 capas, hidden size 2.048) + dos adaptadores LoRA + cabeza de scoring + router MLP |
| Parámetros totales | 1B (base) + adaptadores LoRA (rank 8, alpha 16 sobre `q_proj` y `v_proj`) + cabeza de scoring (2048→128→1) + router (75→64→1) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens por secuencia codificada |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | bilge-community-1.0 (licencia comunitaria BİLGE; ver https://bilge.gov.tr/license) |
| Formato de pesos | safetensors (según dependencias declaradas en la model card) |

## Arquitectura y entrenamiento

La base es el encoder Bilge-embedding-1B de TÜBİTAK BİLGEM con 16 capas Transformer y dimensión oculta 2.048. Sobre él se añaden dos adaptadores LoRA independientes (rank 8, alpha 16) aplicados a `q_proj` y `v_proj` en todas las capas, más una cabeza de scoring `LayerNorm → Linear(2048, 128) → GELU → Dropout(0.1) → Linear(128, 1)`. El modelo *Joint* codifica pregunta, contexto y todas las opciones en una única secuencia y aplica mean pooling sobre los tokens de cada opción. El modelo *Independent* construye una secuencia pregunta–opción–contexto por cada alternativa y hace mean pooling sobre todos los tokens no-padding. Ambos aplican softmax sobre las opciones.

El router recibe 75 características derivadas de las predicciones originales y del encoder Joint: dos proyecciones `LayerNorm → Linear(2048, 32) → GELU` para pregunta y contexto (64 dims), estadísticos de cada modelo (máximo, diferencia top-1/top-2 y entropía: 6 dims), acuerdo entre modelos y número de opciones / 10 (2 dims) y one-hot del tipo de tarea (3 dims). Un MLP `Linear(75, 64) → GELU → Linear(64, 1) → Sigmoid` produce un peso `w` por pregunta, y la probabilidad final es `p = w · mean(p_joint_aligned) + (1 − w) · p_independent`. En tareas `choice`, el modelo Joint aplica *option rotation*: puntúa hasta cinco permutaciones cíclicas de las opciones, realinea las probabilidades al orden original y las promedia.

Los datos de entrenamiento provienen de MASSIVE Türkçe, NLI-TR y Turkish SQuAD v2 (intención y comprensión), GSM8K-TR, ARC-TR y preguntas de exámenes turcos (razonamiento), además de ejemplos de interpretación de tablas, lógica y escenarios cotidianos para el router. El split de test de ARC-Challenge se reservó para evaluación. No se detalla el número total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de opción múltiple en turco con tres modos: `choice` (etiquetas A/B/C o personalizadas), `noul` (do/don't, p. ej. `["Evet", "Hayır"]`) y `score` (escenarios ordenados de menor a mayor satisfacción).
- Salida con `answer`, `index` y `probabilities` en el orden original de entrada.
- Indicador `cut=True` cuando alguna secuencia alcanza el límite de 4.096 tokens.
- Enrutamiento interno automático entre dos puntuadores (Joint e Independent) por pregunta.
- *Option rotation* en modo `choice` para mitigar sesgo de posición.
- No soporta tool calling, function calling, agentes, visión, audio ni generación libre de texto: es un clasificador discriminativo.

## Casos de uso

- Enrutamiento de intención en asistentes conversacionales: el modelo recibe el estado del diálogo y una lista de intenciones candidatas, y devuelve costes normalizados para elegir la intención, aprovechando el modo `choice`.
- Atención al cliente con clasificación de peticiones: la entrada típica ("kargom üç gündür aynı yerde...") se clasifica entre `"Kargo takibi"`, `"Sipariş iptali"`, `"Adres değişikliği"` y similares en una sola llamada.
- Selección de modelo en pipelines LLM: usar Karinca para escoger entre modelos candidatos según la petición del usuario (el README lo etiqueta explícitamente como `model-routing`), reduciendo el coste de invocar el LLM grande en todos los casos.
- Evaluación de NLI y coherencia en turco: dado un par premisa/hipótesis y las opciones `["Doğru", "Yanlış", "Belirsiz"]`, sirve para filtrar pares en datasets de entrenamiento o validación.
- Preguntas factuales con opciones cerradas (exámenes, QA de opción múltiple): en modo `choice` con `keys` personalizadas se obtiene la respuesta seleccionada y las probabilidades por opción.
- Reranking de respuestas generadas por un LLM: dado un estado y varias respuestas candidatas, usar el modo `score` para ordenar de menor a mayor adecuación y elegir la top-1.
- Trazado de la decisión para auditoría: el router produce un peso `w` por pregunta que se puede registrar para analizar cuándo prima el modelo Joint y cuándo el Independent.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (modo Hybrid con *option rotation* activado; las métricas de la columna Decision corresponden al modelo no híbrido):

| Test | Preguntas | Decision | Hybrid |
|---|---:|---:|---:|
| HakemBench | 4.275 | 52,87 % | 53,71 % |
| Turkish Decision Benchmark | 19.861 | 57,11 % | 58,39 % |
| TurkReason | 5.107 | 43,18 % | 49,03 % |
| ARC-TR Challenge | 1.171 | 36,55 % | 38,17 % |
| **Precisión global** | 30.414 | 53,38 % | 55,38 % |
| Media aritmética de los cuatro tests | — | 47,43 % | 49,83 % |

Métricas de velocidad y memoria (según el autor):

| Medición | Decision | Hybrid |
|---|---:|---:|
| Una pregunta, mediana (ms) | 31,42 | 160,87 |
| Una pregunta, percentil 95 (ms) | 33,38 | 217,63 |
| Lotes de 8, preguntas/s | 48,67 | 7,89 |
| Pico de memoria GPU por pregunta (GiB) | 2,47 | 2,65 |

Nota: los benchmarks se usaron durante el desarrollo del modelo, por lo que las cifras pueden estar algo optimistas.

## Requisitos de hardware

- VRAM estimada: ~2,5 GiB de pico por pregunta (según la propia model card, 2,47 GiB en Decision y 2,65 GiB en Hybrid).
- GPU recomendadas: cualquier GPU con ≥4 GiB de VRAM es suficiente; GPUs de referencia del autor no especificadas. Compatible con tarjetas consumer tipo RTX 3050/4060 en adelante; también RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: sí, con cuantización en fp16/bf16 cabe en tarjetas de 4 GiB (los pesos de 1B suponen ~2 GiB más estados de inferencia).
- Opciones de despliegue: el README indica `torch`, `transformers==5.24.1`, `huggingface_hub==1.33.0` y `safetensors`, con un cargador propio (`karinca.py`) distribuido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia: mediana 31,42 ms (Decision) / 160,87 ms (Hybrid); p95 33,38 ms / 217,63 ms; throughput 48,67 preguntas/s (Decision) y 7,89 preguntas/s (Hybrid) en lotes de 8. No se especifica la GPU usada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor frente a modelos de la misma categoría (clasificadores turcos de opción múltiple sobre encoders de 1B). Las únicas cifras comparables son las del modelo Decision no híbrido, del mismo autor, ya recogidas arriba.

| Modelo | Parámetros | Contexto | Precisión global (30.414 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karinca-1B-Decision | 1B + LoRA | 4.096 | 53,38 % | bilge-community-1.0 | Hugging Face (repositorio del autor) |
| Karinca-1B-Decision-Hybrid | 1B + LoRA + router | 4.096 | 55,38 % | bilge-community-1.0 | Hugging Face (repositorio del autor) |
| Bilge-embedding-1B (base) | 1B | 4.096 | no disponible como clasificador | bilge-community-1.0 | Requiere cuenta con acceso aprobado |

## Limitaciones y advertencias

- Solo turco (`tr`): no está entrenado ni evaluado para otros idiomas.
- Es un clasificador discriminativo: no genera texto ni responde con formato libre; el uso fuera de `choice`/`noul`/`score` no es válido.
- Sesgo potencial de posición mitigado con *option rotation*, pero no eliminado; el autor reconoce que las métricas usables para desarrollo pueden estar sesgadas al alza.
- Riesgo de alucinación no aplica como tal, pero sí de clasificaciones erróneas con confianza alta en dominios fuera de los datasets de entrenamiento (MASSIVE, NLI-TR, SQuAD v2, GSM8K-TR, ARC-TR, exámenes YKS).
- La licencia es `bilge-community-1.0` con enlace a https://bilge.gov.tr/license: es una licencia comunitaria con condiciones propias; hay que revisar sus términos antes de uso comercial. Además, el acceso a la base BILGE requiere una cuenta Hugging Face aprobada.
- El repositorio ocupa 0.0 GB declarados: los pesos no están incluidos en este repo, sino que la primera ejecución descarga la base BILGE desde Hugging Face. La ejecución requiere acceso aprobado a ese modelo.
- Requiere código personalizado (`karinca.py`) y versiones concretas de `transformers` (5.24.1) y `huggingface_hub` (1.33.0); no es un pipeline estándar de `transformers`.
- El modo Hybrid cuesta ~5x más en latencia que Decision (160 vs 31 ms por pregunta) y ~6x menos throughput, lo que debe sopesarse frente a la mejora de ~2 puntos porcentuales en precisión.
- El modelo no está cuantizado en el repositorio; no se documenta soporte para GGUF/vLLM/llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Karinca-1B-Decision-Hybrid
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Colección Karınca (modelos de decisión en turco): https://huggingface.co/collections/ismaildlml/karinca-turkce-karar-modelleri-6b2a84d8372f9f5511da1e84
- Versión Decision no híbrida: https://huggingface.co/ismaildlml/Karinca-1B-Decision
- Artículo del autor sobre el desarrollo: https://ismail-konak.com/writing/bilgeden-karincaya/
- Licencia BİLGE: https://bilge.gov.tr/license
- Dataset MASSIVE Türkçe: https://huggingface.co/datasets/mteb/amazon_massive_intent
- Dataset NLI-TR: https://huggingface.co/datasets/boun-tabi/nli_tr
- Dataset Turkish SQuAD v2: https://huggingface.co/datasets/hayriyigit/squad_v2-tr
- Dataset GSM8K-TR: https://huggingface.co/datasets/malhajar/gsm8k-tr
- Dataset ARC-TR: https://huggingface.co/datasets/malhajar/arc-tr
- Dataset de exámenes turcos: https://huggingface.co/datasets/erayyapagci/ykslop-preview
- Benchmark HakemBench: https://huggingface.co/datasets/ufakai/HakemBench
- Benchmark Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Benchmark TurkReason: https://huggingface.co/datasets/umutcaned/turkreason
