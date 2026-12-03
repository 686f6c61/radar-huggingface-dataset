# c-ho/2026-11-28-xlmr-large-baseline_2_5

## Resumen

El modelo `c-ho/2026-11-28-xlmr-large-baseline_2_5` es un ajuste fino (fine-tuning) de XLM-RoBERTa-large, el encoder multilingüe de Facebook AI basado en la arquitectura transformer de tipo encoder-only. Lo desarrolla el usuario `c-ho` y está publicado bajo licencia MIT. Se trata de un modelo de clasificación de tokens (token-classification), es decir, un modelo de etiquetado a nivel de token orientado a la extracción de entidades o términos, en este caso aparentemente del dominio de terminología lingüística.

El modelo parte de los 558.874.657 parámetros de XLM-RoBERTa-large y ha sido entrenado durante 15 épocas con un learning rate de 5e-05, batch total de 256 y precisión mixta nativa (AMP). Los resultados declarados en el conjunto de evaluación muestran una pérdida de 0,3295, precisión de 0,5599, recall de 0,5032, F1 de 0,5300 y accuracy de 0,9500. La métrica de accuracy es alta porque la mayoría de tokens no pertenecen a ninguna entidad, mientras que el F1 global refleja la dificultad del etiquetado.

Es relevante como referencia de partida (baseline) para tareas de reconocimiento de entidades en el ámbito de la terminología lingüística, con categorías como fenómenos fonológicos, morfológicos, sintácticos o semánticos. La model card está generada automáticamente y carece de documentación sobre los datos de entrenamiento, los usos previstos y las limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa-large) |
| Parámetros totales | 558.874.657 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa-large admite hasta 512 tokens de entrada, dato de la arquitectura base, no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (el modelo base XLM-RoBERTa es multilingüe con 100 idiomas, pero la model card no lo declara) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa-large, un transformer encoder-only con 24 capas, 16 cabezas de atención y dimensión oculta de 1024, preentrenado de forma multilingüe sobre datos de CommonCrawl en 100 idiomas. Sobre esta base, el autor ha añadido una cabeza de clasificación de tokens y ha realizado un ajuste fino supervisado. No se especifica en la model card si hubo RLHF, DPO ni ninguna otra fase de alineación; se trata de un entrenamiento supervisado clásico con `Trainer` de Hugging Face.

Los hiperparámetros declarados son: learning rate 5e-05, train batch size 16, eval batch size 16, gradient accumulation de 16 pasos (batch total efectivo de 256), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup ratio de 0,1, 15 épocas y precisión mixta nativa (AMP). El conjunto de datos de entrenamiento no se describe ("unknown dataset" en la model card). Las etiquetas de evaluación sugieren un corpus de anotación de terminología lingüística con categorías como Academicdiscipline, Ambiguouslydefinedconcept, Discoursephenomenon, Graphemicphenomenon, Languagerelatedterm, Languageresourceinformation, Lexicalphenomenon, Morphologicalphenomenon, Morphosyntacticphenomenon, New Tag, Otherlinguisticterm, Phonologicalphenomenon, Semanticphenomenon, Syntacticphenomenon, Topnode Dummy y Unclassifiedlinguisticconcept.

## Capacidades

- Clasificación de tokens (token classification): asigna una etiqueta a cada token de entrada, adecuado para reconocimiento de entidades y extracción de términos.
- Etiquetado de terminología lingüística: distingue fenómenos fonológicos, morfológicos, morfosintácticos, sintácticos, semánticos, léxicos y grafémicos, entre otros.
- Procesamiento multilingüe heredado del modelo base XLM-RoBERTa (no confirmado explícitamente en la model card para este ajuste).
- Generación de texto: no soportada (modelo encoder-only, sin cabeza de generación).
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y agentes: no soportado.
- Modo thinking, visión o audio: no soportado.
- Capacidad de razonamiento matemático o generación de código: no soportada.

## Casos de uso

- Anotación automática de corpus lingüísticos: el modelo puede etiquetar tokens de textos académicos o técnicos con categorías de fenómenos lingüísticos, acelerando la labor de anotadores humanos en proyectos de lingüística computacional.
- Extracción de terminología especializada: útil para identificar términos lingüísticos (por ejemplo, "fonema", "morfema", "sintagma") en documentación técnica o artículos, con la etiqueta correspondiente a su categoría.
- Preetiquetado en pipelines de anotación activa: como baseline para generar etiquetas iniciales que luego se revisan manualmente, reduciendo el coste de anotación desde cero.
- Filtrado y clasificación de contenido educativo: para organizar glosarios, índices temáticos o bases de conocimiento de terminología lingüística a partir de textos no estructurados.
- Análisis de discurso académico: para detectar y clasificar fenómenos del discurso en publicaciones de lingüística, apoyando estudios bibliométricos o de revisión sistemática.
- Evaluación comparativa de modelos de etiquetado: al ser un baseline, sirve como referencia para medir la mejora de modelos posteriores en la misma tarea y conjunto de datos.
- Enriquecimiento de metadatos en repositorios documentales: para etiquetar automáticamente fragmentos de texto con categorías lingüísticas y facilitar búsquedas facetadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index sin entradas adicionales; los datos provienen de la tabla de entrenamiento de la model card):

