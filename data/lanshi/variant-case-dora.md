# lanshi/variant-case-dora

## Resumen

variant-case-dora es un modelo de clasificación de texto biomédico desarrollado por el usuario lanshi (repositorio de entrenamiento en GitHub: lanshi17/PubMedBERT-case_only). Se construye sobre el encoder NeuML/pubmedbert-base-embeddings y añade adaptadores DoRA (Weight-Decomposed Low-Rank Adaptation) más dos cabezas de clasificación independientes que operan sobre la misma representación documental: una cabeza `case` que determina si un documento es un caso clínico o serie de casos, y una cabeza `variant` que determina si el texto reporta una variante genética real.

El modelo resuelve un problema concreto de cribado en literatura biomédica: filtrar corpus de casos clínicos y alimentar pipelines de extracción de variantes genéticas en inglés, chino, japonés, coreano y español. La arquitectura es un transformer encoder con 110,1 millones de parámetros totales, de los cuales solo 614.404 (0,56 %) son entrenables (adaptadores DoRA sobre las proyecciones `query`/`value` más las dos cabezas). El contexto efectivo se gestiona mediante chunking: fragmentos de 480 tokens, hasta 12 por documento, con pooling que combina la media de todos los chunks y la media de los dos primeros.

Es relevante ahora porque demuestra que un ajuste paramétricamente eficiente sobre un encoder biomédico pequeño puede alcanzar métricas de clasificación muy altas (AP 0,937 en la cabeza `case`, AP 0,859 en `variant` sobre validación retenida) con un coste de entrenamiento y despliegue mínimo, y porque publica umbrales calibrados por población (inglés/multilingüe y chino) junto con métricas de evaluación externa honestas que documentan el colapso de precisión en regímenes de baja prevalencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PubMedBERT base) con adaptadores DoRA y dos cabezas de clasificación independientes |
| Parametros totales | 110.096.644 |
| Parametros activos | no disponible (no es MoE); 614.404 parámetros entrenables (0,56 %) |
| Longitud de contexto | 480 tokens por chunk, hasta 12 chunks por documento (ventana efectiva de hasta 5.760 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, ja, ko, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors); también disponible como checkpoint torch.save bajo la clave `model_state` en el artefacto de entrenamiento |

## Arquitectura y entrenamiento

El modelo parte de `NeuML/pubmedbert-base-embeddings`, un encoder de 768 dimensiones congelado. Sobre él se insertan adaptadores DoRA en las proyecciones `query` y `value` de la atención. Cada documento se divide en fragmentos de 480 tokens (máximo 12; se conservan los dos primeros y el resto se muestrea de forma equidistante). Cada chunk produce un vector de 768 dimensiones que se agrega mediante `L2(mean_all) ‖ L2(mean_first_2)`, generando una característica documental de 1536 dimensiones. Sobre esa representación operan dos cabezas lineales separadas (`case` y `variant`), cuyos logits se calibran por temperatura (0,35 para `case`, 0,3 para `variant`) antes del umbralado. Las puntuaciones de ambas cabezas son independientes y no se aplica ninguna restricción conjunta.

El entrenamiento utiliza un corpus fuente de 234.681 documentos (166.268 de ellos casos) con etiquetas silver generadas por un pipeline de cribado basado en reglas y modelos, no anotación manual exhaustiva. Se añade un conjunto de aumento multilingüe de 6.380 documentos en chino, japonés y coreano para enseñar señales de caso y variante entre idiomas; los casos clínicos chinos se recolectaron de PMC de acceso abierto (NCBI efetch) y se anotaron a ciegas en Label Studio. No se redistribuye texto de artículos, identificadores ni ficheros de corpus en el repositorio; solo se publican pesos y configuraciones. El ruido de etiquetas por cabeza se estima en torno al 10 % de las etiquetas humanas en ambas direcciones.

## Capacidades

