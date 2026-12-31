# FinText/Synthetic_FinText_Small_Sentiment

## Resumen

FinTextSmallsyn-Sentiment es un clasificador de sentimiento a nivel de frase para texto financiero en ingles, desarrollado por FinText. Se construye sobre FinText-Small (version 2023), un modelo de lenguaje financiero compacto basado en RoBERTa y preentrenado con texto del dominio financiero, al que se ha aplicado un ajuste fino supervisado con 1.500 frases sinteticas etiquetadas por consenso (500 por clase: Negative, Neutral y Positive).

El modelo resuelve la escasez de etiquetas en analisis de texto financiero mediante el marco generate-tag-consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*. Su relevancia radica en que permite obtener senales de sentimiento financiero sin depender de anotacion humana masiva, manteniendo la designacion temporal del backbone (2023) para mitigar el sesgo de anticipacion (look-ahead bias) en estudios retrospectivos.

El repositorio ocupa 0,6 GB y se distribuye en formato compatible con la libreria transformers, con pipeline de text-classification y soporte para text-embeddings-inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), ajustado desde FinText-Small-2023 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,6 GB en transformers/pytorch) |

## Arquitectura y entrenamiento

El modelo parte de FinText-Small, un modelo de lenguaje financiero compacto basado en RoBERTa y preentrenado sobre texto financiero, en su version de 2023. FinText publica modelos preentrenados especificos por ano (2007-2023) para reducir el sesgo de anticipacion; la designacion de ano corresponde al backbone preentrenado, no a los datos de ajuste fino sintetico.

El ajuste fino se realizo sobre una muestra equilibrada de 1.500 frases financieras sinteticas etiquetadas por consenso, con 500 observaciones en cada una de las tres categorias (Negative, Neutral, Positive). La supervision sintetica se genera mediante el marco generate-tag-consensus presentado en el articulo citado. Los detalles sobre hiperparametros, numero de tokens de entrenamiento y composicion del dataset sintetico no estan disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion de sentimiento a nivel de frase en texto financiero con tres clases: Negative (LABEL_0), Neutral (LABEL_1) y Positive (LABEL_2).
- Procesamiento de texto en ingles del dominio financiero (noticias, comunicados, informes).
- Integracion directa con la libreria transformers mediante pipeline de text-classification.
- Compatible con text-embeddings-inference y endpoints compatibles para despliegue como servicio.
- No se documentan capacidades de generacion, razonamiento, codigo, tool calling, agentes, vision ni audio: es un modelo exclusivamente de clasificacion.

## Casos de uso

- Analisis de sentimiento de noticias financieras: el modelo clasifica titulares y frases de noticias en Positive, Neutral o Negative, permitiendo construir indicadores diarios de tono informativo para estrategias cuantitativas.
- Procesamiento de comunicados de resultados: se puede aplicar a frases extraidas de earnings calls o notas de prensa para medir el tono de la direccion y compararlo entre trimestres.
- Senales para modelos de prediccion de mercados: las etiquetas de sentimiento por frase pueden agregarse por empresa y fecha para alimentar modelos de retorno o volatilidad, aprovechando la designacion temporal 2023 del backbone para evitar look-ahead bias en backtesting.
- Monitorizacion de riesgo reputacional: clasificacion automatica de menciones en prensa financiera para detectar cambios de tono negativos en tiempo casi real.
- Etiquetado asistido en pipelines de datos: uso del clasificador como preetiquetador en corpus financieros no anotados, reduciendo el coste de revision humana.
- Investigacion academica en finanzas computacionales: replicacion de estudios de sentimiento financiero con un modelo de pesos abiertos y versionado por ano, lo que facilita la reproducibilidad metodologica.
- Enriquecimiento de bases de datos documentales: anadir una columna de sentimiento a frases almacenadas en repositorios de informes financieros para busquedas y analisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,6 GB, por lo que la inferencia en precision completa o media deberia caber holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles; por el tamano del repo (0,6 GB) es probable que funcione en cualquier GPU consumer con unos pocos GB de VRAM, aunque no se confirma en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, pero no se documenta.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en FinText-Small-2023 (su backbone), pero no se ofrecen cifras comparativas con otros clasificadores de sentimiento financiero (por ejemplo, FinBERT o variantes de RoBERTa financieras) en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinText_Small_Sentiment | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| FinText-Small-2023 (backbone) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| FinBERT | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente con supervision sintetica (1.500 frases etiquetadas por consenso): el rendimiento en texto real puede diferir del observado en datos sinteticos y no se han publicado evaluaciones.
- Solo soporta ingles; no se documenta cobertura multilingue.
- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido.
- Es un clasificador de tres clases a nivel de frase; no genera texto, no razona y no soporta tool calling ni agentes.
- El backbone corresponde a 2023: los modelos ajustados para otros anos solo estan disponibles a traves de FinText.ai, lo que limita la cobertura temporal en el repositorio publico.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificaciones erroneas en frases ambiguas o fuera del dominio financiero.
- No se documentan sesgos conocidos, pero el entrenamiento con datos sinteticos puede heredar sesgos del generador y del proceso de etiquetado por consenso.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Small_Sentiment
- Articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Articulo *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Sitio de FinText: https://fintext.ai/
- Dataset FinText/Synthetic_Sentiment: https://huggingface.co/datasets/FinText/Synthetic_Sentiment
