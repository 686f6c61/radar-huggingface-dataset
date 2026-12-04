# Chunk1e/swedish-grammaticality-modernbert-large

## Resumen

El modelo `Chunk1e/swedish-grammaticality-modernbert-large` es un ajuste fino de `AI-Sweden-Models/ModernBERT-large` (395,83 millones de parametros) que funciona como regresor para puntuar la correccion gramatical de texto en sueco en una escala continua en el intervalo [0, 1], donde valores mas altos indican mayor gramaticalidad. Lo desarrolla el usuario Chunk1e en el contexto de la tarea de seleccion del master de AI Sweden sobre puntuacion de gramaticalidad en sueco.

A diferencia de un clasificador binario de aceptabilidad, el modelo produce una puntuacion continua, lo que permite ordenar o graduar la calidad de una frase y no solo etiquetarla. Se apoya en la arquitectura ModernBERT, un transformer encoder con atencion alternativa local y global, y en un corpus de entrenamiento de 66.492 ejemplos libres de fuga que combina datos humanos de DaLAJ-GED con datos sinteticos graduados de errores multiples.

Es relevante para tareas de evaluacion de calidad linguistica en sueco: filtrado de corpus, correccion gramatical asistida, evaluacion de sistemas de generacion de texto en sueco y analisis de produccion de aprendices de segunda lengua. Su licencia Apache 2.0 y su tamano moderado lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 395.832.321 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion (el ejemplo de uso trunca a 512 tokens; el entrenamiento uso max_length=256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `AI-Sweden-Models/ModernBERT-large`, un transformer encoder de 395,83 millones de parametros, y anade una cabeza de clasificacion por secuencia adaptada a regresion (una unica salida escalar que se pasa por sigmoide para obtener la puntuacion en [0, 1]). Se entrena con una funcion de perdida `BCEWithLogitsLoss` suave sobre objetivos continuos en [0, 1], combinada con una perdida de ranking logistica por pares dentro del lote (`rank_weight=0.25`, con separacion minima de puntuacion de 0,10).

El conjunto de entrenamiento consta de 66.492 ejemplos sin fuga de datos: DaLAJ-GED equilibrado completo (33.536), DaLAJ sintetico graduado con errores multiples (16.000), frases y parrafos de Wikipedia en sueco nativo con errores sinteticos graduados (16.000) y el `train.jsonl` de partida (478 x 2). Los hiperparametros son 3 epocas, tamano de lote efectivo 32 (16 x 2), tasa de aprendizaje 2e-5 (cabeza x3), programacion coseno con 8 % de calentamiento, `max_length=256`, BF16 AMP y semilla 42. No se menciona RLHF ni DPO; el ajuste es supervisado sobre puntuaciones continuas.

## Capacidades

- Puntuacion de gramaticalidad en sueco: devuelve un valor continuo en [0, 1] por texto de entrada.
- Regresion de calidad linguistica: permite ordenar frases por correccion gramatical, no solo clasificarlas.
- Deteccion de errores multiples: entrenado con ejemplos sinteticos graduados que combinan varios errores en una misma frase.
- Evaluacion de produccion de aprendices: validado sobre DaLAJ, corpus de sueco como segunda lengua de hablantes humanos.
- Procesamiento por lotes: el ejemplo de uso admite multiples textos con padding y truncamiento.
- No soporta tool calling, function calling, agentes, vision ni audio segun la informacion disponible.
- Capacidad multilingue: no disponible; el modelo esta declarado unicamente para sueco.

## Casos de uso

- Filtrado de corpus en sueco: puntuar cada frase de un corpus web o de redes sociales y descartar aquellas con puntuacion baja antes de usarlas en el entrenamiento de modelos mayores, reduciendo ruido gramatical.
- Evaluacion de sistemas de generacion de texto en sueco: usar la puntuacion como metrica automatica de fluidez gramatical para comparar variantes de un modelo o de un decodificador.
- Correccion gramatical asistida: integrar el modelo como componente de puntuacion en un pipeline de GEC que proponga candidatos y seleccione la correccion con mayor puntuacion.
- Analisis de produccion de aprendices de segunda lengua: puntuar redacciones de estudiantes de sueco y detectar patrones de error por nivel, aprovechando su validacion sobre DaLAJ.
- Control de calidad en editorial y localizacion: marcar frases sospechosas en textos traducidos o generados automaticamente para revision humana prioritaria.
- Deteccion de texto generado defectuoso: en pipelines de sintesis de datos, descartar frases sinteticas mal formadas antes de incorporarlas a un dataset.
- Investigacion linguistica: analisis a gran escala de la distribucion de gramaticalidad en distintos registros o generos del sueco.

## Benchmarks y rendimiento

Resultados publicados por el autor (RTX 4070 SUPER en BF16 y CPU Intel Core i5-13600KF):

| Benchmark | N | Spearman | ROC-AUC | MAE | Throughput |
|---|---|---|---|---|---|
| Starter Test (evaluate.py end-to-end, incluye carga) | 120 | 0,856 | 0,981 | 0,063 | 816 muestras/min (8,8 s GPU; 5,65 s CPU sin arranque en frio de Python) |
| DaLAJ Dev (sueco L2 humano real) | 4.536 | 0,758 | 0,938 | 0,104 | 78.605 muestras/min (GPU) |
| DaLAJ Test (sueco L2 humano, ciego) | 4.223 | 0,767 | 0,942 | 0,100 | 79.453 muestras/min (GPU) |
| Graded Val (DaLAJ + Wiki con errores 0/1/2/3) | 2.000 | 0,896 | 0,976 | 0,083 | 54.307 muestras/min (GPU) |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,6 GB; en BF16 los pesos de 395,83 M de parametros ocupan aproximadamente 0,8 GB, mas activaciones y tokens de entrada. Cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 4070 SUPER validada por el autor, RTX 3060 en adelante) y GPUs de datacenter (A100, H100) para alto throughput.
- Cabe en GPU de consumo: si, en modelos con 6-8 GB de VRAM o mas; tambien funciona en CPU (el autor reporta 5,65 s para 120 muestras en un i5-13600KF).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 78.605 muestras/min en GPU en DaLAJ Dev y 54.307 muestras/min en Graded Val; 816 muestras/min end-to-end en el Starter Test incluyendo la carga del modelo.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo base `AI-Sweden-Models/ModernBERT-large` comparte arquitectura y numero de parametros (395,83 M) y licencia Apache 2.0, pero es un modelo de representaciones general y no un regresor de gramaticalidad especifico para sueco.

