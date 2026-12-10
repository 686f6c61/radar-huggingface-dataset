# finis-est/Laya-421M-Claviger-v0

## Resumen

Laya-421M-Claviger-v0 es un modelo de clasificación de texto, concretamente un modelo de decisión (triage) para canales de Discord con múltiples agentes de IA. Lo desarrolla el usuario finis-est como fine-tune del modelo base convaiinnovations/laya, construido sobre un encoder ModernBERT-large con la cabeza de decisión de Laya, y cuenta con 421.293.830 parámetros. Su función no es generar texto, sino recibir el estado de un canal (mensaje, contexto reciente y lista de agentes presentes) y devolver `none` o el nombre del agente que debería responder, junto con las probabilidades de cada opción.

El modelo resuelve un problema concreto en despliegues multi-agente: decidir cuándo un agente debe intervenir en una conversación humana compartida, en lugar de limitarse a responder solo cuando se le menciona o se le cita. Está entrenado y evaluado exclusivamente con conversaciones sintéticas generadas por agentes Claude, por lo que sus métricas deben interpretarse como optimistas. La licencia es Apache 2.0 y el modelo solo soporta inglés.

Es relevante ahora como ejemplo de arquitectura de enrutamiento ligero (421M parámetros, 0,8 GB de repo) que puede ejecutarse en CPU o en GPU de consumo, y como caso práctico de los riesgos de entrenar clasificadores de decisión con datos sintéticos y conjuntos de test pequeños. La versión es v0 y el propio autor advierte de que nunca se ha ejecutado sobre mensajes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large con cabeza de decisión de Laya |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | convaiinnovations/laya (revision 7b928d828b7b0e022f929d9bd2e44165aa270148) |
| Encoder de referencia | answerdotai/ModernBERT-large |
| Libreria | laya (version 0.4.9 en el ejemplo de uso) |
| Tamano del repo | 0,8 GB |
| Tipo de modelo | Modelo de decisión: elige una opción de una lista y devuelve probabilidades; no genera texto |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-large de 28 capas al que se le añade la cabeza de decisión de Laya, que devuelve una distribución de probabilidad sobre las opciones pasadas en tiempo de ejecución (los agentes presentes más la opción `none`). No es un modelo generativo: el estado de entrada es texto plano con el canal, el mensaje y las líneas de mención, respuesta y contexto reciente, y la salida es una elección con sus probabilidades. Durante el fine-tune se congelaron 12 de las 28 capas del encoder para ajustarse a 6 GB de VRAM; el autor señala que un fine-tune completo podría dar mejores resultados.

Los datos de entrenamiento son 150 conversaciones inventadas con 1.127 mensajes humanos, divididas por conversación y congeladas por hash. La partición es: 532 ítems de entrenamiento (tres escritores, 53 reservados para calibración), 130 de dev (tres escritores), 218 de test-a (tres escritores) y 247 de test-adv (un cuarto escritor, solo casos difíciles). Las etiquetas registran si un agente debe responder, cuál y el tipo de caso; un segundo agente con otro modelo etiquetó a ciegas y coincidió en 1.122 de 1.127 ítems, cifra que el autor califica de inflada porque los etiquetadores comparten modelo de origen. No se documenta el uso de RLHF ni DPO, ni el número de tokens de entrenamiento. El código de entrenamiento no es público.

## Capacidades

- Clasificación de decisión: dado un estado de canal y una lista de opciones, devuelve `none` o un agente con probabilidades por opción.
- Triage de mensajes en canales compartidos entre personas y agentes de IA.
- Uso de contexto reciente del canal (líneas de mención, respuesta y mensajes previos) en formato de texto plano.
- Soporte de criterios por opción: se pueden describir las instrucciones y los criterios de cada agente para guiar la decisión.
- Funcionamiento en CPU (`device="cpu"` en el ejemplo oficial) y en GPU de 6 GB de VRAM.
- Capacidad limitada de generalización a rostros de agentes distintos del entrenado: una prueba rápida con cuatro mensajes y agentes inventados acertó 2 de 4.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Enrutamiento de mensajes en un canal de Discord multi-agente: el modelo recibe el mensaje y la lista de agentes presentes y decide cuál debe responder, sustituyendo la regla de responder solo ante mención o cita.
- Despliegue en modo sombra junto a una regla existente: se ejecuta en paralelo sobre el tráfico real para comparar sus decisiones con las de la regla actual antes de darle control, tal como recomienda el autor.
- Filtro de veto en producción: colocado detrás de una regla más estricta, el modelo puede vetar respuestas o permitir que un agente conteste solo cuando su confianza es alta, mitigando su tendencia a responder demasiado.
- Asistencia a agentes de soporte en comunidades: con un agente tipo "host" que responde preguntas y comparte guías, el modelo decide si una pregunta va dirigida a ese agente o es conversación entre miembros.
- Enrutamiento a agentes especializados: con un agente de desarrollo (código y web) y otro de comunidad, el modelo distingue mensajes técnicos de conversación general para dirigirlos al agente adecuado.
- Prototipado e investigación de arquitecturas de triage: al ser un modelo pequeño (421M) y con licencia Apache 2.0, sirve como base para experimentar con enrutamiento multi-agente en entornos controlados.
- Evaluación de calibración y umbrales: útil para estudiar el comportamiento de un clasificador de decisión con datos sintéticos y diseñar políticas de confianza antes de un despliegue real.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, sobre un conjunto de test sintético propio no público (Synthetic Discord triage test set, split test). Ninguno está verificado (`verified: false`).

