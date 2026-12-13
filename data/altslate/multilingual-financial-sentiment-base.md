# altslate/multilingual-financial-sentiment-base

## Resumen

El modelo `altslate/multilingual-financial-sentiment-base` es un clasificador de sentimiento financiero multilingüe desarrollado por el usuario altslate. Se trata de un encoder de 307 millones de parámetros derivado de `jhu-clsp/mmBERT-base`, una arquitectura ModernBERT multilingüe, afinado para etiquetar noticias financieras, titulares y tuits como negativos, neutros o positivos en inglés y otras doce lenguas (alemán, francés, español, portugués, italiano, ruso, árabe, hindi, japonés, chino, coreano e indonesio).

El problema que aborda es la falta de clasificadores de sentimiento financiero que funcionen de forma fiable fuera del inglés y que además sean utilizables comercialmente. Muchos de los modelos populares en esta categoría (FinBERT de ProsusAI, FinancialBERT) tienen licencias no comerciales o no declaradas, y su rendimiento en otros idiomas es prácticamente nulo. Este modelo se publica bajo Apache-2.0 y entrena exclusivamente con fuentes que permiten uso comercial.

Su relevancia radica en la combinación de tres factores: tamaño contenido (307M) que permite inferencia rápida en CPU y GPU, cobertura real de trece idiomas con macro-F1 por encima de 0,66 en todos ellos, y un rendimiento en tuits financieros (0,870 macro-F1) superior al de alternativas generativas más grandes. Está pensado como componente de pipelines de análisis de noticias, señales de trading o monitorización de medios, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional), basado en jhu-clsp/mmBERT-base |
| Parametros totales | 307.532.547 (307M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en fp32/fp16; admite cuantizacion dinamica via PyTorch y exportacion a GGUF/ONNX por herramientas externas) |
| Idiomas soportados | en, de, fr, es, pt, it, ru, ar, hi, ja, zh, ko, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingüe con 307M de parámetros. La cabeza de clasificación es una capa lineal sobre la representación del token de clasificación, con tres clases de salida (negative, neutral, positive). La arquitectura ModernBERT incorpora atención con rotaciones posicionales y capas alternas de atención global y local, lo que reduce el coste computacional frente a un transformer clásico a igualdad de contexto.

El entrenamiento se realizó durante una sola época, con learning rate 3e-5 y batch size 32, sobre tres fuentes: 49.865 textos financieros en inglés del dataset `NOSIBLE/financial-sentiment` (ODC-BY) reetiquetados con el modelo generativo Ornith-1.5-35B-A3B (MIT); 23.615 traducciones de esos textos a doce idiomas generadas por el mismo modelo, conservando la etiqueta del original y descartando traducciones defectuosas; y 8.043 tuits etiquetados por humanos del split de entrenamiento de `zeroshot/twitter-financial-news-sentiment` (MIT). Se eliminaron las 1.500 filas reservadas para desarrollo y cualquier tuit presente también en el split de test. No se empleó RLHF ni DPO: es un ajuste supervisado estándar de clasificación.

## Capacidades

- Clasificación de sentimiento financiero en tres clases (negativo, neutro, positivo) sobre titulares, párrafos de noticias y tuits.
- Cobertura multilingüe real en trece idiomas, con macro-F1 individual entre 0,669 (árabe) y 0,766 (japonés).
- Inferencia rápida en CPU y GPU gracias a su tamaño de 307M de parámetros.
- Integración directa con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles, según los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.
- Salida con puntuación de confianza por clase, útil para umbrales y filtrado en producción.

## Casos de uso

