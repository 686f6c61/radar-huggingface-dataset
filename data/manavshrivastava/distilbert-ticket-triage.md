# manavshrivastava/distilbert-ticket-triage

## Resumen

`manavshrivastava/distilbert-ticket-triage` es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased` para enrutar tickets de soporte empresarial hacia una de cuatro colas: `billing`, `technical`, `account` y `feature_request`. Lo publica Manav Shrivastava, arquitecto de soluciones de IA empresarial, como parte de su colección "Enterprise AI Fine-Tuning Ladder".

El problema que resuelve es el triaje de primera pasada en flujos de soporte: clasificar la intención de un ticket para dirigirlo al equipo adecuado, dejando la confirmación a un operador humano en los casos de baja confianza. Es relevante como artefacto reproducible y didáctico más que como modelo listo para producción: se entrenó sobre un conjunto sintético muy pequeño (576 filas de entrenamiento y 8 de test) y el propio autor advierte de que demuestra el pipeline, no una precisión real.

El modelo tiene 66.956.548 parámetros según los metadatos del Hub, se distribuye en safetensors y ONNX y está etiquetado únicamente para inglés. Su tamaño reducido y su licencia Apache 2.0 lo hacen trivial de desplegar en CPU o en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT, 6 capas) |
| Parametros totales | 66.956.548 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Se trata de un ajuste fino de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilación de BERT. Sobre la cabeza base se añade una cabeza de clasificación de secuencia con cuatro clases de salida (las cuatro colas de triaje). El repositorio incluye además una exportación a ONNX junto a los pesos safetensors.

El ajuste fino se realizó durante 3 épocas con tasa de aprendizaje 2e-5 y tamaño de lote 8. Los datos provienen del dataset sintético `manavshrivastava/enterprise-ticket-triage`: 48 tickets semilla escritos a mano, aumentados con variantes de saludo y urgencia hasta 576 filas de entrenamiento, más 8 tickets de test redactados por separado. No se documenta uso de RLHF ni DPO, ni detalles sobre el volumen de datos de preentrenamiento del modelo base en la información disponible.

## Capacidades

- Clasificación de texto en cuatro etiquetas: `billing`, `technical`, `account` y `feature_request`.
- Clasificación de una única intención por ticket (no gestiona tickets multi-intención).
- Inferencia rápida y de bajo coste gracias al tamaño reducido del encoder.
- Uso mediante la pipeline de `transformers` y exportación a ONNX para despliegues optimizados.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- Solo inglés.

## Casos de uso

- Triaje de primera pasada en mesas de ayuda: el modelo asigna cada ticket entrante a una de las cuatro colas y un operador revisa manualmente las predicciones de baja confianza. Encaja porque el coste computacional es mínimo y la tarea es una clasificación corta de texto.
- Enrutamiento previo a un sistema de ticketing (Jira Service Management, Zendesk, Freshdesk): se invoca el endpoint ONNX o la pipeline desde un webhook que asigna la cola antes de que un humano abra el ticket.
- Filtrado de correo de soporte: clasificar automáticamente el buzón genérico y separar incidencias técnicas de consultas de facturación o solicitudes de funcionalidad.
- Etiquetado asistido para construir un dataset real: usar el modelo como preetiquetador y corregir manualmente, acelerando la anotación de tickets históricos antes de reentrenar con datos propios.
- Prototipo de pipeline de fine-tuning: sirve como referencia reproducible para validar el flujo completo (dataset, entrenamiento, evaluación, exportación ONNX) antes de escalar a un modelo ajustado con datos reales.
- Clasificación en entornos sin GPU: al ser un DistilBERT de ~67 M de parámetros, puede ejecutarse en CPU en un contenedor pequeño sin dependencias de aceleración.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados, `verified: false`):

| Modelo | Tarea | Dataset / split | Accuracy | Macro F1 |
|---|---|---|---|---|
| distilbert-ticket-triage | Ticket queue routing | Enterprise Ticket Triage, test (8 tickets) | 1.00 | 1.00 |
| TF-IDF + regresión logística (baseline) | Ticket queue routing | Enterprise Ticket Triage, test (8 tickets) | 0.875 | 0.867 |

El conjunto de test tiene 8 tickets, por lo que las métricas deben interpretarse como una comprobación del pipeline y no como una estimación de rendimiento en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (67 M de parámetros, ~0,27 GB en fp32) cabe holgadamente en cualquier GPU de consumo y también en CPU.
- GPU recomendadas: no es necesario GPU; para lotes grandes se puede usar cualquier GPU (RTX 4090, A100, H100) sin cuello de botella apreciable.
- Cabe en GPU de consumo: sí, en cualquier GPU con más de ~1 GB de VRAM, y también en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), ONNX Runtime (hay pesos ONNX en el repo), Text Embeddings Inference (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-ticket-triage | 66,96 M | no disponible | Accuracy 1.00 / Macro F1 1.00 en 8 tickets de test sintéticos | Apache 2.0 | Hugging Face Hub |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Accuracy 0.875 / Macro F1 0.867 en el mismo split | no disponible | incluido como referencia en la model card |
| distilbert/distilbert-base-uncased (modelo base) | ~66 M | no disponible en la informacion disponible | no disponible | Apache 2.0 | Hugging Face Hub |

No se han enumerado otros modelos comparables de triaje de tickets en la información disponible.

## Limitaciones y advertencias

- Solo inglés; no se ha entrenado ni evaluado con textos en otros idiomas.
- Cuatro etiquetas gruesas y excluyentes: no cubre categorías específicas ni tickets con más de una intención.
- Datos sintéticos: el conjunto de entrenamiento son 576 filas generadas a partir de 48 tickets semilla. El autor recomienda sustituirlos por tickets reales etiquetados antes de cualquier uso en producción.
- El conjunto de test tiene solo 8 tickets; la puntuación perfecta (1.00) no respalda ninguna afirmación de precisión en producción.
- Las puntuaciones de confianza no están calibradas, así que no deben usarse umbrales de decisión sin recalibración previa.
- Uso previsto limitado: triaje de primera pasada con confirmación humana; no debe usarse para cerrar tickets automáticamente ni para responder al cliente.
- Riesgo de sesgo y de alucinación: inherente a un clasificador entrenado con datos sintéticos y sin documentación sobre distribución de las clases.
- Licencia Apache 2.0: permite uso comercial, pero con las cautelas anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manavshrivastava/distilbert-ticket-triage
- Dataset de entrenamiento: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
- Colección "Enterprise AI Fine-Tuning Ladder": https://huggingface.co/collections/manavshrivastava/enterprise-ai-fine-tuning-ladder-6b3213ac16faac3c93e31aae
- Web personal del autor: https://manavshrivastavagit.github.io
- GitHub del autor: https://github.com/manavshrivastavagit
- Newsletter "AI at Scale" en LinkedIn: https://www.linkedin.com/newsletters/ai-at-scale-7434854339673772032/
- Medium del autor: https://medium.com/@manavshrivastava
- Substack del autor: https://substack.com/@manavshrivastav
- Google Scholar del autor: https://scholar.google.com/citations?user=pnl6W3MAAAAJ&hl=en
- Libro "AI at Scale" en Amazon India: https://www.amazon.in/dp/B0GR1R17YR
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
