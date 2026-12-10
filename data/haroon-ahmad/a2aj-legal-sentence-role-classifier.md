# haroon-ahmad/a2aj-legal-sentence-role-classifier

## Resumen

El A2AJ Legal Sentence Role Classifier es un modelo de clasificación de secuencias en inglés especializado en el dominio jurídico canadiense. Desarrollado por Haroon Ahmad, toma como base el encoder `lexlms/legal-roberta-base` y lo afina para asignar a cada frase de una sentencia judicial una de siete funciones retóricas: `Facts`, `Issue`, `Arguments_Petitioner`, `Arguments_Respondent`, `Reasoning`, `Decision` o `None`. La versión 2.0 sustituye la arquitectura v1.0 (una BiLSTM sobre vectores de frase Kanon-2) por un clasificador RoBERTa afinado, con 124,4 millones de parámetros.

El modelo resuelve un problema concreto de la recuperación de jurisprudencia: segmentar y etiquetar estructuralmente sentencias de tribunales canadienses para que cada fragmento pueda filtrarse por su función argumentativa. Esto permite, por ejemplo, aislar los párrafos donde el tribunal formula la cuestión jurídica o donde razona su decisión, algo útil en sistemas de búsqueda de precedentes y en pipelines de análisis documental legal.

Es relevante porque combina un encoder legal preentrenado con un esquema de etiquetado retórico poco común y publica métricas con intervalos de confianza bootstrap, además de artefactos de evaluación reproducibles (predicciones en Parquet y un script de paridad). Su licencia CC BY-SA 4.0 permite reutilización con atribución y compartir igual. La longitud de contexto efectiva es de 256 tokens, suficiente para la ventana de dos frases previas y dos posteriores que consume el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) con cabeza de clasificación de secuencias |
| Parametros totales | 124.449.799 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (ventana de contexto; frase objetivo limitada a 160 tokens) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre `lexlms/legal-roberta-base`, un encoder RoBERTa adaptado al dominio legal. Cada ejemplo se compone de dos segmentos: el primero contiene la frase objetivo precedida de una marca de posición relativa (`[pos k] <t> sentence </t>`, con `k = round(10 × índice / último índice)`) y el segundo concatena las dos frases anteriores y las dos posteriores separadas por un delimitador. El tokenizador incorpora los tokens especiales `<t>` y `</t>`. La frase objetivo se trunca a 160 tokens y solo el contexto se recorta hasta un máximo de 256 tokens.

El entrenamiento usó 150.000 frases: etiquetas guía sobre 273 sentencias, etiquetas plateadas (silver) de un LLM con confianza ≥ 0,7 sin las clases `Decision`/`None`, y etiquetas de ventana para `Issue`; las clases `Facts` y `Reasoning` se submuestrearon. Se aplicaron pesos de clase atenuados (frecuencia inversa elevada a 0,5), 2 épocas, learning rate 2e-5, batch 32, warm-up del 6% y semilla 61. El mejor checkpoint se eligió por macro F1 de validación (época 1,0; macro 0,765 y F1 de `Issue` 0,846 sobre 30 sentencias reservadas). No se documenta RLHF ni DPO; el ajuste es supervisado sobre etiquetas guía y silver.

## Capacidades

