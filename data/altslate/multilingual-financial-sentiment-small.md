# altslate/multilingual-financial-sentiment-small

## Resumen

El modelo `altslate/multilingual-financial-sentiment-small` es un clasificador de sentimiento financiero multilingüe desarrollado por el usuario altslate. Se trata de un encoder de 140 millones de parámetros basado en `jhu-clsp/mmBERT-small`, afinado para etiquetar noticias financieras, titulares y tuits como negativos, neutros o positivos en inglés y otras doce lenguas (alemán, francés, español, portugués, italiano, ruso, árabe, hindi, japonés, chino, coreano e indonesio).

Su relevancia radica en que combina un tamaño reducido (comparable a FinBERT, 110M) con una licencia Apache-2.0 totalmente permisiva para uso comercial, algo inusual en modelos de sentimiento financiero, muchos de los cuales se entrenan sobre Financial PhraseBank (licencia no comercial) o carecen de licencia explícita. El modelo se distribuye en formatos safetensors y ONNX, con soporte para Transformers.js y Text Embeddings Inference, lo que facilita su despliegue en entornos de producción ligeros, incluidos navegadores y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base mmBERT-small) |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (el repo incluye pesos ONNX); no se detallan otros formatos cuantizados |
| Idiomas soportados | en, de, fr, es, pt, it, ru, ar, hi, ja, zh, ko, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT con 140M de parámetros, y se afina como clasificador de secuencias con tres etiquetas (negative, neutral, positive). Al ser un encoder bidireccional, no genera texto libre: produce una puntuación de sentimiento por secuencia, lo que lo hace adecuado para tareas de clasificación de alta velocidad y bajo coste computacional.

El entrenamiento utiliza dos conjuntos de datos: `NOSIBLE/financial-sentiment` y `zeroshot/twitter-financial-news-sentiment` (split de entrenamiento). Según la model card, todas las fuentes de entrenamiento permiten uso comercial y las etiquetas provienen únicamente de un modelo abierto con licencia MIT, a diferencia de otros modelos comparables que emplean etiquetas generadas por modelos cerrados (Claude y Gemini). No se especifican el número de tokens de entrenamiento ni detalles sobre el dataset multilingüe de ajuste, aunque la evaluación multilingüe se realiza sobre `Kenpache/multilingual-financial-sentiment`, un conjunto en el que el modelo no fue entrenado.

## Capacidades

- Clasificación de sentimiento financiero en tres clases: negativo, neutro y positivo.
- Procesamiento de noticias, titulares, comunicados y tuits financieros.
- Soporte multilingüe en 13 idiomas, con especial cobertura de árabe, alemán, inglés, español, francés, japonés y chino.
- Inferencia rápida en CPU gracias a su tamaño de 140M de parámetros.
- Exportación a ONNX y compatibilidad con Transformers.js para ejecución en navegador.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face.
- No soporta generación de texto, tool calling ni razonamiento multi-paso (es un clasificador, no un modelo generativo).

## Casos de uso

- Análisis de sentimiento de noticias financieras en tiempo real: el modelo clasifica titulares y artículos en múltiples idiomas con latencia baja en CPU, lo que permite integrarlo en pipelines de agregación de noticias para generar señales de mercado.
- Monitorización de redes sociales financieras: puede procesar tuits y mensajes de foros (entrenado específicamente en tuits financieros) para detectar cambios de sentimiento en torno a un ticker o empresa.
- Filtrado de alertas en sistemas de trading algorítmico: al puntuar noticias y comunicados, el modelo puede alimentar reglas de decisión o modelos de riesgo que reaccionen a sentimiento negativo o positivo.
- Enriquecimiento de bases de datos de investigación financiera: clasificación masiva de documentos históricos en varios idiomas para construir índices de sentimiento por empresa y periodo.
- Análisis de sentimiento en atención al cliente financiera: clasificación de reclamaciones o comunicaciones de clientes en distintos idiomas para priorizar casos negativos.
- Detección de riesgo reputacional: seguimiento de menciones públicas en 13 idiomas para identificar tendencias negativas antes de que escalen.
- Procesamiento en el navegador: gracias a la exportación ONNX y Transformers.js, puede ejecutarse en aplicaciones web sin backend para clasificar textos financieros introducidos por el usuario.

## Benchmarks y rendimiento

Macro-F1 en tres conjuntos de test retenidos (tweets: `zeroshot/twitter-financial-news-sentiment` validation, 2.388 filas; multilingüe: `Kenpache/multilingual-financial-sentiment`, 3.314 filas en ar, de, en, es, fr, ja, zh; phrasebank: Financial PhraseBank all-agree, 680 filas).

| Modelo | Tamano | Licencia | Tweets | Multilingue | Phrasebank |
|---|---|---|---|---|---|
| **Este modelo** | 140M | Apache-2.0 | 0.849 | 0.734 | 0.891 |
| altslate/multilingual-financial-sentiment-base | 307M | Apache-2.0 | 0.870 | 0.733 | 0.928 |
| StephanAkkerman/FinTwitBERT-sentiment | 110M | MIT | 0.795 | 0.367 | 0.712 |
| mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis | 82M | Apache-2.0 | 0.706 | 0.327 | 0.998* |
| ProsusAI/finbert | 110M | CC BY-NC-SA 4.0 | 0.668 | 0.356 | 0.960* |
| ahmedrachid/FinancialBERT-Sentiment-Analysis | 110M | No declarada | 0.654 | 0.333 | 0.985* |
| Horizon-Labs/multilingual-sentiment-small | 140M | Apache-2.0 | 0.523 | 0.534 | 0.464 |
| Horizon-Labs/multilingual-sentiment-base | 307M | Apache-2.0 | 0.546 | 0.559 | 0.498 |
| permissive-models/multilingual-financial-sentiment-base | 307M | Apache-2.0 | 0.856 | 0.774 | 0.969 |
| permissive-models/multilingual-financial-sentiment-small | 140M | Apache-2.0 | 0.841 | 0.748 | 0.960 |
| NOSIBLE/financial-sentiment-v1.2-base (LLM generativo) | 600M | Apache-2.0 | 0.766 | 0.768 | 0.976 |

