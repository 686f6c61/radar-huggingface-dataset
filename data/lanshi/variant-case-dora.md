# lanshi/variant-case-dora

## Resumen
variant-case-dora es un modelo de clasificación de texto biomédico desarrollado por el usuario lanshi, disponible en Hugging Face bajo el identificador `lanshi/variant-case-dora`. Se trata de un encoder PubMedBERT congelado sobre el que se han entrenado adaptadores DoRA (PEFT) para resolver dos tareas independientes de clasificación binaria sobre una única representación documental: determinar si un texto es un caso clínico o serie de casos, y determinar si el texto reporta una variante genética real. El modelo está orientado al filtrado automatizado de literatura PMID, como el corpus de AutomatedPubMed.

La relevancia del modelo reside en su enfoque eficiente: con solo 617.478 parámetros entrenables (0,56 % de los 110,1 millones totales del encoder), y utilizando DoRA sobre las proyecciones `query` y `value`, logra métricas de precisión media (AP) de hasta 0,9899 en la detección de casos clínicos y 0,9211 en la detección de variantes genéticas en holdouts con doble anotación y arbitraje. La versión actual es la v8 tierfocal seed 42 con un ajuste fino en segunda etapa denominada variant-only, promovida el 29 de diciembre de 2026.

El modelo procesa documentos en fragmentos de 480 tokens (hasta 12 fragmentos) y combina dos representaciones (media global L2-normalizada de todos los fragmentos y media L2-normalizada de los dos primeros) en una característica de 1536 dimensiones, sobre la que se aplican las dos cabezas de clasificación con temperatura calibrada a 0,45 en ambas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PubMedBERT) congelado + adaptadores DoRA (query/value) + dos cabezas de clasificación |
| Parámetros totales | 110.099.718 (encoder congelado) + 617.478 entrenables (DoRA + cabezas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 480 tokens por fragmento, hasta 12 fragmentos (≤ 5.760 tokens por documento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, chino (zh); la autoría declara también ja, ko y es en las etiquetas de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (PyTorch / safetensors) |
| Tarea | Clasificación de texto (dos cabezas: `case` y `variant`) |
| Modelo base | `NeuML/pubmedbert-base-embeddings` |
| Tamaño del repositorio | 2,2 GB |
| Pipeline | Text-classification |

## Arquitectura y entrenamiento
El modelo parte de `NeuML/pubmedbert-base-embeddings`, un encoder de la familia PubMedBERT con salida de 768 dimensiones. Sobre él se entrenan adaptadores DoRA (Weight-Decomposed Low-Rank Adaptation) en las proyecciones `query` y `value` de la atención, manteniendo el encoder base congelado. Cada documento se divide en fragmentos de 480 tokens (hasta 12 fragmentos; se conservan los dos primeros y el resto se muestrea de manera uniforme), se obtiene una representación por fragmento y se concatenan la media global L2-normalizada y la media L2-normalizada de los dos primeros fragmentos para formar una característica de 1536 dimensiones. Sobre ella funcionan dos cabezas independientes: `case` (1 = caso clínico o serie de casos; 0 = cohorte, cribado, revisión, método, validación, registro o solo resumen) y `variant` (1 = variante positiva o patogénica; 0 = nombres de genes, paneles, pruebas negativas o cribado). El checkpoint publicado se obtiene recortando una cabeza auxiliar `relevance` del entrenamiento de tres tareas, sin que ello altere las puntuaciones de las dos cabezas conservadas.

El entrenamiento se realizó sobre 5.982 documentos (versión v8train = v7 más 500 documentos duros o de frontera provenientes de active learning v3). En la segunda etapa se carga el checkpoint v8 de dos cabezas y se ajustan únicamente las 3.538 filas etiquetadas para variante durante 2 épocas con tasa de aprendizaje 5e-5, enmascarando las etiquetas de `case`. Se menciona un entrenamiento base de tipo tierfocal, y se probaron alternativas (reequilibrado OOF, currículum, top-k MIL, DoRA en todas las capas y co-teaching de dos redes) que no superaron al checkpoint tierfocal. La fusión de puntuaciones con BioLink-large, BioLink-base y MedCPT no aportó ganancias significativas en AP de variante. Las temperaturas de calibración se fijan en 0,45 para ambas cabezas en `config.json`.

## Capacidades
- Clasificación binaria de documentos biomédicos en dos tareas independientes: detección de casos clínicos o series de casos (`case`) y detección de variantes genéticas reales en el texto (`variant`).
- Procesamiento de documentos largos mediante fragmentación en trozos de 480 tokens (hasta 12 trozos, con muestreo uniforme) y agregación de representaciones en una sola característica de 1536 dimensiones.
- Detección de discriminación fina entre terminología genética: variantes positivas frente a nombres de genes, paneles, pruebas negativas y cribado.
- Manejo de documentos multimodales en longitud (artículos completos, resúmenes) gracias a la agregación por fragmentos.
- Capacidad bilingüe en inglés y chino, con umbrales de decisión y calibración específicos para cada idioma.
- Probabilidad calibrada (temperatura 0,45) para permitir decisiones con umbral ajustable y revisión manual mediante margen de revisión.
- Etiquetado auxiliar no publicado (cabeza `relevance`) disponible durante entrenamiento, aunque no se distribuye en el artefacto de producción.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto (es exclusivamente un encoder de clasificación).

## Casos de uso
- Filtrado y priorización de literatura PMID en corpus automatizados: el modelo actúa como clasificador de dos cabezas sobre documentos completos fragmentados, permitiendo seleccionar documentos candidatos con una tasa de aceptación controlada (por ejemplo, 25,7 % del corpus en la calibración conjunta) y umbrales ajustados a la prevalencia de la fuente.
- Detección de casos clínicos o series de casos para revisiones sistemáticas: la cabeza `case` alcanza F1 de 0,941 en `gold_v4_v2` y 0,968 en `gold_v5`, lo que permite enrutar automáticamente literatura clínica relevante hacia revisores especializados o hacia pipelines de extracción de datos clínicos.
- Identificación de documentos con variantes genéticas positivas en cribados: la cabeza `variant` con umbral 0,3522 obtiene recuperación del 91,6 % en `gold_v4_v2`, adecuada para construir conjuntos de entrenamiento de modelos de extracción de variantes o de bases de datos curadas.
- Enrutamiento multilingüe de literatura biomédica: con umbrales específicos para chino (case 0,5435, variant 0,5719) y umbrales ingleses separados, el mismo artefacto puede prefiltrar documentos en ambos idiomas sin reentrenar el encoder.
- Asistente de selección de estudios en plataformas de revisión sistemática: el modelo puede actuar como primera fase de cribado y delegar el resto a revisión humana usando el margen de revisión (`review_margin` = 0,01 para variante) para generar la cola manual.
- Construcción de datasets etiquetados semi-automáticamente: la calibración de temperaturas y la auditoría de concordancia inter-anotador (κ de 0,817–0,937 en `gold_v4_v2`/`gold_v5`) permiten generar etiquetas automáticas de alta calidad y auditar los desacuerdos para añadir documentos de frontera al entrenamiento.
- Filtro en pipelines de vigilancia de publicaciones bioinformáticas: combinando las dos cabezas en una regla conjunta con probabilidad calibrada, el modelo puede emitir alertas cuando un artículo nuevo satisface simultáneamente los criterios de caso clínico y variante genética, reduciendo el volumen de revisión manual.

## Benchmarks y rendimiento

Los resultados se reportan sobre holdouts congelados nunca usados en entrenamiento. `gold_v4_v2` (400 documentos con doble anotación y consenso arbitrado) y `gold_v5` (200 documentos independientes con anotación A/B y arbitraje) son los conjuntos principales; `gold_v3` corresponde al benchmark Lingua.

| Conjunto | Cabeza | n (positivos) | AP / AUC (3 semillas) | P / R / F1 (seed42) | Umbral |
|---|---|---:|---:|---:|---:|
| gold_v3 | case | 200 (41) | 0,9606 ± 0,0047 / 0,9878 | 0,939 / 0,756 / 0,838 | 0,6014 |
| gold_v3 | variant | 190 (107) | 0,8719 ± 0,0057 / 0,8788 | 0,825 / 0,879 / 0,851 | 0,3522 |
| gold_v4_v2 | case | 399 (223) | 0,9899 ± 0,0012 / 0,9880 | 0,946 / 0,937 / 0,941 | 0,6014 |
| gold_v4_v2 | variant | 400 (95) | 0,9126 ± 0,0034 / 0,9612 | 0,680 / 0,916 / 0,780 | 0,3522 |
| gold_v5 | case | 199 (111) | 0,9794 ± 0,0058 / 0,9839 | 0,982 / 0,955 / 0,968 | 0,6014 |
| gold_v5 | variant | 199 (43) | 0,9211 ± 0,0054 / 0,9611 | 0,691 / 0,884 / 0,776 | 0,3522 |

| Evaluación en chino (seed42) | Cabeza | n (positivos) | AP / AUC | P / R / F1 | Umbral |
|---|---|---:|---:|---:|---:|
| zh random OA | case | 60 (3) | 1,000 / 1,000 | 1,000 / 0,667 / 0,800 | 0,5435 |
| zh random OA | variant | 59 (2) | 0,667 / 0,965 | 0,333 / 0,500 / 0,400 | 0,5719 |
| zh case-targeted | case | 59 (59) | Clase única | 1,000 / 0,881 / 0,937 | 0,5435 |
| zh case-targeted | variant | 59 (47) | 0,983 / 0,936 | 0,956 / 0,915 / 0,935 | 0,5719 |

| Calibración conjunta inglesa | n (positivos) | AP / AUC | P / R / F1 | Tasa de marcado |
|---|---:|---:|---:|---:|
| case | 293 (161) | 0,9978 / 0,9973 | 0,9755 / 0,9876 / 0,9815 | 0,5563 |
| variant | 298 (67) | 0,8594 / 0,9435 | 0,6040 / 0,8658 / 0,7121 | 0,338 |

Además, la comparación de la segunda etapa (variant-only) frente al checkpoint v8 tierfocal completo muestra: AP OOF de variante 0,9374 → 0,9386 (AUC 0,9508 → 0,9530); AP de variante en `gold_v4_v2` 0,9103 → 0,9126; AP de variante en `gold_v5` 0,9059 → 0,9211; AP de variante en `gold_v3` 0,8758 → 0,8719; y la AP de `case` estable dentro de ±0,004. En la regla conjunta con umbrales ingleses (case 0,6014; variant 0,3522), la calibración conjunta obtiene P/R/F1 = 0,715 / 0,905 / 0,799, y el corpus completo acepta 8.023 documentos (25,7 %) frente a 8.384 con la versión anterior.

La fiabilidad de la doble anotación se reporta como acuerdo/κ de 0,919/0,817 (relevancia), 0,939/0,876 (caso) y 0,952/0,863 (variante) en `gold_v4_v2`; y 0,938/0,839, 0,969/0,937 y 0,944/0,841 en `gold_v5`. Existe además un suplemento enriquecido en variantes (100 documentos, 50 positivos) que se reporta por separado por ser más difícil.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la ficha del modelo. El encoder base PubMedBERT tiene 110,1 millones de parámetros; en precisión de 16 bits los pesos del encoder rondan los 220 MB, más los adaptadores DoRA y las dos cabezas (617.478 parámetros entrenables). Sin embargo, esta estimación no se deriva de datos de pesos publicados y debe tratarse como orientativa.
- GPU recomendadas: no disponibles en la información proporcionada. Un modelo de encoder con menos de 1 GB de pesos efectivos es apto para GPUs de consumo, pero el autor no publica recomendaciones específicas.
- Cabe en GPU de consumo: probablemente sí (encoder de 110 M de parámetros), aunque no se aportan datos oficiales de VRAM ni latencia.
- Opciones de despliegue: el repositorio incluye `load_model.py` como cargador autocontenido y archivos de configuración `config.json`, `config.deploy.json` y `config.deploy_zh.json` para aplicar los umbrales. No se mencionan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modelo procesa hasta 12 fragmentos de 480 tokens por documento, lo que determina el coste de inferencia por documento, pero no se publican medidas.

## Comparativa con modelos similares
No se dispone de comparativas con modelos de la misma categoría dentro del material proporcionado. El propio autor reporta que la fusión de puntuaciones de PubMedBERT con BioLink-large, BioLink-base y MedCPT no aportó ganancias significativas de AP de variante (las mejores calibraciones fueron solo con PubMedBERT, y los intervalos de confianza bootstrap incluían el cero). No se dispone de datos comparativos con otros clasificadores de casos clínicos o de variantes genéticas.

| Modelo | Parámetros base | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lanshi/variant-case-dora | PubMedBERT (110 M) + 617.478 entrenables | 480 tokens × ≤ 12 fragmentos | AP case hasta 0,9899; AP variant hasta 0,9211 | Apache 2.0 | Hugging Face |
| NeuML/pubmedbert-base-embeddings | PubMedBERT (110 M) | Contexto de PubMedBERT | No disponible | No disponible | Hugging Face (modelo base) |
| BioLink-large / BioLink-base / MedCPT | No disponible | No disponible | Sin ganancia significativa al fusionar con PubMedBERT en la tarea variante | No disponible | No disponible |

## Limitaciones y advertencias
- Rendimiento limitado en chino para la cabeza de variante en documentos aleatorios: AP 0,667 con solo 2 positivos de 59 documentos, con F1 de 0,400; no debe extrapolarse a otros dominios sin recalibrar.
- Los umbrales son dependientes de la población: el propio autor advierte que deben recalibrarse para la tasa de positivos objetivo. Los umbrales ingleses se optimizaron sobre 891 documentos etiquetados (calibration_v1 + gold_v4_v2 + gold_v5) y los chinos sobre un conjunto diferente; aplicar los umbrales por defecto a otra distribución puede degradar la precisión o la recuperación.
- La cabeza de variante presenta una precisión más baja que la de caso (P de 0,60–0,69 con recuperación alta, y P de 0,825–0,956 según conjunto): el modelo está calibrado para priorizar recuperación, con riesgo de falsos positivos.
- Existe un suplemento enriquecido en variantes (100 documentos, 50 positivos) que es más difícil y que debe reportarse por separado, sin mezclarse con el núcleo aleatorio; sus métricas son peores que las del núcleo aleatorio.
- Las etiquetas de relevancia no se distribuyen en el artefacto de dos cabezas; no se pueden reproducir las métricas de relevancia del entrenamiento de tres tareas a partir del checkpoint publicado.
- El alcance del recuento de parámetros no está verificado y no se deriva directamente de los pesos; no se deben inferir requisitos de VRAM a partir de él.
- El modelo es exclusivamente un clasificador de encoder: no genera texto, no realiza razonamiento multi-paso, no soporta tool calling, agentes, visión ni audio.
- El tokenizador es de PubMedBERT con contexto de 480 tokens por fragmento; documentos con estructura muy distinta (resúmenes muy cortos, tablas extensas) pueden caer fuera de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `NeuML/pubmedbert-base-embeddings` y los datos de entrenamiento (literatura PubMed) tienen sus propias condiciones que conviene verificar antes de un despliegue comercial.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en fronteras ambiguas (caso clínico vs. cohorte pequeña; variante real vs. mención de gen); se recomienda revisión manual con el margen configurado (`review_margin` = 0,01 para variante).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/lanshi/variant-case-dora
- Modelo base: `NeuML/pubmedbert-base-embeddings` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Archivos citados en la model card: `model.safetensors`, `config.json`, `config.deploy.json`, `config.deploy_zh.json`, `tokenizer.json`, `tokenizer_config.json`, `load_model.py`, `eval_metrics.json`, `assets/architecture.png`, `assets/architecture.pdf`, `assets/architecture.svg`
- Documento de evidencias mencionado: `EVIDENCE-040.md` (no se proporciona URL)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
