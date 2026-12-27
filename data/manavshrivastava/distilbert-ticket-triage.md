# manavshrivastava/distilbert-ticket-triage

## Resumen

DistilBERT Ticket Triage es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` para enrutar tickets de soporte empresarial entre cuatro colas: `billing`, `technical`, `account` y `feature_request`. Lo publica el usuario `manavshrivastava` en Hugging Face bajo licencia Apache 2.0, con 66.956.548 parámetros de pesos completos y un tamaño de repositorio de 0,3 GB. El pipeline declarado es `text-classification` y el modelo se distribuye en formato `safetensors` y como exportación ONNX.

El modelo está diseñado como ejercicio reproducible ("Hello World") de un pipeline de triaje de primer nivel, no como solución de producción. Su utilidad práctica es demostrar el flujo completo de fine-tuning, evaluación y despliegue de un clasificador ligero con DistilBERT; el autor indica explícitamente que debe sustituirse por tickets reales etiquetados antes de cualquier uso real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parámetros totales | 66.956.548 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el modelo base DistilBERT tiene un límite de 512 tokens |
| Tipos de cuantización | metadatos `base_model:quantized:distilbert/distilbert-base-uncased`; exportación ONNX disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y onnx |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder destilado de `distilbert-base-uncased` con 6 capas y vocabulario uncased. El modelo se ha fine-tuneado como clasificador de secuencia con cuatro etiquetas de salida (`billing`, `technical`, `account`, `feature_request`) durante 3 épocas, con tasa de aprendizaje 2e-5 y tamaño de batch 8.

Los datos de entrenamiento son completamente sintéticos: 48 tickets semilla escritos a mano, ampliados con variantes de saludo y urgencia hasta totalizar 576 filas de entrenamiento, más 8 tickets de test redactados por separado. No se menciona uso de RLHF, DPO ni ningún otro ajuste por preferencias. El autor advierte que el conjunto demuestra que la tubería funciona, no una precisión de producción.

## Capacidades

- Clasificación de texto en inglés en cuatro clases: `billing`, `technical`, `account`, `feature_request`.
- Salida con puntuación de confianza por etiqueta mediante `pipeline("text-classification")`.
- Enrutamiento de primer nivel de tickets de soporte en un flujo con confirmación humana para los casos de baja confianza.
- Inferencia ligera con exportación ONNX disponible.
- No soporta tool calling, generación de texto, agentes, visión ni capacidades multilingües.

## Casos de uso

- Triaje inicial de tickets de soporte: el modelo clasifica una petición de cliente en una de las cuatro colas antes de asignarla a un agente humano, reduciendo la distribución manual.
- Etiquetado previo en una bandeja de entrada de helpdesk: se ejecuta sobre los mensajes entrantes para añadir una etiqueta automática y priorizar la revisión por confianza.
- Prototipado de pipelines enterprise de IA: sirve de plantilla reproducible de fine-tuning de DistilBERT con datos sintéticos para validar infraestructura de entrenamiento, exportación ONNX y servicio de inferencia.
- Filtrado de correos de clientes por departamento: clasifica rápidamente mensajes de `billing` o `account` para enrutar a los equipos financiero o de cuentas.
- Detección de solicitudes de características: identifica peticiones de `feature_request` para dirigirlas a producto en lugar de a soporte técnico.
- Clasificación en entornos con recursos limitados: su tamaño de 66,9 millones de parámetros y la exportación ONNX permiten ejecución en CPU o GPU de gama media en un servicio de baja latencia.

## Benchmarks y rendimiento

| Modelo | Exactitud en test | Macro F1 | Conjunto de test |
|---|---|---|---|
| distilbert-ticket-triage | 1,00 | 1,00 | 8 tickets |
| TF-IDF + regresión logística | 0,875 | 0,867 | 8 tickets |

El autor señala que la puntuación perfecta en un conjunto de 8 tickets debe interpretarse como comprobación del pipeline, no como garantía de rendimiento en producción.

## Requisitos de hardware

- Inferencia en CPU: viable por el tamaño de 66,9 millones de parámetros; la exportación ONNX permite ejecución en CPU sin GPU.
- VRAM estimada: no disponible en la información proporcionada; en FP32 el peso es de aproximadamente 0,27 GB.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, aunque no se ofrecen recomendaciones oficiales.
- Opciones de despliegue: Hugging Face `transformers` (pipeline `text-classification`), ONNX Runtime y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador encoder.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-ticket-triage | 66,9 M | 512 tokens (modelo base) | Exactitud 1,00 en 8 tickets | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| distilbert-base-uncased | 66,9 M | 512 tokens | Base sin fine-tuning para esta tarea | apache-2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Exactitud 0,875, macro F1 0,867 | no disponible | no disponible |

No se han encontrado en la información proporcionada otros modelos comparables de triaje de tickets.

## Limitaciones y advertencias

- Solo inglés; no maneja otros idiomas.
- Cuatro etiquetas gruesas y conjuntos de datos sintéticos de 576 filas de entrenamiento y 8 de test.
- No gestiona tickets con múltiples intenciones.
- La confianza no está calibrada.
- El autor indica que no debe usarse para cierre automático de tickets ni para respuestas al cliente.
- Requiere sustituir el conjunto sintético por tickets reales etiquetados antes de cualquier uso real.
- Repositorio con 0 descargas y 0 likes: sin validación por la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, las advertencias del autor sobre la calidad de los datos deben tenerse en cuenta en un entorno de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manavshrivastava/distilbert-ticket-triage
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
