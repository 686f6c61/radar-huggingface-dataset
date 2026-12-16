# altslate/multilingual-financial-sentiment-base

## Resumen

`altslate/multilingual-financial-sentiment-base` es un clasificador de sentimiento financiero de tipo encoder, con 307,5 millones de parámetros, afinado sobre el modelo base `jhu-clsp/mmBERT-base` (familia ModernBERT multilingüe). Clasifica titulares, noticias y tuits financieros en tres etiquetas: negativo, neutro y positivo. Lo desarrolla el usuario de Hugging Face `altslate` y se publica con licencia Apache-2.0.

Su relevancia radica en dos aspectos. Primero, cubre 13 idiomas (inglés, alemán, francés, español, portugués, italiano, ruso, árabe, hindi, japonés, chino, coreano e indonesio) en un único checkpoint, algo poco habitual en los clasificadores financieros, que suelen estar limitados al inglés. Segundo, toda la cadena de entrenamiento y los datos utilizados permiten uso comercial, a diferencia de FinBERT (CC BY-NC-SA 4.0) o de modelos entrenados con Financial PhraseBank, cuyo licenciamiento es no comercial.

Al ser un encoder de 307M y no un modelo generativo, la inferencia es rápida tanto en CPU como en GPU, y se distribuye también en formato ONNX para su uso con transformers.js y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | en, de, fr, es, pt, it, ru, ar, hi, ja, zh, ko, id (13) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

Datos adicionales del repositorio: tamaño del repo de 3,1 GB, pipeline `text-classification`, librería `transformers`, y compatibilidad declarada con `text-embeddings-inference` y endpoints. El checkpoint dispone de 36 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder de la familia ModernBERT con 307M de parámetros, diseñado para contexto largo y con atención optimizada. Sobre esa base se ha realizado un ajuste supervisado de clasificación de secuencias con tres clases (negativo, neutro, positivo).

El conjunto de entrenamiento combina dos fuentes: `NOSIBLE/financial-sentiment` y el split de entrenamiento de `zeroshot/twitter-financial-news-sentiment`. La model card indica que las etiquetas de entrenamiento provienen únicamente de un modelo abierto con licencia MIT, a diferencia de otros modelos comparables que emplean etiquetas generadas por modelos cerrados (Claude y Gemini). No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste adicionales como DPO o calibración de umbrales.

La evaluación se realizó con un protocolo pre-registrado: un único pase sobre los conjuntos de test tras seleccionar el checkpoint con datos de desarrollo separados. Los tres conjuntos de test son el split de validación de `zeroshot/twitter-financial-news-sentiment` (2.388 filas, in-domain), un subconjunto de `Kenpache/multilingual-financial-sentiment` (3.314 filas en ar, de, en, es, fr, ja y zh, dividido por hash de frase) y el split all-agree de Financial PhraseBank (680 filas, nunca visto en entrenamiento). El autor reconoce explícitamente que `permissive-models`, con modelos del mismo tamaño publicados en noviembre de 2026, supera a este modelo en el conjunto multilingüe y en PhraseBank.

## Capacidades

- Clasificación de sentimiento financiero en tres clases (negativo, neutro, positivo) para titulares, noticias, comunicados y tuits.
- Cobertura multilingüe en 13 idiomas, con especial atención a mercados no anglófonos (árabe, hindi, japonés, chino, coreano, indonesio).
- Clasificación de frases cortas y tuits con jerga financiera (tickers, referencias a resultados, dividendos, guías de ingresos).
- Inferencia rápida en CPU y GPU al tratarse de un encoder de 307M, no de un modelo generativo.
- Exportación a ONNX para despliegue en navegador o entornos sin Python mediante transformers.js.
- Compatible con `text-embeddings-inference` y endpoints gestionados de Hugging Face.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Monitorización de sentimiento de mercado en tiempo real: el modelo puede clasificar flujos de titulares y tuits financieros en 13 idiomas con latencia baja en CPU, lo que permite alimentar paneles de sentimiento por ticker o sector sin depender de GPU.
- Análisis de noticias multilingües para gestores de cartera: al cubrir árabe, hindi, japonés y chino además de las lenguas europeas, permite agregar sentimiento de fuentes locales que los clasificadores solo en inglés no capturan.
- Filtrado previo en pipelines de research cuantitativo: clasificar grandes volúmenes de texto financiero (noticias, informes, transcripciones) antes de pasarlos a un LLM generativo, reduciendo coste y latencia al reservar el modelo grande solo para los documentos relevantes.
- Señal de alerta en sistemas de risk management: detectar automáticamente comunicados o tuits con sentimiento negativo sobre una empresa cotizada para disparar revisiones manuales o alertas.
- Enriquecimiento de datasets para entrenamiento: etiquetar corpus financieros multilingües con un modelo Apache-2.0 cuyas etiquetas provienen de un modelo abierto MIT, lo que evita restricciones de licencia en la cadena de datos.
- Análisis de opinión en redes sociales financieras (FinTwit y equivalentes en otros idiomas): el modelo obtiene 0,870 de macro-F1 en el conjunto de tuits, el mejor resultado de su comparativa en ese dominio.
- Clasificación en el navegador o en el edge: gracias a la exportación ONNX y a transformers.js, puede ejecutarse en clientes web para clasificar texto financiero sin enviar datos a un servidor.

