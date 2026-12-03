# Nat4learn/my_awesome_wnut_model

## Resumen

my_awesome_wnut_model es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning de distilbert-base-uncased. Lo publica el usuario Nat4learn en Hugging Face y su nombre sugiere que se ha entrenado sobre el corpus WNUT, un conjunto de datos de referencia para el reconocimiento de entidades nombradas en textos ruidosos (tuits, foros y contenido generado por usuarios). El modelo resuelve la tarea de etiquetado secuencial a nivel de token, es decir, asignar una etiqueta BIO a cada token de una secuencia de entrada.

Se trata de un modelo pequeño, con 66.372.877 parámetros, derivado de la arquitectura DistilBERT (una versión destilada de BERT con 6 capas). Su relevancia es limitada: la model card está generada automáticamente por el Trainer de Hugging Face y no documenta el conjunto de datos, el etiquetado ni el uso previsto. Los resultados declarados en evaluación (F1 de 0,4010 y precisión de 0,5628) son modestos y apuntan a un experimento académico o de aprendizaje más que a un modelo listo para producción.

A pesar de ello, resulta útil como ejemplo de pipeline de fine-tuning para NER con Transformers y como base ligera para prototipos de extracción de entidades en dominios ruidosos, siempre que se valide y documente adecuadamente antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT) |
| Parametros totales | 66.372.877 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; el autor no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT fine-tuneado para clasificación de tokens. DistilBERT es un transformer encoder de 6 capas y 66 millones de parámetros que se obtiene por destilación del conocimiento de BERT-base (12 capas, 110 millones de parámetros), conservando aproximadamente el 97 % del rendimiento del profesor con un 40 % menos de parámetros y una inferencia unas dos veces más rápida. La cabeza de clasificación de tokens se añade sobre la salida del encoder y se entrena de forma supervisada con etiquetas BIO.

El entrenamiento, según la model card, usó un learning rate de 2e-05, batch size de 16, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, semilla 42 y 2 épocas (426 pasos totales). No se especifica el conjunto de datos, el esquema de etiquetas ni si hubo aumento de datos. El nombre del modelo apunta a WNUT, pero la model card indica "unknown dataset", por lo que la composición del corpus de entrenamiento no está verificada. No se documenta RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de tokens a nivel de token (token classification), típicamente para reconocimiento de entidades nombradas (NER) con esquema BIO.
- Extracción de entidades en textos ruidosos o informales, si el corpus de entrenamiento efectivamente corresponde a WNUT.
- Procesamiento de secuencias de hasta 512 tokens con tokenizador WordPiece en minúsculas (uncased).
- Inferencia rápida y ligera en CPU gracias a su tamaño reducido (66 millones de parámetros).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base es monolingüe en inglés.

## Casos de uso

- Prototipado de NER en redes sociales: el modelo puede etiquetar menciones de personas, organizaciones y lugares en tuits o comentarios, aprovechando su entrenamiento sobre un corpus tipo WNUT y su tolerancia a texto informal.
- Extracción de entidades en pipelines de moderación de contenido: dado su bajo coste computacional, se puede desplegar en CPU para preetiquetar grandes volúmenes de texto antes de una revisión humana.
- Anonimización de datos personales: combinado con un mapeo de etiquetas adecuado, puede detectar nombres y localizaciones para enmascararlos en registros antes de su compartición.
- Enriquecimiento de bases de datos de atención al cliente: extracción de nombres de producto, ubicaciones y organizaciones de tickets y correos para poblar campos estructurados.
- Docencia y experimentación: sirve como ejemplo reproducible de fine-tuning de DistilBERT con el Trainer de Hugging Face, útil para cursos de NLP y para comparar configuraciones de entrenamiento.
- Baseline para investigación en NER ruidoso: permite establecer una referencia rápida (F1 de 0,4010) sobre la que medir mejoras con modelos mayores o con más datos.
- Preetiquetado en anotación asistida: generación de etiquetas preliminares que los anotadores corrigen, acelerando la construcción de corpus propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index vacío; datos tomados de la model card):

| Metrica | Epoca 1 (paso 213) | Epoca 2 (paso 426) |
|---|---|---|
| Validation loss | 0,2899 | 0,2719 |
| Precision | 0,5213 | 0,5628 |
| Recall | 0,1928 | 0,3114 |
| F1 | 0,2815 | 0,4010 |
| Accuracy | 0,9362 | 0,9417 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La accuracy elevada (0,9417) es engañosa en tareas de etiquetado secuencial con desbalanceo de clases, ya que la mayoría de tokens corresponden a la etiqueta "O" (fuera de entidad); el F1 de 0,4010 refleja mejor el rendimiento real en la detección de entidades.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 265 MB para los pesos (66,4 millones de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 1 GB.
- En FP16: aproximadamente 133 MB de pesos; en int8 dinámico, en torno a 66 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece un rendimiento sobrado. También funciona en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 de 4 GB, e incluso en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: pipeline de Transformers, Text Embedding Inference (TEI) para clasificación, ONNX Runtime, TorchScript y exportación a formatos ligeros. No se han publicado pesos GGUF, por lo que llama.cpp u Ollama no están soportados de forma nativa.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, se espera un throughput de miles de secuencias por segundo en GPU y de decenas a cientos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| my_awesome_wnut_model | 66,4 M | 512 | Token classification (NER) | apache-2.0 | Hugging Face, 36 descargas |
| dslim/bert-base-NER | 110 M | 512 | NER (CoNLL-2003) | MIT | Hugging Face, ampliamente usado |
| Jean-Baptiste/roberta-large-ner-english | 355 M | 512 | NER (OntoNotes) | MIT | Hugging Face |
| distilbert-base-uncased | 66,4 M | 512 | Modelo base (MLM) | apache-2.0 | Hugging Face |

La comparación directa con dslim/bert-base-NER o Jean-Baptiste/roberta-large-ner-english es desfavorable en rendimiento esperado (F1 de 0,4010 frente a valores típicos superiores a 0,90 en corpus estándar), aunque estos últimos se entrenan sobre dominios distintos y no son directamente equiparables a WNUT. La ventaja del modelo de Nat4learn es su tamaño reducido y su licencia permisiva; su desventaja es la falta de documentación y la ausencia de métricas comparables publicadas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos, el esquema de etiquetas ni el uso previsto, lo que impide verificar qué entidades detecta realmente.
- El F1 de 0,4010 y el recall de 0,3114 son bajos para uso en producción; el modelo pierde aproximadamente dos tercios de las entidades reales.
- La accuracy de 0,9417 está inflada por el desbalanceo de clases y no debe interpretarse como rendimiento global.
- Riesgo elevado de alucinación de etiquetas y de falsos negativos en entidades poco frecuentes o con formatos no vistos durante el entrenamiento.
- El modelo base es uncased y monolingüe en inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El límite de 512 tokens obliga a trocear documentos largos, con posible pérdida de entidades en los límites de los fragmentos.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de procedencia de los datos de entrenamiento; conviene auditar el corpus antes de un despliegue comercial.
- No hay pesos cuantizados publicados ni integración con llama.cpp u Ollama, lo que limita las opciones de despliegue en entornos sin PyTorch.
- El modelo se creó en 2026 según los metadatos, pero no hay historial de mantenimiento ni issues; se desconoce si recibirá actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nat4learn/my_awesome_wnut_model
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
- Documentación de clasificación de tokens: https://huggingface.co/docs/transformers/tasks/token_classification
- Corpus WNUT (referencia del nombre): https://noisy-text.github.io/
- Documentación del Trainer de Hugging Face: https://huggingface.co/docs/transformers/main_classes/trainer
