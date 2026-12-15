# CobuildX-AI/cbx-phishing-detector-68M

## Resumen

cbx-phishing-detector-68M es un clasificador de texto en inglés especializado en detectar phishing y spam en correo electrónico y SMS. Lo desarrolla CobuildX-AI y está construido mediante fine-tuning del encoder Ettin 68M (jhu-clsp/ettin-encoder-68m), un modelo de arquitectura ModernBERT con 68,1 millones de parámetros. El modelo devuelve una de tres etiquetas por mensaje: `legitimate`, `spam` o `phishing_scam`, distinguiendo entre promoción no engañosa y fraude real.

Su relevancia radica en el diseño orientado a producción: incorpora puntos de operación precalibrados (1%, 2% y 3%) que fijan la tasa de falsos positivos sobre mensajes legítimos, lo que permite ajustar el compromiso entre recall y precisión según el coste de bloquear correo legítimo. Con 68M de parámetros cabe en CPU (un texto de 512 tokens tarda unos 105 ms con 8 hilos en fp32), lo que lo hace viable para filtrado en línea sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base Ettin 68M) |
| Parametros totales | 68.146.179 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado si es mayor) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; repo de 0,3 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/ettin-encoder-68m, un encoder de la familia ModernBERT con 68,1M de parámetros, adaptado a clasificación de texto con tres etiquetas. La cabeza de clasificación produce puntuaciones por etiqueta y la decisión final se aplica mediante una regla de umbrales definida en `cbx_config.json` (`decision`): si la puntuación de `phishing_scam` supera su umbral se asigna esa etiqueta; en caso contrario, si `spam` supera el suyo se asigna `spam`; si no, `legitimate`.

El entrenamiento combina correo electrónico y SMS reales y generados en inglés. El texto de entrenamiento sustituye datos personales por marcadores como `[NAME]`, `[EMAIL]` y `[PHONE]`, aunque el modelo también funciona con nombres y direcciones reales. Se incluyen tres puntos de operación (`1%`, `2%` por defecto y `3%`) calibrados sobre validación para mantener una tasa de falsos positivos objetivo sobre mensajes legítimos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (en un encoder de clasificación no es lo habitual).

## Capacidades

- Clasificación de mensajes en tres clases: `legitimate`, `spam` y `phishing_scam`.
- Detección de phishing de credenciales, facturas falsas, avisos de entrega fraudulentos, suspensiones de cuenta, scams de anticipo, premios, inversión y romance.
- Distinción entre spam promocional abierto y fraude con engaño.
- Procesamiento de correo (con formato `Subject: ...\n\n<cuerpo>`) y SMS.
- Manejo de URLs dentro del texto.
- Clasificación por lotes (lista de textos devuelve lista de resultados).
- Selección de punto de operación para controlar la tasa de falsos positivos.
- Inferencia en CPU y GPU.
- No soporta tool calling, agentes, visión ni audio (es un clasificador, no un generador).

## Casos de uso

- Filtrado de correo entrante en pasarelas de correo: el modelo clasifica cada mensaje antes de la entrega y aplica cuarentena o etiquetado según el punto de operación elegido; el punto `1%` reduce falsos positivos cuando bloquear correo legítimo es costoso.
- Moderación de SMS en plataformas de mensajería: con 20 ms por mensaje corto en CPU, puede procesarse en línea sin GPU y a bajo coste por mensaje.
- Protección de usuarios en formularios de contacto y soporte: clasificar mensajes de clientes para derivar posibles scams a revisión humana antes de que un agente interactúe.
- Enriquecimiento de alertas SOC: etiquetar correos reportados por empleados para priorizar los `phishing_scam` frente a `spam` o `legitimate`.
- Detección de campañas de ingeniería social en bandejas compartidas: el modelo identifica avisos de suspensión de cuenta, facturas falsas y entregas fraudulentas, categorías que el modelo cubre explícitamente.
- Automatización de triaje en soporte al cliente: separar promociones no solicitadas de comunicaciones legítimas para enrutar correctamente los tickets.
- Evaluación de proveedores de correo: usar el modelo como referencia para medir la calidad de filtros existentes sobre corpus propios.