| Métrica | Valor |
|---|---|
| Loss | 0,3295 |
| Precision | 0,5599 |
| Recall | 0,5032 |
| F1 | 0,5300 |
| Accuracy | 0,9500 |
| Academicdiscipline F1 | 0,8125 |
| Ambiguouslydefinedconcept F1 | 0,2069 |
| Discoursephenomenon F1 | 0,2963 |
| Graphemicphenomenon F1 | 0,1818 |
| Languagerelatedterm F1 | 0,7228 |
| Languageresourceinformation F1 | 0,3668 |
| Lexicalphenomenon F1 | 0,4779 |
| Morphologicalphenomenon F1 | 0,5407 |
| Morphosyntacticphenomenon F1 | 0,6966 |
| New Tag F1 | 0,3792 |
| Otherlinguisticterm F1 | 0,5199 |
| Phonologicalphenomenon F1 | 0,7027 |
| Semanticphenomenon F1 | 0,1282 |
| Syntacticphenomenon F1 | 0,5554 |
| Topnode Dummy F1 | 0,4171 |
| Unclassifiedlinguisticconcept F1 | 0,4878 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) el modelo de 559 M de parámetros requiere aproximadamente 2,2 GB solo para pesos; con overhead de activaciones y batch pequeño, entre 3 y 4 GB. En fp16/bf16, alrededor de 1,1 GB de pesos y 2-3 GB en total. En cuantización de 8 bits, aproximadamente 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16 con batch pequeño. Una RTX 3060, RTX 4060, RTX 4090 o A100 son suficientes; el modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: transformers (PyTorch), vLLM (soporte limitado para encoder-only), TGI, ONNX Runtime, y conversión a GGUF para llama.cpp/Ollama (aunque el soporte de token-classification en estos últimos es limitado). Para producción, la vía más directa es un servidor de inferencia con transformers o un endpoint compatible con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder de 559 M de parámetros, en una GPU moderna se espera un throughput del orden de cientos a miles de tokens por segundo con batch moderado, pero no hay mediciones confirmadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| c-ho/2026-11-28-xlmr-large-baseline_2_5 | 558.874.657 | no disponible (base: 512) | Token classification (terminología lingüística) | MIT | Hugging Face |
| FacebookAI/xlm-roberta-large | 558.874.657 | 512 | Modelo base multilingüe (encoder) | MIT | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (encoder) | MIT | Hugging Face |
| bert-base-multilingual-cased | 178 M | 512 | Modelo base multilingüe (encoder) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la tarea específica de etiquetado de terminología lingüística, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento, los usos previstos ni las limitaciones, lo que dificulta evaluar su robustez y generalización.
- El F1 global es moderado (0,5300) y algunas categorías tienen F1 muy bajo (Semanticphenomenon 0,1282; Graphemicphenomenon 0,1818; Ambiguouslydefinedconcept 0,2069), lo que indica un rendimiento desigual entre etiquetas.
- La accuracy de 0,9500 puede resultar engañosa debido al desbalance de clases: la mayoría de tokens no pertenecen a ninguna entidad.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto libre, pero puede asignar etiquetas incorrectas con alta confianza en tokens ambiguos o fuera de dominio.
- No se declaran los idiomas soportados en la model card; aunque el modelo base es multilingüe, el ajuste fino podría estar sesgado hacia el idioma o dominio del corpus de entrenamiento (no especificado).
- Licencia MIT: permite uso comercial, modificación y redistribución, pero sin garantías por parte del autor.
- El tamaño del repositorio (33,6 GB) es desproporcionado para un modelo de 559 M de parámetros, lo que sugiere que contiene artefactos adicionales (checkpoints, logs u otros ficheros) que conviene revisar antes de descargar.
- No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c-ho/2026-11-28-xlmr-large-baseline_2_5
- Modelo base XLM-RoBERTa-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado papers, blogs, repositorios o demos adicionales en la búsqueda web proporcionada.
