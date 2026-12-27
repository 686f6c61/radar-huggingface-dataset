# Hamzaa112/egx30-marbert-sentiment

## Resumen

EGX30 Arabic news sentiment (MARBERTv2, fine-tuned) es un modelo de clasificación de sentimiento financiero en árabe desarrollado por el usuario Hamzaa112 sobre la base de UBC-NLP/MARBERTv2, un encoder BERT preentrenado específicamente para dialectos y árabe moderno. El modelo clasifica noticias financieras en tres etiquetas: negativo, neutral y positivo, y está orientado a titulares y resúmenes de noticias relacionadas con el índice bursátil egipcio EGX30.

Se trata de un fine-tuning de un transformer encoder de 162,8 millones de parámetros, con una longitud máxima de entrada de 128 tokens durante el entrenamiento y una configuración estándar (4 épocas, learning rate 2e-5, batch 16, weight decay 0,01, semilla 42). El corpus de ajuste consta de 3.200 artículos financieros egipcios, de los cuales 3.000 fueron etiquetados por un profesor LLM y 200 por anotadores humanos.

Su relevancia radica en que cubre un nicho poco atendido: el análisis de sentimiento financiero en árabe egipcio aplicado a un índice concreto. El autor reporta una precisión aproximada del 71% y un macro-F1 de 0,60 sobre las 200 filas humanas, frente al 45,5% previo al fine-tuning. El proyecto define además una puntuación derivada P(positivo) − P(negativo) en el rango de −1 a +1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base MARBERTv2 |
| Parametros totales | 162.843.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización no documentada) |
| Idiomas soportados | árabe (dialectal y moderno estándar, según el modelo base MARBERTv2) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 162,8 millones de parámetros, inicializado desde `UBC-NLP/MARBERTv2` y adaptado a una tarea de clasificación de secuencias con tres clases mediante una cabeza de `AutoModelForSequenceClassification`. La entrada se construye concatenando el titular y el resumen de la noticia con el separador `" . "`, tras un proceso de limpieza del texto.

El ajuste se realizó sobre 3.200 artículos financieros egipcios: 3.000 etiquetas generadas por un profesor LLM y 200 etiquetas anotadas por humanos. La configuración fue de 4 épocas, learning rate de 2e-5, batch de 16, longitud máxima de 128 tokens, weight decay de 0,01 y semilla 42. La evaluación reportada se hizo con el mismo esquema, entrenando sin las 200 filas humanas y probando sobre ellas: aproximadamente 71% de precisión y macro-F1 de alrededor de 0,60, frente al 45,5% medido antes del fine-tuning. El proyecto utiliza además una puntuación derivada P(positivo) − P(negativo), acotada entre −1 y +1.

No se documenta el uso de RLHF, DPO, decodificación especulativa ni mecanismos de atención lineal en la información disponible.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutral, positivo) sobre texto financiero en árabe.
- Procesamiento de noticias del índice EGX30 a partir de titular y resumen concatenados.
- Cálculo implícito de puntuación de polaridad en el rango −1 a +1 a partir de las probabilidades de salida.
- Comprensión de árabe egipcio de dominio financiero, heredada del modelo base MARBERTv2.
- Inferencia batch mediante la API estándar de `transformers`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Seguimiento diario de sentimiento del EGX30: clasificar automáticamente los titulares y resúmenes de noticias financieras egipcias para construir una serie temporal de polaridad agregada por jornada o por emisor.
- Generación de señales para modelos cuantitativos: convertir la pulgada P(positivo) − P(negativo) en una variable numérica de entrada para estrategias de asignación de cartera o backtesting sobre valores del EGX30.
- Monitorización de alertas en sala de análisis: filtrar flujos de noticias en árabe y priorizar las de sentimiento negativo extremo para revisión humana inmediata.
- Enriquecimiento de bases de datos de noticias: etiquetar de forma masiva archivos históricos de prensa financiera egipcia para búsquedas y análisis retrospectivos de correlación entre sentimiento y precio.
- Panel de opinión pública económico: agregar el sentimiento de noticias macroeconómicas y comparar su evolución con indicadores locales de volatilidad.
- Filtro previo en pipelines de agentes o RAG: descartar o clasificar documentos árabes antes de pasarlos a modelos generativos de más coste, reduciendo tokens procesados.
- Investigación en NLP árabe: servir como línea base de clasificación de sentimiento de dominio financiero para comparar fine-tunings dialécticos frente a modelos genéricos como AraBERT.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del autor, obtenidos con el mismo esquema de entrenamiento sin las 200 filas humanas y evaluados sobre esas 200 filas.

