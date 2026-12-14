# FinText/Synthetic_FinBERT_Sentiment

## Resumen

FinBERTsyn-Sentiment es un clasificador de sentimiento a nivel de frase especializado en texto financiero en ingles. Lo desarrolla el grupo FinText y se inicializa a partir de `yiyanghkust/finbert-pretrain`, un encoder BERT preentrenado sobre un corpus financiero, que despues se ajusta fino sobre una muestra equilibrada de 1.500 frases financieras sinteticas etiquetadas por consenso (500 por cada clase: Negative, Neutral y Positive).

El modelo resuelve un problema clasico del NLP financiero: la escasez de datos etiquetados de calidad. Para ello emplea el marco de supervision sintetica generate-tag-consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). La salida es una de tres etiquetas de sentimiento (LABEL_0: Negative, LABEL_1: Neutral, LABEL_2: Positive).

Es relevante porque demuestra que es posible entrenar clasificadores financieros utiles con supervision sintetica y consenso, sin depender de grandes conjuntos etiquetados manualmente, y porque se distribuye directamente como pipeline de `transformers` con soporte de Text Embeddings Inference y endpoints compatibles. El modelo esta orientado exclusivamente a ingles y a clasificacion de sentimiento, no a generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), inicializado desde `yiyanghkust/finbert-pretrain` |
| Parametros totales | no disponible (modelo base BERT; tamano del repo 1,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la arquitectura BERT del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 1,3 GB en formato `transformers`/PyTorch) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT para clasificacion de secuencias. Parte de `yiyanghkust/finbert-pretrain`, un BERT preentrenado sobre corpus financiero, y se ajusta fino como clasificador de tres clases (Negative, Neutral, Positive) para sentimiento a nivel de frase.

El ajuste fino se realiza sobre una muestra equilibrada de 1.500 frases financieras sinteticas etiquetadas por consenso, con 500 observaciones por categoria. La supervision sintetica se construye mediante el marco generate-tag-consensus del articulo citado: se generan frases, se etiquetan y se consensuan las etiquetas. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion detallada del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del propio marco de supervision sintetica.

## Capacidades

- Clasificacion de sentimiento a nivel de frase en texto financiero en ingles, con tres clases (Negative, Neutral, Positive).
- Analisis de sentimiento sobre noticias financieras, comunicados de resultados y texto corporativo en ingles.
- Integracion directa con el pipeline `text-classification` de `transformers`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles.
- No soporta generacion de texto, razonamiento generativo, tool calling, agentes ni capacidades multimodales (vision, audio).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento de noticias financieras: clasificar titulares y frases de prensa economica en ingles para alimentar senales de mercado o paneles de seguimiento, aprovechando el ajuste especifico al dominio financiero.
- Procesamiento de comunicados de resultados: extraer el tono de frases concretas de earnings releases y notas de prensa para resumir la reaccion cualitativa de una empresa.
- Monitorizacion de redes y foros financieros: puntuar comentarios y publicaciones en ingles sobre activos concretos para construir indicadores de sentimiento agregado.
- Investigacion academica en finanzas: disponer de un clasificador reproducible de sentimiento financiero como linea base en estudios de economia financiera y NLP.
- Filtrado y enriquecimiento de datasets: etiquetar automaticamente grandes volumenes de texto financiero en ingles para tareas posteriores de analisis o entrenamiento.
- Sistemas de alerta temprana: detectar frases con sentimiento negativo en informes o noticias para activar revisiones manuales en areas de riesgo.
- Clasificacion por lotes en pipelines de datos: integrar el modelo via `transformers` o Text Embeddings Inference para procesar corpus financieros en ingles de forma escalable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un BERT de clasificacion y con un repo de 1,3 GB, es esperable que quepa en GPU consumer, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada; la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinBERTsyn-Sentiment | no disponible | no disponible | no disponible | no disponible | Hugging Face (`FinText/Synthetic_FinBERT_Sentiment`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo en ingles; no apto para texto financiero en castellano u otros idiomas.
- Clasificador de sentimiento de tres clases a nivel de frase; no genera texto ni razona de forma generativa.
- Entrenado sobre solo 1.500 frases sinteticas etiquetadas por consenso, lo que puede limitar la generalizacion a dominios o estilos no representados.
- Riesgo de alucinacion no aplica como tal (no es generativo), pero si riesgo de clasificacion erronea en frases ambiguas, ironicas o con sentimiento mixto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar antes de desplegar en produccion.
- No se han publicado benchmarks, por lo que el rendimiento real frente a otros clasificadores financieros no esta cuantificado.
- La informacion sobre contexto maximo, cuantizacion y requisitos de hardware no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_Sentiment
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Articulo: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
