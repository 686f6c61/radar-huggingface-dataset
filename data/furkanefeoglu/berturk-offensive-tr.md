# furkanefeoglu/berturk-offensive-tr

## Resumen

berturk-offensive-tr es un modelo de clasificación de texto en turco, ajustado a partir de dbmdz/bert-base-turkish-cased, que etiqueta tuits como ofensivos (OFF) o no ofensivos (NOT). Lo desarrolla el usuario furkanefeoglu y está entrenado sobre el corpus OffensEval 2020 Turkish (coltekin/offenseval2020_tr), una de las referencias académicas para la detección de lenguaje ofensivo en turco.

El modelo resuelve una tarea concreta de moderación de contenido: clasificación binaria de toxicidad en redes sociales. Con 110,6 millones de parámetros y una arquitectura BERT estándar (encoder transformer con atención bidireccional), se sitúa en la categoría de modelos ligeros y desplegables en hardware modesto. Su relevancia radica en que ofrece una línea base reproducible (código, log de experimentos y análisis de errores públicos) con un macro-F1 de 0,8114 en el conjunto de test oficial, a menos de dos puntos del mejor sistema de la competición.

Al estar publicado bajo licencia MIT y con pesos en safetensors y ONNX, es directamente utilizable en pipelines de moderación, investigación académica y evaluación comparativa de modelos multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, atención bidireccional) |
| Parametros totales | 110.618.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; el tag indica base_model:quantized) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de dbmdz/bert-base-turkish-cased, un BERT base en turco con vocabulario cased. La cabeza de clasificación es binaria (OFF / NOT) con umbral de decisión 0,5 sobre P(OFF). La longitud máxima de secuencia durante el entrenamiento fue de 128 tokens, lo que limita el contexto efectivo a tuits o textos cortos.

El entrenamiento se realizó con el `Trainer` de Hugging Face sobre 2 GPU T4 (Kaggle), durante aproximadamente 14 minutos. Hiperparámetros: learning rate 2e-5, 3 épocas, batch size 32, warm-up del 10 %, weight decay 0,01, precisión fp16 y semilla 42. El conjunto de entrenamiento fueron 28.580 tuits (90 % del fichero oficial de train), reservando el 10 % restante como dev. No se menciona RLHF, DPO ni técnicas de alineación; es un fine-tuning supervisado clásico sobre etiquetas de OffensEval 2020.

## Capacidades

- Clasificación binaria de texto en turco: etiqueta OFF (ofensivo) o NOT (no ofensivo).
- Detección de lenguaje ofensivo y discurso de odio en tuits y textos cortos de redes sociales.
- Extracción de puntuaciones de probabilidad (score) para umbralización ajustable.
- Procesamiento de entradas de hasta 128 tokens.
- Integración con la librería `transformers` mediante `pipeline("text-classification")`.
- Exportación a ONNX para inferencia optimizada.
- Compatible con text-embeddings-inference y endpoints de Hugging Face (tags del Hub).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de comentarios en plataformas turcas: el modelo clasifica cada mensaje como ofensivo o no ofensivo en milisegundos, lo que permite filtrar en tiempo real antes de la publicación y derivar los casos dudosos a revisión humana.
- Filtrado previo en pipelines de anotación: como primera pasada para priorizar qué tuits revisar manualmente en proyectos de etiquetado de toxicidad, reduciendo el coste de anotación.
- Monitorización de redes sociales: análisis de streams de tuits en turco para cuantificar la prevalencia de lenguaje ofensivo en periodos electorales, eventos deportivos o campañas concretas.
- Investigación académica en PLN turco: línea base reproducible (código y logs públicos) para comparar nuevos modelos de detección de toxicidad sobre OffensEval 2020.
- Sistemas de alerta temprana en comunidades online: integración en foros o chats para marcar mensajes con alta P(OFF) y activar protocolos de revisión.
- Clasificación por lotes de corpus históricos: procesamiento offline de archivos de tuits para construir series temporales de toxicidad por tema o región.
- Componente auxiliar en un sistema mayor de análisis de sentimiento: combinar la señal de ofensividad con clasificadores de polaridad para distinguir críticas duras de insultos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test oficial de OffensEval 2020 Turkish (3.528 tuits):

| Modelo | Macro-F1 en test |
|---|---|
| TF-IDF char n-grams + regresión logística | 0,759 |
| **berturk-offensive-tr (semilla 42)** | **0,811** (intervalo bootstrap 95 %: 0,795–0,828) |
| Mismo ajuste, media de 3 semillas | 0,811 ± 0,007 |
| Mejor sistema de OffensEval 2020 (Galileo) | 0,826 |

El resultado de 0,8114 está marcado como no verificado (`verified: false`) en el model-index. La diferencia con el mejor sistema de la competición es de 1,5 puntos de macro-F1.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 450 MB de pesos más activaciones; en fp16 alrededor de 225 MB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (T4, A100, H100).
- También ejecuta en CPU con latencias de decenas de milisegundos por muestra para entradas de 128 tokens.
- Opciones de despliegue: `transformers` (pipeline), ONNX Runtime, Text Embeddings Inference (TEI), endpoints de Hugging Face. No se menciona soporte GGUF ni llama.cpp.
- Throughput y latencia exactos: no disponibles en la información proporcionada. El entrenamiento completo en 2× T4 requirió unos 14 minutos para 3 épocas sobre 28.580 muestras, lo que da una idea del coste de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (OffensEval 2020 TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berturk-offensive-tr | 110,6 M | 128 | 0,811 | MIT | Hugging Face (transformers, ONNX) |
| TF-IDF char n-grams + regresión logística | no aplica (modelo lineal) | no aplica | 0,759 | no disponible | línea base del mismo estudio |
| Mejor sistema OffensEval 2020 (Galileo) | no disponible | no disponible | 0,826 | no disponible | competición académica |
| dbmdz/bert-base-turkish-cased (base sin ajustar) | 110,6 M | 512 | no disponible (no entrenado para esta tarea) | MIT | Hugging Face |

No se dispone de datos de otros clasificadores turcos de toxicidad en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Detecta bien la profanidad explícita, pero se le escapan aproximadamente 4 de cada 10 tuits ofensivos sin palabras malsonantes (sarcasmo, burla, insinuación).
- Falsos positivos frecuentes en tuits airados pero no insultantes (política, fútbol) y en jerga amistosa como "lan" o "moruk".
- Entrenado con tuits turcos de 2019; las etiquetas contienen ruido y el vocabulario puede estar desactualizado respecto a expresiones actuales.
- No es apto para decisiones automáticas de moderación sin revisión humana, según el propio autor.
- Limitado a turco y a entradas de 128 tokens; textos más largos requieren truncado o segmentación.
- El resultado de benchmark está declarado por el autor y no verificado de forma independiente.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de entrenamiento.
- Riesgo de alucinación bajo en sentido estricto (es un clasificador, no un generador), pero sí hay riesgo de clasificaciones erróneas por sesgo de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furkanefeoglu/berturk-offensive-tr
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset OffensEval 2020 Turkish: https://huggingface.co/datasets/coltekin/offenseval2020_tr
- Código, log de experimentos y análisis de errores: https://github.com/furkanefeoglu/turkish-offensive-clf
- Referencia del corpus: Çöltekin, Ç. (2020). A Corpus of Turkish Offensive Language on Social Media. LREC 2020.
