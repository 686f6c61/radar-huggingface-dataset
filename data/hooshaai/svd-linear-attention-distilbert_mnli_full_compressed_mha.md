# Hooshaai/svd-linear-attention-distilbert_mnli_full_compressed_mha

## Resumen

`Hooshaai/svd-linear-attention-distilbert_mnli_full_compressed_mha` es un modelo de clasificación de texto en inglés obtenido mediante compresión de `distilbert/distilbert-base-uncased` con técnicas de descomposición en valores singulares (SVD) y sustitución de atención multi-cabeza por atención lineal. Lo publica Hoosha AI (autoría de Mohammad Taha Majlesi) como parte de su línea de experimentos NeuralOps sobre compresión de transformers, y está ajustado para la tarea MNLI del benchmark GLUE (inferencia de lenguaje natural multigénero).

El interés del modelo es fundamentalmente metodológico: documenta un pipeline reproducible de compresión que reduce los parámetros de 66.955.779 a 55.012.611 (una tasa de compresión de 1,2171x, es decir, un 17,84 % menos de parámetros) y reporta métricas de evaluación junto con el coste de recuperación. Los resultados, sin embargo, son muy pobres: 34,0 % de accuracy y F1 de 0,1693, con estado `PASS_LOW` según la propia model card. No es un modelo apto para producción, sino una pieza de investigación sobre los límites de la compresión agresiva en tareas de clasificación de tres clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de DistilBERT, con atención multi-cabeza comprimida mediante SVD y atención lineal |
| Parametros totales | 55.012.611 (tras compresión; 66.955.779 antes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de DistilBERT, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos de `transformers` (compatible con `AutoModelForSequenceClassification`); formato exacto no disponible |
| Pipeline | `text-classification` |
| Dataset de evaluación | `nyu-mll/glue` (MNLI) |
| Parametros entrenables de recuperación | 442.368 |
| Tasa de compresión | 1,2171x (17,84 %) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y ~67 M de parámetros. Sobre esa base se aplica un proceso de compresión en dos frentes: descomposición SVD de las matrices de proyección y reemplazo de la atención multi-cabeza estándar por atención lineal, lo que reduce el coste cuadrático de la atención a coste lineal en la longitud de secuencia. Tras la compresión, se recuperan 442.368 parámetros entrenables para ajustar el modelo a la tarea MNLI.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de clasificación). Tampoco se especifica el rango de truncamiento SVD, el número de cabezas resultantes ni la formulación exacta de la atención lineal empleada. La evaluación reportada tarda 20,48 s y produce una pérdida de validación de 1,1000.

## Capacidades

- Clasificación de texto en inglés para la tarea MNLI (inferencia de lenguaje natural multigénero, tres clases: entailment, neutral, contradiction).
- Generación de texto: no soportada (es un modelo encoder de clasificación).
- Razonamiento, código y matemáticas: no soportadas de forma nativa.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: ninguna destacable; el valor del modelo es su carácter experimental en compresión.

## Casos de uso

- Investigación sobre compresión de transformers: el modelo sirve como punto de referencia para medir la degradación de accuracy al aplicar SVD y atención lineal sobre DistilBERT en una tarea de clasificación de tres clases.
- Reproducción de experimentos NeuralOps: permite validar el pipeline de compresión publicado en el repositorio `github.com/tahamajs/NeuralOps` y comparar tasas de compresión frente a métricas de rendimiento.
- Estudio de la relación parámetros-rendimiento: con 55 M de parámetros y 34 % de accuracy, es un caso de estudio sobre el umbral mínimo de capacidad necesario para MNLI.
- Benchmark de eficiencia en inferencia: la atención lineal reduce el coste computacional en secuencias largas, por lo que puede emplearse para medir latencia y throughput en entornos con restricciones de memoria.
- Docencia y formación: ejemplo práctico de cómo una compresión agresiva sin ajuste suficiente degrada gravemente una tarea de clasificación.
- Evaluación de técnicas de recuperación de parámetros: los 442.368 parámetros entrenables de recuperación permiten estudiar cuánto rendimiento se recupera tras la compresión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 34,0000 % |
| F1 | 0,1693 |
| F1 macro | 0,1693 |
| Precision | 0,1134 |
| Recall | 0,3333 |
| Val loss | 1,1000 |
| Estado | PASS_LOW |
| Tiempo de evaluación | 20,48 s |
| Parámetros antes | 66.955.779 |
| Parámetros después | 55.012.611 |
| Tasa de compresión | 1,2171x (17,84 %) |

No se han publicado resultados comparativos con otros modelos en la información disponible. Los valores anteriores corresponden a la evaluación MNLI reportada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 220 MB para los pesos (55 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en fp16 rondaría los 110 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también funciona en CPU.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (uso directo con `AutoModelForSequenceClassification`), exportación a ONNX, y potencialmente `llama.cpp`/`Ollama` no aplican por ser un modelo de clasificación; TGI y vLLM son compatibles con modelos de clasificación aunque no se documenta soporte explícito.
- Latencia y throughput estimados: no disponibles; el autor reporta 20,48 s para la evaluación completa sobre MNLI, sin desglose por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert_mnli_full_compressed_mha` | 55,0 M | No disponible | Accuracy 34,0 %, F1 0,1693 | MIT | Hugging Face |
| `distilbert/distilbert-base-uncased` (base sin ajuste MNLI) | ~66,9 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-MNLI` | ~110 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| `roberta-large-mnli` | ~355 M | 512 tokens | No disponible en la información | MIT | Hugging Face |

La comparación con alternativas no puede establecerse con cifras porque la información proporcionada no incluye benchmarks de los modelos de referencia. El dato relevante es que el modelo comprimido obtiene un accuracy del 34 % en una tarea de tres clases, lo que indica una degradación severa respecto a lo esperable en MNLI.

## Limitaciones y advertencias

- Rendimiento muy bajo: 34 % de accuracy y F1 de 0,1693 en una tarea de tres clases, apenas por encima del azar (33,3 %). No es apto para uso en producción.
- Estado `PASS_LOW` declarado por el propio autor, lo que refleja que el modelo no supera los umbrales de calidad esperados.
- Sesgos conocidos: no documentados, pero hereda los sesgos de `distilbert-base-uncased` y del dataset GLUE/MNLI.
- Riesgo de alucinación: no aplica directamente por ser un clasificador, pero la clasificación errónea es muy probable dado el bajo rendimiento.
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: MIT, permite uso comercial, pero el rendimiento hace inviable ese uso.
- Caveat de producción: la atención lineal y la compresión SVD pueden alterar el comportamiento en secuencias largas; no hay documentación sobre estabilidad numérica ni sobre el rango de longitudes soportado.
- El repositorio tiene un tamaño de 0,0 GB reportado, lo que sugiere que los pesos pueden no estar completamente disponibles o que el tamaño es muy reducido; conviene verificar la descarga antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_compressed_mha
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
