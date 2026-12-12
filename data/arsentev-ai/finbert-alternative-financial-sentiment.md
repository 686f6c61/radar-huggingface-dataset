# arsentev-ai/finbert-alternative-financial-sentiment

## Resumen

Financial Sentiment es un clasificador de sentimiento financiero en ingles desarrollado por Evgenii Arsentev (arsentev-ai) que etiqueta texto como positivo, negativo o neutro. Se presenta explicitamente como una alternativa abierta a ProsusAI/finbert: mantiene el mismo pipeline de `text-classification` y los mismos nombres y orden de etiquetas, por lo que puede sustituir a FinBERT cambiando una linea de codigo. Con 70.831.107 parametros (frente a los 109M de FinBERT) y 283 MB de pesos en safetensors, es aproximadamente 1,5 veces mas pequeno y, segun el autor, 2,1 veces mas rapido en CPU.

El modelo se construye mediante destilacion de conocimiento sobre `microsoft/deberta-v3-xsmall`, un backbone DeBERTa-v3 de tipo transformer encoder con atencion desacoplada y embeddings de posicion relativos. Su relevancia practica esta en la licencia: FinBERT se distribuye bajo CC BY-NC-SA 4.0, lo que prohibe el uso comercial, mientras que este modelo usa licencia MIT, lo que lo hace apto para integrarse en productos y pipelines de produccion sin restricciones de explotacion comercial.

El modelo esta pensado para clasificacion de titulares de noticias financieras, tuits de mercado, transcripciones de llamadas de resultados e informes regulatorios, no como modelo generativo. Es un encoder pequeno y especializado, disenado para inferencia de alto rendimiento en CPU o GPU, con un contexto heredado del backbone DeBERTa-v3 (no declarado de forma explicita en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-xsmall, atencion desacoplada) |
| Parametros totales | 70.831.107 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone DeBERTa-v3-xsmall) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion via ONNX/PyTorch) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (3 clases: positive / negative / neutral) |
| Modelo base | microsoft/deberta-v3-xsmall |
| Tamano del repositorio | 0,3 GB |
| Descargas en Hugging Face | 60 |
| Compatibilidad | text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-xsmall afinado mediante destilacion de conocimiento. DeBERTa-v3 introduce atencion desacoplada (contenido y posicion calculados por separado) y embeddings de posicion relativos, lo que mejora la representacion de dependencias locales en textos cortos y medianos. El clasificador de tres clases se entrena sobre la salida del encoder para producir etiquetas de sentimiento financiero.

El entrenamiento combina varios conjuntos de datos financieros: `zeroshot/twitter-financial-news-sentiment`, `Jean-Baptiste/financial_news_sentiment`, `NOSIBLE/financial-sentiment`, `AlphaDojo/dojo_stock_news`, `StephanAkkerman/financial-tweets-stocks`, `zcyeee/sp500-earnings-call-turns` y `milosand1/sec-filings-tone`. La model card menciona destilacion de conocimiento como tecnica principal, pero no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no aplicable en un clasificador). El autor publica los scripts de entrenamiento y evaluacion en el repositorio de GitHub, lo que permite reproducir los resultados.

## Capacidades

- Clasificacion de sentimiento financiero en tres clases: positive, negative, neutral.
- Procesamiento de titulares de noticias, tuits, transcripciones de llamadas de resultados y fragmentos de informes SEC.
- Sustitucion directa de ProsusAI/finbert con el mismo pipeline y los mismos nombres de etiqueta.
- Inferencia en CPU y GPU, local, sin dependencia de servicios externos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador puro.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento de noticias en tiempo real: ingesta de titulares de agencias y clasificacion por polaridad para alimentar senales de trading o alertas de riesgo; el modelo esta entrenado con datos de noticias financieras y tuits de mercado.
- Monitorizacion de redes sociales financieras: clasificacion de tuits de cuentas de mercado (dataset StephanAkkerman/financial-tweets-stocks) para medir el tono del sentimiento minorista.
- Analisis de transcripciones de llamadas de resultados: procesamiento por turnos de las earnings calls (dataset zcyeee/sp500-earnings-call-turns) para detectar cambios de tono de la direccion.
- Revision de informes regulatorios: clasificacion del tono de fragmentos de filings SEC (dataset milosand1/sec-filings-tone) como senal complementaria en analisis de riesgo.
- Filtrado y enriquecimiento de corpus financieros: etiquetado masivo de documentos para construir datasets de entrenamiento o indices de busqueda con metadatos de sentimiento.
- Sustitucion de FinBERT en produccion comercial: cualquier pipeline que use ProsusAI/finbert puede migrar cambiando una linea de codigo y ganar licencia MIT, menor tamano y mayor velocidad en CPU.
- Clasificacion en lote de alto rendimiento: con 47 textos/s en 8 hilos de CPU y 1.275 textos/s en una GPU, es adecuado para procesar volumenes grandes de documentos sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). La comparacion con ProsusAI/finbert procede de la model card; el resto de cifras son del propio modelo.

