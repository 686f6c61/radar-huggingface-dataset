# gova1/distilbert-banking-intents

## Resumen

`distilbert-banking-intents` es un modelo de clasificación de texto obtenido mediante ajuste fino de `distilbert-base-uncased`, publicado en Hugging Face por el usuario `gova1`. Su propósito declarado es la clasificación de intenciones en el dominio bancario, aunque la model card no documenta el conjunto de datos empleado ni las etiquetas concretas de salida.

Arquitectura transformer encoder de tipo DistilBERT, con 66.957.317 parámetros y pesos en formato safetensors. El modelo se entrenó durante 3 épocas con un tamaño de lote de 16, una tasa de aprendizaje de 2e-05 y el optimizador AdamW fused, alcanzando una precisión de 0,9634 y un F1 de 0,9630 en el conjunto de evaluación declarado.

Su relevancia es limitada pero práctica: se trata de un clasificador ligero y desplegable en CPU para enrutado de peticiones o detección de intención en entornos bancarios, con licencia Apache 2.0 y compatibilidad con `text-embeddings-inference` y endpoints de Hugging Face. No obstante, la ausencia de documentación sobre el dataset y las etiquetas obliga a validarlo antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 66.957.317 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base DistilBERT admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base está entrenado en inglés; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas destilado de BERT-base, con 66,9 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado para clasificación de texto (`text-classification`), tal como indica la etiqueta `generated_from_trainer`.

El procedimiento de entrenamiento documentado en la model card incluye: tasa de aprendizaje de 2e-05, tamaño de lote de entrenamiento de 16, tamaño de lote de evaluación de 8, semilla 42, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, planificador lineal y 3 épocas. La evolución declarada por época fue: época 1 con pérdida de validación 1,0638, precisión 0,8642 y F1 0,8596; época 2 con pérdida 0,5083, precisión 0,9630 y F1 0,9633; época 3 con pérdida 0,3721, precisión 0,9877 y F1 0,9876. El conjunto de datos de entrenamiento y evaluación no se especifica ("unknown dataset"). No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de texto en una única pasada (pipeline `text-classification`), orientada a la detección de intenciones en el dominio bancario.
- Generación de etiquetas de clase con puntuaciones de confianza asociadas.
- No dispone de capacidad generativa de texto libre.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües no documentadas; el modelo base es de vocabulario en inglés (`uncased`).
- No incluye modo de razonamiento explícito ni etiquetas think.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face.

## Casos de uso

- Enrutado de consultas en atención al cliente bancaria: clasificar el mensaje entrante del usuario en una intención (por ejemplo, consulta de saldo, bloqueo de tarjeta, reclamación) para dirigirlo al flujo o departamento correspondiente. El modelo es adecuado por su baja latencia y su tamaño reducido, aunque las etiquetas concretas deben verificarse contra el `config.json` del repositorio.
- Preclasificación en pipelines de tickets: etiquetar automáticamente correos o formularios de soporte antes de pasarlos a un modelo generativo de mayor tamaño, reduciendo coste computacional en la primera etapa.
- Moderación y triaje de conversaciones en chat bancario: detectar intenciones sensibles (fraude, cancelación, reclamación) para activar protocolos específicos.
- Clasificación por lotes de encuestas o transcripciones: procesar grandes volúmenes de texto en CPU sin GPU, gracias a los 66,9 millones de parámetros del modelo.
- Servicio de inferencia ligero en contenedores: desplegar el modelo con `text-embeddings-inference` o con la API de inferencia de Hugging Face para endpoints de baja concurrencia.
- Componente de evaluación comparativa: usar el modelo como línea base en experimentos de clasificación de intenciones frente a modelos encoder más grandes o LLM generativos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluación no especificado) son:

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0,3976 |
| Accuracy | 0,9634 |
| F1 | 0,9630 |

Evolución por época según la model card:

| Epoca | Step | Validation Loss | Accuracy | F1 |
|---|---|---|---|---|
| 1.0 | 41 | 1,0638 | 0,8642 | 0,8596 |
| 2.0 | 82 | 0,5083 | 0,9630 | 0,9633 |
| 3.0 | 123 | 0,3721 | 0,9877 | 0,9876 |

El campo `model-index` del repositorio aparece vacío (`results: []`), por lo que no hay resultados de benchmarks estándar (MMLU, GLUE, etc.) publicados. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 268 MB para los pesos (66,9 M de parámetros × 4 bytes), más overhead de activaciones; en FP16 alrededor de 134 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU de centro de datos (A100, H100) innecesarias para el tamaño del modelo; su uso solo tendría sentido para servir grandes volúmenes en paralelo.
- Opciones de despliegue: `transformers` (pipeline de clasificación de texto), `text-embeddings-inference`, endpoints de Hugging Face y exportación a ONNX o a formatos compatibles con llama.cpp no documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gova1/distilbert-banking-intents | 66,9 M | no disponible (base: 512 tokens) | Accuracy 0,9634; F1 0,9630 (evaluación propia) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | No aplica (modelo base sin ajuste de clasificación) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | No aplica (modelo base) | Apache 2.0 | Hugging Face |
| Modelos de clasificación de intenciones bancarias de terceros | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparación con alternativas específicas de clasificación de intenciones bancarias no está disponible en la información proporcionada. Frente a `distilbert-base-uncased`, este modelo añade una cabeza de clasificación ajustada, pero carece de la documentación de etiquetas y dataset que permitiría una comparación rigurosa.

## Limitaciones y advertencias

- La model card indica explícitamente "More information needed" en las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento: no se documenta el dataset, el número de clases ni el significado de las etiquetas.
- El conjunto de evaluación no está identificado, por lo que las métricas declaradas (accuracy 0,9634, F1 0,9630) no son verificables ni comparables con otros trabajos.
- El modelo base es `distilbert-base-uncased`, entrenado en inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será inferior.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en intenciones fuera de la distribución del dataset de entrenamiento, que se desconoce.
- La ventana de contexto efectiva no se declara en la model card; el modelo base DistilBERT admite hasta 512 tokens, pero no se confirma que el ajuste fino respete ese límite.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el usuario debe asumir la responsabilidad de validar el modelo y sus etiquetas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan sesgos conocidos; al no conocerse el dataset, no es posible evaluar sesgos de género, etnia o dominio.
- Para producción se recomienda inspeccionar `config.json` e `id2label`/`label2id` del repositorio para conocer las clases reales antes de integrar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gova1/distilbert-banking-intents
- Modelo base: https://huggingface.co/distilbert-base-uncased
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
