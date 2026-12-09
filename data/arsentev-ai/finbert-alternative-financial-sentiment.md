# arsentev-ai/finbert-alternative-financial-sentiment

## Resumen

`arsentev-ai/finbert-alternative-financial-sentiment` es un modelo de clasificación de sentimiento financiero en inglés, publicado por Evgenii Arsentev bajo licencia MIT. Se posiciona explícitamente como una alternativa abierta y comercialmente usable a `ProsusAI/finbert`, del que replica la interfaz: misma pipeline `text-classification`, mismas etiquetas (`positive`, `negative`, `neutral`) y mismo orden de índices, de modo que la sustitución se reduce a cambiar el identificador del modelo en una línea de código.

Técnicamente es un DeBERTa-v3 xsmall (`microsoft/deberta-v3-xsmall`, 12 capas, dimensión oculta 384) con una cabeza de clasificación de secuencia, 70,8 millones de parámetros incluyendo embeddings y una longitud máxima de secuencia de 512 tokens. Se ha entrenado mediante destilación de conocimiento desde un profesor DeBERTa-v3-large afinado para sentimiento financiero, que etiquetó con soft labels textos financieros abiertos; el alumno se entrenó con esas etiquetas suaves junto con las etiquetas humanas disponibles.

Su relevancia actual es doble: por un lado, es más pequeño y rápido que FinBERT (71M frente a 109M parámetros; 47 frente a 22,4 textos por segundo en CPU y 1275 frente a 566 en GPU según el autor) y, por otro, su licencia MIT elimina la restricción no comercial de FinBERT (CC BY-NC-SA 4.0), lo que permite integrarlo en productos y servicios de pago sin fricción legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (microsoft/deberta-v3-xsmall), 12 capas, hidden size 384, con cabeza de clasificación de secuencia |
| Parametros totales | 70.831.107 (incluye embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens máximo; evaluado a 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v3 en su variante xsmall, con 12 capas y dimensión oculta 384, al que se añade una cabeza de clasificación de secuencia para tres clases (positivo, negativo, neutro). No emplea atención lineal, SSM ni decodificación especulativa: es un clasificador discriminativo estándar de la familia BERT/DeBERTa, pensado para inferencia de baja latencia sobre textos cortos y medios.

El entrenamiento se basa en destilación de conocimiento. Primero se afinó un profesor DeBERTa-v3-large para sentimiento financiero sobre 43.585 frases etiquetadas procedentes de `zeroshot/twitter-financial-news-sentiment` (MIT), `Jean-Baptiste/financial_news_sentiment` (MIT) y `NOSIBLE/financial-sentiment` (ODC-By, registros anteriores a 2025). Después, el profesor etiquetó con soft labels textos financieros abiertos en inglés y el alumno se entrenó con esas etiquetas suaves combinadas con las etiquetas humanas donde estaban disponibles. El autor declara que solo se usaron datos cuyas licencias permiten redistribuir los pesos bajo MIT. Los conjuntos de evaluación (Financial PhraseBank, FiQA, SEntFiN y FinEntity) son etiquetados por humanos y, según la model card, ninguno se utilizó para entrenar el modelo.

## Capacidades

- Clasificación de sentimiento financiero en tres clases (`positive`, `negative`, `neutral`) sobre texto en inglés, con scores de probabilidad por etiqueta mediante `top_k=None`.
- Compatibilidad directa con la pipeline `text-classification` de Transformers y con las etiquetas de FinBERT, lo que permite sustituir un modelo por otro sin reescribir el código de integración.
- Procesamiento de documentos de hasta 512 tokens, adecuado para titulares, tuits, párrafos de noticias y fragmentos de informes.
- Inferencia de alto rendimiento en CPU (47 textos/s con 8 hilos) y en GPU (1275 textos/s), según las mediciones del autor.
- Compatible con Text Embeddings Inference y con endpoints de Hugging Face, según los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es exclusivamente un clasificador.

## Casos de uso

- Análisis de sentimiento de noticias financieras en tiempo real: ingesta de titulares y teletipos, clasificación por lotes a 1275 textos/s en GPU y agregación de un indicador de tono de mercado por activo o sector. El tamaño reducido y la ventana de 512 tokens permiten procesar volúmenes altos con coste bajo.
- Monitorización de redes sociales y tuits financieros: el modelo se entrenó con datos de Twitter financiero, por lo que es adecuado para medir el sentimiento de menciones de tickers y detectar giros de opinión antes de que se reflejen en el precio.
- Filtrado y enrutado de alertas en mesas de trading: clasificación de flujos de noticias para priorizar eventos negativos o positivos y descartar ruido neutro, con latencia de milisegundos en CPU.
- Análisis de transcripciones de earnings calls: división del texto en fragmentos de hasta 512 tokens y clasificación del tono por sección (declaraciones preparadas, preguntas y respuestas) para comparar el sentimiento de la dirección entre trimestres.
- Procesamiento de presentaciones regulatorias (SEC filings): clasificación del tono de secciones de riesgo, MD&A o comunicados para detectar cambios de lenguaje que anticipen revisiones o contingencias.
- Enriquecimiento de datasets y features para modelos cuantitativos: generación de variables de sentimiento a partir de corpus históricos de noticias, con la ventaja de que la licencia MIT permite redistribuir los pesos y los derivados en productos comerciales.
- Moderación y análisis de opinión en plataformas de inversión: clasificación de comentarios de usuarios en foros y apps de brokerage para resumir el clima de opinión sobre un valor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (Macro F1 y accuracy; no verificados de forma independiente):

| Dataset | Macro F1 | Accuracy |
|---|---|---|
| Financial PhraseBank (test) | 0,8347 | 0,8371 |
| FiQA Sentiment (test) | 0,6445 | 0,7064 |
| SEntFiN (test) | 0,8192 | 0,8156 |
| FinEntity (held-out half) | 0,7131 | 0,7019 |

Comparativa de Macro F1 y velocidad publicada en la model card:

| Modelo | Parámetros | CPU, textos/s | GPU, textos/s | Financial PhraseBank | FiQA | SEntFiN | FinEntity | Media | Licencia |
|---|---|---|---|---|---|---|---|---|---|
| arsentev-ai/finbert-alternative-financial-sentiment | 71M | 47,0 | 1275 | 0,835 | 0,644 | 0,819 | 0,713 | 0,753 | MIT |
| ProsusAI/finbert | 109M | 22,4 | 566 | 0,856* | 0,530 | 0,718 | 0,629 | 0,683 | CC BY-NC-SA 4.0 |

(*) FinBERT fue afinado sobre Financial PhraseBank, por lo que su resultado en ese conjunto no es una evaluación held-out. Las mediciones de velocidad usan los mismos 1.000 textos de test, lotes de 32, hasta 256 tokens, CPU con 8 hilos y GPU NVIDIA RTX PRO 4000 en fp32.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (70,8M parámetros, aproximadamente 283 MB de pesos más activaciones), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor midió 1275 textos/s en una NVIDIA RTX PRO 4000. Funciona igualmente en RTX 4090, RTX 3060, T4, A100 o H100, donde el cuello de botella será el preprocesado y no el modelo.
- CPU: viable para producción de bajo volumen; 47 textos/s con 8 hilos según el autor.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face (tag `endpoints_compatible`), ONNX Runtime o TorchScript para optimización. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa.
- Latencia y throughput: los únicos datos disponibles son los del autor (47 textos/s en CPU y 1275 en GPU con lotes de 32 y hasta 256 tokens); no hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 medio (4 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arsentev-ai/finbert-alternative-financial-sentiment | 71M | 512 | 0,753 | MIT | Hugging Face, Transformers |
| ProsusAI/finbert | 109M | 512 | 0,683 | CC BY-NC-SA 4.0 (no comercial) | Hugging Face, Transformers |
| yiyanghkust/finbert-tone | no disponible en la información proporcionada | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa solo puede establecerse con FinBERT, único modelo para el que la información proporcionada incluye cifras. Frente a él, el modelo de Arsentev es un 35% más pequeño, aproximadamente el doble de rápido en CPU y 2,25 veces más rápido en GPU, con una media de Macro F1 superior (0,753 frente a 0,683) y una licencia permisiva para uso comercial. FinBERT conserva ventaja en Financial PhraseBank (0,856 frente a 0,835), aunque con la salvedad de que fue afinado sobre ese conjunto.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe ni evaluación en otros idiomas.
- Ventana máxima de 512 tokens: los documentos largos deben fragmentarse, lo que puede diluir el sentimiento global o mezclar tonos de secciones distintas.
- El rendimiento cae de forma notable en FiQA (Macro F1 0,6445), un dominio de opiniones financieras de usuarios; el modelo es menos fiable fuera del registro de noticias y titulares.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o con sentimiento mixto; conviene calibrar umbrales sobre datos propios.
- Sesgos potenciales derivados del corpus de entrenamiento (tuits financieros, titulares y textos web), con posible sobrerrepresentación de ciertos sectores, empresas y registros lingüísticos.
- No es un modelo generativo: no puede explicar sus decisiones ni producir texto; para auditoría habrá que recurrir a técnicas externas de interpretabilidad.
- La licencia MIT permite uso comercial y redistribución, pero el autor declara no estar afiliado ni respaldado por Prosus ni por los autores de FinBERT; la comparación con FinBERT es meramente descriptiva.
- No hay pesos cuantizados publicados ni soporte nativo en llama.cpp u Ollama, lo que limita su despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/finbert-alternative-financial-sentiment
- Repositorio con código, scripts de entrenamiento y script de evaluación: https://github.com/arsentev-ai/finbert-alternative-financial-sentiment
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Modelo al que sustituye (FinBERT): https://huggingface.co/ProsusAI/finbert
- Paper de DeBERTa: https://arxiv.org/abs/1908.10063
- Dataset zeroshot/twitter-financial-news-sentiment: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset Jean-Baptiste/financial_news_sentiment: https://huggingface.co/datasets/Jean-Baptiste/financial_news_sentiment
- Dataset NOSIBLE/financial-sentiment: https://huggingface.co/datasets/NOSIBLE/financial-sentiment
- Dataset AlphaDojo/dojo_stock_news: https://huggingface.co/datasets/AlphaDojo/dojo_stock_news
- Dataset StephanAkkerman/financial-tweets-stocks: https://huggingface.co/datasets/StephanAkkerman/financial-tweets-stocks
- Dataset zcyeee/sp500-earnings-call-turns: https://huggingface.co/datasets/zcyeee/sp500-earnings-call-turns
- Dataset milosand1/sec-filings-tone: https://huggingface.co/datasets/milosand1/sec-filings-tone
