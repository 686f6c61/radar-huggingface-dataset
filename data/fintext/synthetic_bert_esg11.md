# FinText/Synthetic_BERT_ESG11

## Resumen

BERTsyn-ESG11 es un clasificador basado en BERT para la clasificación ESG (Environmental, Social and Governance) de grano fino en texto financiero. Lo desarrolla FinText y parte del modelo base `google-bert/bert-base-uncased`, sobre el que se ha realizado un ajuste fino supervisado con un conjunto de frases financieras sintéticas etiquetadas por consenso y equilibradas entre once categorías ESG.

El modelo resuelve un problema habitual en el análisis financiero: la escasez de etiquetas fiables para clasificar texto en categorías ESG. Para ello emplea el marco de supervisión sintética generate-tag-consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). La entrada es una frase del dominio financiero y la salida es una de once categorías ESG, lo que permite automatizar el análisis de informes, noticias y comunicados corporativos.

Su relevancia radica en que ofrece una alternativa ligera (arquitectura BERT base, 110 millones de parámetros) y con licencia Apache 2.0 para tareas de clasificación ESG, sin necesidad de modelos generativos de gran tamaño. El repositorio ocupa 1,3 GB y el modelo está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), inicializado desde `google-bert/bert-base-uncased` |
| Parametros totales | 110 millones (BERT base, dato derivado del modelo base; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT base; no indicado explícitamente en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; el repositorio usa la librería `transformers` (pesos en formato PyTorch/safetensors) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en la arquitectura BERT (transformer encoder bidireccional) de `google-bert/bert-base-uncased`. Se ha ajustado fino para una tarea de clasificación con once etiquetas ESG: Climate Change, Corporate Behavior, Corporate Governance, Environmental Opportunities, Human Capital, Natural Capital, Non-ESG, Pollution and Waste, Product Liability, Social Opportunities y Stakeholder Opposition.

El entrenamiento se realizó sobre una muestra equilibrada y específica de la tarea, compuesta por frases financieras sintéticas etiquetadas mediante consenso. La supervisión sintética se construye con el marco generate-tag-consensus presentado en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Clasificación de texto financiero en once categorías ESG de grano fino.
- Detección de contenido no ESG mediante la etiqueta `Non-ESG`.
- Procesamiento de frases del dominio financiero en inglés.
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de informes de sostenibilidad: el modelo permite etiquetar automáticamente frases de memorias corporativas en las once categorías ESG, facilitando el análisis de la exposición ambiental y social de una empresa sin revisión manual frase a frase.
- Análisis de noticias financieras: se puede procesar en lote titulares y párrafos de prensa económica para medir la cobertura temática ESG de una compañía o sector a lo largo del tiempo.
- Monitorización de riesgos regulatorios: la categoría Corporate Governance y Stakeholder Opposition permite detectar menciones a conflictos con accionistas o incumplimientos de gobierno corporativo en comunicados y filings.
- Construcción de datasets etiquetados: al ser un clasificador ligero y con licencia Apache 2.0, puede usarse como etiquetador auxiliar para preanotar grandes volúmenes de texto financiero antes de una revisión humana.
- Screening de carteras ESG: integrar el clasificador en un pipeline de análisis fundamental para puntuar la exposición ESG de emisores a partir de texto no estructurado y combinarla con métricas cuantitativas.
- Investigación académica en finanzas: el modelo sirve como línea base reproducible para experimentos de clasificación ESG, dado que el artículo asociado documenta el marco de supervisión sintética empleado.
- Detección de contenido no relevante: la etiqueta Non-ESG permite filtrar frases financieras que no abordan temáticas ESG, reduciendo ruido en pipelines de análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un BERT base de 110 millones de parámetros, la inferencia en precisión completa requiere aproximadamente 0,5 GB de VRAM; en cuantización de 8 bits o inferior puede reducirse por debajo de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference` en el repositorio) y endpoints compatibles. No se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERTsyn-ESG11 (FinText) | 110 M (BERT base) | 512 tokens | Clasificación ESG en 11 categorías | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base generalista (no clasificador ESG) | Apache 2.0 | Hugging Face |
| Clasificadores ESG basados en FinBERT | No disponible | No disponible | Clasificación financiera/ESG | No disponible | No disponible |

La comparativa con alternativas específicas de clasificación ESG no está disponible en la información proporcionada. El modelo base `google-bert/bert-base-uncased` se incluye como referencia por ser el punto de partida del ajuste fino.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza su rendimiento en castellano ni en otros idiomas.
- La supervisión se basa en datos sintéticos etiquetados por consenso, por lo que puede heredar sesgos o errores sistemáticos del proceso de generación y etiquetado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en frases ambiguas o fuera del dominio financiero.
- La longitud de contexto está limitada a 512 tokens (límite estándar de BERT base), lo que obliga a fragmentar documentos largos.
- La model card no documenta métricas de evaluación ni análisis de sesgos; no se dispone de evidencia cuantitativa de su rendimiento en producción.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se distribuye sin garantías y su uso en decisiones de inversión o cumplimiento regulatorio debe validarse con datos propios.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_BERT_ESG11
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Artículo asociado: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
