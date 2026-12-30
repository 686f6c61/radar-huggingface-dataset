# honglian123/Erlangshen-RoBERTa-330M-Sentiment

## Resumen

Erlangshen-RoBERTa-330M-Sentiment es un modelo encoder de clasificación de sentimiento en chino, resultado de afinar chinese-roberta-wwm-ext-large (330 millones de parámetros) sobre 8 conjuntos de datos de análisis de sentimiento en dominios chinos con un total de 227.347 muestras. Forma parte de la familia Erlangshen (二郎神) del proyecto Fengshenbang-LM, desarrollado por IDEA-CCNL.

El modelo resuelve una tarea concreta de procesamiento de lenguaje natural: la clasificación de polaridad y de aspectos en textos en chino. Su utilidad radica en que condensa el rendimiento de un encoder grande (RoBERTa large con whole word masking, entrenado en chino) en una arquitectura BERT con licencia Apache 2.0, lo que permite desplegarlo en entornos de producción sin restricciones comerciales y con requisitos de cómputo muy inferiores a los de un modelo generativo.

Es relevante para equipos que necesitan análisis de sentimiento en chino fiable (reseñas, redes sociales, atención al cliente) y que no quieren depender de modelos generativos grandes, más costosos y con más riesgo de alucinación. El modelo se publica bajo la métrica de accuracy y el pipeline text-classification, con documentación en Modelscope.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT/RoBERTa encoder (chinese-roberta-wwm-ext-large, whole word masking) |
| Parametros totales | 330M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (pytorch), no disponible detalle de safetensors |
| Tarea | text-classification (sentiment-analysis) |
| Metrica | accuracy |
| Tamano del repo | 1.3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia RoBERTa-BERT, inicializado desde chinese-roberta-wwm-ext-large de HFL (whole word masking). Sobre esa base se ha realizado fine-tuning supervisado para clasificación de sentimiento en chino sobre 8 conjuntos de datos de dominios distintos, con 227.347 muestras en total. No se informa en la información disponible de uso de RLHF, DPO ni técnicas de alineación generativa, ya que no es un modelo generativo.

La innovación principal es la combinación del preentrenamiento whole word masking en chino con una agregación multi-dominio de datos de sentimiento, lo que busca generalizar más allá de un único corpus. El modelo encabeza la serie Erlangshen de sentimiento junto a variantes de 110M y 1.3B (MegatronBERT). No se detalla la composición exacta del dataset ni el número de tokens de preentrenamiento en la información proporcionada.

## Capacidades

- Clasificación de sentimiento en textos en chino (polaridad).
- Clasificación a nivel de aspecto (ASAP-ASPECT) según los benchmarks reportados.
- Tarea de clasificación de texto en general dentro del pipeline text-classification.
- Modelo encoder, no generativo: no produce texto ni razonamiento libre.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de capacidades multilingües más allá del chino.
- No dispone de visión, audio ni modo thinking.
- Salida típica: etiquetas de clasificación con puntuaciones de confianza (según pipeline de Modelscope).

## Casos de uso

- Análisis de reseñas de productos en chino: clasificar automáticamente la polaridad de reseñas de e-commerce para agregar métricas de satisfacción y detectar productos con problemas recurrentes.
- Monitorización de redes sociales: procesar grandes volúmenes de publicaciones en chino para detectar tendencias de opinión y alertas de crisis reputacional.
- Atención al cliente automatizada: enrutar tickets o conversaciones según el sentimiento del cliente para priorizar casos negativos hacia agentes humanos.
- Análisis de aspectos en opiniones: usar la capacidad de ASAP-ASPECT para identificar el sentimiento asociado a características concretas de un producto o servicio.
- Investigación académica en PLN: servir como baseline de 330M parámetros para comparar modelos de sentimiento en chino con licencia permisiva.
- Enriquecimiento de datasets y anotación semiautomática: etiquetar a gran escala corpus no anotados de chino para entrenar modelos posteriores o construir índices de sentimiento.
- Sistemas de encuestas y feedback interno: clasificar respuestas abiertas en chino en encuestas de satisfacción o clima laboral.

