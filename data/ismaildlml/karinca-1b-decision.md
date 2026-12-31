# ismaildlml/Karinca-1B-Decision

## Resumen

Karınca-1B-Decision es un modelo de decisión en turco desarrollado por el usuario ismaildlml sobre el encoder BILGEM-AI/Bilge-embedding-1B de TÜBİTAK BİLGEM. No es un modelo generativo: resuelve preguntas de opción múltiple, decisiones binarias y tareas de puntuación devolviendo la opción más probable en un único forward pass, en lugar de generar texto libre.

La innovación principal es un mecanismo de *layer mixing* que, a partir de la representación de la pregunta en la última capa, aprende mediante dos proyecciones cuánto contribuye cada una de las 16 capas del encoder a la puntuación de cada opción. Sobre el encoder se aplica un único adaptador LoRA (rank 8, alpha 16) en `q_proj` y `v_proj` de todas las capas, más una cabeza de scoring MLP de dos capas.

Es relevante ahora porque propone una alternativa ligera (1B parámetros, 2,47 GiB de pico en BF16 sobre una NVIDIA L4, ~31 ms por pregunta) a los LLM generativos para tareas de clasificación y decisión en turco, con una ventana de 4.096 tokens por pregunta y un benchmark propio de 30.414 preguntas en el que alcanza un 53,38 % de precisión global. El modelo tiene 19 descargas y fue publicado el 22 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (16 capas, hidden size 2.048) con LoRA y cabeza de scoring MLP |
| Parámetros totales | 1B (modelo base Bilge-embedding-1B); LoRA rank 8, alpha 16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens codificados por secuencia |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | No disponible (el repo contiene `karinca.py` y `config.json`; los pesos de BILGE se descargan por separado) |

## Arquitectura y entrenamiento

El modelo parte del encoder Bilge-embedding-1B (16 capas Transformer, hidden size 2.048). Sobre él se entrena un LoRA único con rank 8 y alpha 16 aplicado a `q_proj` y `v_proj` en todas las capas, y una cabeza de scoring con la secuencia `LayerNorm → Linear(2048, 128) → GELU → Dropout(0.1) → Linear(128, 1)`. La innovación es el *layer mixing*: para cada opción se calcula el mean pooling de sus tokens en cada una de las 16 capas (excluyendo separadores); la representación de la pregunta en la última capa pasa por `LayerNorm → Linear(2048, 32) → GELU` y dos proyecciones separadas generan los pesos α (softmax) de las 16 capas y el ratio de mezcla g (sigmoid), compartidos por todas las opciones de una misma pregunta. La combinación final usa normalización L2 de la última capa: `m[i] = Σ_l α[l] · normalize_L2(h[i,l])`, `v[i] = (1 − g) · h[i,16] + g · ‖h[i,16]‖₂ · m[i]`, `z[i] = MLP(v[i])`.

Los datos de entrenamiento cubren tres bloques: niyet y comprensión de texto con MASSIVE turco, NLI-TR y Turkish SQuAD v2; razonamiento con GSM8K-TR, ARC-TR (splits de train) y preguntas de exámenes turcos (YKS/LOP); y puntuación con reseñas de producto de SentiTurca y ejemplos sintéticos que preguntan cuántos criterios cumple una respuesta. No se indica el número total de tokens ni si se usó RLHF o DPO. El modelo no genera texto: puntúa opciones.

## Capacidades

- Resolución de preguntas de opción múltiple (`kind="choice"`) con etiquetas A, B, C… o etiquetas personalizadas mediante `keys`.
- Decisiones binarias verdadero/falso (`kind="noul"`), con el orden correcto/incorrecto en `choices`.
- Tareas de puntuación o ranking (`kind="score"`) con descripciones ordenadas de menor a mayor nivel.
- Procesamiento conjunto de todas las opciones de una pregunta en un solo forward pass (codificación compartida).
- Comprensión de intención, NLI, lectura comprensiva, aritmética básica (GSM8K-TR) y preguntas de ciencias (ARC-TR) en turco.
- Análisis de sentimiento y evaluación de criterios sobre reseñas de producto.
- Salida estructurada: `answer` (texto elegido), `index` (posición desde 0) y `probabilities` (en el orden de entrada); un indicador `cut` avisa si alguna secuencia alcanzó el límite de 4.096 tokens.
- No soporta generación de texto libre, tool calling, agentes ni visión.

## Casos de uso

- Enrutamiento de peticiones de soporte al cliente: clasificar mensajes de clientes turcos en categorías (seguimiento de envío, cancelación, cambio de dirección) con un único forward pass de ~31 ms por pregunta, lo que permite procesar ~48 preguntas por segundo en la L4 sin generación de texto.
- Moderación y filtrado de contenidos: decisiones binarias (`kind="noul"`) sobre si un texto cumple o infringe una política, aprovechando el coste de memoria bajo (2,47 GiB en BF16).
- Análisis de sentimiento y evaluación automática de respuestas: ranking de descripciones con `kind="score"` sobre reseñas o sobre criterios de calidad de una respuesta, usando los modelos entrenados con SentiTurca y datos sintéticos.
- Clasificación de intención en asistentes conversacionales turcos: sustituir o complementar el router de intenciones con un modelo entrenado sobre MASSIVE turco, manteniendo baja latencia en CPU/GPU modesta.
- Evaluación educativa: corrección automática de preguntas tipo test de exámenes turcos (YKS/LOP, ARC-TR) devolviendo la opción más probable y sus probabilidades por opción.
- Inferencia de relaciones textuales: usar las comprobaciones de NLI (NLI-TR) para validar si una afirmación se sigue de un contexto, como paso previo en pipelines RAG.
- Puntuación de calidad en pipelines de datos: filtrar pares pregunta-respuesta o filtrar respuestas que cumplan un listado de criterios antes de alimentar un modelo generativo.