## Benchmarks y rendimiento

Macro-F1 sobre tres conjuntos de test retenidos. Los asteriscos indican modelos entrenados con Financial PhraseBank (in-domain).

| Modelo | Tamano | Licencia | Tweets | Multilingue | PhraseBank |
|---|---|---|---|---|---|
| **este modelo** | 307M | Apache-2.0 | **0.870** | **0.733** | 0.928 |
| StephanAkkerman/FinTwitBERT-sentiment | 110M | MIT | 0.795 | 0.367 | 0.712 |
| mrm8488/distilroberta-...-financial-news-sentiment-analysis | 82M | Apache-2.0 | 0.706 | 0.327 | 0.998* |
| ProsusAI/finbert | 110M | CC BY-NC-SA 4.0 | 0.668 | 0.356 | 0.960* |
| ahmedrachid/FinancialBERT-Sentiment-Analysis | 110M | no declarada | 0.654 | 0.333 | 0.985* |
| Horizon-Labs/multilingual-sentiment-small | 140M | Apache-2.0 | 0.523 | 0.534 | 0.464 |
| Horizon-Labs/multilingual-sentiment-base | 307M | Apache-2.0 | 0.546 | 0.559 | 0.498 |
| permissive-models/multilingual-financial-sentiment-base | 307M | Apache-2.0 | 0.856 | **0.774** | 0.969 |
| permissive-models/multilingual-financial-sentiment-small | 140M | Apache-2.0 | 0.841 | 0.748 | 0.960 |
| NOSIBLE/financial-sentiment-v1.2-base (LLM generativo) | 600M | Apache-2.0 | 0.766 | 0.768 | **0.976** |

Macro-F1 por idioma en el conjunto multilingüe:

| Modelo | ar | de | en | es | fr | ja | zh |
|---|---|---|---|---|---|---|---|
| **este modelo** | 0.669 | 0.733 | 0.726 | 0.717 | 0.749 | 0.766 | 0.727 |
| permissive-models base (307M) | 0.698 | 0.786 | 0.761 | 0.755 | 0.761 | 0.802 | 0.797 |
| NOSIBLE v1.2 (600M) | 0.664 | 0.768 | 0.794 | 0.747 | 0.739 | 0.789 | 0.823 |
| Horizon-Labs sentiment-base | 0.515 | 0.551 | 0.512 | 0.557 | 0.526 | 0.604 | 0.591 |
| FinTwitBERT | 0.115 | 0.341 | 0.615 | 0.220 | 0.279 | 0.188 | 0.200 |

