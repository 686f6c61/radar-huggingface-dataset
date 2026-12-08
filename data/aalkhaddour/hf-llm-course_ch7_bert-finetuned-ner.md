# aalkhaddour/hf-llm-course_ch7_bert-finetuned-ner

## Resumen

`aalkhaddour/hf-llm-course_ch7_bert-finetuned-ner` es un modelo de clasificación de tokens (token classification) obtenido por ajuste fino de `google-bert/bert-base-cased` sobre un conjunto de datos no especificado, orientado a reconocimiento de entidades nombradas (NER). Lo publica el usuario aalkhaddour como parte del capítulo 7 de un curso sobre LLM, y su model card se ha generado automáticamente con la plantilla del `Trainer` de Hugging Face, sin documentación adicional sobre el dataset, los idiomas o los usos previstos.

Se trata de un BERT base en su variante cased (sensible a mayúsculas), con 107.726.601 parámetros totales confirmados en los pesos safetensors y un repositorio de 1,3 GB. La arquitectura es un transformer encoder estándar de 12 capas, con una cabeza de clasificación token a token añadida durante el ajuste fino. El entrenamiento consistió en 3 épocas con AdamW fused, learning rate 2e-5, batch size 8 y scheduler lineal, alcanzando en validación una F1 de 0,9431 y una accuracy de 0,9866.

Su relevancia es limitada: las métricas declaradas son buenas en el conjunto de evaluación, pero al no documentarse el corpus de entrenamiento ni las etiquetas BIO utilizadas, no es posible reproducir ni validar el comportamiento en dominios distintos. Es un artefacto didáctico útil para estudiar el flujo de ajuste fino de BERT para NER, no un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas) con cabeza de clasificación de tokens |
| Parametros totales | 107.726.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-cased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones ocultas, preentrenado con objetivos de masked language modeling y next sentence prediction. Sobre esa base se añade una capa lineal de clasificación por token para resolver la tarea de NER con etiquetas en formato BIO (el esquema concreto no se documenta). El ajuste fino se realizó con 3 épocas, learning rate 2e-5, batch size de 8 en entrenamiento y evaluación, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, y scheduler lineal. El conjunto de datos de entrenamiento no se especifica en la model card.

Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. No hay innovaciones técnicas destacables: es un ajuste fino convencional sin RLHF, DPO ni decodificación especulativa. La evolución de la pérdida de entrenamiento (0,0761 en la época 1, 0,0338 en la 2 y 0,0216 en la 3) frente a una pérdida de validación prácticamente plana (0,0659, 0,0665 y 0,0599) sugiere un ajuste razonable sin sobreajuste severo, aunque la falta de detalle sobre el dataset impide confirmarlo.

## Capacidades

- Reconocimiento de entidades nombradas (NER) a nivel de token: identifica y clasifica entidades en texto según el esquema de etiquetas del dataset de entrenamiento (no documentado).
- Clasificación de tokens genérica: al ser una cabeza de token classification, puede reutilizarse para otras tareas token a token (POS tagging, chunking) solo tras un nuevo ajuste fino.
- Comprensión contextual bidireccional: al ser un encoder BERT, aprovecha el contexto a izquierda y derecha de cada token.
- Sensibilidad a mayúsculas: la variante cased conserva información de capitalización, relevante para nombres propios y acrónimos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no documentadas; el modelo base está entrenado principalmente en inglés.

## Casos de uso

- Extracción de entidades en documentos internos: dado un corpus de textos en el mismo dominio y esquema de etiquetas que el dataset de entrenamiento, el modelo puede etiquetar personas, organizaciones y lugares; requiere validar antes que las etiquetas coinciden con las esperadas.
- Prototipado docente de pipelines NER: sirve como ejemplo reproducible del flujo `Trainer` de Hugging Face para ajustar BERT en token classification, con hiperparámetros y métricas documentados.
- Preetiquetado para anotación humana: el modelo puede generar etiquetas preliminares sobre nuevos textos para acelerar el trabajo de anotadores, con revisión posterior obligatoria dada la falta de documentación del dominio.
- Extracción de entidades en inglés sobre texto con capitalización significativa: la variante cased ayuda a distinguir nombres propios, útil en artículos periodísticos o informes.
- Base para un segundo ajuste fino: al ser un checkpoint ya adaptado a NER, puede servir de inicialización para dominios específicos con menos datos, aunque sin garantías frente a partir directamente de `bert-base-cased`.
- Evaluación comparativa de técnicas de ajuste fino: útil en experimentos académicos que comparen hiperparámetros o esquemas de etiquetado sobre BERT, dado que las curvas de entrenamiento están publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (no se especifica el dataset):

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Validation loss | 0,0659 | 0,0665 | 0,0599 |
| Precision | 0,9057 | 0,9353 | 0,9344 |
| Recall | 0,9364 | 0,9472 | 0,9519 |
| F1 | 0,9208 | 0,9412 | 0,9431 |
| Accuracy | 0,9817 | 0,9854 | 0,9866 |

El model-index de la model card no contiene resultados adicionales (lista vacía). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 450 MB para los pesos (107,7 M de parámetros × 4 bytes) más activaciones; con batch pequeño cabe holgadamente en cualquier GPU consumer.
- En fp16: aproximadamente 220 MB de pesos, ejecutable en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo es pequeño y no requiere hardware de datacenter.
- Cabe en GPU consumer sin problema, e incluso puede ejecutarse en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, TorchScript, ONNX Runtime, o servidores de inferencia como TGI o vLLM (soporte de encoder para token classification limitado en algunos backends).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (bert-base-cased fine-tuned NER) | 107,7 M | hasta 512 tokens (BERT base) | NER | Apache 2.0 | Hugging Face |
| `dslim/bert-base-NER` | ~108 M | hasta 512 tokens | NER (CoNLL-2003, 4 clases) | MIT | Hugging Face |
| `Jean-Baptiste/roberta-large-ner-english` | ~355 M | hasta 512 tokens | NER en inglés | MIT | Hugging Face |
| `google-bert/bert-base-cased` (base sin ajustar) | 108 M | hasta 512 tokens | MLM / base para fine-tuning | Apache 2.0 | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible porque el dataset de evaluación del modelo no se documenta y las métricas no son directamente comparables.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el dominio, el esquema de etiquetas y la composición del corpus, lo que impide saber qué entidades reconoce y con qué granularidad.
- Métricas no reproducibles: la F1 de 0,9431 corresponde a un conjunto de evaluación no identificado; no debe extrapolarse a otros dominios.
- Riesgo de alucinación de etiquetas: como todo modelo de token classification, puede asignar entidades a tokens que no lo son, especialmente en textos fuera del dominio de entrenamiento.
- Idiomas no declarados: el modelo base está entrenado principalmente en inglés; el comportamiento en castellano u otros idiomas no está validado.
- Límite de contexto de 512 tokens heredado de BERT base; documentos largos requieren segmentación con posible pérdida de entidades en los límites.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto de curso sin comunidad ni validación externa.
- No apto para producción sin evaluación propia sobre el dominio objetivo y con el esquema de etiquetas real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aalkhaddour/hf-llm-course_ch7_bert-finetuned-ner
- Modelo base: https://huggingface.co/bert-base-cased
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentación de token classification: https://huggingface.co/docs/transformers/tasks/token_classification
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