## Benchmarks y rendimiento

| Test | Preguntas | Decision | Hybrid |
|---|---:|---:|---:|
| HakemBench | 4.275 | 52,87 % | 53,71 % |
| Turkish Decision Benchmark | 19.861 | 57,11 % | 58,39 % |
| TurkReason | 5.107 | 43,18 % | 49,03 % |
| ARC-TR Challenge | 1.171 | 36,55 % | 38,17 % |
| **Precisión global** | 30.414 | **53,38 %** | **55,38 %** |
| Media de los cuatro tests | — | 47,43 % | 49,83 % |

| Medición | Decision | Hybrid |
|---|---:|---:|
| Una pregunta, mediana (ms) | 31,42 | 160,87 |
| Una pregunta, percentil 95 (ms) | 33,38 | 217,63 |
| Lotes de ocho, preguntas/s | 48,67 | 7,89 |
| Pico de memoria GPU (GiB) | 2,47 | 2,65 |

La precisión se calcula como acierto de la opción de mayor probabilidad. En el score global cada pregunta pesa igual; en la última fila, cada test pesa igual. Las mediciones se hicieron en una NVIDIA L4 con BF16, 24 preguntas por test, con tokenización incluida en el tiempo y excluyendo la carga y el warm-up; la memoria proviene de `max_memory_allocated()` de PyTorch. El autor indica que algunos de estos benchmarks se usaron durante el desarrollo.

## Requisitos de hardware

- VRAM pico registrada: 2,47 GiB en BF16 para Karinca-1B-Decision y 2,65 GiB para la variante Hybrid, sobre NVIDIA L4.
- El modelo base tiene 1B parámetros (encoder de 16 capas, hidden 2.048), por lo que cabe en cualquier GPU de consumo con al menos 4 GB de VRAM; no se han publicado pruebas en GPU concretas de consumo.
- GPU utilizada en las mediciones: NVIDIA L4. No hay datos publicados para A100, H100 ni RTX 4090.
- Despliegue: código de inferencia propio del repo (`karinca.py`), con `torch`, `transformers==5.24.1`, `huggingface_hub==1.33.0` y `safetensors`. No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Requiere un cuenta de Hugging Face con acceso a BILGE, que se descarga en el primer uso junto con código de modelo propio de BILGE.
- Latencia y throughput: mediana de 31,42 ms y P95 de 33,38 ms por pregunta; 48,67 preguntas/s en lotes de ocho (variante Decision).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karınca-1B-Decision | 1B (encoder + LoRA) | 4.096 tokens | 53,38 % global | bilge-community-1.0 | HF (acceso a BILGE) |
| Karınca-1B-Decision-Hybrid | 1B (encoder + LoRA + rotación de opciones) | 4.096 tokens | 55,38 % global | bilge-community-1.0 | HF (acceso a BILGE) |
| BILGE-AI/Bilge-embedding-1B | 1B (encoder) | No disponible | No disponible (embedding, no decision) | Bilge Community 1.0 | HF (acceso restringido) |

No se dispone de datos de otros modelos de decisión turcos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre turco; no hay soporte documentado para otros idiomas.
- No genera texto: no sirve para tareas generativas, resúmenes, agentes, tool calling ni diálogo abierto.
- Ventana estricta de 4.096 tokens por secuencia; si se supera en alguna opción, se marca con `cut=True` y la decisión puede verse degradada.
- Las puntuaciones de benchmark son moderadas (36,55 % en ARC-TR Challenge, 43,18 % en TurkReason), por lo que está lejos de niveles de fiabilidad aptos para decisiones críticas sin revisión humana.
- No se han publicado tipos de cuantización, así que no hay datos de calidad tras cuantizar ni de ejecución en CPU.
- Restricción de licencia: bilge-community-1.0; debe consultarse https://bilge.gov.tr/license antes de uso comercial, ya que las condiciones no se detallan en la información disponible.
- Requiere acceso autenticado a BILGE (weight gating) y ejecuta código de modelo propio tanto de Karınca como de BILGE, lo que implica revisar su seguridad en producción.
- El repo de Karınca no incluye los pesos de BILGE; el paquete depende de una descarga adicional en el primer arranque.
- Los `config.json` del repo incluyen metadatos del cargador de Karınca y cuentan como descarga del modelo.
- No hay información sobre sesgos, alucinación (el modelo puntúa opciones y no puede inventar texto libre), consumo energético ni soporte comunitario (0 likes, 19 descargas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Karinca-1B-Decision
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Variante Hybrid: https://huggingface.co/ismaildlml/Karinca-1B-Decision-Hybrid
- Colección Karınca: https://huggingface.co/collections/ismaildlml/karinca-turkce-karar-modelleri-6b2a84d8372f9f5511da1e84
- Licencia: https://bilge.gov.tr/license
- Artículo del autor: https://ismail-konak.com/writing/bilgeden-karincaya/
- Benchmarks y datasets: https://huggingface.co/datasets/ufakai/HakemBench, https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark, https://huggingface.co/datasets/umutcaned/turkreason, https://huggingface.co/datasets/malhajar/arc-tr
- Datasets de entrenamiento: https://huggingface.co/datasets/mteb/amazon_massive_intent, https://huggingface.co/datasets/boun-tabi/nli_tr, https://huggingface.co/datasets/hayriyigit/squad_v2-tr, https://huggingface.co/datasets/malhajar/gsm8k-tr, https://huggingface.co/datasets/erayyapagci/ykslop-preview, https://huggingface.co/datasets/turkish-nlp-suite/SentiTurca