| Metrica | Valor | Contexto |
|---|---|---|
| Accuracy | aprox. 71% | Evaluación sobre 200 filas anotadas por humanos, entrenando sin ellas |
| Macro-F1 | aprox. 0,60 | Misma evaluación |
| Accuracy antes del fine-tuning | 45,5% | Modelo base sin ajustar (referencia del autor) |

No se han publicado resultados comparativos sobre MMLU, HumanEval, GSM8K ni benchmarks financieros estándar en la información disponible.

## Requisitos de hardware

- Inferencia en CPU viable: con 162,8 millones de parámetros y entradas de 128 tokens, el modelo se ejecuta razonablemente en CPU para lotes pequeños.
- Memoria: el repositorio ocupa 0,7 GB en safetensors (fp32 aproximado); el peso en memoria de inferencia es del orden de 650 MB en fp32 y aproximadamente 325 MB en fp16/bf16.
- GPU: cabe con holgura en cualquier GPU consumer, incluidas RTX 3060 (12 GB), RTX 4060, RTX 4090 y superiores; en modelos de 8 GB de VRAM el margen es amplio para lotes medianos.
- Despliegue: compatible con la API estándar de `transformers`, y con servidores de inferencia de encoder como TGI y motores con soporte de ONNX Runtime o exportaciones a GGUF mediante herramientas externas (no documentadas por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamzaa112/egx30-marbert-sentiment | 162,8 M | 128 | Sentimiento financiero en árabe egipcio (3 clases) | No disponible | Hugging Face |
| UBC-NLP/MARBERTv2 (base) | del orden de 162 M | no disponible en la ficha | Modelo base de representación del árabe | No disponible en la información | Hugging Face |
| AraBERT (familia) | del orden de 110 M (BERT-base) | no disponible en la ficha | Representación y tareas del árabe moderno | No disponible en la información | Hugging Face |
| Modelos financieros en árabe públicos | no disponible | no disponible | Sentimiento financiero | no disponible | no disponible |

La comparativa directa con otros clasificadores de sentimiento financiero en árabe no está disponible en la información proporcionada. Frente a su modelo base, la ventaja medible es el paso del 45,5% al ~71% de precisión en la evaluación del autor.

## Limitaciones y advertencias

- El tamaño del conjunto de evaluación humana es reducido (200 filas), por lo que las métricas reportadas (~71% de precisión, ~0,60 de macro-F1) tienen una incertidumbre considerable.
- El 93,75% de las etiquetas de entrenamiento proceden de un profesor LLM, lo que introduce los sesgos y errores sistemáticos de ese modelo en el clasificador resultante.
- Dominio muy estrecho: noticias de EGX30 en árabe egipcio. El rendimiento fuera de ese dominio (otros países, otros sectores, otros dialectos árabes) no está evaluado.
- Longitud máxima de entrada de 128 tokens: textos más largos deben truncarse, con pérdida de información del resumen.
- Licencia no especificada en el repositorio: antes de cualquier uso comercial es imprescindible verificar los términos de la licencia del modelo base MARBERTv2 y contactar con el autor.
- Riesgo de alucinación bajo en sentido estricto (es un clasificador, no un generador), pero riesgo de clasificaciones erróneas en textos ambiguos, irónicos o con negaciones complejas, dado el macro-F1 de 0,60.
- La clase neutral presenta habitualmente el mayor solapamiento con positivo y negativo en tareas de sentimiento con tres categorías; el rendimiento por clase no está reportado.
- No se documentan sesgos de género, ideológicos o geográficos ni análisis de robustez frente a texto malformado o publicidad financiera.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Hamzaa112/egx30-marbert-sentiment
- Modelo base: https://huggingface.co/UBC-NLP/MARBERTv2