| Dataset | Metrica | Este modelo | ProsusAI/finbert |
|---|---|---|---|
| Financial PhraseBank (test) | Macro F1 | 0,8347 | 0,856 |
| Financial PhraseBank (test) | Accuracy | 0,8371 | no disponible |
| FiQA Sentiment (test) | Macro F1 | 0,6445 | 0,530 |
| FiQA Sentiment (test) | Accuracy | 0,7064 | no disponible |
| SEntFiN (test) | Macro F1 | 0,8192 | 0,718 |
| SEntFiN (test) | Accuracy | 0,8156 | no disponible |
| FinEntity (held-out half) | Macro F1 | 0,7131 | 0,629 |
| FinEntity (held-out half) | Accuracy | 0,7019 | no disponible |

Media de Macro F1 en los cuatro conjuntos: 0,753 frente a 0,683 de FinBERT, segun el autor. FinBERT fue entrenado con Financial PhraseBank, por lo que su ventaja en ese conjunto concreto (0,856 frente a 0,835) no es representativa de generalizacion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 283 MB de pesos; en fp16 aproximadamente 150 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en cualquier GPU de consumo e incluso en CPU: 47 textos/s con 8 hilos de CPU.
- Throughput en GPU: 1.275 textos/s en una GPU (modelo de GPU no especificado en la model card).
- Opciones de despliegue: transformers (Python 3.9+), text-embeddings-inference, endpoints de Hugging Face; compatible con exportacion a ONNX para cuantizacion.
- Latencia: no se publican cifras de latencia por peticion; el throughput en CPU y GPU es el dato disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Macro F1 medio (4 sets) | Licencia | Uso comercial |
|---|---|---|---|---|---|
| arsentev-ai/finbert-alternative-financial-sentiment | 71M | 3 | 0,753 | MIT | Si |
| ProsusAI/finbert | 109M | 3 | 0,683 | CC BY-NC-SA 4.0 | No |
| microsoft/deberta-v3-xsmall (base) | 22M | no aplica | no disponible | MIT | Si |

La comparativa directa con FinBERT es la mas relevante: el modelo de Arsentev es mas pequeno, mas rapido en CPU y con mejor media de F1 en los cuatro conjuntos de prueba, ademas de contar con licencia permisiva. El backbone DeBERTa-v3-xsmall se incluye como referencia de arquitectura, no como clasificador de sentimiento.

## Limitaciones y advertencias

- Solo soporta ingles; textos en otros idiomas no estan cubiertos.
- Es un clasificador de tres clases: no distingue intensidad, ironia ni sentimiento mixto dentro de un mismo texto.
- Riesgo de alucinacion no aplicable (no genera texto), pero si de clasificacion erronea en textos ambiguos, sarcasticos o con jerga de mercado no vista en entrenamiento.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; la model card indica `verified: false` en el model-index.
- FinBERT fue entrenado con Financial PhraseBank, por lo que la comparacion en ese conjunto favorece artificialmente al modelo original.
- La longitud de contexto no esta declarada explicitamente; textos muy largos deben truncarse o dividirse en fragmentos.
- Aunque la licencia es MIT, conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo en un producto comercial.
- Modelo con muy pocas descargas (60) y sin likes: ecosistema y validacion comunitaria limitados.
- Sesgos potenciales derivados de los datasets de noticias y tuits financieros, con posible sobrerrepresentacion de empresas cotizadas en EE. UU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/finbert-alternative-financial-sentiment
- Pagina del autor: https://arsentev.ai/research/finbert-alternative-financial-sentiment
- Repositorio GitHub (codigo, scripts de entrenamiento y evaluacion): https://github.com/arsentev-ai/finbert-alternative-financial-sentiment
- DOI Zenodo: https://doi.org/10.5281/zenodo.25011978
- Wikidata del modelo: https://www.wikidata.org/wiki/Q142435813
- ORCID del autor: https://orcid.org/0000-0002-9120-7298
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Paper DeBERTa (arXiv:1908.10063): https://arxiv.org/abs/1908.10063
- Modelo de referencia FinBERT: https://huggingface.co/ProsusAI/finbert
