# FinText/Synthetic_BERT_Emotion

## Resumen

`FinText/Synthetic_BERT_Emotion` (tambien denominado `BERTsyn-Emotion` en la model card) es un clasificador de emociones a nivel de frase entrenado sobre `google-bert/bert-base-uncased` y especializado en texto financiero en ingles. Lo desarrolla FinText y predice una de ocho categorias emocionales (Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise y Trust) a partir de una frase del dominio financiero.

Su rasgo diferencial no es la arquitectura, sino el metodo de supervision: se entrena sobre frases financieras sinteticas etiquetadas mediante un marco de generate–tag–consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). Esto responde al problema de la escasez de etiquetas emocionales anotadas en el dominio financiero, donde los datasets publicos son pequenos y costosos de construir.

Es relevante porque propone una via practica para obtener clasificadores de emocion en finanzas sin anotacion humana masiva, y porque el modelo se distribuye con licencia Apache 2.0 y formato compatible con el pipeline `text-classification` de `transformers`. El repositorio ocupa 1,3 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), base uncased |
| Parametros totales | ~110 M (derivado de `google-bert/bert-base-uncased`; no detallado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitacion estandar de BERT base: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante estandar; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors / PyTorch (repositorio `transformers`, 1,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un BERT base uncased estandar, un transformer encoder-only de 12 capas y ~110 millones de parametros, inicializado desde `google-bert/bert-base-uncased` y afinado como clasificador de secuencia con una cabeza de ocho clases. No se documentan modificaciones estructurales sobre el backbone.

El entrenamiento se realiza sobre una muestra equilibrada y especifica de la tarea, compuesta por frases financieras sinteticas etiquetadas por consenso. El proceso de generate–tag–consensus consiste en generar frases sinteticas en el dominio financiero, etiquetarlas con varios anotadores o modelos y conservar unicamente las etiquetas con acuerdo, de modo que la supervision resultante sea ruidosa pero consistente. La model card no detalla el numero de ejemplos, el numero de epocas, la tasa de aprendizaje ni si hubo etapas adicionales de ajuste. No se menciona RLHF ni DPO, algo esperable en un clasificador encoder-only.

## Capacidades

- Clasificacion de emociones a nivel de frase en texto financiero en ingles, con ocho etiquetas: Anger (LABEL_0), Anticipation (LABEL_1), Disgust (LABEL_2), Fear (LABEL_3), Joy (LABEL_4), Sadness (LABEL_5), Surprise (LABEL_6) y Trust (LABEL_7).
- Integracion directa con el pipeline `text-classification` de `transformers`.
- Uso como modelo de embeddings de texto mediante `text-embeddings-inference` y endpoints compatibles, segun las etiquetas del repositorio.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling: es un clasificador discriminativo.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento extendido.
- Cobertura linguistica limitada al ingles.

## Casos de uso

- Analisis de sentimiento y emocion en comunicados de resultados: el modelo clasifica frases de earnings calls o notas de prensa en las ocho categorias, permitiendo construir series temporales de emocion por empresa y detectar cambios de tono entre trimestres.
- Monitorizacion de riesgo reputacional en noticias financieras: procesar titulares y parrafos de prensa para marcar frases con alta probabilidad de Fear o Anger y priorizar su revision por analistas.
- Senal auxiliar en modelos cuantitativos: agregar las probabilidades de emocion por documento como features adicionales en estrategias de trading o en modelos de prediccion de volatilidad.
- Filtrado y enriquecimiento de datasets financieros: etiquetar grandes volumenes de texto no anotado para construir corpus de investigacion sobre emocion y comportamiento de mercado.
- Analisis de foros y redes sociales de inversion: clasificar mensajes de comunidades financieras para medir el clima emocional de la comunidad en torno a un activo.
- Investigacion academica en finanzas conductuales: usar el modelo como linea base reproducible (licencia Apache 2.0) en estudios sobre la relacion entre emocion del discurso corporativo y retornos.
- Extraccion de embeddings para clustering tematico: aprovechar la salida del encoder para agrupar frases financieras por similitud semantica antes de aplicar la clasificacion emocional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (accuracy, F1, matriz de confusion) ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para el modelo de ~110 M de parametros; aproximadamente 0,5 GB en fp16. El repositorio de 1,3 GB incluye pesos y artefactos adicionales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. Tambien funciona en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` y endpoints compatibles; no se documentan pesos GGUF para `llama.cpp` ni soporte explicito en Ollama o vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_BERT_Emotion | ~110 M | no disponible (estandar BERT: 512) | Clasificacion de emocion financiera (8 clases) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | ~110 M | 512 tokens | Modelo base generalista (MLM) | Apache 2.0 | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M | 512 tokens | Sentimiento financiero (3 clases) | Apache 2.0 | Hugging Face |
| Modelos de emocion generalistas basados en RoBERTa | ~125 M | 512 tokens | Clasificacion de emocion en texto general | variable | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano, ya que no hay datos de rendimiento publicados para este modelo. Frente a FinBERT, la diferencia principal es el esquema de etiquetas (ocho emociones frente a tres polaridades) y el metodo de supervision sintetica; frente a `bert-base-uncased`, aporta un ajuste especifico de dominio y tarea.

## Limitaciones y advertencias

- Entrenado exclusivamente con supervision sintetica: el rendimiento sobre texto financiero real puede degradarse si la distribucion de las frases generadas no cubre los patrones reales (jerga, abreviaturas, errores tipograficos, multimodalidad de los documentos).
- El etiquetado por consenso reduce el ruido pero no lo elimina; las etiquetas pueden reflejar el sesgo de los anotadores o modelos usados en la fase de consenso.
- Solo ingles: no hay soporte para castellano ni otros idiomas.
- Contexto limitado a nivel de frase: el modelo no modela discurso ni dependencias entre frases, por lo que emociones que emergen del contexto largo pueden perderse.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en frases ambiguas o ironicas.
- No se publican metricas de evaluacion ni detalles del dataset de entrenamiento, lo que dificulta la reproducibilidad y la comparacion justa con otras alternativas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del articulo asociado si se usa en productos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_BERT_Emotion
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Articulo asociado (SSRN): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
