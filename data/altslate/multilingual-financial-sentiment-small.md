# altslate/multilingual-financial-sentiment-small

## Resumen

Multilingual financial sentiment (small) es un clasificador de sentimiento financiero desarrollado por altslate, un modelo encoder de 140 millones de parámetros construido sobre jhu-clsp/mmBERT-small. Su función es etiquetar noticias financieras, titulares y tuits como negativos, neutros o positivos en inglés y otros doce idiomas (alemán, francés, español, portugués, italiano, ruso, árabe, hindi, japonés, chino, coreano e indonesio). Resuelve el problema del análisis de sentimiento financiero multilingüe con un coste computacional bajo, ya que su tamaño es comparable a FinBERT y funciona con rapidez incluso en CPU.

El modelo se distribuye con licencia Apache-2.0 y todos sus datos de entrenamiento son de uso comercial, lo que lo diferencia de alternativas como ProsusAI/finbert, cuya licencia CC BY-NC-SA 4.0 restringe el uso comercial. Se ofrece en dos variantes: esta versión small (140M) y una base de 307M parámetros con mejor rendimiento en tuits y en el corpus Financial PhraseBank.

La relevancia actual del modelo reside en su combinación de multilingüismo real (trece idiomas), licencia permisiva y eficiencia: es un encoder de 140M parámetros que puede desplegarse en infraestructura modesta, con resultados competitivos frente a modelos generativos mucho mayores en la tarea específica de clasificación de sentimiento en tuits financieros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small) |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, pt, it, ru, ar, hi, ja, zh, ko, id (13 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, concretamente un fine-tuning de jhu-clsp/mmBERT-small, con 140 millones de parámetros totales. Se trata de un clasificador de secuencias (text-classification) que produce tres etiquetas: negative, neutral y positive. Al ser un encoder y no un modelo generativo, su inferencia es considerablemente más rápida y ligera que la de un LLM decoder-only de tamaño comparable.

El entrenamiento se realizó sobre 49.865 textos financieros en inglés procedentes del dataset NOSIBLE/financial-sentiment (licencia ODC-BY), compuesto por 30.000 párrafos y 20.000 frases sueltas. Las etiquetas originales de NOSIBLE no se utilizaron: cada texto fue reetiquetado por el modelo Ornith-1.5-35B-A3B (licencia MIT). A partir de esos textos se generaron 23.615 traducciones a doce idiomas adicionales (japonés, chino, alemán, francés, español, árabe, hindi, portugués, coreano, italiano, ruso e indonesio) mediante el mismo modelo Ornith, conservando cada traducción la etiqueta de su texto inglés de origen. No se especifica en la información disponible si se aplicaron técnicas de RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación de sentimiento financiero en tres clases (negativo, neutro, positivo) para noticias, titulares y tuits.
- Soporte multilingüe en trece idiomas: inglés, alemán, francés, español, portugués, italiano, ruso, árabe, hindi, japonés, chino, coreano e indonesio.
- Procesamiento de textos cortos (titulares, tuits) y de párrafos financieros más extensos.
- Inferencia rápida en CPU gracias a su tamaño de 140M parámetros.
- Integración con la librería transformers mediante pipeline de text-classification.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; es exclusivamente un clasificador.

## Casos de uso

- Análisis de sentimiento de noticias financieras en tiempo real: el modelo puede clasificar titulares y artículos de agencias en varios idiomas para alimentar paneles de monitorización de mercado, aprovechando su velocidad de inferencia en CPU.
- Procesamiento de tuits financieros (FinTwit): entrenado parcialmente con datos de tuits financieros, resulta adecuado para medir el sentimiento de publicaciones en redes sociales sobre acciones y activos concretos.
- Filtrado y enrutamiento de alertas: en un sistema de alertas de trading, el modelo puede etiquetar automáticamente comunicados de empresas y descartar o priorizar según el sentimiento detectado.
- Análisis multilingüe de informes corporativos: permite procesar comunicados de prensa y resultados trimestrales en español, alemán, francés, japonés o chino sin necesidad de modelos separados por idioma.
- Enriquecimiento de datasets financieros: útil para etiquetar grandes volúmenes de texto histórico con sentimiento y construir series temporales de opinión de mercado.
- Moderación y clasificación de contenido en foros de inversión: puede clasificar mensajes de comunidades financieras para detectar tono negativo o positivo y priorizar la revisión humana.
- Integración en pipelines de datos con Hugging Face Inference Endpoints: al ser compatible con text-embeddings-inference y endpoints, puede desplegarse como servicio de clasificación en producción con coste reducido.

## Benchmarks y rendimiento

Resultados de macro-F1 en tres conjuntos de test retenidos, según la model card del autor:

| Modelo | Tamano | Licencia | Tuits | Multilingue | PhraseBank |
|---|---|---|---|---|---|
| Este modelo | 140M | Apache-2.0 | 0.849 | 0.734 | 0.891 |
| altslate/multilingual-financial-sentiment-base | 307M | Apache-2.0 | 0.870 | 0.733 | 0.928 |
| StephanAkkerman/FinTwitBERT-sentiment | 110M | MIT | 0.795 | 0.367 | 0.712 |
| mrm8488/distilroberta-financial-news-sentiment | 82M | Apache-2.0 | 0.706 | 0.327 | 0.998* |
| ProsusAI/finbert | 110M | CC BY-NC-SA 4.0 | 0.668 | 0.356 | 0.960* |
| ahmedrachid/FinancialBERT-Sentiment-Analysis | 110M | no declarada | 0.654 | 0.333 | 0.985* |
| Horizon-Labs/multilingual-sentiment-small | 140M | Apache-2.0 | 0.523 | 0.534 | 0.464 |
| Horizon-Labs/multilingual-sentiment-base | 307M | Apache-2.0 | 0.546 | 0.559 | 0.498 |
| NOSIBLE/financial-sentiment-v1.2-base (LLM generativo) | 600M | Apache-2.0 | 0.766 | 0.768 | 0.976 |

\* Entrenados sobre Financial PhraseBank (in-domain).

Macro-F1 multilingüe por idioma:

| Modelo | ar | de | en | es | fr | ja | zh |
|---|---|---|---|---|---|---|---|
| Este modelo | 0.685 | 0.741 | 0.724 | 0.718 | 0.736 | 0.763 | 0.723 |
| NOSIBLE v1.2 (600M) | 0.664 | 0.768 | 0.794 | 0.747 | 0.739 | 0.789 | 0.823 |
| Horizon-Labs sentiment-base | 0.515 | 0.551 | 0.512 | 0.557 | 0.526 | 0.604 | 0.591 |
| FinTwitBERT | 0.115 | 0.341 | 0.615 | 0.220 | 0.279 | 0.188 | 0.200 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (140M parámetros en fp32 ocupan aproximadamente 560 MB); en fp16 o int8, menos de 300 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también funciona en CPU sin GPU dedicada.
- Cabe en cualquier GPU consumer e incluso en dispositivos de gama baja; el tamaño del repositorio es de 0,6 GB.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, Hugging Face Inference Endpoints, y servidores compatibles con la API de transformers.
- Latencia y throughput: no se han publicado mediciones específicas en la información disponible; el autor indica que "funciona rápido en CPU" por su tamaño de 140M parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tuits (F1) | Multilingue (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 140M | no disponible | 0.849 | 0.734 | Apache-2.0 | Hugging Face |
| altslate/multilingual-financial-sentiment-base | 307M | no disponible | 0.870 | 0.733 | Apache-2.0 | Hugging Face |
| ProsusAI/finbert | 110M | no disponible | 0.668 | 0.356 | CC BY-NC-SA 4.0 | Hugging Face |
| NOSIBLE/financial-sentiment-v1.2-base | 600M | no disponible | 0.766 | 0.768 | Apache-2.0 | Hugging Face |

Frente a ProsusAI/finbert, este modelo ofrece mejor rendimiento en tuits (0.849 frente a 0.668) y multilingüe (0.734 frente a 0.356), además de una licencia Apache-2.0 que permite uso comercial, mientras que finbert restringe el uso comercial con CC BY-NC-SA 4.0. Frente a la variante base de altslate (307M), el modelo small pierde algo de rendimiento en tuits (0.849 frente a 0.870) y en PhraseBank (0.891 frente a 0.928) pero mantiene un rendimiento multilingüe prácticamente idéntico (0.734 frente a 0.733) con menos de la mitad de parámetros. Frente a NOSIBLE v1.2 (600M, generativo), el modelo small es mejor en tuits (0.849 frente a 0.766) pero peor en multilingüe (0.734 frente a 0.768) y en PhraseBank (0.891 frente a 0.976).

## Limitaciones y advertencias

- El árabe es el idioma con peor rendimiento (macro-F1 de 0.685), por lo que su uso en ese idioma requiere cautela.
- El modelo tiende a clasificar como positivos más anuncios rutinarios de lo que lo hace la variante base (por ejemplo, el anuncio de un dividendo).
- Los modelos entrenados específicamente sobre Financial PhraseBank obtienen mejores resultados en ese corpus, aunque sus puntuaciones son in-domain y no comparables directamente.
- Riesgo de alucinación bajo en el sentido generativo (es un clasificador, no genera texto), pero puede producir clasificaciones erróneas en textos ambiguos o con ironía.
- No se especifica la longitud máxima de contexto soportada, lo que limita la planificación para documentos muy extensos.
- No dispone de capacidades generativas, de tool calling ni de razonamiento multi-paso; su uso está acotado a clasificación.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datasets de origen (ODC-BY para NOSIBLE) en caso de redistribución de datos derivados.
- El modelo se creó en diciembre de 2026 y cuenta con cero descargas y cero likes en el momento de la consulta, por lo que su validación por la comunidad es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/multilingual-financial-sentiment-small
- Variante base (307M): https://huggingface.co/altslate/multilingual-financial-sentiment-base
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset NOSIBLE/financial-sentiment: https://huggingface.co/datasets/NOSIBLE/financial-sentiment
- Dataset zeroshot/twitter-financial-news-sentiment: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset Kenpache/multilingual-financial-sentiment: https://huggingface.co/datasets/Kenpache/multilingual-financial-sentiment
- Dataset Financial PhraseBank: https://huggingface.co/datasets/gtfintechlab/financial_phrasebank_sentences_allagree
- Modelo de referencia FinTwitBERT: https://huggingface.co/StephanAkkerman/FinTwitBERT-sentiment
- Modelo de referencia ProsusAI/finbert: https://huggingface.co/ProsusAI/finbert
- Modelo de referencia NOSIBLE v1.2: https://huggingface.co/NOSIBLE/financial-sentiment-v1.2-base
