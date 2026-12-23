# ihatephatcat/csc4233-secb-g015-roberta-mgb

## Resumen
`csc4233-secb-g015-roberta-mgb` es un clasificador binario de pasajes cortos en ingles, afinado desde `FacebookAI/roberta-base` para distinguir texto humano (etiqueta 0) de texto generado por IA (etiqueta 1). Lo publica el usuario `ihatephatcat` como proyecto academico de fin de curso (CSC4233, seccion B, grupo G015) en la American International University-Bangladesh, con un checkpoint seleccionado por validacion con semilla 4233.

El modelo emplea la arquitectura RoBERTa base (transformer encoder con BPE a nivel de byte) y una cabeza nueva de clasificacion de secuencias, con 124.647.170 parametros totales y un repositorio de 0,5 GB en safetensors. Se entrena sobre el subconjunto MGB de MAGA-Bench, con 11.200 pasajes de entrenamiento, 2.400 de validacion y 2.400 de test retenido, equilibrados por etiqueta.

Su relevancia es acotada: es un artefacto de investigacion y docencia para evaluacion dentro del propio benchmark, no una herramienta de deteccion de autoría. El autor advierte explicitamente que las probabilidades no estan calibradas y que la salida no debe usarse como prueba de autoria ni para sanciones academicas o laborales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder, BPE a nivel de byte con preservacion de mayusculas) + cabeza de clasificacion de secuencias |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada truncada a los primeros 64 palabras separadas por espacios; tokenizacion nativa con tope de 160 tokens incluyendo tokens especiales |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; se distribuye en FP32/safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (repo de 0,5 GB, 7 ficheros originales con SHA-256 en SHA256SUMS.json) |

## Arquitectura y entrenamiento
El modelo es un `RobertaForSequenceClassification` de dos clases inicializado desde `FacebookAI/roberta-base` (revision `e2da8e2f811d1448a5b465c236feacd80ffbac7b`) con cabeza de clasificacion nueva. El preprocesado toma las primeras 64 palabras separadas por espacios unidas por espacios simples, con tokenizacion nativa limitada a 160 tokens incluyendo tokens especiales y padding dinamico al hacer batching.

El afinado completo (full fine-tuning) se ejecuto en una Tesla T4 de Kaggle con PyTorch 2.11.0+cu130, Transformers 4.57.6, Datasets 4.4.1, autocast FP16 y GradScaler. Hiperparametros: AdamW con LR 2e-5, betas (0.9, 0.999), epsilon 1e-8, weight decay 0.01, clipping de gradiente a 1.0, microbatch 16 con acumulacion 2 (batch efectivo 32), padding dinamico a 8 y schedule lineal con 105 actualizaciones de warmup sobre 1.050 actualizaciones planificadas. Se probaron cuatro learning rates durante tres epocas por encoder; la seleccion por macro-F1 de validacion eligio la epoca 1 y LR 2e-5 (desempate por epoca mas temprana y LR menor). El entrenamiento de tres epocas tardo 244,74 s sin contar validacion, guardado y carga.

Los datos provienen del subconjunto MGB de MAGA-Bench (`anyangsong/MAGA`, revision original `34c51fc6e71561bf1203945d90d253269f9f2ab8` y revision Parquet `2f823105b84bff13f48b564f938c1f9ee8d516e7`). Se seleccionaron 8.000 pares humano/IA de dos dominios y 12 alias de generador, con exclusion por calidad a nivel de par y cribado de duplicados y casi duplicados normalizados (completos y recortados) para eliminar familias fuente relacionadas. La seleccion estratificada de pares fue proporcional a las capacidades elegibles con semilla 4233. Las fuentes humanas son contribuyentes de Wikipedia via GPT-wiki-intro y Natural Questions (CC BY-SA 3.0). No se documento RLHF ni DPO.

## Capacidades
- Clasificacion binaria de pasajes cortos en ingles: humano (0) frente a generado por IA (1).
- Salida de probabilidades softmax por clase, aunque sin calibrar.
- Procesamiento por lotes con padding dinamico y truncado determinista a 64 palabras.
- Evaluacion reproducible dentro del benchmark MAGA-Bench MGB.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento extendido, vision ni audio.

## Casos de uso
- Docencia e investigacion sobre deteccion de texto generado: el checkpoint sirve como referencia reproducible para comparar clasificadores clasicos (BoW) frente a transformers afinados en el mismo split y condiciones.
- Evaluacion interna de pipelines de deteccion: permite medir macro-F1 y matriz de confusion sobre el conjunto retenido de 2.400 pasajes para validar cambios de preprocesado o de umbral.
- Linea base para experimentos de clasificacion de pasajes cortos: al estar construido sobre RoBERTa base con una cabeza nueva, es un punto de partida sencillo para probar tecnicas de calibracion o regularizacion.
- Analisis de errores en corpus balanceados: su matriz de confusion (1165/35/29/1171) facilita estudiar falsos positivos humanos frente a falsos negativos de IA en un entorno controlado de laboratorio.
- Comparacion de estrategias de seleccion de checkpoint: el proceso documentado (cuatro LR, tres epocas, seleccion por macro-F1 de validacion) sirve de plantilla metodologica para proyectos academicos similares.
- Servicio de inferencia ligero para pruebas: con 124,6 M de parametros y entrada limitada a 64 palabras, puede desplegarse en CPU o en una GPU consumer para demos de aula sin requisitos de infraestructura.
- Filtrado exploratorio en conjuntos de datos de investigacion: util para marcar pasajes candidatos a revisión manual en corpus ingleses, siempre con supervision humana y sin valor probatorio.