\* Entrenados sobre Financial PhraseBank (in-domain).

Macro-F1 multilingüe por idioma:

| Modelo | ar | de | en | es | fr | ja | zh |
|---|---|---|---|---|---|---|---|
| **Este modelo** | 0.685 | 0.741 | 0.724 | 0.718 | 0.736 | 0.763 | 0.723 |
| permissive-models small (140M) | 0.676 | 0.760 | 0.758 | 0.722 | 0.737 | 0.787 | 0.741 |
| NOSIBLE v1.2 (600M) | 0.664 | 0.768 | 0.794 | 0.747 | 0.739 | 0.789 | 0.823 |
| Horizon-Labs sentiment-base | 0.515 | 0.551 | 0.512 | 0.557 | 0.526 | 0.604 | 0.591 |

Nota de la model card: los modelos de `permissive-models` publicados en noviembre de 2026 son mejores en el conjunto multilingüe y en phrasebank; este modelo solo supera en tweets por unos 0,01. La diferencia clave es que las etiquetas de `permissive-models` provienen en parte de modelos cerrados (Claude y Gemini), mientras que este modelo usa solo un modelo abierto con licencia MIT.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,2 GB en fp32/fp16 para 140M de parámetros; menos de 0,5 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: Transformers (pipeline), ONNX Runtime, Transformers.js, Text Embeddings Inference, endpoints de Hugging Face.
- Latencia y throughput: no se publican cifras concretas; al ser un encoder de 140M, la latencia esperada es de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multilingue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo** | 140M | No disponible | Sí (13 idiomas) | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| ProsusAI/finbert | 110M | 512 tokens (BERT estándar) | No (solo inglés) | CC BY-NC-SA 4.0 (no comercial) | Hugging Face |
| StephanAkkerman/FinTwitBERT-sentiment | 110M | No disponible | No (solo inglés) | MIT | Hugging Face |
| permissive-models/multilingual-financial-sentiment-small | 140M | No disponible | Sí | Apache-2.0 | Hugging Face |

La ventaja principal de este modelo frente a finbert y FinTwitBERT es la cobertura multilingüe y la licencia comercialmente permisiva. Frente a `permissive-models`, la diferencia está en el origen de las etiquetas de entrenamiento y en el rendimiento ligeramente superior en tuits.

## Limitaciones y advertencias

- Es un clasificador de tres clases; no genera explicaciones ni texto libre.
- El rendimiento en árabe (0,685) y en algunos idiomas es inferior al de inglés y japonés; la precisión puede degradarse en textos financieros muy técnicos o con jerga local.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede haber clasificaciones erróneas en textos ambiguos o sarcásticos.
- Aunque la licencia es Apache-2.0 y las fuentes de entrenamiento permiten uso comercial, conviene verificar las condiciones de los datasets originales (`NOSIBLE/financial-sentiment` y `zeroshot/twitter-financial-news-sentiment`) para usos específicos.
- El modelo fue entrenado en tuits financieros, por lo que su rendimiento en textos formales largos puede ser inferior al de modelos entrenados en noticias.
- No se dispone de información sobre la longitud máxima de contexto soportada; se recomienda validar con secuencias largas antes de usarlo en producción.
- Los modelos de `permissive-models` publicados posteriormente superan a este en multilingüe y phrasebank; si el caso de uso no es tuits, conviene evaluarlos.

## Enlaces

- Hugging Face: https://huggingface.co/altslate/multilingual-financial-sentiment-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Versión base (307M): https://huggingface.co/altslate/multilingual-financial-sentiment-base
- Dataset NOSIBLE/financial-sentiment: https://huggingface.co/datasets/NOSIBLE/financial-sentiment
- Dataset zeroshot/twitter-financial-news-sentiment: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset Kenpache/multilingual-financial-sentiment: https://huggingface.co/datasets/Kenpache/multilingual-financial-sentiment
- Dataset Financial PhraseBank: https://huggingface.co/datasets/gtfintechlab/financial_phrasebank_sentences_allagree
- Modelos comparables:
  - https://huggingface.co/StephanAkkerman/FinTwitBERT-sentiment
  - https://huggingface.co/mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis
  - https://huggingface.co/ProsusAI/finbert
  - https://huggingface.co/ahmedrachid/FinancialBERT-Sentiment-Analysis
  - https://huggingface.co/Horizon-Labs/multilingual-sentiment-small
  - https://huggingface.co/Horizon-Labs/multilingual-sentiment-base
  - https://huggingface.co/permissive-models/multilingual-financial-sentiment-base
  - https://huggingface.co/permissive-models/multilingual-financial-sentiment-small
  - https://huggingface.co/NOSIBLE/financial-sentiment-v1.2-base
