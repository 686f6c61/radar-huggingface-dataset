# ismaildlml/Karinca-1B-Decision

## Resumen

Karinca-1B-Decision es un modelo de decisión en turco desarrollado por el usuario ismaildlml, construido como un ajuste fino (LoRA) sobre el encoder BILGEM-AI/Bilge-embedding-1B de TÜBİTAK BİLGEM. Resuelve tareas de opción múltiple, decisiones binarias y clasificación por niveles (scoring) en una sola pasada hacia adelante (forward pass), procesando todas las opciones de una pregunta de forma conjunta en la misma secuencia. La innovación principal es un mecanismo de *layer mixing* que aprende, a partir de la pregunta, cuánto contribuye cada una de las 16 capas del encoder a la representación de cada opción.

El modelo está pensado para aplicaciones de clasificación y enrutamiento en turco: atención al cliente, análisis de intención, evaluación de respuestas y tareas de razonamiento de opción múltiple. Su contexto es de 4.096 tokens por secuencia codificada, emplea un encoder Transformer de 16 capas con hidden size 2.048 y una cabeza de scoring MLP de dos capas. Es relevante porque ofrece una alternativa ligera y rápida (31,42 ms de mediana por pregunta en una NVIDIA L4 con BF16) frente a modelos generativos de mayor tamaño para tareas de decisión estructurada.