El autor señala explícitamente que `permissive-models` supera a este modelo en el conjunto multilingüe y en PhraseBank, y que este modelo solo es mejor en tuits, por unos 0,01 puntos. La diferencia de origen de las etiquetas (modelos cerrados frente a un modelo abierto MIT) es el principal argumento del autor para preferir su checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa a partir del tamaño (307M parámetros), en fp32 serían aproximadamente 1,2 GB de pesos; en fp16/bf16 unos 0,6 GB; en int8 unos 0,3 GB. Estas cifras son estimaciones derivadas del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: no disponible. Al ser un encoder de 307M, cualquier GPU consumer reciente (RTX 3060, RTX 4090) puede ejecutarlo con holgura; también es viable en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM en fp16, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: `transformers` (pipeline de text-classification), ONNX Runtime, transformers.js, `text-embeddings-inference` y endpoints de Hugging Face. No se menciona compatibilidad explícita con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo indica que "se ejecuta rápido en CPU o GPU" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tweets (F1) | Multilingue (F1) | Licencia | Notas |
|---|---|---|---|---|---|---|
| **altslate/multilingual-financial-sentiment-base** | 307M | no disponible | **0.870** | 0.733 | Apache-2.0 | Etiquetas de modelo abierto MIT; 13 idiomas |
| permissive-models/multilingual-financial-sentiment-base | 307M | no disponible | 0.856 | **0.774** | Apache-2.0 | Mejor en multilingüe y PhraseBank; etiquetas parcialmente de modelos cerrados |
| NOSIBLE/financial-sentiment-v1.2-base | 600M | no disponible | 0.766 | 0.768 | Apache-2.0 | LLM generativo, no encoder; mejor en PhraseBank |
| ProsusAI/finbert | 110M | no disponible | 0.668 | 0.356 | CC BY-NC-SA 4.0 | Solo inglés; entrenado con PhraseBank; no comercial |
| StephanAkkerman/FinTwitBERT-sentiment | 110M | no disponible | 0.795 | 0.367 | MIT | Buen rendimiento en tuits en inglés; multilingüe muy limitado |

La comparativa muestra que, entre los modelos con licencia permisiva y cobertura multilingüe real, los principales competidores son `permissive-models` (mismo tamaño, mejor en multilingüe) y `NOSIBLE` (600M, generativo, mejor en PhraseBank). Frente a los clasificadores clásicos en inglés (FinBERT, FinTwitBERT), este modelo gana en cobertura idiomática y en rendimiento sobre tuits, pero pierde en PhraseBank frente a los modelos entrenados in-domain con esa fuente.

## Limitaciones y advertencias

- El propio autor reconoce que `permissive-models` supera a este modelo en el conjunto multilingüe (0,774 frente a 0,733) y en PhraseBank (0,969 frente a 0,928). Para texto no procedente de tuits, el autor recomienda preferir los modelos de `permissive-models`.
- El rendimiento en árabe (0,669) y en inglés (0,726) es inferior al de los modelos comparables; el árabe es el idioma con peor macro-F1 de la tabla por idioma.
- El test de tuits es in-domain (se entrenó con el split de entrenamiento de ese mismo dataset), por lo que el 0,870 puede sobreestimar el rendimiento en tuits financieros de otras fuentes o dominios.
- El modelo no se ha entrenado con Financial PhraseBank por su licencia no comercial; su 0,928 en ese conjunto no es directamente comparable con los modelos que sí lo usan en entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos o con sarcasmo, habituales en tuits financieros.
- No se documentan sesgos específicos del modelo ni análisis de sesgo por idioma o sector.
- La longitud de contexto no está publicada; aunque ModernBERT soporta contextos largos, no se indica el máximo efectivo tras el ajuste.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que los datos de entrenamiento deben verificarse individualmente si se redistribuye el modelo o los datasets derivados.
- El modelo tiene 36 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.
- No se han publicado requisitos de hardware, latencias ni throughput, lo que dificulta estimar costes de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/multilingual-financial-sentiment-base
- Versión small (140M): https://huggingface.co/altslate/multilingual-financial-sentiment-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset NOSIBLE/financial-sentiment: https://huggingface.co/datasets/NOSIBLE/financial-sentiment
- Dataset zeroshot/twitter-financial-news-sentiment: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset Kenpache/multilingual-financial-sentiment: https://huggingface.co/datasets/Kenpache/multilingual-financial-sentiment
- Dataset Financial PhraseBank (all-agree): https://huggingface.co/datasets/gtfintechlab/financial_phrasebank_sentences_allagree
- Modelo comparable permissive-models: https://huggingface.co/permissive-models/multilingual-financial-sentiment-base
- Modelo comparable NOSIBLE: https://huggingface.co/NOSIBLE/financial-sentiment-v1.2-base
- Modelo comparable FinTwitBERT: https://huggingface.co/StephanAkkerman/FinTwitBERT-sentiment
- Modelo comparable FinBERT: https://huggingface.co/ProsusAI/finbert
