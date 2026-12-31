# FinText/Synthetic_RoBERTa_Sentiment

## Resumen

RoBERTasyn-Sentiment es un clasificador de sentimiento a nivel de frase para texto financiero en inglés, desarrollado por FinText. Se inicializa a partir de `FacebookAI/roberta-base` (arquitectura transformer encoder-only de 125 millones de parámetros) y se ajusta sobre una muestra equilibrada de 1.500 frases financieras sintéticas etiquetadas por consenso, con 500 observaciones en cada una de las tres categorías: Negative, Neutral y Positive.

El modelo aborda el problema de la escasez de etiquetas en el análisis de texto financiero mediante el marco generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). La supervisión sintética permite entrenar clasificadores de sentimiento sin depender de grandes conjuntos anotados manualmente, lo que resulta relevante para dominios especializados donde la anotación experta es costosa.

Es un modelo pequeño y ligero (repo de 1,5 GB, pesos base de RoBERTa) pensado para integrarse en pipelines de análisis de noticias financieras, informes de resultados o comunicados corporativos mediante la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa-base) |
| Parametros totales | 125 millones (arquitectura RoBERTa-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de RoBERTa-base; no especificado en la model card) |
| Tipos de cuantizacion | No disponible (compatible con cuantización estándar de transformers/PyTorch, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch / safetensors (repo de 1,5 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de `FacebookAI/roberta-base`: un transformer encoder-only con 12 capas, 768 dimensiones de ocultación y 12 cabezas de atención, con 125 millones de parámetros. Sobre esta base se añade una cabeza de clasificación de secuencia para tres clases (Negative, Neutral, Positive).

El ajuste fino se realizó sobre una muestra equilibrada de 1.500 frases financieras sintéticas con etiquetado por consenso (500 por clase), generadas mediante el marco generate–tag–consensus del artículo citado. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un clasificador encoder-only). Tampoco se especifican hiperparámetros de entrenamiento ni innovaciones técnicas adicionales más allá del propio esquema de supervisión sintética.

## Capacidades

- Clasificación de sentimiento a nivel de frase en texto financiero en inglés, con tres etiquetas: Negative (LABEL_0), Neutral (LABEL_1) y Positive (LABEL_2).
- Procesamiento de frases y párrafos cortos dentro del límite de contexto de RoBERTa-base.
- Integración directa con la pipeline `text-classification` de `transformers`.
- Compatible con Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento explícito.

## Casos de uso

- Análisis de sentimiento de titulares financieros: el modelo clasifica titulares de prensa económica en Negative, Neutral o Positive, permitiendo construir índices de sentimiento diarios sobre feeds de noticias.
- Monitorización de comunicados de resultados: se pueden procesar frases de informes trimestrales o notas de prensa corporativas para detectar el tono de cada declaración y agregar señales por empresa o sector.
- Señales para estrategias cuantitativas: integrado en un pipeline de ingesta, el clasificador puede generar features de sentimiento por activo que alimenten modelos predictivos o sistemas de alerta.
- Filtrado y priorización de documentos: en un sistema de revisión documental, el modelo permite etiquetar grandes volúmenes de texto financiero y priorizar aquellos con sentimiento negativo para revisión humana.
- Análisis de redes sociales financieras: clasificación de publicaciones cortas de inversores o analistas para medir el ánimo de mercado en tiempo casi real.
- Enriquecimiento de bases de datos de research: etiquetado automático de corpus históricos de noticias o transcripciones para construir datasets de sentimiento financiero reutilizables.
- Detección de cambios de tono en series temporales: al aplicar el modelo frase a frase sobre informes sucesivos de una misma compañía, se pueden detectar deterioros o mejoras en el lenguaje corporativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB para los pesos (125 M de parámetros) más overhead de activaciones; en fp16/bf16 baja a unos 250 MB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 si se procesan grandes lotes en producción; para uso puntual basta una GPU de gama media o incluso CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI), y servidores de inferencia compatibles con endpoints de Hugging Face. No se documenta soporte específico de llama.cpp u Ollama (no aplica a un encoder de este tipo en el formato habitual).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un modelo de 125 M de parámetros, la latencia por frase es baja en GPU y aceptable en CPU por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_RoBERTa_Sentiment | 125 M | 512 tokens (RoBERTa-base) | Sentimiento financiero (3 clases) | No disponible | Hugging Face |
| FinBERT (ProsusAI/finbert) | 110 M (BERT-base) | 512 tokens | Sentimiento financiero (3 clases) | Apache 2.0 | Hugging Face |
| FinBERT-tone (yiyanghkust/finbert-tone) | 110 M (BERT-base) | 512 tokens | Tono financiero (3 clases) | Apache 2.0 | Hugging Face |
| Twitter-RoBERTa-base-sentiment | 125 M (RoBERTa-base) | 512 tokens | Sentimiento general en redes | No disponible | Hugging Face |

No hay datos de benchmarks publicados para este modelo que permitan comparar su rendimiento numérico frente a FinBERT u otras alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con 1.500 frases sintéticas etiquetadas por consenso; el volumen reducido y el origen sintético pueden limitar la generalización frente a datos reales de producción.
- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- La licencia no está especificada en la información disponible, por lo que el uso comercial presenta incertidumbre legal y debería consultarse con el autor antes de desplegarlo en producción.
- Es un clasificador de tres clases a nivel de frase; no captura sentimiento a nivel de documento ni relaciones entre frases.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas en frases ambiguas, irónicas o con jerga financiera poco representada en el conjunto sintético.
- El límite de contexto de RoBERTa-base (512 tokens) restringe el análisis a frases o párrafos cortos.
- No se documentan sesgos conocidos ni evaluaciones de robustez; se recomienda validar sobre un conjunto propio antes de usarlo en decisiones financieras.
- El modelo tiene 24 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_RoBERTa_Sentiment
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Artículo: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