## Benchmarks y rendimiento

| Modelo | ASAP-SENT | ASAP-ASPECT | ChnSentiCorp |
|---|---|---|---|
| Erlangshen-Roberta-110M-Sentiment | 97,77 | 97,31 | 96,61 |
| Erlangshen-Roberta-330M-Sentiment | 97,9 | 97,51 | 96,66 |
| Erlangshen-MegatronBert-1.3B-Sentiment | 98,1 | 97,8 | 97 |

Los datos provienen de la model card del autor. Las métricas corresponden a accuracy según el campo metrics del repositorio. No hay comparación frente a otros modelos fuera de la familia Erlangshen.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 660 MB para los pesos más overhead de activaciones según el lote. En FP32, en torno a 1,3 GB de pesos.
- Cuantización a int8 reduce el peso a unos 330 MB; no se documentan formatos de cuantización oficiales.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, con margen amplio.
- También es viable en CPU para lotes pequeños, dado el tamaño de 330M.
- Opciones de despliegue: PyTorch/Transformers, Modelscope pipelines (documentado), y presumiblemente ONNX y llama.cpp no aplican por ser encoder, aunque no se documenta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (ChnSentiCorp) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erlangshen-Roberta-330M-Sentiment | 330M | no disponible (BERT, ~512) | 96,66 | apache-2.0 | Hugging Face / Modelscope |
| Erlangshen-Roberta-110M-Sentiment | 110M | no disponible (~512) | 96,61 | apache-2.0 | Hugging Face / Modelscope |
| Erlangshen-MegatronBert-1.3B-Sentiment | 1,3B | no disponible (~512) | 97 | apache-2.0 | Hugging Face / Modelscope |
| chinese-roberta-wwm-ext-large (base) | 330M | no disponible (~512) | no disponible | apache-2.0 (según repositorio HFL) | Hugging Face |

La familia Erlangshen de sentimiento permite elegir entre 110M y 1,3B según presupuesto de cómputo y tolerancia a latencia. La variante de 330M ofrece un punto intermedio.

## Limitaciones y advertencias

- Solo soporta chino; no es multilingüe.
- Es un encoder de clasificación, no genera texto ni razona; no sirve para tareas generativas.
- Riesgo de sesgo heredado de los 8 datasets de sentimiento en chino y del preentrenamiento chinese-roberta-wwm-ext-large; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación limitado (no es generativo), pero sí puede producir clasificaciones erróneas en dominios fuera del entrenamiento o en textos sarcásticos/ambivalentes.
- Longitud de contexto no documentada explícitamente; en arquitectura BERT suele ser de 512 tokens, lo que limita textos largos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar términos de los datasets de entrenamiento (no detallados en la model card).
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha (ID honglian123/Erlangshen-RoBERTa-330M-Sentiment), lo que sugiere un espejo o réplica no oficial del modelo original Fengshenbang/Erlangshen-RoBERTa-330M-Sentiment; conviene verificar la procedencia del checkpoint antes de producción.
- Tamaño del repo de 1,3 GB puede incluir checkpoints múltiples o pesos en un formato no estándar; no disponible detalle del formato de pesos.
- No hay resultados de benchmarks fuera de la model card oficial, por lo que las cifras deben tomarse como reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/honglian123/Erlangshen-RoBERTa-330M-Sentiment
- Repositorio Fengshenbang-LM: https://github.com/IDEA-CCNL/Fengshenbang-LM
- Documentación Fengshenbang: https://fengshenbang-doc.readthedocs.io/
- Paper Fengshenbang 1.0: https://arxiv.org/abs/2209.02970
- Modelo base chinese-roberta-wwm-ext-large: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
