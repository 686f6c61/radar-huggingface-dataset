# arsentev-ai/finbert-alternative-financial-sentiment

## Resumen

`finbert-alternative-financial-sentiment` es un modelo de clasificación de sentimiento financiero en inglés desarrollado por arsentev-ai, pensado como sustituto directo de ProsusAI/finbert con licencia MIT tanto para código como para pesos. Se construye sobre `microsoft/deberta-v3-xsmall` (71 millones de parámetros) y clasifica texto financiero en tres etiquetas: `positive`, `negative` y `neutral`, manteniendo la misma interfaz de pipeline y el mismo orden de etiquetas que FinBERT.

Su relevancia radica en dos factores. Primero, la licencia: los pesos de FinBERT son CC BY-NC-SA 4.0, lo que impide el uso comercial, mientras que este modelo libera pesos bajo MIT. Segundo, la eficiencia: con 71M de parámetros frente a los 109M de FinBERT, reporta 47,0 textos por segundo en CPU de 8 hilos frente a 22,4, y 1.275 frente a 566 textos por segundo en una GPU.

El autor declara una macro-F1 media de 0,753 sobre cuatro conjuntos de test etiquetados por humanos y no usados en entrenamiento, frente a 0,683 de FinBERT; excluyendo Financial PhraseBank (donde FinBERT fue entrenado), la diferencia es 0,726 frente a 0,626. El modelo se distribuye en formato safetensors, con 99 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, backbone `microsoft/deberta-v3-xsmall`) |
| Parámetros totales | 70.831.107 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16 según el repo; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | safetensors |
| Tarea | text-classification (3 clases: positive, negative, neutral) |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | microsoft/deberta-v3-xsmall |
| Librería | transformers |
| Etiquetas | 0 = positive, 1 = negative, 2 = neutral |

## Arquitectura y entrenamiento

El modelo emplea un encoder DeBERTa-v3 de tamaño xsmall como backbone, con 70,8 millones de parámetros, seguido de una cabeza de clasificación de tres clases. DeBERTa-v3 introduce atención desacoplada y un preentrenador de embeddings mejorado respecto a DeBERTa-v2; el autor etiqueta el modelo con `deberta-v2` y `deberta-v3` en los tags, pero el `base_model` declarado es `microsoft/deberta-v3-xsmall`.

El entrenamiento se realizó mediante destilación de conocimiento y ajuste fino sobre una mezcla de siete conjuntos de datos financieros: `zeroshot/twitter-financial-news-sentiment`, `Jean-Baptiste/financial_news_sentiment`, `NOSIBLE/financial-sentiment`, `AlphaDojo/dojo_stock_news`, `StephanAkkerman/financial-tweets-stocks`, `zcyeee/sp500-earnings-call-turns` y `milosand1/sec-filings-tone`. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta por dataset ni si se aplicó RLHF o DPO (en un modelo de clasificación no es habitual). El autor referencia el paper arXiv:1908.10063 (DeBERTa) en los tags.

## Capacidades

- Clasificación de sentimiento financiero en inglés en tres clases: positivo, negativo y neutro.
- Compatible con el pipeline `text-classification` de transformers, con la misma firma que ProsusAI/finbert.
- Etiquetas y orden idénticos a FinBERT (0 positive, 1 negative, 2 neutral), lo que permite sustitución directa.
- Funciona sobre titulares de noticias financieras, tuits bursátiles, transcripciones de earnings calls y filings SEC, según los datasets de entrenamiento.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un clasificador discriminativo.
- Capacidad multilingüe limitada al inglés (idioma declarado: `en`).

## Casos de uso

- Análisis de titulares en tiempo real: clasificar flujos de noticias financieras en positivo, negativo o neutro para alimentar paneles de sentimiento de mercado; el modelo procesa 1.275 textos por segundo en GPU, suficiente para ingesta de alta frecuencia.
- Monitorización de redes sociales bursátiles: etiquetar tuits y posts sobre acciones para detectar cambios de opinión; el entrenamiento incluye `StephanAkkerman/financial-tweets-stocks` y `zeroshot/twitter-financial-news-sentiment`.
- Análisis de transcripciones de earnings calls: puntuar turnos de conversación de resultados trimestrales (dataset `zcyeee/sp500-earnings-call-turns`) para medir el tono de la dirección.
- Procesamiento de filings SEC: extraer el tono de comunicados regulatorios (dataset `milosand1/sec-filings-tone`) en pipelines de cumplimiento o análisis de riesgo.
- Señales cuantitativas: agregar el sentimiento diario por ticker como feature en modelos de predicción de precios o de volatilidad.
- Sustitución de FinBERT en productos comerciales: al tener licencia MIT en pesos y código, permite integrar el clasificador en SaaS financieros sin las restricciones no comerciales de FinBERT; el cambio es una línea de código en el pipeline.
- Clasificación en entornos sin GPU: con 47 textos por segundo en CPU de 8 hilos, es viable en servidores modestos o en procesos batch nocturnos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Dataset | Macro F1 | Accuracy |
|---|---|---|
| Financial PhraseBank (test) | 0,8347 | 0,8371 |
| FiQA Sentiment (test) | 0,6445 | 0,7064 |
| SEntFiN (test) | 0,8192 | 0,8156 |
| FinEntity (held-out half) | 0,7131 | 0,7019 |