- Clasificación binaria de documentos biomédicos como caso clínico o serie de casos (cabeza `case`), distinguiendo de cohortes, cribados, revisiones, métodos, validaciones, registros y documentos solo con abstract.
- Clasificación binaria de presencia de variante genética real (cabeza `variant`), distinguiendo de menciones de nombres de genes, paneles, pruebas negativas o cribados.
- Procesamiento de documentos largos mediante chunking de 480 tokens con pooling multi-chunk.
- Soporte multilingüe declarado en inglés, chino, japonés, coreano y español, con calidad medida solo en chino y español (pares).
- Umbrales calibrados por población de despliegue: inglés/multilingüe (case 0,877; variant 0,687) y chino (case 0,823; variant 0,935).
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Cribado de corpus de casos clínicos: la cabeza `case` permite filtrar grandes volúmenes de literatura biomédica para construir un corpus de reportes de caso con umbral ajustado a la prevalencia esperada (0,877 en inglés con precisión 0,898 y recall 0,851).
- Alimentación de pipelines de extracción de variantes: la cabeza `variant` actúa como filtro previo al extractor, reduciendo el coste computacional al descartar documentos que solo mencionan genes o paneles sin reportar una variante real.
- Revisión sistemática asistida: combinación de ambas cabezas para priorizar documentos que sean simultáneamente caso clínico y reporten variante, reduciendo el número de documentos a revisar manualmente.
- Vigilancia de literatura multilingüe: con umbrales específicos para chino (0,935 para alta precisión o 0,887 para alto recall), se puede integrar en flujos de monitorización de publicaciones en chino de acceso abierto.
- Enrutado documental en bases de conocimiento clínicas: clasificar entradas antes de asignarlas a índices de casos o de variantes, usando las dos puntuaciones independientes como señales separadas.
- Análisis de cohorts retrospectivas: procesar abstracts y textos completos de estudios para separar diseños de caso/serie de casos de cohortes o cribados en tareas de caracterización de evidencia.
- Preetiquetado para anotación humana: usar las salidas del modelo como sugerencias iniciales en herramientas de anotación (Label Studio), dado que el ruido de etiquetas estimado es de aproximadamente el 10 % en ambas direcciones.

## Benchmarks y rendimiento

Validación retenida por grupo y tiempo (23.573 documentos, ratio de casos 1:11):

| Cabeza | AP | AUC | Mejor F1 | Mejor umbral |
|---|---|---|---|---|
| case | 0,9372 | 0,9820 | 0,9083 | 0,888 |
| variant | 0,8587 | 0,8720 | 0,7931 | 0,685 |

Tres semillas (42/7/123), cada una validada en su propio split:

| Cabeza | AP (3 semillas) | AUC (3 semillas) |
|---|---|---|
| case | 0,9304 ± 0,0136 | 0,9803 |
| variant | 0,8519 ± 0,0068 | 0,8621 |

Documentos externos nunca usados en entrenamiento (`eval_gold`):

| Conjunto | Cabeza | n (positivos) | Métrica |
|---|---|---|---|
| gold-49, inglés | case | 49 | AP 0,9938 |
| gold-49, inglés | variant | 49 | AP 1,000 con umbral 0,881 (30 positivos) |
| gold de variantes en/es (anotado con Lingua) | variant | 100 | AP 0,8610 / AUC 0,8705 (v3 semilla 42); referencia ajustada con Lingua: 0,8310 |
| pares en español | variant | 30 (14 pares) | precisión por pares 0,900 (27/30) |
| casos clínicos chinos (dirigido a casos) | variant | 59 (47) | AP 0,9504 / AUC 0,821; P 0,797 / R 1,000 con umbral 0,687 |
| literatura china aleatoria de acceso abierto | variant | 59 (2) | AP 0,750 / AUC 0,982; con umbral 0,687 marca 23/59 (P 0,087) |

Umbrales de despliegue publicados:

