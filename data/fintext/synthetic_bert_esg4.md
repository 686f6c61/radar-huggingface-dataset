# FinText/Synthetic_BERT_ESG4

## Resumen

BERTsyn-ESG4 es un clasificador de texto basado en BERT desarrollado por FinText para la clasificación de contenido ESG (Environmental, Social and Governance) en textos financieros. El modelo parte de `google-bert/bert-base-uncased` y se ha ajustado (fine-tuning) sobre una muestra equilibrada de frases financieras sintéticas etiquetadas por consenso, cubriendo cuatro categorías: Environmental, Governance, Non-ESG y Social.

El problema que resuelve es la escasez de etiquetas en el análisis de texto financiero con criterios ESG. Para ello utiliza el marco de supervisión sintética generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). El modelo recibe una frase del dominio financiero y devuelve una de las cuatro categorías ESG.

Es relevante porque ofrece una alternativa de código abierto (licencia Apache 2.0) para tareas de clasificación ESG en un ámbito donde las anotaciones manuales son costosas y escasas, y porque demuestra un enfoque reproducible de generación de datos sintéticos con etiquetado por consenso. La arquitectura es BERT base (transformer encoder), con pesos en formato PyTorch/safetensors dentro de un repositorio de 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), inicializado desde google-bert/bert-base-uncased |
| Parametros totales | no disponible (el modelo base BERT-base tiene ~110 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base admite hasta 512 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio de 1,3 GB en la libreria transformers; se espera safetensors/PyTorch, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un BERT base (`google-bert/bert-base-uncased`) ajustado para clasificación de texto con cuatro clases. La arquitectura es un transformer encoder bidireccional con una cabeza de clasificación sobre la representación del token [CLS]. El entrenamiento parte de los pesos preentrenados de BERT-base y se realiza un fine-tuning supervisado sobre una muestra equilibrada de frases financieras sintéticas.

La supervisión se construye mediante el marco generate–tag–consensus: se generan frases financieras sintéticas, se etiquetan y se filtran mediante un mecanismo de consenso entre etiquetadores. El resultado es un conjunto de datos equilibrado entre las cuatro categorías (Environmental, Governance, Non-ESG y Social). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a un clasificador BERT).

## Capacidades

- Clasificación de texto en cuatro categorías ESG: Environmental (LABEL_0), Governance (LABEL_1), Non-ESG (LABEL_2) y Social (LABEL_3).
- Procesamiento de frases del dominio financiero en inglés.
- Integración directa con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatible con text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio: es un clasificador discriminativo.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Clasificación de informes y notas de prensa financieras: el modelo permite etiquetar automáticamente frases de documentos corporativos en una de las cuatro categorías ESG, facilitando el filtrado previo de grandes volúmenes de texto antes de un análisis más profundo.
- Screening de carteras con criterios ESG: se puede aplicar sobre noticias y comunicados de empresas para detectar menciones ambientales, sociales o de gobernanza y alimentar puntuaciones agregadas por compañía.
- Enriquecimiento de datasets financieros: útil para etiquetar corpus no anotados con categorías ESG y construir conjuntos de entrenamiento o validación para modelos posteriores.
- Monitorización de cumplimiento y reputación: clasificación de comunicaciones públicas para identificar riesgos de gobernanza o impacto social en tiempo casi real dentro de un pipeline de análisis de medios.
- Investigación académica en finanzas: el modelo sirve como línea base reproducible (licencia Apache 2.0) para estudios sobre divulgación ESG y análisis de texto financiero.
- Detección de contenido no ESG: la clase Non-ESG permite descartar frases irrelevantes en pipelines de extracción de información financiera, reduciendo el ruido antes de etapas de análisis semántico.
- Integración en APIs de análisis documental: al ser compatible con text-embeddings-inference y endpoints compatibles, puede desplegarse como servicio de clasificación dentro de plataformas de procesamiento de documentos financieros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repositorio (1,3 GB) y tratarse de un BERT base, la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM, aunque este dato no está confirmado en la ficha.
- GPU recomendadas: no disponible. Un modelo de esta categoría suele ejecutarse sin problemas en GPUs consumer, pero no se especifican modelos concretos en la información disponible.
- Cabe en consumer GPU: no disponible (no confirmado en la ficha).
- Opciones de despliegue: `transformers` (pipeline de text-classification), text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en `google-bert/bert-base-uncased`, pero no se han publicado comparativas con otros clasificadores ESG en la ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BERTsyn-ESG4 | no disponible | no disponible | apache-2.0 | Hugging Face (FinText/Synthetic_BERT_ESG4) |
| google-bert/bert-base-uncased | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas ESG especificas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se ha entrenado únicamente en inglés; no se garantiza su funcionamiento en castellano u otros idiomas.
- La supervisión procede de datos sintéticos etiquetados por consenso, por lo que puede heredar sesgos o errores del proceso de generación y etiquetado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en frases ambiguas o fuera del dominio financiero.
- No se han publicado métricas de evaluación (exactitud, F1, matriz de confusión) en la información disponible, lo que dificulta valorar su rendimiento en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el artículo asociado en trabajos académicos según indica el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación externa.
- No se especifican la longitud máxima de entrada ni los requisitos de hardware, datos necesarios para planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_BERT_ESG4
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Artículo citado: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