- Monitorización de noticias financieras en tiempo real: el modelo clasifica titulares de agencias y medios en varios idiomas y permite construir un feed de sentimiento agregado por activo o sector. Su velocidad en CPU facilita desplegarlo junto al ingestor de noticias sin GPU dedicada.
- Señales de trading algorítmico: integrado en un pipeline que procesa tuits de FinTwit y titulares, genera una puntuación de sentimiento por ticker que puede combinarse con indicadores técnicos. El macro-F1 de 0,870 en tuits lo hace adecuado para este dominio específico.
- Análisis de sentimiento de resultados corporativos multinacionales: al cubrir trece idiomas, una misma empresa puede evaluarse a partir de prensa en japonés, alemán o hindi sin necesidad de traducir previamente, evitando pérdida de matiz en la traducción.
- Enrutamiento y priorización en mesas de análisis: clasificar automáticamente grandes volúmenes de documentos y destacar los de sentimiento negativo para revisión humana, reduciendo el tiempo de triaje.
- Investigación académica en finanzas computacionales: al ser Apache-2.0 y no entrenar con Financial PhraseBank (licencia no comercial), permite reproducir experimentos y publicar resultados sin restricciones de licencia sobre los datos de entrenamiento.
- Moderación y alertas en comunidades de inversión: detectar mensajes con tono negativo o positivo en foros multilingües para activar alertas o moderar contenido, con la ventaja de funcionar en foros en árabe, coreano o indonesio.
- Enriquecimiento de bases de datos de eventos financieros: etiquetar corpus históricos de noticias para construir series temporales de sentimiento por empresa y país, aprovechando la cobertura de idiomas y la licencia permisiva.

## Benchmarks y rendimiento

Macro-F1 en tres conjuntos de test retenidos, ejecutados una sola vez tras seleccionar el checkpoint con datos de desarrollo:

| Modelo | Tamano | Licencia | Tweets | Multilingue | Phrasebank |
|---|---|---|---|---|---|
| Este modelo | 307M | Apache-2.0 | 0,870 | 0,733 | 0,928 |
| StephanAkkerman/FinTwitBERT-sentiment | 110M | MIT | 0,795 | 0,367 | 0,712 |
| mrm8488/distilroberta-financial-news-sentiment-analysis | 82M | Apache-2.0 | 0,706 | 0,327 | 0,998* |
| ProsusAI/finbert | 110M | CC BY-NC-SA 4.0 | 0,668 | 0,356 | 0,960* |
| ahmedrachid/FinancialBERT-Sentiment-Analysis | 110M | No declarada | 0,654 | 0,333 | 0,985* |
| Horizon-Labs/multilingual-sentiment-small | 140M | Apache-2.0 | 0,523 | 0,534 | 0,464 |
| Horizon-Labs/multilingual-sentiment-base | 307M | Apache-2.0 | 0,546 | 0,559 | 0,498 |
| NOSIBLE/financial-sentiment-v1.2-base (LLM generativo) | 600M | Apache-2.0 | 0,766 | 0,768 | 0,976 |

\* Entrenados con Financial PhraseBank, por lo que su puntuación en ese conjunto es in-domain.

Desglose de macro-F1 multilingüe por idioma:

| Modelo | ar | de | en | es | fr | ja | zh |
|---|---|---|---|---|---|---|---|
| Este modelo | 0,669 | 0,733 | 0,726 | 0,717 | 0,749 | 0,766 | 0,727 |
| NOSIBLE v1.2 (600M) | 0,664 | 0,768 | 0,794 | 0,747 | 0,739 | 0,789 | 0,823 |
| Horizon-Labs sentiment-base | 0,515 | 0,551 | 0,512 | 0,557 | 0,526 | 0,604 | 0,591 |
| FinTwitBERT | 0,115 | 0,341 | 0,615 | 0,220 | 0,279 | 0,188 | 0,200 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en fp16 y 1,2 GB en fp32 para los pesos; el pico de memoria durante la inferencia depende de la longitud de secuencia y del batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para lotes pequeños; para alto throughput, A100, H100, L4 o T4 son adecuadas. En consumer, una RTX 3060, 4060 o superior es más que suficiente.
- Cabe holgadamente en GPU de consumo e incluso en CPU: el modelo está pensado para ejecutarse en CPU con latencias de milisegundos por muestra en lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline nativo), Text Embeddings Inference (TEI) para servir clasificación a escala, ONNX Runtime y exportación a GGUF para llama.cpp/Ollama mediante conversión externa. También es compatible con endpoints compatibles según los tags del repositorio.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no hay datos medidos que citar.

## Comparativa con modelos similares