## Benchmarks y rendimiento

| Metrica (test retenido F4, 2.400 registros, CPU FP32) | Valor |
|---|---|
| Accuracy | 0,973333 |
| Macro-precision | 0,973345 |
| Macro-recall | 0,973333 |
| Macro-F1 | 0,973333 |
| Macro-F1 comparador BoW | 0,949542 |
| Diferencia frente a BoW | +2,379 puntos porcentuales |
| Macro-F1 de validacion (epoca 1, LR 2e-5) | 0,974583329 |

Matriz de confusion (filas: verdadero Humano/AI; columnas: predicho Humano/AI): [[1165, 35], [29, 1171]]. El checkpoint RoBERTa corrigio 96 errores del BoW e introdujo 39. El autor indica que los resultados agregados de tres semillas de full fine-tuning no estan completos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos mas activaciones; en FP16 alrededor de 0,25 GB de pesos. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia es suficiente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Cabe holgadamente en GPU consumer: GTX 1650, RTX 3050, RTX 3060, RTX 4090 y similares; tambien funciona en CPU (los resultados F4 se obtuvieron en CPU FP32).
- Opciones de despliegue: Transformers, Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference` y `endpoints_compatible`), y exportacion a ONNX o cuantizacion a int8 mediante herramientas estandar, aunque el autor no publica variantes GGUF ni recetas de cuantizacion.
- Latencia y throughput: no disponibles. El autor solo reporta 244,74 s para el entrenamiento completo de tres epocas en T4, sin mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csc4233-secb-g015-roberta-mgb | 124,6 M | 64 palabras / 160 tokens | Macro-F1 0,9733 en test retenido F4 | CC BY-SA 3.0 | Hugging Face (repo publico, 0 descargas) |
| FacebookAI/roberta-base | 124,6 M | 512 tokens | No afinado para esta tarea; sin resultados publicados en MAGA | MIT | Hugging Face |
| Comparador BoW del proyecto | no disponible | 64 palabras | Macro-F1 0,9495 | no disponible | Solo documentado en la model card |
| Otros clasificadores de deteccion de IA en MAGA-Bench | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en el mismo benchmark dentro de la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: el entrenamiento usa un benchmark equilibrado y con longitud controlada artificialmente; el rendimiento con prevalencias de clase realistas es desconocido.
- Riesgo de alucinacion: no aplica como generador, pero las probabilidades softmax no estan calibradas y no deben interpretarse como confianza fiable.
- Falsos positivos humanos: el autor senala que los falsos positivos sobre texto humano aumentaron respecto al comparador clasico pese a la mejora de F1 agregada.
- Generalizacion limitada: el rendimiento en dominios no vistos, sistemas de generacion distintos, otros idiomas, dialectos, textos editados y autoria mixta es desconocido.
- Solapamiento con Wikipedia: existe posible solapamiento entre el corpus de entrenamiento y el preentrenamiento de RoBERTa.
- Uso prohibido por el autor: la puntuacion nunca debe usarse como evidencia de autoria individual, mala conducta ni base para sanciones academicas o laborales; no identifica el generador ni establece procedencia.
- Restricciones de licencia: CC BY-SA 3.0 con obligacion de compartir igual; el autor solo puede ceder los derechos que controla y se mantienen los avisos MIT de RoBERTa y MAGA y las condiciones de las licencias del texto subyacente.
- Aprobacion academica: el autor indica que no se ha verificado la aprobacion facultativa del split personalizado.
- Reproducibilidad: el repositorio solo incluye `mgb_offsets_v1.json` con desplazamientos de metadatos; el texto fuente se recupera directamente de los datasets originales, por lo que la reproduccion depende de la disponibilidad de estos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ihatephatcat/csc4233-secb-g015-roberta-mgb
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset MAGA: https://huggingface.co/datasets/anyangsong/MAGA
- Paper MAGA-Bench: https://arxiv.org/abs/2601.04633
- Paper RoBERTa: https://arxiv.org/abs/1907.11692
- Dataset GPT-wiki-intro: https://huggingface.co/datasets/aadityaubhat/GPT-wiki-intro
- Natural Questions: https://aclanthology.org/Q19-1026/
- Aviso de datos de Natural Questions: https://github.com/google-research-datasets/natural-questions/blob/master/nq_open/README.md
- Licencia de la coleccion Wikipedia: https://huggingface.co/datasets/legacy-datasets/wikipedia
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Guia de Creative Commons sobre entrenamiento de IA: https://creativecommons.org/using-cc-licensed-works-for-ai-training-2/
