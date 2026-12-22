# ismaildlml/Karinca-1B-Decision-Hybrid

## Resumen

Karinca-1B-Decision-Hybrid es un modelo de decisión para turco desarrollado por el usuario ismaildlml sobre el modelo base BILGEM-AI/Bilge-embedding-1B de TÜBİTAK BİLGEM. Su tarea no es la generación de texto libre, sino la selección de opciones (multiple-choice): dado un estado o contexto, una pregunta y un conjunto de opciones, devuelve la opción más probable junto con la distribución de probabilidades.

La innovación principal es un esquema híbrido que combina dos estrategias de puntuación: una "Joint" que evalúa pregunta, contexto y todas las opciones en una sola secuencia, y una "Independent" que puntúa cada opción por separado. Un router entrenado decide, pregunta a pregunta, el peso de cada estrategia en la probabilidad final. Además, en tareas de tipo `choice` aplica rotación de opciones para mitigar el sesgo posicional.

Es relevante porque cubre una necesidad poco atendida en turco: clasificación y enrutamiento de decisiones con contexto largo (4.096 tokens por secuencia) y un coste de inferencia bajo (2,65 GiB de pico en GPU L4 con BF16). Su licencia comunitaria BİLGE y la dependencia de pesos con acceso restringido condicionan su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (16 capas, hidden size 2.048) con dos adaptadores LoRA y cabezas de scoring |
| Parámetros totales | No disponible (el nombre indica 1B, no se detalla el recuento exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens por secuencia codificada |
| Tipos de cuantización | No disponible (el autor solo documenta BF16 en las mediciones) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (otra, con enlace a bilge.gov.tr/license) |
| Formato de pesos | safetensors (según dependencias declaradas: torch, transformers, safetensors) |

Detalles adicionales de arquitectura:

| Componente | Valor |
|---|---|
| LoRA | Dos adaptadores independientes, `q_proj` y `v_proj` en todas las capas, rank 8, alpha 16 |
| Scoring head | LayerNorm → Linear(2048, 128) → GELU → Dropout(0.1) → Linear(128, 1) |
| Router | Linear(75, 64) → GELU → Linear(64, 1) → Sigmoid |
| Combinación | p = w · mean(p_joint_aligned) + (1 − w) · p_independent |

## Arquitectura y entrenamiento

El modelo parte del encoder Bilge-embedding-1B (16 capas Transformer, hidden size 2.048) y añade dos adaptadores LoRA sobre `q_proj` y `v_proj` en todas las capas, más dos cabezas de scoring y un router. La cabeza "Joint" procesa en una misma secuencia la pregunta, el contexto y todas las opciones, y aplica mean pooling sobre los tokens de cada opción en la última capa. La cabeza "Independent" construye una secuencia distinta por cada opción (pregunta–opción–contexto) y promedia todos los tokens no de padding. Ambas aplican softmax sobre las opciones.

El router recibe 75 características: 64 procedentes de proyecciones separadas de pregunta y contexto (LayerNorm → Linear(2048, 32) → GELU), 6 estadísticos por modelo (probabilidad máxima, diferencia entre las dos primeras probabilidades y entropía), 2 indicadores de coincidencia entre modelos y número de opciones, y 3 de tipo de tarea en one-hot. Produce un peso `w` por pregunta. En tareas `choice`, la cabeza Joint puntúa hasta cinco rotaciones cíclicas de las opciones y promedia las probabilidades realineadas; el resto de componentes solo ve el orden original.

Los datos de entrenamiento incluyen MASSIVE Türkçe, NLI-TR y Turkish SQuAD v2 para comprensión de intención y texto; GSM8K-TR, ARC-TR (splits de entrenamiento) y preguntas de exámenes turcos para razonamiento; y ejemplos adicionales de interpretación de tablas, lógica y escenarios cotidianos para el router. El split ARC-Challenge se reservó para evaluación. No se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Selección de opciones en turco: devuelve `answer`, `index` y `probabilities` en el orden de entrada.
- Tres modos de decisión: `choice` (etiquetas A, B, C… o claves personalizadas), `noul` (par correcto/incorrecto, por ejemplo Evet/Hayır) y `score` (opciones ordenadas de menor a mayor).
- Enrutamiento de modelos: el router decide el peso entre las dos estrategias de scoring por pregunta.
- Rotación de opciones en modo `choice` para reducir el sesgo posicional.
- Manejo de contexto largo: hasta 4.096 tokens por secuencia, con aviso `cut=True` cuando alguna secuencia alcanza el límite.
- Comprensión de intención, inferencia de lenguaje natural, respuesta a preguntas y razonamiento matemático y científico en turco, según los conjuntos de datos de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de consultas de atención al cliente: el modelo decide entre categorías como "Kargo takibi", "Sipariş iptali" o "Adres değişikliği" a partir del mensaje del usuario, como muestra el ejemplo de la model card, con 4.096 tokens de contexto para incluir historial.
- Clasificación de intenciones en asistentes conversacionales: el modo `choice` permite mapear cada turno a una intención predefinida y alimentar un pipeline de diálogo.
- Filtrado de contenido y moderación: el modo `noul` (Evet/Hayır) sirve para decidir si un texto cumple una política, con la probabilidad como umbral configurable.
- Evaluación de respuestas en sistemas de QA: el modo `score` ordena explicaciones o respuestas candidatas de menor a mayor calidad, útil para ranking.
- Corrección de exámenes y tests de opción múltiple: el modelo puntúa opciones en preguntas de ciencias y matemáticas (entrenado con ARC-TR y GSM8K-TR), aplicable a plataformas educativas en turco.
- Análisis de tablas y escenarios de lógica: el router se entrenó con ejemplos de interpretación de tablas y lógica, lo que permite usarlo en selección de opciones sobre datos estructurados descritos en texto.
- Preprocesado en pipelines de datos turcos: clasificación por lotes de registros con hasta 4.096 tokens, con un throughput documentado de 7,89 preguntas por segundo en grupos de ocho sobre una NVIDIA L4.

## Benchmarks y rendimiento

Resultados de la model card (precisión calculada tomando la opción de mayor probabilidad; en Hybrid con rotación de opciones activada):

| Test | Preguntas | Decision | Hybrid |
|---|---:|---:|---:|
| HakemBench | 4.275 | 52,87 % | 53,71 % |
| Turkish Decision Benchmark | 19.861 | 57,11 % | 58,39 % |
| TurkReason | 5.107 | 43,18 % | 49,03 % |
| ARC-TR Challenge | 1.171 | 36,55 % | 38,17 % |
| General (30.414 preguntas) | 30.414 | 53,38 % | 55,38 % |
| Media de los cuatro tests | — | 47,43 % | 49,83 % |

Métricas de velocidad y memoria (NVIDIA L4, BF16, 24 preguntas por test, incluyendo tokenización, cambios de adaptador y rotación; sin carga de modelo ni warm-up):

| Medida | Decision | Hybrid |
|---|---:|---:|
| Mediana por pregunta (ms) | 31,42 | 160,87 |
| Percentil 95 por pregunta (ms) | 33,38 | 217,63 |
| Grupos de ocho (preguntas/s) | 48,67 | 7,89 |
| Pico de memoria GPU (GiB) | 2,47 | 2,65 |

No se han publicado resultados de benchmarks comparativos frente a modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2,65 GiB de pico en BF16 para Hybrid (2,47 GiB para Decision), medido con PyTorch `max_memory_allocated()` en NVIDIA L4.
- GPU recomendadas: NVIDIA L4 (medición oficial). Por tamaño, cabe en cualquier GPU con al menos 3-4 GiB de VRAM libre, incluidas RTX 3060, RTX 4060 y RTX 4090; no se han publicado mediciones en estas tarjetas.
- Cabe en GPU de consumo: sí, según el pico de memoria documentado, aunque no hay pruebas publicadas en hardware de consumo.
- Opciones de despliegue: el autor solo documenta inferencia con PyTorch y transformers 5.24.1, huggingface_hub 1.33.0 y safetensors, ejecutando el módulo `karinca.py` y el código de modelo propio de BİLGE. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF.
- Latencia y throughput: mediana de 31,42 ms por pregunta (Decision) y 160,87 ms (Hybrid); 48,67 y 7,89 preguntas/s en grupos de ocho, respectivamente.
- Acceso: requiere una cuenta de Hugging Face con permiso para el modelo BİLGE; en la primera ejecución se descarga la versión de BİLGE usada en el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karinca-1B-Decision-Hybrid | ~1B (no detallado) | 4.096 tokens | Decisión multiple-choice híbrida con router | bilge-community-1.0 | Pesos en HF con acceso a BİLGE |
| Karinca-1B-Decision | ~1B (no detallado) | 4.096 tokens | Decisión multiple-choice, estrategia única | bilge-community-1.0 | Pesos en HF con acceso a BİLGE |
| BILGEM-AI/Bilge-embedding-1B | ~1B (no detallado) | No disponible | Embeddings de texto en turco | BİLGE | Acceso restringido en HF |

No hay datos de benchmarks de terceros para establecer comparaciones de rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- Solo soporta turco; no se documenta capacidad multilingüe.
- Está diseñado exclusivamente para selección de opciones; no genera texto libre ni mantiene conversaciones.
- El límite de 4.096 tokens por secuencia puede truncar contextos largos; el campo `cut=True` avisa cuando ocurre.
- En modo `choice`, Independent y el router solo ven el orden original de las opciones, por lo que el sesgo posicional se mitiga solo parcialmente.
- La precisión general es moderada (55,38 % en Hybrid sobre 30.414 preguntas) y baja en ARC-TR Challenge (38,17 %), lo que limita su uso en tareas de razonamiento complejo.
- Los resultados de benchmarks se usaron durante el desarrollo del modelo, lo que puede introducir sesgo de selección.
- La licencia bilge-community-1.0 no es una licencia open source estándar; las condiciones de uso comercial deben consultarse en bilge.gov.tr/license.
- Los pesos de BİLGE no están incluidos en el repositorio y su acceso está restringido, lo que añade una dependencia externa para el despliegue.
- El repositorio figura con 0,0 GB de tamaño y 0 descargas, por lo que no hay evidencia pública de uso en producción.
- No se documentan sesgos conocidos, tasas de alucinación ni pruebas de robustez; al ser un clasificador, el riesgo de alucinación se manifiesta como asignación errónea de probabilidad a opciones incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Karinca-1B-Decision-Hybrid
- Versión Decision: https://huggingface.co/ismaildlml/Karinca-1B-Decision
- Colección Karınca: https://huggingface.co/collections/ismaildlml/karinca-turkce-karar-modelleri-6b2a84d8372f9f5511da1e84
- Modelo base Bilge-embedding-1B: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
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
