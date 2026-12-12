# Juanpab07/beto-32-ner-spanish-2026_JP07

## Resumen

El modelo `Juanpab07/beto-32-ner-spanish-2026_JP07` es un ajuste fino de BETO (BERT en español) para la tarea de reconocimiento de entidades nombradas (NER) en castellano. Lo desarrolla el usuario Juanpab07 y se distribuye a través de Hugging Face bajo la librería transformers, con pesos en formato safetensors y un total de 109.267.209 parámetros, lo que corresponde a la arquitectura BERT-base.

El modelo parte de `dccuchile/bert-base-spanish-wwm-uncased`, el checkpoint de BETO entrenado con enmascaramiento de palabras completas sobre un corpus en español. Sobre esa base se ha realizado un ajuste supervisado de token-classification durante 6 épocas, alcanzando un F1 de 0,8327 y una precisión de 0,8240 en el conjunto de evaluación declarado por el autor.

Es relevante como ejemplo de modelo pequeño y desplegable en CPU para extracción de entidades en español, aunque la información publicada es muy escasa: la model card está generada automáticamente y no detalla el dataset de entrenamiento, los idiomas soportados ni la licencia. Cualquier evaluación en producción debe hacerse con cautela y validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) |
| Parametros totales | 109.267.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT-base, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo base en español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT-base con 109,3 millones de parámetros, derivado de `dccuchile/bert-base-spanish-wwm-uncased`. La cabeza de clasificación es de token-classification, adecuada para etiquetar secuencias BIO de entidades nombradas. El ajuste se realizó con el Trainer de transformers (versión 5.24.1) sobre PyTorch 2.14.1+cu130, con AdamW fused, learning rate 2e-5, batch size 32, scheduler lineal y 6 épocas, con precisión mixta nativa (AMP).

No se especifica en la model card el dataset de entrenamiento (aparece como "None dataset"), ni el número de tokens, ni si hubo técnicas de aumento de datos o regularización adicional. Tampoco se documenta una innovación técnica destacable más allá del ajuste fino estándar. El entrenamiento consta de 1.566 pasos totales (261 pasos por época), lo que sugiere un conjunto de entrenamiento de tamaño moderado.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en textos en español, mediante etiquetado a nivel de token.
- Clasificación de secuencias token a token (pipeline `token-classification` de transformers).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingües: no disponibles; el modelo base es monolingüe en español.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Extracción de entidades en documentos administrativos españoles: el modelo puede etiquetar nombres de personas, organizaciones y lugares en textos de formularios o expedientes, aprovechando su ajuste específico en NER sobre BETO.
- Anonimización de datos personales (PII): al detectar entidades como nombres propios, el modelo permite enmascararlas antes de almacenar o compartir textos, útil en cumplimiento de RGPD.
- Enriquecimiento de bases de datos periodísticas: extracción automática de personas y organizaciones mencionadas en noticias para construir índices y grafos de entidades.
- Procesamiento de correos y tickets de soporte: identificación de nombres de clientes, empresas y ubicaciones para enrutamiento o etiquetado automático.
- Preprocesado para pipelines de NLP más complejos: servir como primer paso de extracción de entidades antes de un sistema de resolución de entidades o de un modelo generativo de mayor tamaño.
- Análisis de reseñas y opiniones en español: detección de marcas y productos mencionados para análisis de sentimiento a nivel de entidad.
- Prototipado rápido en CPU: al ser un modelo de 109 M de parámetros, puede ejecutarse en entornos sin GPU para pruebas de concepto y validación de pipelines.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (no se especifica el dataset):

| Metrica | Valor |
|---|---|
| Loss | 0,1505 |
| Precision | 0,8240 |
| Recall | 0,8416 |
| F1 | 0,8327 |
| Accuracy | 0,9650 |

Evolución por época (validation):

| Epoca | Loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,1607 | 0,7669 | 0,7483 | 0,7575 | 0,9537 |
| 2 | 0,1355 | 0,8051 | 0,8038 | 0,8045 | 0,9612 |
| 3 | 0,1339 | 0,8141 | 0,8295 | 0,8217 | 0,9635 |
| 4 | 0,1402 | 0,8081 | 0,8385 | 0,8230 | 0,9637 |
| 5 | 0,1470 | 0,8243 | 0,8409 | 0,8325 | 0,9652 |
| 6 | 0,1505 | 0,8240 | 0,8416 | 0,8327 | 0,9650 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo para pesos (109 M × 4 bytes), más overhead de activaciones; en la práctica, menos de 1 GB.
- En FP16: aproximadamente 0,22 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, `vLLM` (soporte limitado para encoders), `TGI`, `ONNX Runtime` o `Optimum` para exportación. `llama.cpp` y `Ollama` no son adecuados para este tipo de modelo encoder.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo BERT-base, se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juanpab07/beto-32-ner-spanish-2026_JP07 | 109,3 M | no disponible | NER español | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased | ~110 M | 512 tokens | Modelo base español | no disponible | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | ~125 M | 512 tokens | Modelo base español | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los idiomas, la licencia ni los usos previstos.
- Riesgo de alucinación y de falsos positivos/negativos en la detección de entidades, especialmente en dominios distintos al de entrenamiento.
- No se especifican sesgos conocidos; al derivar de BETO, hereda los sesgos presentes en el corpus de entrenamiento original.
- Longitud de contexto no documentada; la arquitectura BERT-base suele limitarse a 512 tokens, por lo que textos más largos requieren truncamiento o segmentación.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No apto para generación de texto ni tareas generativas; es exclusivamente un modelo de clasificación de tokens.
- Se recomienda validar el rendimiento en el dominio concreto de producción antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/beto-32-ner-spanish-2026_JP07
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
