# elena1346/resumidor-t5-cnn

## Resumen

resumidor-t5-cnn es un modelo de generación de texto a texto especializado en resumen extractivo y abstractivo, obtenido mediante fine-tuning de google-t5/t5-small sobre un subconjunto del corpus CNN/DailyMail 3.0.0. Lo desarrolla el usuario elena1346 en el contexto de un curso académico de Machine Learning, y se publica en Hugging Face bajo licencia Apache 2.0. Su propósito es condensar artículos de noticias en inglés en resúmenes breves de entre 60 y 80 tokens.

El modelo emplea la arquitectura T5ForConditionalGeneration, un transformer encoder-decoder estándar con 60,5 millones de parámetros totales, una ventana de entrada máxima de 512 tokens y salida limitada a 60-80 tokens. No incorpora innovaciones arquitectónicas propias: hereda íntegramente la topología de t5-small y solo modifica los pesos mediante ajuste supervisado.

Su relevancia es limitada y de carácter didáctico o experimental: el entrenamiento se realizó con tan solo 200 artículos y 30 de validación por restricciones de cómputo, lo que produce un modelo de bajo coste computacional (0,2 GB de pesos safetensors) pero con capacidad de generalización muy restringida. Es útil como referencia de pipeline de fine-tuning de T5 para resumen, no como solución de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5ForConditionalGeneration) |
| Parámetros totales | 60.506.624 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; 60-80 tokens de salida |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización estándar de transformers/GGUF por conversión, no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder clásico de la familia T5, con tokenizador SentencePiece y vocabulario de 32.128 tokens. El modelo parte de google-t5/t5-small y se ajusta con el objetivo de generación condicional (text2text) usando pares artículo-highlights del dataset CNN/DailyMail 3.0.0. El preentrenamiento original de T5-small (span corruption sobre C4) queda heredado y no se documenta en esta ficha.

El fine-tuning se realizó durante 2 épocas con un batch size de 8, learning rate 3e-05, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-08), scheduler lineal y semilla 42, sobre 200 artículos de entrenamiento y 30 de validación. No se documenta uso de RLHF, DPO ni decodificación especulativa. La pérdida de validación final fue de 2,3055. El entrenamiento se ejecutó con Transformers 5.27.0, PyTorch 2.14.1+cpu, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Generación de resúmenes abstractivos de artículos de noticias en inglés, con salida de 60-80 tokens.
- Generación de texto a texto genérica heredada de T5-small (traducción, respuesta a preguntas) en la medida en que el fine-tuning no la haya degradado; no verificada por el autor.
- Comprensión de entradas de hasta 512 tokens.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Resumen de notas de prensa en inglés: el modelo condensa artículos de hasta 512 tokens en un resumen de 60-80 tokens, adecuado para boletines internos o feeds de noticias de baja criticidad.
- Prototipado académico de pipelines de resumen: sirve como punto de partida para comparar estrategias de fine-tuning de T5 con datasets reducidos en cursos y talleres.
- Generación de titulares o sumarios breves: por su límite de salida, encaja en la producción de snippets de una o dos frases a partir de cuerpos noticiosos.
- Baseline en experimentos de evaluación ROUGE: útil como referencia de bajo coste frente a modelos de resumen más grandes en pruebas comparativas.
- Preprocesado de corpus para indexación: puede generar resúmenes preliminares de documentos en inglés antes de pasarlos a un sistema de búsqueda o clasificación.
- Demostraciones docentes de Hugging Face Transformers: el reducido tamaño del repo (0,2 GB) permite desplegarlo en entornos con CPU y mostrar el ciclo completo de inferencia con pipeline de summarization.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validación (30 artículos de CNN/DailyMail), según la model card:

| Métrica | Época 1 | Época 2 (final) |
|---|---|---|
| Validation loss | 2,3501 | 2,3055 |
| ROUGE-1 | 37,0317 | 37,3358 |
| ROUGE-2 | 16,1687 | 16,2271 |
| ROUGE-L | 27,9308 | 27,8138 |
| ROUGE-Lsum | 34,1615 | 34,2991 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El model-index oficial no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 250 MB de pesos más memoria de activaciones; cabe holgadamente en cualquier GPU consumer.
- En fp16 o int8, el consumo de pesos baja a aproximadamente 120 MB y 60 MB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); también funciona en CPU, como refleja el entrenamiento original en PyTorch 2.14.1+cpu.
- Cabe en GPU consumer y en dispositivos de borde con 1-2 GB de memoria.
- Opciones de despliegue: pipeline de summarization de Transformers, Text Generation Inference (el tag text-generation-inference está presente), endpoints compatibles de Hugging Face, y conversión a GGUF para llama.cpp u Ollama (no documentada por el autor).
- Latencia y throughput: no disponibles. Por el tamaño (60 M de parámetros) se espera latencia de milisegundos por resumen en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| resumidor-t5-cnn | 60,5 M | 512 entrada / 60-80 salida | Apache 2.0 | Fine-tuning de t5-small sobre 200 artículos de CNN/DailyMail |
| google-t5/t5-small | 60,5 M | 512 | Apache 2.0 | Modelo base multiuso; requiere fine-tuning para resumen |
| google/pegasus-cnn_dailymail | ~568 M | 1024 | Apache 2.0 | Fine-tuning específico de PEGASUS sobre CNN/DailyMail completo |
| facebook/bart-large-cnn | ~406 M | 1024 | MIT | Fine-tuning de BART sobre CNN/DailyMail |

La comparación de rendimiento cuantitativo con pegasus-cnn_dailymail y bart-large-cnn no está disponible en la información proporcionada, ya que el autor solo reporta ROUGE sobre 30 ejemplos de validación. En términos de tamaño, resumidor-t5-cnn es entre 7 y 9 veces menor que las alternativas especializadas, lo que se traduce en menor calidad esperada pero también en un coste de despliegue mucho más bajo.

## Limitaciones y advertencias

- Entrenado con solo 200 artículos y validado con 30: la generalización es muy limitada y los ROUGE reportados no son representativos del rendimiento sobre corpus reales.
- Riesgo elevado de alucinación y de copiar fragmentos literales del artículo de entrada, dado el escaso ajuste.
- Ventana de entrada de 512 tokens: los artículos más largos deben truncarse, con pérdida de información.
- Salida limitada a 60-80 tokens, lo que impide resúmenes detallados.
- Solo inglés; no se declaran capacidades multilingües.
- Sin datos sobre sesgos; al derivar de noticias, puede reproducir sesgos presentes en CNN/DailyMail.
- Uso previsto declarado como académico (curso de Machine Learning); no se recomienda su uso en producción sin una evaluación adicional.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable ese escenario.
- No hay métricas de latencia, throughput ni evaluación humana publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elena1346/resumidor-t5-cnn
- Modelo base: https://huggingface.co/google-t5/t5-small
- Dataset CNN/DailyMail 3.0.0: https://huggingface.co/datasets/cnn_dailymail
- Documentación de T5 en Transformers: https://huggingface.co/docs/transformers/model_doc/t5
- Pipeline de summarization: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.SummarizationPipeline
