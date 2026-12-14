# faizath/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificación de audio obtenido mediante fine-tuning de DistilHuBERT (ntu-spl/distilhubert) sobre el conjunto de datos GTZAN, un corpus de referencia para la clasificación de géneros musicales. Lo publica el usuario faizath en Hugging Face y su propósito es asignar una etiqueta de género musical a un fragmento de audio. El modelo tiene 23.691.402 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en el rango de modelos ligeros aptos para inferencia en CPU o GPU de consumo.

La relevancia de este modelo es práctica: DistilHuBERT es una versión destilada de HuBERT que reduce el coste computacional manteniendo buena parte de la capacidad representacional del original, y este fine-tuning concreto añade una cabeza de clasificación sobre las representaciones del modelo base. Con una precisión declarada de 0,89 sobre el conjunto de evaluación de GTZAN, resulta un punto de partida razonable para tareas de etiquetado musical, aunque conviene tratar esa cifra con cautela porque el autor la declara sobre el split de entrenamiento (`split: train`), no sobre un split de test independiente.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las de dicha licencia. No se declaran idiomas soportados porque la tarea es de audio, no de texto. Su pipeline en el Hub es `audio-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT destilado (DistilHuBERT) con cabeza de clasificación de audio |
| Parametros totales | 23.691.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada definida por la configuración del extractor de características, no declarada en la información disponible) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors; no se declaran variantes GGUF u otras) |
| Idiomas soportados | no disponible (tarea de audio, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es DistilHuBERT, una destilación de HuBERT (Hidden-Unit BERT) desarrollada por ntu-spl. HuBERT es un transformer que aprende representaciones de audio auto-supervisadas a partir de unidades discretas obtenidas por agrupamiento de características acústicas; DistilHuBERT reduce el tamaño y el coste de inferencia mediante destilación de conocimiento desde un HuBERT de mayor tamaño. Sobre esa base, este repositorio añade una cabeza de clasificación entrenada para predecir géneros musicales.

El fine-tuning se realizó sobre el dataset marsyas/gtzan, en su configuración `all`, según los metadatos de la model card. No se especifican en la información disponible el número de épocas, la tasa de aprendizaje, el tamaño de lote, la composición exacta del split de evaluación ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta si hubo una fase de ajuste adicional con datos etiquetados más allá del propio GTZAN. El modelo se generó con la librería `transformers` (tag `generated_from_trainer`).

## Capacidades

- Clasificación de audio en 10 categorías de género musical (las clases de GTZAN: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock).
- Extracción de representaciones acústicas mediante el encoder DistilHuBERT subyacente, reutilizable para otras tareas de audio si se sustituye la cabeza de clasificación.
- Inferencia ligera: 23,7 millones de parámetros permiten ejecución en CPU con latencias razonables para audio de pocos segundos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües en sentido textual; opera sobre señal de audio.
- No dispone de modo de razonamiento explícito (thinking mode), visión ni audio generativo.

## Casos de uso

- Etiquetado automático de bibliotecas musicales: dado un fichero de audio, el modelo devuelve la probabilidad de cada género de GTZAN, lo que permite organizar colecciones grandes sin intervención manual. Es adecuado por su tamaño reducido y su coste de inferencia bajo.
- Preprocesado para sistemas de recomendación: las etiquetas de género generadas pueden alimentar un motor de recomendación o un sistema de filtrado colaborativo como característica adicional.
- Moderación y clasificación de contenido en plataformas de audio: detectar géneros concretos para aplicar políticas de contenido o para enrutar fragmentos a revisores especializados.
- Investigación en music information retrieval (MIR): servir como línea base reproducible para comparar nuevas arquitecturas de clasificación de género sobre GTZAN, dado que el modelo y los pesos están publicados.
- Prototipado rápido en aplicaciones móviles o edge: con 0,1 GB de pesos y 23,7 M de parámetros, el modelo puede desplegarse en dispositivos con recursos limitados para demos de clasificación musical en tiempo casi real.
- Análisis de catálogos para sellos discográficos o agregadores: clasificación masiva de pistas entrantes para asignar metadatos de género antes de la revisión humana.
- Extracción de embeddings para clustering: usar la salida del encoder como vector de características para agrupar pistas por similitud tímbrica o estilística, más allá de las diez clases de GTZAN.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el model-index. No se han publicado otros resultados en la información disponible.

| Tarea | Dataset | Split | Métrica | Valor | Verificado |
|---|---|---|---|---|---|
| Audio classification | GTZAN (marsyas/gtzan, config all) | train | Accuracy | 0,89 | No |

Advertencia: el resultado se declara sobre el split `train`, no sobre un split de test independiente. Esto puede sobreestimar el rendimiento real en datos no vistos y no es directamente comparable con cifras publicadas sobre el split de test de GTZAN.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (23,7 M de parámetros, aproximadamente 95 MB en fp32 y unos 47 MB en fp16), más el espacio de activaciones para el audio de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, una A100 o H100 no aporta ventaja significativa porque el modelo es muy pequeño y el cuello de botella estará en el preprocesado de audio.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y similares; también funciona en CPU.
- Opciones de despliegue: `transformers` con pipeline `audio-classification`, TorchScript o exportación a ONNX para inferencia en producción. No se declaran variantes GGUF, por lo que llama.cpp u Ollama no son aplicables directamente sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera inferencia en decenas de milisegundos por fragmento en GPU moderna y en el orden de cientos de milisegundos en CPU, pero estas cifras no están documentadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / entrada | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| faizath/distilhubert-finetuned-gtzan | 23,7 M | Clasificación de género musical (GTZAN) | Ventana de audio no declarada | Accuracy 0,89 (split train) | Apache 2.0 |
| ntu-spl/distilhubert (modelo base) | no disponible en la información | Representación auto-supervisada de audio | no disponible | No aplica (sin cabeza de clasificación) | no disponible en la información |
| HuBERT base (facebook/hubert-base-ls960) | ~95 M | Representación auto-supervisada de audio | no disponible | No aplica directamente | no disponible en la información |

No se dispone en la información proporcionada de otros fine-tunings comparables sobre GTZAN con métricas verificables, por lo que la comparación de rendimiento con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- La métrica de 0,89 se declara sobre el split de entrenamiento, no sobre test; el rendimiento en datos no vistos puede ser inferior.
- GTZAN es un dataset con problemas documentados en la literatura (duplicados, etiquetas ruidosas y fragmentos mal etiquetados), lo que limita la fiabilidad de las métricas y del propio modelo entrenado sobre él.
- El modelo solo predice las diez clases de GTZAN; no reconoce subgéneros ni géneros fuera de ese vocabulario.
- No se documentan sesgos específicos, pero al estar entrenado sobre un corpus musical limitado y de origen concreto, puede tener un rendimiento desigual según la región, la época o el estilo de producción de la música evaluada.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí puede asignar etiquetas con alta confianza a audios ambiguos o fuera de distribución; conviene calibrar umbrales de confianza.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del dataset GTZAN y del modelo base DistilHuBERT para su caso concreto.
- No se declaran limitaciones de longitud de audio; el extractor de características del modelo base impone una ventana concreta que no se especifica en la información disponible.
- No hay garantías de mantenimiento ni soporte por parte del autor; el repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faizath/distilhubert-finetuned-gtzan
- Modelo base: https://huggingface.co/ntu-spl/distilhubert
- Dataset GTZAN en Hugging Face: https://huggingface.co/datasets/marsyas/gtzan