| Población | Cabeza | Umbral | Precisión | Recall |
|---|---|---|---|---|
| inglés/multilingüe (tal cual) | case | 0,877 | 0,898 | 0,851 |
| inglés/multilingüe (tal cual) | variant | 0,687 | 0,766 | 0,822 |
| chino, P≥0,9 con 3,8 % de positivos | variant | 0,935 | 1,000 | 0,449 |
| chino, R≥0,9 con 3,8 % de positivos | variant | 0,887 | 0,272 | 0,959 |

El conjunto aleatorio chino solo contiene 2 positivos: documenta el colapso de precisión con una tasa de positivos del ~3 %, no la calidad de ranking.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp32 ocupa aproximadamente 0,44 GB (110 M de parámetros); en fp16 alrededor de 0,22 GB. El repositorio pesa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; se ha validado con `device="cuda"` en el loader de ejemplo. Para lotes grandes, una RTX 3090/4090 o A100/H100 permiten mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 2060 o superior, e incluso en CPU para volúmenes moderados).
- Opciones de despliegue: `load_model.py` del repositorio (torch + transformers + peft); el repositorio de entrenamiento ofrece `MultiTaskPredictor` con el comando `pb-multitask predict --config config.deploy.json --input docs.jsonl --output scores.jsonl`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (es un clasificador, no un modelo generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| variant-case-dora | 110,1 M (614 K entrenables) | 480 tokens por chunk, hasta 12 chunks | Clasificación multitarea biomédica (caso + variante) | Apache 2.0 | Hugging Face (lanshi/variant-case-dora) |
| NeuML/pubmedbert-base-embeddings | ~110 M | 512 tokens (BERT base) | Embeddings biomédicos | Apache 2.0 | Hugging Face |
| PubMedBERT (Microsoft) | ~110 M | 512 tokens | Modelo base biomédico | MIT | Hugging Face (microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext) |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo base es de orientación inglesa; la calidad en chino, japonés y coreano solo se ha medido en chino y es inferior a la del inglés. Los umbrales dependen de la población de despliegue.
- La cabeza `case` se entrena con etiquetas de esquema; los documentos en inglés solo con abstract (marcados como "unknown") se excluyen del entrenamiento, por lo que la cabeza es menos fiable cuando solo se dispone de abstract.
- No se deben reutilizar los umbrales ingleses sobre entrada en chino; es necesario recalibrar con `calibrate_thresholds.py` cuando la tasa de positivos difiere.
- El ruido de etiquetas por cabeza se estima en torno al 10 % de las etiquetas humanas en ambas direcciones, ya que las etiquetas de entrenamiento son silver, no anotación manual exhaustiva.
- En regímenes de baja prevalencia (por ejemplo, ~3 % de positivos en literatura china aleatoria) la precisión colapsa: con umbral 0,687 se marcan 23 de 59 documentos con solo 2 positivos reales (P 0,087).
- Las dos cabezas son independientes y no se aplica ninguna restricción conjunta; las puntuaciones pueden ser inconsistentes entre sí.
- Riesgo de alucinación no aplicable en el sentido generativo (es un clasificador), pero sí hay riesgo de falsos positivos y falsos negativos en ambas cabezas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no redistribuye texto de artículos ni identificadores; el cumplimiento de las licencias de las fuentes de datos (PMC de acceso abierto) es responsabilidad del usuario.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lanshi/variant-case-dora
- Repositorio de entrenamiento: https://github.com/lanshi17/PubMedBERT-case_only
- Modelo base: https://huggingface.co/NeuML/pubmedbert-base-embeddings
- Figura de arquitectura (en el repositorio del modelo): assets/architecture.png, assets/architecture.svg, assets/architecture.pdf
- Loader de ejemplo: load_model.py (en el repositorio del modelo)
- Configuraciones de despliegue: config.deploy.json, config.deploy_zh.json (en el repositorio del modelo)
- Métricas de evaluación: eval_metrics.json (en el repositorio del modelo)
