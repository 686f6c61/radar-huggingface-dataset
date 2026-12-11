# bamnlp/emotionhub-xlmr-base-dims-cpm-tec-writer

## Resumen

El modelo `emotionhub-xlmr-base-dims-cpm-tec-writer` es un clasificador de texto multietiqueta especializado en el análisis de dimensiones emocionales segun el modelo teorico CPM (Component Process Model) de Scherer. Lo desarrolla el grupo bamnlp y se distribuye a traves de Hugging Face bajo licencia CC BY 4.0. Parte del modelo base `FacebookAI/xlm-roberta-base` y ha sido ajustado (fine-tuning) sobre un unico corpus: CPM-TEC, en su variante de escritura (writer), descrito por Casel, Heindl y Klinger en KONVENS 2021.

El modelo no genera texto ni mantiene conversaciones: es un cabezal de clasificacion que, a partir del estado oculto del primer token de un texto de entrada, produce cinco puntuaciones independientes en el rango 0..1 correspondientes a los componentes emocionales del CPM: cognitivo, neurofisiologico, motivacional, expresion motora y sentimiento subjetivo. Las dos ultimas se interpretan como probabilidades de etiqueta si/no, mientras que las tres primeras son dimensiones puntuadas.

Es relevante para investigadores y desarrolladores que necesiten anotar emociones con una granularidad teorica mayor que la de los clasificadores basicos de emociones discretas (alegria, tristeza, etc.), y que trabajen con textos en ingles. Su tamano reducido (278 millones de parametros, 0,6 GB de repositorio) permite desplegarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezales lineales por tarea |
| Parametros totales | 278.044.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y `heads.pt` (cabezales auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder XLM-RoBERTa base (transformer bidireccional de 12 capas, hidden size 768, 278 millones de parametros) y anade cabezales pequenos especificos por tarea. Cada cabezal es una secuencia `Dropout(0.1) -> Linear(768, 768) -> Tanh -> Dropout(0.1) -> Linear(768, n_dims)` que opera sobre el estado oculto del primer token (`<s>`) de la ultima capa. Las salidas se pasan por una sigmoide, de modo que todas las puntuaciones quedan en el intervalo 0..1. Los cabezales se distribuyen por separado en `heads.pt` y se reconstruyen en tiempo de inferencia segun el fichero `card.json`, que describe las dimensiones auxiliares.

El ajuste se realizo exclusivamente sobre el corpus CPM-TEC (variante writer), con semilla 13, segun indica la model card. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo de clasificacion de este tipo). El autor reporta una puntuacion de validacion de 0,735, calculada como correlacion de Pearson para las dimensiones puntuadas y macro-F1 para las etiquetas si/no. No se detalla la particion train/validation/test ni el procedimiento exacto de evaluacion.

## Capacidades

- Clasificacion multietiqueta de dimensiones emocionales CPM: componente cognitivo, neurofisiologico, motivacional, expresion motora y sentimiento subjetivo.
- Salidas continuas en 0..1 para las tres dimensiones puntuadas y probabilidades para las dos etiquetas si/no.
- Procesamiento de textos en ingles, incluyendo narrativas personales y descripciones de suenos (el ejemplo de la model card usa un sueno).
- Inferencia por lotes con `padding` y `truncation` mediante el tokenizador de XLM-RoBERTa.
- Integracion con la libreria `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`).
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (segun los tags del repositorio).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Analisis de diarios personales o narrativas de suenos: el modelo puntua los cinco componentes CPM sobre cada entrada, permitiendo estudiar la estructura emocional de textos autobiograficos en ingles con una granularidad teorica superior a la de las etiquetas discretas.
- Investigacion en psicologia computacional: permite replicar o extender estudios basados en el Component Process Model sobre corpus anotados, gracias a que las salidas continuas facilitan analisis correlacionales.
- Anotacion asistida de corpus: util como preanotador para reducir el coste de etiquetado manual en proyectos que sigan el marco CPM, con revision humana posterior.
- Analisis de resenas o testimonios en ingles: las dimensiones motivacional y cognitiva pueden usarse como senales complementarias en estudios de opinion o experiencia de usuario.
- Filtrado y triaje de contenido: la probabilidad de sentimiento subjetivo y expresion motora puede emplearse para priorizar textos con alta carga emocional en pipelines de moderacion o soporte.
- Experimentacion academica y docencia: su tamano reducido (0,6 GB) y su licencia permisiva lo hacen adecuado para practicas de ajuste fino, evaluacion de cabezales y comparacion de marcos teoricos emocionales.
- Integracion en servicios de analisis de texto en produccion: al ser compatible con Text Embeddings Inference y endpoints de Hugging Face, puede desplegarse como microservicio de clasificacion para enriquecer textos con metadatos emocionales.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Puntuacion de validacion CPM-TEC (writer) | 0,735 | Pearson r para dimensiones puntuadas; macro-F1 para etiquetas si/no |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. No se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (278 M parametros), mas activaciones y cabezales; en la practica, 2-3 GB son suficientes para lotes pequenos.
- En FP16/BF16: alrededor de 0,6 GB de pesos; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; para produccion, T4, L4, A10G o A100 son adecuadas; en consumer, RTX 3060, 4060, 4090, etc.
- Cabe en CPU para inferencia de baja concurrencia; el modelo es pequeno y el tokenizador de XLM-RoBERTa es el principal coste en CPU.
- Opciones de despliegue: `transformers` (referencia), Text Embeddings Inference (soportado segun tags), endpoints de Hugging Face, y potencialmente `optimum`/ONNX. No se documenta soporte nativo de llama.cpp u Ollama (poco habituales para clasificadores encoder).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-cpm-tec-writer | 278 M | 512 | Dimensiones CPM (5 salidas) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingue | MIT | Hugging Face |
| Clasificadores de emociones discretas basados en RoBERTa (p. ej., `j-hartmann/emotion-english-distilroberta-base`) | ~82 M | 512 | Emociones discretas (7 clases) | MIT / otras | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto, tarea y licencia. El modelo de bamnlp se distingue por su marco teorico (CPM) y por la granularidad de sus salidas, no por superar a alternativas en benchmarks estandar.

## Limitaciones y advertencias

- Entrenado sobre un unico corpus (CPM-TEC writer); la generalizacion a otros dominios o generos textuales no esta garantizada.
- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas, pese a que el modelo base es multilingue.
- El modelo es un clasificador, no un generador: no debe usarse para tareas de generacion, razonamiento o dialogo.
- Riesgo de sesgos inhererentes al corpus de entrenamiento (probablemente narrativas personales en ingles) y a la anotacion subjetiva de emociones.
- Las salidas son puntuaciones probabilisticas; no deben interpretarse como diagnosticos psicologicos ni como medidas clinicas.
- El uso comercial esta permitido bajo CC BY 4.0, pero exige atribucion y citar los papers del corpus de entrenamiento (Casel, Heindl y Klinger, KONVENS 2021).
- La evaluacion reportada (0,735) mezcla metricas (Pearson y macro-F1) y no detalla la particion; conviene tratarla como orientativa.
- Requiere cargar manualmente `heads.pt` y reconstruir los cabezales; no es un pipeline de `transformers` listo para usar sin codigo adicional.
- No se documentan cuantizaciones oficiales ni soporte en llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-cpm-tec-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus: Casel, Heindl, Klinger (2021), "Emotion Recognition under Consideration of the Emotion Component Process Model", KONVENS: https://aclanthology.org/2021.konvens-1.5/
- Datos del corpus CPM-TEC (writer): https://www.emotionanalysis.de/datasets/#cpm-tec@writer
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
