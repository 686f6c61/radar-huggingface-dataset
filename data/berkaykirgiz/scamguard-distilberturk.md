# berkaykirgiz/scamguard-distilberturk

## Resumen

ScamGuard AI es un modelo de clasificación binaria de mensajes en turco, ajustado a partir de DistilBERTurk (`dbmdz/distilbert-base-turkish-cased`), que distingue entre mensajes legítimos y mensajes de phishing. Lo publica el usuario berkaykirgiz como demostración de investigación para la asignatura CIF425, con 68.090.114 parámetros totales y un repositorio de 0,3 GB en formato safetensors.

El modelo resuelve una tarea concreta: filtrar mensajes sospechosos en turco. Se entrenó sobre el dataset sintético `Oltanom/turkish-phishing-synthetic` (CC BY 4.0) y reporta un macro F1 de 0,8689 y una accuracy de 0,8696 en un conjunto de test con plantillas disjuntas. Su relevancia es limitada: es una prueba de concepto, no un sistema de seguridad en producción.

No hay información pública sobre licencia, idiomas declarados, pipeline ni datos de entrenamiento más allá de lo indicado en la model card. El autor advierte explícitamente de que no debe usarse como veredicto definitivo de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parametros totales | 68.090.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (implícito por el modelo base; no declarado en metadatos) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/distilbert-base-turkish-cased`, un DistilBERT en turco con casing preservado. DistilBERT es un transformer encoder destilado de BERT, con 6 capas y 768 dimensiones ocultas en su configuración base, lo que explica los 68 millones de parámetros. La cabeza de clasificación se ajustó para una tarea binaria (legítimo frente a phishing).

El entrenamiento se realizó sobre `Oltanom/turkish-phishing-synthetic`, un dataset sintético bajo licencia CC BY 4.0. La evaluación se hizo sobre un conjunto de test con plantillas disjuntas respecto al entrenamiento, lo que reduce el riesgo de fuga de datos por plantillas repetidas. No se documentan hiperparámetros, número de épocas, composición exacta del dataset ni si hubo técnicas de regularización o aumento de datos. Tampoco se indica si se aplicó calibración de probabilidades.

## Capacidades

- Clasificación binaria de texto en turco: etiqueta legítimo o phishing.
- Salida de probabilidad por clase (comportamiento estándar de una cabeza de clasificación, no confirmado en la model card).
- Procesamiento de mensajes cortos de tipo SMS, correo o mensajería instantánea.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- No hay modo de razonamiento ni etiquetas think.
- Capacidad multilingüe no declarada; el modelo base está especializado en turco.

## Casos de uso

- Filtrado preliminar de SMS sospechosos en turco: el modelo puede puntuar cada mensaje entrante y marcar como candidatos a revisión aquellos con alta probabilidad de phishing, reduciendo el volumen que llega a un analista humano.
- Señal auxiliar en pasarelas de mensajería: integrar el clasificador como una capa adicional de scoring junto a listas de bloqueo y reglas heurísticas, sin sustituirlas.
- Investigación académica sobre detección de phishing en turco: sirve como línea base reproducible para comparar con modelos más grandes o con datasets reales.
- Etiquetado asistido de corpus: usar el modelo para preanotar grandes volúmenes de mensajes turcos y acelerar la revisión manual posterior.
- Monitorización de campañas sintéticas: al haberse entrenado con datos sintéticos, es útil para validar pipelines de detección en entornos de laboratorio antes de pasar a datos reales.
- Detección de plantillas recurrentes: en conjuntos con mensajes muy similares a los del dataset sintético, el modelo puede servir para agrupar y priorizar alertas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro F1 | 0,8689 | Test sintético, plantillas disjuntas |
| Accuracy | 0,8696 | Test sintético, plantillas disjuntas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco hay comparación con modelos alternativos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB solo de pesos, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16: en torno a 140 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder de 68 M de parámetros en GPU consumer se espera un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berkaykirgiz/scamguard-distilberturk | 68,1 M | no disponible (base: 512) | Clasificación binaria phishing en turco | no disponible | Hugging Face |
| dbmdz/distilbert-base-turkish-cased | ~68 M | 512 | Modelo base turco (encoder) | no disponible (verificar upstream) | Hugging Face |
| BERTurk (dbmdz/bert-base-turkish-cased) | ~110 M | 512 | Modelo base turco (encoder) | no disponible (verificar upstream) | Hugging Face |

No hay datos públicos de rendimiento de los modelos comparables en esta misma tarea, por lo que la comparación se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no se ha evaluado sobre ataques reales; los falsos negativos y falsos positivos son posibles.
- No debe usarse como veredicto definitivo de seguridad; solo como señal auxiliar.
- Entrenado con datos sintéticos, por lo que puede generalizar mal a phishing real con vocabulario, formatos o idiomas distintos.
- Licencia no disponible: no se puede confirmar el uso comercial sin verificar el repositorio y la licencia del modelo base.
- Idiomas no declarados en los metadatos; el modelo base es turco, pero no hay confirmación de cobertura más allá del turco.
- Longitud de contexto no documentada en la model card; el modelo base DistilBERT admite 512 tokens.
- Sin calibración de probabilidades documentada, por lo que los umbrales de decisión deben ajustarse con datos propios.
- Proyecto académico (CIF425) sin mantenimiento declarado ni versionado posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkaykirgiz/scamguard-distilberturk
- Modelo base: https://huggingface.co/dbmdz/distilbert-base-turkish-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/Oltanom/turkish-phishing-synthetic