Comparativa declarada por el autor frente a ProsusAI/finbert:

| Métrica | ProsusAI/finbert | Este modelo |
|---|---|---|
| Macro-F1 medio en 4 test sets | 0,683 | 0,753 |
| Macro-F1 sin PhraseBank | 0,626 | 0,726 |
| Parámetros | 109M | 71M |
| Textos/s en CPU (8 hilos) | 22,4 | 47,0 |
| Textos/s en GPU | 566 | 1.275 |
| Licencia de pesos | CC BY-NC-SA 4.0 | MIT |

Por dataset, el autor reporta: Financial PhraseBank 0,835 frente a 0,856 de FinBERT (FinBERT fue entrenado con ese conjunto); FiQA 0,644 frente a 0,530; SEntFiN 0,819 frente a 0,718; FinEntity 0,713 frente a 0,629. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, al no ser tareas aplicables a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 71M de parámetros, los pesos en fp32 ocupan aproximadamente 0,28 GB; en fp16, unos 0,14 GB. Con overhead de activaciones, cabe holgadamente en cualquier GPU con 1 GB o más de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) ejecuta el modelo con holgura; el cuello de botella será el throughput de batch, no la memoria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face, y servidores de inferencia estándar de transformers. No se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput estimados: 47,0 textos/s en CPU de 8 hilos y 1.275 textos/s en una GPU (setup no detallado en la información disponible).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (4 test sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arsentev-ai/finbert-alternative-financial-sentiment | 71M | no disponible | 0,753 (declarado) | MIT | Hugging Face |
| ProsusAI/finbert | 109M | 512 tokens (BERT base) | 0,683 (según el autor) | CC BY-NC-SA 4.0 | Hugging Face |
| microsoft/deberta-v3-xsmall | 70M | no disponible | no disponible | MIT | Hugging Face (modelo base, sin ajuste financiero) |

El modelo base `microsoft/deberta-v3-xsmall` no está ajustado para sentimiento financiero, por lo que no es un sustituto directo; se incluye como referencia de arquitectura y licencia. No se dispone de datos de otros clasificadores financieros comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; textos en otros idiomas no están cubiertos.
- Es un clasificador de tres clases; no genera explicaciones ni razonamiento, solo etiquetas y probabilidades.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en textos ambiguos, sarcásticos o con jerga financiera no vista en entrenamiento.
- Los benchmarks del model-index están marcados como `verified: false`; conviene reproducirlos con `evaluate.py` antes de tomar decisiones de producción.
- En Financial PhraseBank el modelo queda por debajo de FinBERT (0,835 frente a 0,856), porque FinBERT fue entrenado con ese conjunto; la ventaja se concentra en conjuntos no vistos.
- La longitud máxima de contexto no está documentada en la información disponible; textos largos (por ejemplo, filings completos) requerirán troceado previo.
- Aunque la licencia MIT permite uso comercial, el modelo hereda los sesgos de los datasets financieros de Twitter, noticias y filings, que sobrerrepresentan el mercado estadounidense y el inglés.
- No se documentan cuantizaciones oficiales ni soporte GGUF; el despliegue en llama.cpp no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/finbert-alternative-financial-sentiment
- Repositorio GitHub: https://github.com/arsentev-ai/finbert-alternative-financial-sentiment
- Licencia en GitHub: https://github.com/arsentev-ai/finbert-alternative-financial-sentiment/blob/main/LICENSE
- Releases: https://github.com/arsentev-ai/finbert-alternative-financial-sentiment/releases
- DOI Zenodo: https://doi.org/10.5281/zenodo.25011978
- Wikidata: https://www.wikidata.org/wiki/Q142435813
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Paper DeBERTa (arXiv:1908.10063): https://arxiv.org/abs/1908.10063
- Modelo de referencia FinBERT: https://huggingface.co/ProsusAI/finbert
