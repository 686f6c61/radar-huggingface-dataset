# Horizon-Labs/multilingual-zeroshot-large

## Resumen
Horizon-Labs/multilingual-zeroshot-large es un modelo de clasificación zero-shot multilingüe de código abierto desarrollado por Horizon Labs. Utiliza una arquitectura XLM-RoBERTa-large (backbone BAAI/bge-m3, licencia MIT) con 567.756.802 parámetros (~568M) y una ventana de contexto de 8.000 tokens, aunque el entrenamiento se realizó con secuencias de hasta 1.024 tokens. Permite clasificar texto en más de 30 idiomas en etiquetas arbitrarias definidas por el usuario sin necesidad de entrenamiento adicional, mediante inferencia de lenguaje natural (NLI) con etiquetas `not_entailment` y `entailment`.

El modelo resuelve el problema de la clasificación de texto en múltiples idiomas sin datos etiquetados, ofreciendo una alternativa multilingüe a facebook/bart-large-mnli con un contexto mucho mayor. Su licencia Apache-2.0 y el uso exclusivo de datasets con permisos comerciales (multi_nli, snli, WANLI y un dataset sintético propio) lo hacen apto para entornos de producción comerciales. Incluye pesos en safetensors y ONNX (fp32 e int8 para embeddings), con soporte para transformers.js, lo que facilita su despliegue tanto en GPU como en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large, backbone BAAI/bge-m3) |
| Parametros totales | 567.756.802 (~568M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens (entrenado hasta 1.024 tokens) |
| Tipos de cuantizacion | ONNX fp32 e int8 (embeddings int8 de 1,5 GB con 99-100 % de acuerdo en la etiqueta top) |
| Idiomas soportados | 25 idiomas listados: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, tr, ar, fa, he, hi, bn, zh, ja, ko, vi, id, th, sw, el (la model card indica 30+) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo se basa en el backbone BAAI/bge-m3, una arquitectura XLM-RoBERTa-large con 568M de parámetros y licencia MIT, adaptada para clasificación zero-shot mediante NLI. Para cada etiqueta candidata se evalúa si el texto implica la hipótesis "This example is {label}." (o la plantilla personalizada que indique el usuario), devolviendo las etiquetas `not_entailment` (0) y `entailment` (1). El contexto nativo es de 8.000 tokens, si bien el ajuste fino se realizó con longitudes de hasta 1.024 tokens.

El entrenamiento emplea únicamente datos con permisos comerciales: nyu-mll/multi_nli, stanfordnlp/snli, alisawuffles/WANLI y el dataset sintético propio Horizon-Labs/multilingual-zeroshot-synthetic. No se usaron XNLI, ANLI ni otros conjuntos con licencias no comerciales. Desde la versión v1.1, los datos sintéticos incluyen taxonomías genéricas de etiquetas (temas, secciones de noticias, tópicos de preguntas, emociones, sentimiento). La model card indica que no se ha publicado información sobre RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Clasificación zero-shot multilingüe de texto con etiquetas arbitrarias definidas por el usuario.
- Soporte de clasificación mono-etiqueta (`multi_label=False`) y multi-etiqueta (`multi_label=True`).
- Plantillas de hipótesis personalizables mediante `hypothesis_template` para tareas específicas (por ejemplo, intenciones de usuario).
- Uso genérico como modelo NLI pasando `text` y `text_pair` a un pipeline de `text-classification`.
- Compatibilidad con el pipeline `zero-shot-classification` de transformers.
- Exportación ONNX e integración con transformers.js para ejecución en navegador y CPU.
- Capacidad multilingüe: el texto puede estar en cualquiera de los idiomas soportados, mientras que las etiquetas y la plantilla permanecen en inglés.
- No dispone de generación de texto, razonamiento generativo, visión, audio, tool calling ni modo de agente; es un modelo discriminativo de clasificación.

## Casos de uso
- Enrutamiento de tickets de soporte: el modelo puede clasificar mensajes de clientes en categorías como "refund request", "shipping question" o "account problem" en 25 idiomas con 8.000 tokens de contexto, sin necesidad de datos etiquetados por idioma.
- Moderación de contenido multilingüe: permite filtrar textos en 25 idiomas hasta 8.000 tokens en categorías personalizables (spam, toxicidad, tema sensible), funcionando en CPU con la versión ONNX int8 de 1,5 GB.
- Clasificación de intenciones para asistentes de voz o chatbots: con una plantilla personalizada como "The user wants to {}." se pueden asignar intenciones ("set an alarm", "play music", "weather") a transcripciones en varios idiomas.
- Etiquetado temático de corpus de investigación: clasificación de noticias, documentos o publicaciones en taxonomías de temas (política, deportes, economía, ciencia y tecnología) sin entrenamiento previo, apto para pipelines de anotación automática.
- Análisis de sentimiento y emociones en redes sociales: con etiquetas como "positive", "negative", "neutral" o emociones específicas, y soporte `multi_label=True` para textos con varios matices.
- Filtrado previo en pipelines de RAG o búsqueda documental: asignación de categorías a fragmentos documentales antes de la indexación o recuperación, aprovechando el contexto largo de 8.000 tokens para documentos extensos.
- Clasificación de reseñas de producto por aspectos (pantalla, batería, precio, cámara) con múltiples etiquetas activas simultáneamente, en mercados internacionales.

## Benchmarks y rendimiento
Los resultados se han medido con el mismo script, plantillas en inglés y etiquetas en inglés para todos los modelos. La columna § indica que los nombres de etiquetas aparecieron en los datos sintéticos de entrenamiento (incluidas taxonomías genéricas como SIB-200, AG News o Yahoo Answers), por lo que esos resultados no son estrictamente zero-shot respecto a los nombres de etiqueta. ‡ indica entrenamiento parcial con datos de licencia no comercial.

| Benchmark | Este modelo (568M) | small v2.0 (141M) | base (308M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) | bge-m3-zeroshot-v2.0 (568M) ‡ |
|---|---|---|---|---|---|---|---|
| MASSIVE intents (60 etiquetas), 16 idiomas | 0,535 | 0,479 | 0,505 | 0,411 | 0,351 | 0,404 | 0,611 |
| MTOP intents (88 etiquetas), 6 idiomas | 0,424 | 0,463 | 0,420 | 0,303 | 0,353 | 0,386 | 0,442 |
| SIB-200 topics (7 etiquetas), 16 idiomas § | 0,834 | 0,805 | 0,826 | 0,782 | 0,654 | 0,526 | 0,837 |

Media por idioma combinando MASSIVE y SIB-200 (extracto, inglés):

| Idioma | Este modelo (568M) | small v2.0 (141M) | base (308M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) |
|---|---|---|---|---|---|
| English | 0,716 | 0,710 | 0,713 | 0,596 | 0,5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos en la información disponible, ya que el modelo es de clasificación.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: alrededor de 2,3 GB para los 568M parámetros (más activaciones según lote y longitud); en ONNX int8 los embeddings ocupan 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; la model card recomienda GPU para rendimiento alto y ONNX en CPU para despliegue ligero.
- Cabe en GPU de consumo (por ejemplo, RTX 3060, RTX 4090) con amplio margen.
- Opciones de despliegue: pipeline `zero-shot-classification` de transformers, ONNX Runtime, transformers.js (navegador y CPU), y exportación a servidores de inferencia compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que con GPU se obtiene mayor rendimiento y que la versión int8 mantiene un 99-100 % de acuerdo en la etiqueta top.
- El tamaño total del repositorio es de 6,0 GB, por lo que hay que considerar el espacio en disco al descargarlo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-zeroshot-large | 568M | 8.000 tokens (entrenado a 1.024) | 25 idiomas | Apache-2.0 | MASSIVE 0,535; SIB-200 0,834 |
| Horizon-Labs/multilingual-zeroshot-small v2.0 | 141M | no disponible | multilingüe | no disponible en la información | MASSIVE 0,479; MTOP 0,463 (mejor que el large) |
| Horizon-Labs/multilingual-zeroshot-base | 308M | no disponible | multilingüe | no disponible en la información | MASSIVE 0,505; SIB-200 0,826 |
| bge-m3-zeroshot-v2.0-c | 568M | no disponible | multilingüe | comercial (sufijo -c) | MASSIVE 0,411; SIB-200 0,782 |
| mDeBERTa-v3-base-xnli | 278M | no disponible | multilingüe | no disponible en la información | MASSIVE 0,351; SIB-200 0,654 |
| xlm-roberta-large-xnli | 560M | no disponible | multilingüe | no disponible en la información | MASSIVE 0,404; SIB-200 0,526 |
| bge-m3-zeroshot-v2.0 (‡ no comercial) | 568M | no disponible | multilingüe | no comercial | MASSIVE 0,611; SIB-200 0,837 |

Frente a los modelos basados en XNLI y la familia bge-m3-zeroshot, este modelo obtiene mejor resultado en MASSIVE intents (0,535 frente a 0,411 y 0,404) y SIB-200 (0,834 frente a 0,782 y 0,526), aunque queda por detrás de la variante ‡ (0,611 y 0,837) y del small v2.0 en MTOP (0,424 frente a 0,463). La ventaja clave es la combinación de contexto de 8.000 tokens, licencia Apache-2.0 y uso exclusivo de datos comerciales.

## Limitaciones y advertencias
- Es un modelo discriminativo de clasificación zero-shot, no un modelo generativo: no produce texto, no razona de forma abierta ni soporta tool calling ni agentes.
- Las etiquetas y la plantilla de hipótesis deben estar en inglés; solo el texto clasificado puede estar en cualquiera de los idiomas soportados.
- Riesgo de sesgo en los datos de entrenamiento (MultiNLI, SNLI, WANLI y datos sintéticos), no cuantificado en la información disponible.
- Riesgo de alucinación en el sentido de asignar etiquetas incorrectas con alta confianza cuando las etiquetas candidatas son ambiguas o solapadas; se recomienda revisar los scores y usar `multi_label=True` cuando varias etiquetas puedan aplicar.
- El contexto nativo es de 8.000 tokens, pero el ajuste fino se realizó hasta 1.024 tokens, por lo que el rendimiento más allá de esa longitud no está garantizado empíricamente.
- En los benchmarks marcados con § (SIB-200, y según la model card también Yahoo Answers y AG News de forma casi exacta), los nombres de etiqueta aparecieron en los datos sintéticos de entrenamiento, por lo que esas cifras no deben interpretarse como estrictamente zero-shot. En CLINC150, 31 de las 150 intenciones aparecieron en los datos de entrenamiento.
- La model card advierte de que los modelos de la familia —incluido este— pueden no ser comparables de forma limpia en algunos benchmarks por lo anterior.
- Licencia Apache-2.0 sin restricciones comerciales conocidas, pero conviene verificar los términos de los datasets base (bge-m3 es MIT) antes de redistribuir derivados.
- La versión small v2.0 supera a este modelo en intenciones finas (MTOP y CLINC150) con un cuarto de los parámetros; este modelo solo es superior en temas, emociones e idiomas con pocos recursos.
- El repositorio ocupa 6,0 GB, muy por encima de los 2,3 GB de los pesos fp32, debido a los artefactos ONNX incluidos.

## Enlaces
- Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-large
- Demo en Space: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot
- Leaderboard de clasificación zero-shot multilingüe: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot-leaderboard
- Colección Agent I/O Guards: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Código fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Versión small v2.0: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-small
- Dataset nyu-mll/multi_nli: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset stanfordnlp/snli: https://huggingface.co/datasets/stanfordnlp/snli
- Dataset alisawuffles/WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset Horizon-Labs/multilingual-zeroshot-synthetic: https://huggingface.co/datasets/Horizon-Labs/multilingual-zeroshot-synthetic
