# ismaildlml/Karinca-1B-Decision

## Resumen

Karinca-1B-Decision es un modelo turco de toma de decisiones desarrollado por el usuario ismaildlml sobre el encoder BILGEM-AI/Bilge-embedding-1B (TÜBİTAK BİLGEM). Resuelve tareas de opción múltiple, decisiones binarias y puntuación ordinal en un único *forward pass*, procesando conjuntamente todas las alternativas de una misma secuencia. Está pensado para clasificación de intenciones, preguntas de razonamiento y evaluación de respuestas, todo en turco.

El modelo se construye mediante un adaptador LoRA único (rank 8, alpha 16) sobre las proyecciones `q_proj` y `v_proj` de las 16 capas del encoder, más una *scoring head* MLP y un mecanismo de *layer mixing* que aprende, a partir de la pregunta, cuánto debe contribuir cada capa al vector de cada opción. El contexto máximo es de 4.096 tokens por secuencia codificada.

Es relevante porque ofrece una alternativa compacta (encoder de 1.000 millones de parámetros, ~2,5 GiB de VRAM en BF16) para tareas de decisión cerrada en turco, un idioma con pocos modelos especializados de este tipo. El repositorio tiene solo 9 descargas y 0 likes en el momento de la consulta, y los pesos base de BILGE no se distribuyen en el repo: hay que descargarlos por separado con acceso autorizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (base Bilge-embedding-1B), 16 capas, hidden size 2.048, con LoRA y layer mixer |
| Parametros totales | No disponible (base de ~1B; LoRA rank 8 en q_proj y v_proj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens por secuencia codificada |
| Tipos de cuantizacion | No disponible (entrenamiento/inferencia en BF16) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (bilge-community-1.0) |
| Formato de pesos | safetensors (LoRA y capas adicionales); pesos base BILGE descargados aparte |

## Arquitectura y entrenamiento

El modelo parte del encoder Bilge-embedding-1B de TÜBİTAK BİLGEM (16 capas Transformer, hidden size 2.048). Sobre él se añade un único adaptador LoRA que afecta a `q_proj` y `v_proj` en todas las capas (rank 8, alpha 16) y una *scoring head* con la estructura `LayerNorm → Linear(2048, 128) → GELU → Dropout(0.1) → Linear(128, 1)`.

La innovación principal es el *layer mixing*. Para cada opción se aplica *mean pooling* sobre sus tokens en las 16 capas (excluyendo separadores). La representación de la pregunta en la última capa pasa por `LayerNorm → Linear(2048, 32) → GELU` y de ahí salen dos proyecciones: una produce pesos α (softmax) sobre las 16 capas y otra produce un coeficiente g (sigmoid) de mezcla. El vector final de cada opción combina la representación de la última capa normalizada con la mezcla ponderada de capas intermedias. Las opciones de una misma pregunta comparten los α y g calculados.

El entrenamiento usa datos turcos de varias fuentes: MASSIVE Türkçe, NLI-TR y SQuAD v2 en turco para comprensión e intención; GSM8K-TR, ARC-TR y preguntas de exámenes turcos (ykslop-preview) para razonamiento; SentiTurca y ejemplos sintéticos de evaluación de respuestas para puntuación. No se indica el número total de tokens ni si hubo RLHF/DPO.

## Capacidades

- Decisiones de opción múltiple en un solo *forward pass* sobre varias alternativas (`kind="choice"`).
- Decisiones binarias con orden fijo correcto/incorrecto (`kind="noul"`, por ejemplo `["Evet", "Hayır"]`).
- Puntuación ordinal (`kind="score"`), ordenando explicaciones de menor a mayor nivel.
- Clasificación de intenciones (entrenado con MASSIVE Türkçe).
- Inferencia de relación semántica (NLI-TR) y respuesta a preguntas extractivas/comprensivas (SQuAD v2-TR).
- Razonamiento matemático y de ciencias a nivel escolar (GSM8K-TR, ARC-TR).
- Evaluación de respuestas según criterios (datos sintéticos de *grading*).
- Soporte multi-secuencia con truncado indicado (`cut=True` si alguna secuencia supera 4.096 tokens).
- No incluye generación de texto libre, tool calling ni capacidades de agente: es un modelo discriminativo de elección entre candidatos.

## Casos de uso

- Clasificación de intención en atención al cliente: dado un mensaje del usuario y un conjunto de intenciones predefinidas, el modelo devuelve la opción más probable con probabilidades por candidato en una sola pasada, útil para enrutado de tickets.
- Enrutado de reclamaciones (por ejemplo, "kargo takibi", "sipariş iptali", "adres değişikliği") como en el ejemplo de la model card; al ser turco nativo no requiere traducción intermedia.
- Evaluación de respuestas en sistemas de QA: usando `kind="score"` se pueden ordenar respuestas candidatas por calidad o cumplimiento de criterios, adecuado para *ranking* en pipelines de evaluación.
- Detección de implicación y contradicción (NLI) en corpus turcos: entrenado con NLI-TR, sirve para deduplicación semántica o comprobación de coherencia entre pares de frases.
- Filtrado de contenido y moderación binaria: usando `kind="noul"` con "Evet"/"Hayır" o etiquetas equivalentes se clasifican comentarios o publicaciones como aptos/no aptos.
- Selección de respuesta en exámenes tipo test (YKS, ARC-TR): dado el enunciado y las opciones, se obtiene la alternativa más probable; el modelo está entrenado con preguntas de exámenes turcos.
- Análisis de sentimiento por producto: a partir de SentiTurca, se puede puntuar un comentario en una escala ordinal de sentimiento.
- Verificación de razonamiento en cadenas de razonamiento: seleccionar la mejor entre varias soluciones candidatas a un problema aritmético o de ciencias.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo Decision y su variante Hybrid (rotación de opciones activada). Las tasas son de acierto eligiendo la opción con mayor probabilidad.

| Test | Preguntas | Decision | Hybrid |
|---|---:|---:|---:|
| HakemBench | 4.275 | 52,87 % | 53,71 % |
| Turkish Decision Benchmark | 19.861 | 57,11 % | 58,39 % |
| TurkReason | 5.107 | 43,18 % | 49,03 % |
| ARC-TR Challenge | 1.171 | 36,55 % | 38,17 % |
| Genel doğruluk (ponderado) | 30.414 | 53,38 % | 55,38 % |
| Media aritmética de los cuatro tests | — | 47,43 % | 49,83 % |

Métricas de velocidad y memoria (NVIDIA L4, BF16, 24 preguntas por test; incluye tokenización y, en Hybrid, cambios de adaptador y rotación; sin carga ni warm-up):

| Metric | Decision | Hybrid |
|---|---:|---:|
| Mediana por pregunta (ms) | 31,42 | 160,87 |
| Percentil 95 por pregunta (ms) | 33,38 | 217,63 |
| Lotes de 8 (preguntas/s) | 48,67 | 7,89 |
| Pico de memoria GPU (GiB) | 2,47 | 2,65 |

## Requisitos de hardware

- VRAM estimada en BF16: ~2,47 GiB de pico en GPU según la medición del autor (Decision), ~2,65 GiB para Hybrid; con overhead de CUDA y activaciones, conviene reservar 3–4 GiB.
- GPU recomendadas: NVIDIA L4 (medida de referencia); cualquier A100, H100 o L40S lo ejecuta con holgura. También funciona en RTX 4090, RTX 3090 y RTX 4080.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GiB o más; incluso en RTX 3060 12 GB o RTX 4060 Ti 8 GB.
- Despliegue: el modelo no sigue una interfaz estándar de Hugging Face `AutoModel`; requiere cargar el repositorio con `snapshot_download`, añadir el directorio al `sys.path` e instanciar `Karinca.from_pretrained(path)`. Dependencias indicadas: `torch`, `transformers==5.24.1`, `huggingface_hub==1.33.0` y `safetensors`.
- Servidores de alto rendimiento (vLLM, TGI, Ollama, llama.cpp) no están soportados oficialmente por la naturaleza no generativa del modelo; habría que envolver la API `Karinca` en un microservicio.
- Latencia observada en L4: ~31 ms de mediana por pregunta en Decision (95.º percentil 33,38 ms) y ~161 ms en Hybrid; throughput de ~48,67 preguntas/s en lotes de 8 para Decision y 7,89 preguntas/s para Hybrid.

## Comparativa con modelos similares

No se han identificado modelos directamente comparables en la información proporcionada. Las alternativas más cercanas serían otros modelos de clasificación turca basados en encoders (XLM-R, BERTurk o mBERT), pero no se aportan datos de benchmarks sobre ellos en la documentación revisada.

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karinca-1B-Decision | Base ~1B con LoRA | 4.096 | 53,38 % (30.414 preguntas) | Bilge Community 1.0 | HF, requiere acceso a BILGE |
| Karinca-1B-Decision-Hybrid | Igual + rotación de opciones | 4.096 | 55,38 % | Bilge Community 1.0 | HF, requiere acceso a BILGE |
| BERTurk / mBERT | No disponible | No disponible | No disponible | Variable | HF |

## Limitaciones y advertencias

- Ámbito únicamente turco: los benchmarks y datos de entrenamiento son turcos; no hay evidencia de rendimiento en otros idiomas.
- Limitación de contexto: 4.096 tokens por secuencia codificada; si alguna secuencia excede el límite, `decide()` devuelve `cut=True`, lo que puede degradar la decisión sin aviso adicional salvo por esa bandera.
- No es un modelo generativo: no produce texto libre ni dispone de tool calling o modo de agente; solo elige entre candidatos dados.
- Acceso restringido: los pesos base de BILGE no están en este repositorio y requieren iniciar sesión en Hugging Face y aceptar las condiciones del repositorio BILGEM-AI/Bilge-embedding-1B.
- Licencia Bilge Community 1.0: revisar los términos antes de uso comercial; no es una licencia permisiva estándar tipo MIT o Apache.
- Riesgo de alucinación reducido por el carácter discriminativo, pero el modelo puede elegir la opción incorrecta por sesgo de posición o de formato; la variante Hybrid aplica rotación de opciones precisamente para mitigarlo, a costa de velocidad (más de 5 veces más lenta).
- Los datos de velocidad dependen de la GPU y del firmware; las cifras publicadas corresponden a NVIDIA L4, BF16, y no deben extrapolarse sin medir.
- Repositorio con poca adopción pública (9 descargas, 0 likes) y creado en diciembre de 2026: no hay historial de producción fuera del autor; conviene validar antes de uso crítico.
- El tamaño del repositorio figura como 0,0 GB, coherente con que solo contiene el adaptador LoRA y capas adicionales, no los pesos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Karinca-1B-Decision
- Variante Hybrid: https://huggingface.co/ismaildlml/Karinca-1B-Decision-Hybrid
- Colección Karınca: https://huggingface.co/collections/ismaildlml/karinca-turkce-karar-modelleri-6b2a84d8372f9f5511da1e84
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Datasets citados:
  - MASSIVE Türkçe: https://huggingface.co/datasets/mteb/amazon_massive_intent
  - NLI-TR: https://huggingface.co/datasets/boun-tabi/nli_tr
  - SQuAD v2 turco: https://huggingface.co/datasets/hayriyigit/squad_v2-tr
  - GSM8K-TR: https://huggingface.co/datasets/malhajar/gsm8k-tr
  - ARC-TR: https://huggingface.co/datasets/malhajar/arc-tr
  - Exámenes turcos (ykslop-preview): https://huggingface.co/datasets/erayyapagci/ykslop-preview
  - SentiTurca: https://huggingface.co/datasets/turkish-nlp-suite/SentiTurca
  - HakemBench: https://huggingface.co/datasets/ufakai/HakemBench
  - Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
  - TurkReason: https://huggingface.co/datasets/umutcaned/turkreason
