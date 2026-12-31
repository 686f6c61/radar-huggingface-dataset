# FinText/Synthetic_FinText_Base_Sentiment

## Resumen

FinTextBasesyn-Sentiment es un clasificador de sentimiento a nivel de frase para texto financiero en inglés, desarrollado por FinText. Se inicializa a partir de FinText-Base-2023, un modelo de lenguaje financiero basado en RoBERTa, y se ajusta finamente sobre una muestra equilibrada de 1.500 frases financieras sintéticas etiquetadas por consenso (500 por cada categoría: Negative, Neutral y Positive).

El modelo resuelve el problema de la escasez de etiquetas en análisis de texto financiero mediante un marco de supervisión sintética generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*. Su relevancia radica en que permite clasificar sentimiento financiero con un backbone específico de dominio y con control del sesgo de anticipación (look-ahead bias), ya que FinText publica backbones preentrenados por año (2007–2023).

La arquitectura es un transformer encoder tipo RoBERTa con pipeline de text-classification y tres clases de salida. El repositorio ocupa 1,5 GB y está orientado a inferencia en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (backbone FinText-Base-2023) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 1,5 GB en formato transformers/PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de FinText-Base-2023, un backbone RoBERTa preentrenado sobre texto financiero y descrito en el artículo *Re(Visiting) Large Language Models in Finance*. Sobre ese backbone se realiza un ajuste fino supervisado para clasificación de sentimiento en tres clases (Negative, Neutral, Positive) usando 1.500 frases financieras sintéticas equilibradas.

La supervisión sintética se genera mediante el marco generate–tag–consensus: se generan frases financieras sintéticas, se etiquetan y se consensúan las etiquetas entre múltiples anotadores o modelos. La designación de año (2023) corresponde al backbone preentrenado, no a los datos sintéticos de ajuste fino. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de sentimiento a nivel de frase en texto financiero con tres clases: Negative (LABEL_0), Neutral (LABEL_1) y Positive (LABEL_2).
- Procesamiento de texto en inglés de dominio financiero.
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Análisis de sentimiento de titulares financieros: el modelo clasifica frases cortas de noticias económicas en Negative, Neutral o Positive, lo que permite construir series temporales de sentimiento por empresa o sector.
- Monitorización de comunicados y notas de prensa: se puede aplicar a frases extraídas de comunicados corporativos para detectar tono negativo o positivo en tiempo casi real.
- Señales para estrategias cuantitativas: las etiquetas de sentimiento por frase pueden agregarse por día o por activo como feature en modelos de predicción de retornos o volatilidad.
- Investigación académica en finanzas: el uso de backbones por año (2007–2023) mitiga el look-ahead bias, lo que resulta adecuado para estudios de eventos y backtesting históricos.
- Filtrado y enriquecimiento de datasets: el clasificador puede etiquetar grandes volúmenes de frases financieras para construir datasets de entrenamiento o validación de otros modelos.
- Análisis de llamadas de resultados y transcripciones: aplicado a frases segmentadas de transcripciones, permite medir el tono de la dirección en cada intervención.
- Sistemas de alerta temprana: combinado con reglas de umbral sobre la proporción de frases negativas, puede alimentar alertas de riesgo reputacional o financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,5 GB, por lo que la inferencia en precisión completa o media precisión cabe previsiblemente en GPUs consumer, aunque el dato exacto no está confirmado.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio (1,5 GB), aunque no se documenta qué modelos concretos.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinText_Base_Sentiment | no disponible | no disponible | Sentimiento financiero (3 clases) | no disponible | Hugging Face |
| FinText-Base-2023 (backbone) | no disponible | no disponible | Modelo de lenguaje financiero | no disponible | Hugging Face / FinText.ai |
| FinBERT (referencia de dominio) | no disponible en la información | no disponible | Sentimiento financiero | no disponible en la información | no disponible en la información |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse sobre datos sintéticos, el modelo puede reflejar los sesgos del generador y del proceso de consenso.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas erróneas en frases ambiguas o fuera de dominio.
- Limitaciones de contexto o idioma: solo inglés; la longitud máxima de contexto no está documentada.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat de producción: el ajuste fino se realizó sobre solo 1.500 frases sintéticas equilibradas, lo que limita la cobertura de dominios y estilos; se recomienda validar en el corpus objetivo antes de desplegar.
- La designación de año (2023) del backbone implica que modelos ajustados para otros años deben obtenerse por separado a través de FinText.ai para evitar look-ahead bias en estudios históricos.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Base_Sentiment
- Artículo *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- FinText.ai: https://fintext.ai/
- Dataset FinText/Synthetic_Sentiment: https://huggingface.co/datasets/FinText/Synthetic_Sentiment
