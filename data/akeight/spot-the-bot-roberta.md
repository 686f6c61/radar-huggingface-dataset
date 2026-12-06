# akeight/spot-the-bot-roberta

## Resumen

Spot-the-Bot RoBERTa es un modelo de clasificación de texto binaria obtenido mediante fine-tuning de `FacebookAI/roberta-base` (124,6 millones de parámetros). Lo desarrolla el usuario akeight en el marco del proyecto Break Through Tech Fall AI Studio en colaboración con Chewy, y su tarea es distinguir entre texto escrito por humanos y texto generado por IA, concretamente respuestas de ChatGPT frente a respuestas humanas del corpus HC3.

El modelo resuelve un problema acotado pero de interés creciente: la detección de contenido sintético. Frente a los experimentos previos del proyecto basados en clasificadores TF-IDF, redes neuronales y embeddings de frases, este checkpoint permite comparar enfoques clásicos con un transformer afinado de extremo a extremo, con una ventana máxima de 384 tokens y un conjunto de entrenamiento de aproximadamente 58.000 ejemplos.

Su relevancia es fundamentalmente metodológica y educativa: el propio autor documenta que el rendimiento fuerte sobre HC3 no se traslada a texto generado por modelos más recientes, lo que convierte al modelo en un caso de estudio útil sobre deriva de datos (dataset shift) y generalización en detectores de texto IA. No está pensado para decisiones de alta criticidad ni para atribuir autoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa para clasificación de secuencias (transformer encoder, 12 capas, 768 de dimensión oculta, 12 cabezas de atención) |
| Parámetros totales | 124.647.170 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors de precisión completa; admite cuantización dinámica estándar de PyTorch en inferencia) |
| Idiomas soportados | inglés (etiqueta `language: en` en la model card) |
| Licencia | cc-by-sa-4.0 (el modelo base RoBERTa es MIT; el dataset HC3 es CC BY-SA 4.0) |
| Formato de pesos | safetensors (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder estilo RoBERTa con una cabeza de clasificación de secuencias de dos etiquetas (humano / IA). Se parte del checkpoint preentrenado `roberta-base` de Meta y se afina de forma supervisada sobre el corpus HC3 (Human ChatGPT Comparison Corpus), que empareja respuestas humanas y respuestas de ChatGPT sobre las mismas preguntas. La configuración seleccionada usa secuencias de 384 tokens y aproximadamente 58.000 ejemplos de entrenamiento; el autor indica que se probaron varios tamaños de dataset y que este checkpoint es el elegido entre esas variantes.

El entrenamiento se ejecutó en Google Colab con PyTorch y Hugging Face Transformers. No se documentan en la información disponible detalles sobre hiperparámetros, número de épocas, uso de RLHF/DPO (no aplicable a un clasificador) ni composición exacta del split. La model card remite los cuadernos de entrenamiento y evaluación al repositorio GitHub del proyecto, que no se ha podido verificar aquí. La innovación técnica es limitada por diseño: se trata de un fine-tuning estándar de clasificación, y su valor está en la comparación controlada con clasificadores TF-IDF y basados en embeddings.

## Capacidades

- Clasificación binaria de texto: etiqueta una entrada como escrita por humano o generada por IA.
- Detección de texto estilo ChatGPT en inglés, especialmente en el dominio y registro de HC3 (preguntas y respuestas).
- Evaluación comparativa frente a clasificadores clásicos (TF-IDF, redes neuronales simples, embeddings de frases) dentro del mismo proyecto.
- Análisis de generalización cruzada: el autor lo emplea para medir la degradación del rendimiento sobre texto generado por modelos más recientes.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento explícito (thinking mode), visión ni audio.
- Capacidad multilingüe: no disponible; el modelo está entrenado y etiquetado para inglés.
- No es un modelo generativo: no produce texto, solo una puntuación de clasificación.

## Casos de uso

- Investigación sobre detección de texto IA: sirve como línea base transformer frente a clasificadores TF-IDF y de embeddings en experimentos reproducibles, gracias a que el proyecto publica cuadernos de evaluación separados.
- Estudio de deriva de datos: permite cuantificar cuánto cae la precisión cuando el texto de prueba procede de modelos más nuevos que ChatGPT, un escenario habitual al desplegar detectores en producción.
- Filtrado preliminar en corpus de investigación: para marcar respuestas sospechosas de ser sintéticas en conjuntos de datos en inglés y revisarlas manualmente después, nunca como decisión automática.
- Docencia en NLP: ejemplo compacto (0,5 GB, 124 M de parámetros) de fine-tuning de RoBERTa para clasificación, ejecutable en Google Colab o en una GPU de consumo.
- Comparación de arquitecturas en trabajos académicos: punto de referencia para medir si un detector más moderno mejora realmente sobre un transformer pequeño afinado.
- Análisis de calidad de datos en pipelines de anotación: detectar posibles respuestas generadas por IA mezcladas con anotaciones humanas en inglés, siempre con revisión humana posterior.
- Reproducción de experimentos: replicar los resultados del proyecto Spot-the-Bot con el checkpoint de 384 tokens y 58K ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que se evaluó con accuracy, F1 macro, recall de humano, recall de IA y tasa de falsos positivos sobre humano, tanto en datos reservados de HC3 como en un dataset externo con texto de varios modelos, pero no incluye las cifras. Tampoco se proporcionan resultados de MMLU, HumanEval, GSM8K ni similares, que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (124,6 M de parámetros, aproximadamente 0,5 GB de pesos) y en torno a 0,3 GB en FP16; el consumo real lo domina el tamaño del lote y la longitud de secuencia (máximo 384 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es más que suficiente. Para lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y prácticamente cualquier modelo con 4 GB o más.
- También funciona en CPU con latencia aceptable para clasificación por lotes, dado el tamaño reducido del modelo.
- Opciones de despliegue: Hugging Face Transformers (`AutoModelForSequenceClassification`), Hugging Face Text Generation Inference no aplica (no es generativo), ONNX Runtime, TorchScript, o exportación a GGUF para llama.cpp si se convierte el modelo; vLLM no es la vía natural para un clasificador de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, se espera un throughput alto en GPU (miles de secuencias cortas por segundo en una T4 con lotes moderados), pero es una estimación, no un dato medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akeight/spot-the-bot-roberta | 124,6 M | 384 tokens | Detección humano/IA binaria | CC BY-SA 4.0 | Hugging Face, 83 descargas |
| Clasificadores TF-IDF del mismo proyecto | no disponible | no aplica | Detección humano/IA binaria | no disponible | Repositorio del proyecto |
| Modelos basados en sentence embeddings del mismo proyecto | no disponible | no disponible | Detección humano/IA binaria | no disponible | Repositorio del proyecto |
| Detectores comerciales de texto IA (p. ej. GPTZero, Originality.ai) | no disponible | no disponible | Detección de texto IA | propietaria | API de pago |

No se dispone de datos de rendimiento comparativos numéricos entre estas alternativas en la información proporcionada. La comparación con detectores comerciales es cualitativa: estos últimos cubren múltiples generadores y se actualizan con frecuencia, mientras que este checkpoint está anclado a HC3 y a ChatGPT de una época concreta.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no debe usarse como determinación definitiva de autoría; las predicciones son salidas experimentales de clasificación.
- Deriva de datos: el entrenamiento se basa en respuestas de ChatGPT relativamente antiguas; el rendimiento cae sobre texto de modelos más recientes y dominios no vistos.
- Falsos positivos sobre humanos: texto humano puede clasificarse erróneamente como generado por IA, con el riesgo reputacional que ello implica.
- Sensibilidad a la longitud del texto, el estilo de escritura, la temática y la composición del dataset de entrada.
- Ventana de contexto limitada a 384 tokens: textos más largos se truncan, lo que puede alterar la predicción.
- Solo inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- No validado para decisiones de alta criticidad (educación, contratación, moderación, forense).
- Licencia CC BY-SA 4.0: impone atribución y compartir igual, lo que puede condicionar el uso comercial y la redistribución; además persisten las obligaciones del dataset HC3 (CC BY-SA 4.0) y la nota MIT del modelo base.
- Sesgos conocidos: no documentados explícitamente en la información disponible; cabe esperar sesgos heredados de RoBERTa y de la composición de HC3.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza.
- Con 83 descargas y 0 likes, la validación por parte de la comunidad es mínima; conviene tratar el checkpoint con cautela en cualquier evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akeight/spot-the-bot-roberta
- Modelo base RoBERTa: https://huggingface.co/FacebookAI/roberta-base
- Dataset HC3: https://huggingface.co/datasets/Hello-SimpleAI/HC3
- Paper de HC3: https://arxiv.org/abs/2301.07597
- Repositorio GitHub del proyecto Spot-the-Bot: no disponible en la información proporcionada (la model card lo menciona sin enlace)
- Demo: no disponible