- Clasificación de frases de sentencias judiciales en siete roles retóricos.
- Segmentación de sentencias en frases mediante `split_sentences` incluido en `roles.py`.
- Etiquetado con conciencia de contexto: incorpora las dos frases previas y las dos siguientes más la posición relativa en el documento.
- Identificación de la cuestión jurídica (`Issue`), con mejora de precisión respecto a v1.0.
- Salida de probabilidades por clase además de la etiqueta (`tagger.predict` devuelve roles y probs).
- Verificación de paridad reproducible sobre 1.012 frases (`python roles.py --parity`).
- Procesamiento por lotes de sentencias en texto plano mediante CLI (`python roles.py judgment.txt`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Segmentación estructural de sentencias: dado un fallo en texto plano, el modelo etiqueta cada frase y permite reconstruir secciones (hechos, cuestión, argumentos, razonamiento, decisión) para indexación posterior.
- Recuperación de precedentes por función: filtrar únicamente frases de `Reasoning` o `Decision` antes de generar embeddings de búsqueda, reduciendo ruido en sistemas de case-law retrieval.
- Extracción de la cuestión jurídica: aislar frases `Issue` para alimentar resúmenes o bases de datos de preguntas resueltas por tribunales canadienses.
- Enriquecimiento de corpus A2AJ: anotar metadatos retóricos a gran escala sobre el dataset `a2aj/canadian-case-law` para entrenar o evaluar otros modelos legales.
- Análisis de argumentación por parte: separar `Arguments_Petitioner` y `Arguments_Respondent` para estudiar la estructura del debate procesal.
- Preprocesado para resumen extractivo legal: seleccionar candidatos de `Facts` y `Reasoning` como entrada de un modelo generativo, reduciendo la longitud del contexto.
- Control de calidad documental: detectar sentencias mal segmentadas o con secciones faltantes comparando la distribución de roles esperada.

## Benchmarks y rendimiento

| Test set | Clave de respuestas | F1 Issue (v1.0 → v2.0) | Macro F1 (v1.0 → v2.0) |
|---|---|---|---|
| test31 (31 sentencias) | principal | 0,680 → 0,788 | 0,744 → 0,788 |
| test31 | guía | 0,584 → 0,720 (ganancia +0,135; IC 95% [+0,052, +0,219]) | 0,729 → 0,780 |
| test7 (7 sentencias, 1.012 frases) | principal | 0,526 → 0,529 | no disponible → 0,685 |

La mejora en test31 se atribuye principalmente a la precisión (menos falsos positivos de `Issue`). En test7 no hay ganancia en `Issue`. Los resultados provienen de una sola semilla de entrenamiento y las etiquetas de test son generadas por un LLM siguiendo una guía escrita, no por juristas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (124,4 M de parámetros); el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con ≥ 1 GB de VRAM; una RTX 3060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4090, etc.
- Despliegue: `transformers` con PyTorch ≥ 2.2; también es viable exportar a ONNX o usar `optimum`. No se documentan integraciones con vLLM, llama.cpp ni Ollama (el modelo no es generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a2aj-legal-sentence-role-classifier (este) | 124,4 M | 256 tokens | Clasificación de roles retóricos en sentencias canadienses | CC BY-SA 4.0 | Hugging Face |
| lexlms/legal-roberta-base | ~125 M (base) | 512 tokens (RoBERTa) | Encoder legal general (preentrenamiento) | No disponible en la información | Hugging Face |
| Modelos de clasificación legal genéricos (p. ej., LegalBERT) | ~110 M | 512 tokens | Clasificación de texto legal general | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Solo inglés y entrenado exclusivamente con sentencias de tribunales y órganos administrativos canadienses (A2AJ); el rendimiento fuera de ese dominio no está validado.
- Las etiquetas de test provienen de un LLM siguiendo una guía, no de abogados; los conjuntos de test son pequeños (31 y 7 sentencias).
- Las frases `Issue` son raras y los encabezados y listas de motivos se confunden a menudo con ellas.
- Resultados basados en una sola semilla de entrenamiento; la variabilidad entre semillas no se reporta.
- El modelo es un artefacto de investigación: no ofrece asesoramiento jurídico y sus etiquetas no son conclusiones legales.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual; conviene revisar implicaciones para uso comercial en productos derivados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de etiquetado erróneo en frases ambiguas o atípicas.
- El truncado a 160 tokens de la frase objetivo puede perder información en frases muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/haroon-ahmad/a2aj-legal-sentence-role-classifier
- Modelo base: https://huggingface.co/lexlms/legal-roberta-base
- Dataset: https://huggingface.co/datasets/a2aj/canadian-case-law
- Código: https://github.com/haroonahmaddata/canadian-precedent-validity
- Cita: Haroon Ahmad. *Validity-Aware Temporal Graph Retrieval for Case Law: Event-Dated Overruling and Point-Level Filtering, with a Canadian Case Study.* arXiv preprint, 2026.