| Metrica | Valor |
|---|---|
| Precision | 72,5 |
| Recall | 70,3 |
| F1 | 71,4 |
| Accuracy (agente correcto elegido) | 69,2 |

Datos adicionales de evaluación aportados en la model card: en el conjunto de dev de 130 ítems, la confianza media fue 0,865 frente a una accuracy de 0,808; la temperatura ajustada alcanzó su tope de 5,0 sobre una porción de calibración de 53 ítems; las respuestas con confianza de 0,9 o superior acertaron el 86,6 % de las veces, no el 90 %. El conjunto de test tiene 465 ítems procedentes de 60 conversaciones, por lo que los intervalos de confianza son amplios.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB según el autor (límite con el que se ajustó el fine-tune con 12 capas congeladas); el repo pesa 0,8 GB en safetensors.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 6 GB de VRAM debería ser suficiente, y el ejemplo oficial funciona en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6 GB o más (gama RTX xx60 y superiores), aunque el autor no detalla modelos probados.
- Opciones de despliegue: la librería `laya` (version 0.4.9 en el ejemplo) con `laya.load(...)` y `agent.predict(...)`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya-421M-Claviger-v0 | 421M | no disponible | Triage de agentes en Discord | Apache 2.0 | Hugging Face (16 descargas) |
| convaiinnovations/laya (base) | no disponible | no disponible | Modelo de decisión de propósito general | no disponible | Hugging Face |
| answerdotai/ModernBERT-large (encoder) | no disponible | no disponible | Encoder de texto | no disponible | Hugging Face |

No se conocen en la información disponible otros modelos de triage multi-agente comparables en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Datos completamente sintéticos: los mensajes los escribieron cuatro agentes Claude y el etiquetado lo hicieron modelos Claude, con una única idea compartida de cómo suena Discord; el chat real es más desordenado.
- Sin tráfico real: el modelo nunca se ha ejecutado sobre mensajes reales; el conjunto de test está construido en torno a casos difíciles, mientras que los canales reales son mayoritariamente conversación informal, por lo que la precisión en producción será menor con la misma tasa de respuestas falsas.
- Conjunto de test pequeño: 465 ítems de 60 conversaciones, con intervalos de confianza amplios.
- Sobreconfianza: confianza media de 0,865 frente a accuracy de 0,808 en dev; la temperatura ajustada topó en 5,0 sobre solo 53 ítems; las respuestas con confianza ≥0,9 acertaron el 86,6 %.
- Responde con demasiada frecuencia si se usa solo; el autor recomienda colocarlo detrás de una regla más estricta con capacidad de veto.
- Preguntas de ayuda sin destinatario: por diseño responde pocas y esta versión las trata como `none`.
- Atado a su lista de agentes: aunque las opciones se pasan en tiempo de ejecución, una prueba con agentes inventados acertó 2 de 4; requiere evaluación propia con otros rostros de agentes.
- Fine-tune parcial: 12 de 28 capas congeladas por limitación de VRAM; un fine-tune completo podría rendir mejor.
- Solo inglés: no soporta otros idiomas.
- Fuera de alcance: moderación o cualquier decisión sobre personas, respuestas automáticas sin supervisión humana ni mecanismo de respaldo.
- Código de entrenamiento no público, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y recomienda recalibrar sobre un conjunto propio de varios cientos de ítems antes de confiar en la confianza del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finis-est/Laya-421M-Claviger-v0
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Encoder: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset de entrenamiento: https://huggingface.co/datasets/finis-est/claviger-triage-synthetic
- Paper referenciado en los tags (arXiv 2412.13663): https://arxiv.org/abs/2412.13663