## Limitaciones y advertencias

- Ambito limitado al sueco: no se ha validado su comportamiento en otros idiomas.
- Riesgo de sesgo hacia los dominios de entrenamiento (DaLAJ, Wikipedia y datos sinteticos): puede puntuar de forma menos fiable registros muy distintos como lenguaje coloquial, jerga o texto tecnico.
- Los datos sinteticos graduados pueden introducir artefactos: el modelo podria aprender correlaciones espurias entre la longitud o la estructura de la frase y la puntuacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la puntuacion es una estimacion probabilistica y puede ser erronea en casos limite; no debe usarse como unica senal en produccion sin validacion humana.
- El truncamiento a 256 tokens en entrenamiento y a 512 en el ejemplo de uso implica que textos mas largos se recortan y la puntuacion no refleja el documento completo.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base y de los datasets de origen (DaLAJ, SuperLim-2, Wikipedia) para usos derivados.
- Creado en diciembre de 2026 segun los metadatos del repositorio; con 23 descargas y 0 likes, no hay evidencia de adopcion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chunk1e/swedish-grammaticality-modernbert-large
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Chunk1e/swedish-grammaticality-scoring
- Codigo y articulo corto (GitHub): https://github.com/chunke2/AI-Sweden
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-large
- Dataset SuperLim-2: https://huggingface.co/datasets/sprakbanken-se/superlim-2
