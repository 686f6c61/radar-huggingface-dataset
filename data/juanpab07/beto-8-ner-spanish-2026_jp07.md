# Juanpab07/beto-8-ner-spanish-2026_JP07

## Resumen

beto-8-ner-spanish-2026_JP07 es un modelo de clasificación de tokens (token classification) especializado en reconocimiento de entidades nombradas (NER) en castellano. Se trata de un ajuste fino (fine-tuning) del modelo BETO, concretamente de la variante `dccuchile/bert-base-spanish-wwm-uncased`, un BERT entrenado con whole word masking sobre un corpus masivo de castellano. El autor del ajuste es el usuario Juanpab07 y el modelo se publicó en Hugging Face en diciembre de 2026.

El modelo resuelve la tarea de identificar y etiquetar entidades (personas, organizaciones, lugares, etc.) en texto en castellano, devolviendo etiquetas BIO a nivel de token. Con 109.267.209 parámetros y una arquitectura transformer encoder de tipo BERT base, se posiciona como una opción ligera para pipelines de extracción de información en producción, con un tamaño de repositorio de solo 0,4 GB en formato safetensors.

Es relevante porque ofrece un modelo NER en castellano con métricas de evaluación declaradas (F1 de 0,8324 y accuracy de 0,9642) y compatible con el ecosistema `transformers` y endpoints de Hugging Face. No obstante, la información sobre el dataset de entrenamiento, la licencia y los idiomas soportados no está disponible en la model card, lo que limita su evaluación para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, BETO) |
| Parametros totales | 109.267.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base entrenado en castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en BETO (`dccuchile/bert-base-spanish-wwm-uncased`), un transformer encoder de tipo BERT base con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, entrenado originalmente con whole word masking sobre un corpus de castellano. Sobre esta base se añade una cabeza de clasificación de tokens para la tarea NER, dando lugar al total de 109.267.209 parámetros.

El ajuste fino se realizó con el `Trainer` de Hugging Face durante 6 épocas, con un learning rate de 2e-05, batch size de 8 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y precisión mixta nativa (Native AMP). El dataset de entrenamiento no se especifica en la model card (aparece como "None dataset"). Las versiones de framework empleadas fueron Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. No se documenta el uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del ajuste supervisado estándar.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas (NER) en castellano, devolviendo etiquetas a nivel de token.
- Extracción de entidades en texto: la arquitectura permite identificar personas, organizaciones, lugares y otras categorías según el esquema de etiquetas del dataset de entrenamiento (no documentado).
- Generación de texto: no, es un modelo discriminativo de clasificación, no generativo.
- Razonamiento, código y matemáticas: no aplica; el modelo está especializado exclusivamente en etiquetado de tokens.
- Tool calling / function calling: no soportado.
- Soporte de agentes y multi-step reasoning: no soportado.
- Capacidades multilingües: no documentadas; el modelo base está orientado al castellano.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Extracción de entidades en pipelines de noticias: el modelo puede procesar artículos periodísticos en castellano y etiquetar personas, organizaciones y localizaciones para alimentar bases de datos de conocimiento o sistemas de indexación semántica.
- Anonimización de datos personales (PII): en el preprocesado de documentos para cumplimiento de RGPD, el modelo permite detectar nombres de personas y organizaciones antes de aplicar enmascaramiento, aprovechando su F1 de 0,8324 en la tarea NER.
- Enriquecimiento de CRM y atención al cliente: a partir de transcripciones o correos en castellano, el modelo extrae entidades clave (empresas, ubicaciones, nombres) para poblar fichas de cliente de forma automática.
- Procesamiento de documentos legales y administrativos: identificación de partes implicadas, organismos y localidades en contratos o expedientes, como paso previo a la revisión humana.
- Búsqueda y recuperación de información: indexación de entidades para motores de búsqueda internos o sistemas de question answering sobre corpus en castellano, mejorando la precisión de los filtros por entidad.
- Análisis de redes sociales y opinión: extracción de marcas, personas y lugares mencionados en publicaciones en castellano para estudios de reputación o análisis de tendencias.
- Preetiquetado para anotación humana: uso del modelo como generador de etiquetas preliminares en herramientas de anotación (por ejemplo, Label Studio o Prodigy), reduciendo el esfuerzo manual en la construcción de datasets NER.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación (model-index sin resultados estructurados; datos tomados de la model card):

| Metrica | Valor |
|---|---|
| Loss | 0,2817 |
| Precision | 0,8218 |
| Recall | 0,8432 |
| F1 | 0,8324 |
| Accuracy | 0,9642 |

Evolución durante el entrenamiento (mejor F1 en la época 6):

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,2627 | 0,8055 | 0,8119 | 0,8087 | 0,9606 |
| 2 | 0,2716 | 0,8086 | 0,8067 | 0,8077 | 0,9613 |
| 3 | 0,2615 | 0,8286 | 0,8337 | 0,8311 | 0,9639 |
| 4 | 0,2725 | 0,8020 | 0,8308 | 0,8161 | 0,9614 |
| 5 | 0,2765 | 0,8234 | 0,8387 | 0,8310 | 0,9642 |
| 6 | 0,2817 | 0,8218 | 0,8432 | 0,8324 | 0,9642 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un BERT base de ~109 M de parámetros, la inferencia en FP32 requiere aproximadamente 0,45 GB de pesos; en FP16 alrededor de 0,22 GB. Sumando activaciones y overhead, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funcionan RTX 3060, RTX 4090, A100, H100, T4, etc. Para alto throughput en servidor se recomienda A100 o H100.
- ¿Cabe en GPU consumer? Sí, en cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), Hugging Face Inference Endpoints (`endpoints_compatible`), vLLM no aplica (modelo no generativo), TGI no aplica; ONNX Runtime u Optimum para optimización en CPU/GPU.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia corta en GPU moderna, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-8-ner-spanish-2026_JP07 | 109,3 M | no disponible (BERT base, ~512) | NER castellano | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased | ~110 M | 512 | Modelo base (no NER específico) | no disponible en la ficha | Hugging Face |
| Modelos NER en castellano basados en BETO (genéricos) | ~110 M | 512 | NER castellano | variable según autor | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento no está documentado ("None dataset" en la model card), por lo que se desconoce el esquema de etiquetas exacto, el dominio y la cobertura de entidades.
- La licencia no está disponible; no se puede confirmar el uso comercial sin contactar con el autor.
- Los idiomas soportados no se declaran explícitamente; aunque el modelo base es de castellano, no hay confirmación formal.
- Riesgo de alucinación y errores de etiquetado: como todo modelo NER, puede fallar en entidades ambiguas, nombres poco frecuentes o dominios distintos al de entrenamiento; el F1 de 0,8324 indica un margen de error no despreciable.
- Sesgos potenciales heredados del corpus de BETO (texto web y enciclopédico) que pueden afectar a la detección de entidades en variedades dialectales o registros informales.
- Limitación de contexto: al ser un BERT base, la ventana típica es de 512 tokens; textos más largos requieren segmentación.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria ni reportes de uso en producción.
- Generado automáticamente por el `Trainer`; la model card está incompleta (secciones "More information needed").
- No apto para generación de texto, razonamiento ni tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/beto-8-ner-spanish-2026_JP07
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