## Benchmarks y rendimiento

Evaluación sobre 6.349 mensajes reales no usados en entrenamiento ni en decisiones de diseño (Enron, SpamAssassin, corpus de phishing de Jose Nazario 2025 y UCI SMS Spam test split), más 600 casos generados difíciles.

| Modelo | Mensajes reales (macro F1) | Casos generados difíciles (macro F1) |
|---|---:|---:|
| Este modelo (68M) | 0,819 | 1,000 |
| 17M (misma familia) | 0,785 | 0,999 |

F1 por etiqueta sobre mensajes reales (punto de operación por defecto, 2%):

| Etiqueta | F1 |
|---|---:|
| `legitimate` | 0,94 |
| `spam` | 0,66 |
| `phishing_scam` | 0,85 |

Puntos de operación sobre mensajes reales (recall / precisión de `phishing_scam` / tasa de falsos positivos):

| Modelo | `1%` | `2%` | `3%` |
|---|---:|---:|---:|
| Este modelo (68M) | 0,83 / 0,87 / 1,6% | 0,87 / 0,84 / 2,5% | 0,89 / 0,80 / 3,5% |
| 17M (misma familia) | 0,69 / 0,91 / 0,8% | 0,75 / 0,85 / 1,8% | 0,78 / 0,81 / 2,8% |
| cybersectony/phishing-email-detection-distilbert_v2.4.1 (2 clases, sin spam) | 0,30 / 0,42 / 0,9% | 0,42 / 0,47 / 1,6% | 0,54 / 0,50 / 2,9% |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (68M parámetros, ~0,27 GB de pesos); en fp16 aproximadamente 0,14 GB.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere GPU de datacenter.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en iGPU.
- CPU: 20 ms por texto corto (63 tokens) y 105 ms por texto de 512 tokens con 8 hilos en fp32.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference` en el Hub), endpoints compatibles; también puede servirse con cualquier runtime que cargue safetensors.
- Throughput estimado: no disponible de forma agregada; a partir de la latencia por texto, del orden de decenas de mensajes por segundo en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-phishing-detector-68M | 68,1M | 512 | 0,819 | Apache 2.0 | Hugging Face |
| cbx-phishing-detector-17M | 17M (aprox.) | no disponible | 0,785 | Apache 2.0 | misma familia |
| cybersectony/phishing-email-detection-distilbert_v2.4.1 | no disponible | no disponible | no comparable (2 clases, sin spam) | no disponible | Hugging Face |

El modelo de la misma familia de 17M es más ligero y tiene mayor precisión de phishing a costa de menor recall (0,75 frente a 0,87 en el punto `2%`). El modelo DistilBERT de cybersectony se limita a dos clases y muestra recall y precisión mucho más bajos en la comparación publicada por el autor.

## Limitaciones y advertencias

- Solo inglés: no cubre otros idiomas.
- Contexto limitado a 512 tokens; los mensajes más largos se truncan y el campo `truncated` lo indica.
- F1 de `spam` relativamente bajo (0,66): la frontera entre promoción no engañosa y correo legítimo es difusa.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de errores de clasificación: falsos positivos sobre correo legítimo según el punto de operación (hasta 3,5% en `3%`).
- Los resultados en casos generados (macro F1 1,000) son optimistas y no representan el rendimiento en tráfico real; la métrica relevante es la de mensajes reales (0,819).
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios.
- El modelo card incluye una sección "Intended use and disclaimer" que conviene leer antes de producción.
- No debe usarse como único mecanismo de decisión en sistemas donde un falso positivo tenga consecuencias graves; se recomienda combinarlo con reglas y revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/CobuildX-AI/cbx-phishing-detector-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Modelo comparable: https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1