El modelo no incluye los pesos base de BİLGE en el repositorio: solo se distribuyen el adaptador LoRA y las capas adicionales, por lo que es necesario tener acceso autorizado a Bilge-embedding-1B y ejecutar el código de inferencia propio del autor (`karinca.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (base Bilge-embedding-1B): 16 capas, hidden size 2.048, con LoRA y layer mixing |
| Parametros totales | No disponible (el repositorio solo contiene LoRA y capas adicionales; el modelo base es de 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens por secuencia codificada |
| Tipos de cuantizacion | No disponible (inferencia en BF16 segun las mediciones publicadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (license: other) |
| Formato de pesos | safetensors (repositorio de 0,0 GB; pesos base no incluidos) |

## Arquitectura y entrenamiento

El modelo parte del encoder Bilge-embedding-1B (16 capas Transformer, hidden size 2.048) y aplica un único adaptador LoRA en todas las capas sobre `q_proj` y `v_proj`, con rank 8 y alpha 16. Sobre las representaciones del encoder se añade una cabeza de scoring con la estructura `LayerNorm → Linear(2048, 128) → GELU → Dropout(0.1) → Linear(128, 1)`. La innovación clave es el *layer mixing*: para cada opción se aplica mean pooling en cada una de las 16 capas (excluyendo los separadores), y a partir de la representación de la pregunta en la última capa se proyectan dos vectores: uno de pesos `α` (softmax sobre las 16 capas) y otro de mezcla `g` (sigmoid). El vector final de cada opción combina la representación de la última capa con la mezcla ponderada de capas normalizadas por L2, y pasa por el MLP de scoring. Todas las opciones de una misma pregunta comparten los valores de `α` y `g`.

El entrenamiento utilizó datos en turco de varias fuentes: MASSIVE Türkçe, NLI-TR y Turkish SQuAD v2 para intención y comprensión de texto; GSM8K-TR, ARC-TR y preguntas de exámenes turcos (ykslop-preview) para razonamiento; y SentiTurca junto con ejemplos sintéticos para tareas de graduación. Los splits de entrenamiento de ARC-TR se usaron para entrenar y el split de test de ARC-Challenge para evaluar. No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación de opción múltiple en turco en una sola pasada (`kind="choice"`), con etiquetas por defecto A, B, C… o etiquetas personalizadas mediante `keys`.
- Decisiones binarias (`kind="noul"`), con el orden correcto/incorrecto especificado por el usuario.
- Tareas de graduación o scoring (`kind="score"`), ordenando opciones de menor a mayor nivel.
- Comprensión de intención y texto en turco (entrenado con MASSIVE Türkçe, NLI-TR y SQuAD v2 en turco).
- Razonamiento básico de opción múltiple: matemáticas (GSM8K-TR), ciencias (ARC-TR) y preguntas de examen.
- Devuelve la opción seleccionada (`answer`), su índice (`index`) y las probabilidades en el orden de entrada (`probabilities`).
- Indicador `cut=True` cuando alguna secuencia alcanza el límite de 4.096 tokens.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de peticiones de atención al cliente: el modelo recibe el mensaje del usuario y una lista de intenciones (por ejemplo, "Kargo takibi", "Sipariş iptali", "Adres değişikliği") y devuelve la opción más probable en una sola pasada, con latencia de decenas de milisegundos, adecuado para clasificación en línea.
- Análisis de sentimiento y graduación de reseñas: usando `kind="score"` con descripciones ordenadas de menor a mayor valoración, se puede clasificar un comentario de producto en niveles de satisfacción, aprovechando el entrenamiento con SentiTurca.
- Filtrado binario de contenido o respuestas: con `kind="noul"` y opciones como ["Evet", "Hayır"], se puede evaluar si una respuesta cumple un criterio, útil en pipelines de moderación o control de calidad.
- Evaluación automática de respuestas de examen: dado un enunciado y varias opciones, el modelo selecciona la respuesta más probable; su entrenamiento con preguntas de exámenes turcos (ykslop-preview) lo hace adecuado para prototipos de corrección automática.
- Clasificación de intención en asistentes de voz o chatbots turcos: al procesar todas las opciones en una sola secuencia, se reduce el coste frente a generar texto libre, y el contexto de 4.096 tokens permite incluir historial conversacional corto.
- Razonamiento de opción múltiple en dominios científicos y matemáticos: entrenado con ARC-TR y GSM8K-TR, puede usarse para responder preguntas de ciencias o problemas aritméticos con opciones cerradas en aplicaciones educativas.
- Triage de tickets o correos: clasificar un mensaje entrante en categorías predefinidas (facturación, soporte técnico, devoluciones) con probabilidades por categoría para priorización.

## Benchmarks y rendimiento

Resultados publicados en la model card (doctrullado: exactitud calculada como la opción de mayor probabilidad):

| Test | Preguntas | Decision | Hybrid |
|---|---:|---:|---:|
| HakemBench | 4.275 | 52,87 % | 53,71 % |
| Turkish Decision Benchmark | 19.861 | 57,11 % | 58,39 % |
| TurkReason | 5.107 | 43,18 % | 49,03 % |
| ARC-TR Challenge | 1.171 | 36,55 % | 38,17 % |
| **General accuracy** | 30.414 | 53,38 % | 55,38 % |
| Media simple de los cuatro tests | — | 47,43 % | 49,83 % |

Métricas de velocidad y memoria (NVIDIA L4, BF16, 24 preguntas por test, sin carga ni warm-up; memoria medida con `max_memory_allocated()` de PyTorch):

| Medición | Decision | Hybrid |
|---|---:|---:|
| Pregunta individual, mediana (ms) | 31,42 | 160,87 |
| Pregunta individual, percentil 95 (ms) | 33,38 | 217,63 |
| Grupos de ocho, preguntas/s | 48,67 | 7,89 |
| Pregunta individual, pico de memoria GPU (GiB) | 2,47 | 2,65 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,47 GiB de pico en GPU para el modelo Decision en BF16 (medido en NVIDIA L4).
- GPU recomendadas: NVIDIA L4 es la referencia medida; cualquier GPU con al menos ~3 GiB de VRAM libre debería ser suficiente para el modelo Decision.
- Cabe en GPU de consumo: sí, con holgura en tarjetas con 4 GiB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090), siempre que se tenga acceso al modelo base.
- Opciones de despliegue: el autor proporciona código de inferencia propio (`karinca.py`) que requiere `torch`, `transformers==5.24.1`, `huggingface_hub==1.33.0` y `safetensors`, además de autenticación con `hf auth login`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados (Decision): 31,42 ms de mediana por pregunta, 48,67 preguntas/s en lotes de ocho en NVIDIA L4 con BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Karinca-1B-Decision | Base 1B + LoRA (no disponible el total) | 4.096 tokens | Bilge Community License 1.0 | Requiere acceso a Bilge-embedding-1B | 53,38 % en 30.414 preguntas |
| Karinca-1B-Decision-Hybrid | Base 1B + LoRA + adaptadores (no disponible el total) | 4.096 tokens | Bilge Community License 1.0 | Requiere acceso a Bilge-embedding-1B | 55,38 % en 30.414 preguntas |
| Bilge-embedding-1B (base) | 1B | No disponible | Bilge Community License 1.0 | Público con acceso autorizado | No disponible para tareas de decisión |

No se han encontrado en la información proporcionada otros modelos comparables especializados en decisión de opción múltiple en turco.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse con datos en turco de fuentes diversas, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinación: el modelo no genera texto libre, pero puede seleccionar opciones incorrectas con alta confianza; la exactitud general publicada es del 53,38 %, lo que implica un margen de error considerable.
- Limitaciones de contexto: 4.096 tokens por secuencia codificada; el indicador `cut=True` señala cuándo se ha alcanzado el límite. Solo soporta turco.
- Restricciones de licencia: se aplica la Bilge Community License 1.0 y las condiciones de uso de Bilge-embedding-1B; es necesario revisar su compatibilidad con uso comercial antes de desplegar.
- Los pesos base de BİLGE no se incluyen en el repositorio; es necesario disponer de acceso autorizado y ejecutar el código de inferencia propio del autor.
- El modelo está orientado a tareas de decisión cerrada (opción múltiple, binaria y scoring); no es un modelo generativo ni soporta tool calling ni agentes.
- Los resultados de benchmarks se han usado durante el desarrollo del modelo, según indica la propia model card, por lo que pueden no reflejar un rendimiento completamente independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ismaildlml/Karinca-1B-Decision
- Versión Hybrid: https://huggingface.co/ismaildlml/Karinca-1B-Decision-Hybrid
- Colección Karınca: https://huggingface.co/collections/ismaildlml/karinca-turkce-karar-modelleri-6b2a84d8372f9f5511da1e84
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Condiciones de uso de Bilge: https://www.bilge.gov.tr/kullanici-bilgilendirme-ve-sorumluluk-metni/
- Dataset MASSIVE Türkçe: https://huggingface.co/datasets/mteb/amazon_massive_intent
- Dataset NLI-TR: https://huggingface.co/datasets/boun-tabi/nli_tr
- Dataset Turkish SQuAD v2: https://huggingface.co/datasets/hayriyigit/squad_v2-tr
- Dataset GSM8K-TR: https://huggingface.co/datasets/malhajar/gsm8k-tr
- Dataset ARC-TR: https://huggingface.co/datasets/malhajar/arc-tr
- Dataset ykslop-preview: https://huggingface.co/datasets/erayyapagci/ykslop-preview
- Dataset SentiTurca: https://huggingface.co/datasets/turkish-nlp-suite/SentiTurca
- Benchmark HakemBench: https://huggingface.co/datasets/ufakai/HakemBench
- Benchmark Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Benchmark TurkReason: https://huggingface.co/datasets/umutcaned/turkreason
