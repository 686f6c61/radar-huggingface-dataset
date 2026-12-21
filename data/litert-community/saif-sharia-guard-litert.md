# litert-community/saif-sharia-guard-litert

## Resumen

SAIF Sharia Guard (LiteRT) es un modelo de clasificación de texto multilingüe (indonesio, inglés y árabe) diseñado como guardrail de cumplimiento de la sharía y de seguridad para agentes de IA. Lo publica la organización `litert-community` como conversión a formato LiteRT (`.tflite`) del modelo base `ridloabelian/saif-sharia-guard-onnx`, que a su vez deriva de `intfloat/multilingual-e5-small` (117,6 M de parámetros) con una capa `LayerNorm` posterior al pooling y tres cabezas de clasificación.

El modelo resuelve un problema muy concreto en el ámbito de las finanzas islámicas y de los agentes de IA: clasificar una entrada en tres decisiones (`approved`, `flagged`, `rejected`), seis categorías (`none`, `riba`, `gharar`, `maysir`, `kehalalan`, `agent_security`) y una puntuación de riesgo de 0 a 100. Su relevancia actual radica en que está empaquetado para inferencia en dispositivo (Android) mediante LiteRT, con variantes cuantizadas INT8 que reducen el tamaño a unos 116 MB.

La model card reporta una precisión de decisión del 93,14 % y un Macro F1 de 0,9172 en la evaluación upstream, además de un HCAB CAS de 0,9000 con una tasa de falsos rechazos del 3,33 %. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base `intfloat/multilingual-e5-small`) con `LayerNorm` post-pooling y 3 cabezas de clasificación |
| Parametros totales | 117,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (secuencia de inferencia verificada; `seq=192`) |
| Tipos de cuantizacion | FP32, weight-only INT8, dynamic INT8 |
| Idiomas soportados | indonesio (id), inglés (en), árabe (ar) |
| Licencia | MIT |
| Formato de pesos | LiteRT (`.tflite`); modelo base en ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `intfloat/multilingual-e5-small` (117,6 M de parámetros). Sobre la representación pooled del encoder se aplica una capa `LayerNorm` y tres cabezas de clasificación independientes que producen la decisión de 3 clases, la categoría de 6 clases y la puntuación de riesgo continua de 0 a 100. La conversión a LiteRT se realizó con `litert-torch` y `ai-edge-quantizer`, generando tres artefactos: FP32, weight-only INT8 y dynamic INT8.

El entrenamiento se realizó sobre benchmarks públicos y clean-room: `ridloabelian/indonesian-ziswaf-standards`, `ridloabelian/fiqh-muashir` y `ridloabelian/halal-calibrated-alignment-bench`, confirmados libres de PII. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. Se reporta una evaluación zero-shot con Halal-Calibrated Alignment Score (HCAB CAS) de 0,9000.

## Capacidades

- Clasificación de texto en tres decisiones: `approved`, `flagged` y `rejected`.
- Clasificación en seis categorías: `none`, `riba`, `gharar`, `maysir`, `kehalalan` y `agent_security`.
- Predicción de una puntuación de riesgo continua en el rango 0-100.
- Detección de riesgos de cumplimiento de la sharía en contenido financiero y de consumo.
- Detección de riesgos de seguridad en agentes de IA (categoría `agent_security`).
- Soporte multilingüe en indonesio, inglés y árabe.
- Ejecución en dispositivo (Android) mediante LiteRT.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Filtrado previo de consultas en asistentes financieros islámicos: el modelo clasifica cada entrada del usuario como aprobada, marcada o rechazada antes de pasarla a un LLM generativo, evitando respuestas sobre riba, gharar o maysir.
- Guardrail de agentes de IA en producción: la categoría `agent_security` permite detectar intentos de manipulación o contenido inseguro en las entradas a un agente antes de ejecutar acciones.
- Verificación de cumplimiento halal en catálogos de productos: clasificación de descripciones de productos en la categoría `kehalalan` para marcar automáticamente artículos que requieren revisión humana.
- Moderación en aplicaciones móviles de finanzas islámicas: al ejecutarse como `.tflite` en Android, permite filtrar contenido localmente sin enviar datos del usuario a servidores externos.
- Priorización de revisiones humanas: la puntuación de riesgo 0-100 permite ordenar una cola de casos para que los revisores atiendan primero los de mayor riesgo.
- Detección de contenido sospechoso en plataformas multilingües: el soporte de indonesio, inglés y árabe cubre mercados del sudeste asiático y Oriente Medio con un único modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Accuracy | 93,14 % |
| Macro F1 | 0,9172 |
| Zero-Shot HCAB CAS | 0,9000 |
| False Refusal Rate | 3,33 % |

Paridad de la conversión LiteRT respecto al modelo original:

| Variante | Tamano (MB) | Latencia CPU (seq=192) | Min Cosine vs PyTorch FP32 | Min Cosine vs ONNX INT8 |
|---|---:|---:|---:|---:|
| FP32 | 448,584 | 304,97 ms | 1,0 | 0,995474 |
| Weight-Only INT8 | 116,517 | 1022,7 ms | 0,999908 | 0,995842 |
| Dynamic INT8 | 116,455 | 220,46 ms | 0,999809 | 0,995481 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo está pensado para ejecución en CPU/dispositivo, no en GPU).
- GPU recomendadas: no aplica; el objetivo es inferencia on-device en Android y CPU.
- Cabe en dispositivo móvil: la variante dynamic INT8 ocupa 116,455 MB y la weight-only INT8 116,517 MB; la FP32 ocupa 448,584 MB.
- Opciones de despliegue: runtime LiteRT (`.tflite`) en Android y entornos compatibles; el modelo base está disponible en ONNX.
- Latencia medida en CPU (seq=192): 304,97 ms en FP32, 220,46 ms en dynamic INT8 y 1022,7 ms en weight-only INT8. La variante dynamic INT8 es la más rápida y la más pequeña, por lo que es la opción recomendada para producción en dispositivo.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de clasificación de cumplimiento de la sharía empaquetados en LiteRT. Como referencia del encoder subyacente:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| SAIF Sharia Guard (LiteRT) | 117,6 M | 192 tokens | LiteRT / ONNX | MIT |
| `intfloat/multilingual-e5-small` | 117,6 M | 512 tokens (típico del encoder base) | safetensors | MIT |

El resto de alternativas específicas de guardrail sharia: no disponible.

## Limitaciones y advertencias

- El modelo es un clasificador, no un generador: no debe usarse para responder preguntas ni para razonamiento complejo.
- La longitud de contexto verificada es de 192 tokens; entradas más largas requieren truncado o segmentación.
- Solo cubre indonesio, inglés y árabe; otros idiomas no están soportados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos y falsos negativos) en casos límite de fiqh.
- La model card no detalla sesgos conocidos ni la composición completa del dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero el modelo no sustituye la revisión de un experto en fiqh en decisiones con consecuencias legales o financieras.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria amplia.
- La variante weight-only INT8 es notablemente más lenta (1022,7 ms) que la dynamic INT8 (220,46 ms) manteniendo un tamaño casi idéntico; conviene evitar la weight-only en producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/saif-sharia-guard-litert
- Modelo base (ONNX): https://huggingface.co/ridloabelian/saif-sharia-guard-onnx
- Encoder subyacente: https://huggingface.co/intfloat/multilingual-e5-small
- LiteRT (documentación): https://developers.google.com/edge/litert
- LiteRT (repositorio): https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- LiteRT-LM: https://developers.google.com/edge/litert-lm/overview
- LiteRT Community en Hugging Face: https://huggingface.co/litert-community