| Criterio | Este modelo | ProsusAI/finbert | FinTwitBERT-sentiment | NOSIBLE v1.2-base |
|---|---|---|---|---|
| Parametros | 307M | 110M | 110M | 600M |
| Tipo | Encoder clasificador | Encoder clasificador | Encoder clasificador | LLM generativo |
| Idiomas | 13 | Solo inglés | Solo inglés | Multilingüe (sin detallar) |
| Contexto | No disponible | 512 tokens | 512 tokens | No disponible |
| Tweets (macro-F1) | 0,870 | 0,668 | 0,795 | 0,766 |
| Multilingüe (macro-F1) | 0,733 | 0,356 | 0,367 | 0,768 |
| Phrasebank (macro-F1) | 0,928 | 0,960* | 0,712 | 0,976 |
| Licencia | Apache-2.0 | CC BY-NC-SA 4.0 | MIT | Apache-2.0 |
| Uso comercial | Sí | No | Sí | Sí |

\* In-domain: entrenado con Financial PhraseBank.

Frente a FinTwitBERT y finbert, la ventaja es la cobertura multilingüe y la licencia permisiva; frente a NOSIBLE v1.2, la ventaja es el rendimiento en tuits y el menor coste computacional, aunque NOSIBLE supera en el conjunto multilingüe y en phrasebank.

## Limitaciones y advertencias

- El árabe es el idioma más débil, con macro-F1 de 0,669, claramente por debajo del resto; conviene validar su uso en producción para ese idioma.
- En el conjunto multilingüe y en PhraseBank, el modelo generativo NOSIBLE v1.2 (600M) obtiene mejores resultados (0,768 frente a 0,733 y 0,976 frente a 0,928); si el caso de uso no requiere tuits, NOSIBLE puede ser preferible.
- Los modelos entrenados con Financial PhraseBank (finbert, mrm8488, FinancialBERT) puntúan más alto en ese conjunto por ser in-domain; la comparación directa en ese benchmark favorece artificialmente a esos modelos.
- Las etiquetas de entrenamiento de los textos en inglés y de las traducciones fueron generadas por un modelo (Ornith-1.5-35B-A3B), no por anotadores humanos; esto puede introducir sesgos y errores sistemáticos heredados del etiquetador, especialmente en dominios financieros poco representados.
- Las traducciones automáticas pueden contener artefactos o pérdida de matiz financiero; el autor descartó traducciones defectuosas, pero no hay garantía de calidad uniforme en los doce idiomas traducidos.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas con alta confianza en textos ambiguos, irónicos o fuera de dominio.
- Sesgos conocidos: no se documentan análisis de sesgo demográfico, geográfico o de sector; el corpus de entrenamiento está dominado por textos en inglés y tuits financieros, lo que puede infrarepresentar mercados emergentes.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que las fuentes de entrenamiento permiten uso comercial; conviene revisar los términos de los datasets originales (ODC-BY y MIT) si se redistribuye el modelo.
- No es un modelo generativo: no puede redactar resúmenes, responder preguntas ni razonar; su uso está limitado a clasificación de tres clases.
- No se especifica la longitud máxima de contexto soportada en la información disponible; para documentos largos habrá que truncar o segmentar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/multilingual-financial-sentiment-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset NOSIBLE/financial-sentiment: https://huggingface.co/datasets/NOSIBLE/financial-sentiment
- Dataset zeroshot/twitter-financial-news-sentiment: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset Kenpache/multilingual-financial-sentiment: https://huggingface.co/datasets/Kenpache/multilingual-financial-sentiment
- Financial PhraseBank (all-agree): https://huggingface.co/datasets/gtfintechlab/financial_phrasebank_sentences_allagree
- Modelo comparable FinTwitBERT: https://huggingface.co/StephanAkkerman/FinTwitBERT-sentiment
- Modelo comparable ProsusAI/finbert: https://huggingface.co/ProsusAI/finbert
- Modelo comparable NOSIBLE v1.2-base: https://huggingface.co/NOSIBLE/financial-sentiment-v1.2-base
- Modelo comparable Horizon-Labs sentiment-base: https://huggingface.co/Horizon-Labs/multilingual-sentiment-base
- Modelo comparable mrm8488 distilroberta: https://huggingface.co/mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis
- Modelo comparable FinancialBERT: https://huggingface.co/ahmedrachid/FinancialBERT-Sentiment-Analysis
