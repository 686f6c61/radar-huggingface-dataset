# IDP0grootan/GrootVeil

## Resumen

GrootVeil es un modelo de clasificación de tokens (token-classification) especializado en la detección de información personal identificable (PII) y en el reconocimiento de entidades nombradas (NER). Lo desarrolla el usuario IDP0grootan y se publica bajo un acceso restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones de uso antes de descargarlo. Su propósito es servir como capa de anonimización o filtrado en pipelines que procesan texto con datos sensibles.

El modelo se construye sobre la arquitectura ModernBERT, un transformer encoder de última generación que incorpora atención con RoPE, alternancia entre atención local y global, y un preentrenamiento más eficiente que BERT clásico. Con 307.558.693 parámetros totales, se sitúa en la gama de los encoders grandes orientados a tareas de etiquetado secuencial, no a generación de texto.

Es relevante ahora porque la presión regulatoria (RGPD, AI Act) hace que las organizaciones necesiten detectar y enmascarar PII antes de enviar texto a modelos generativos o a sistemas externos. GrootVeil ofrece una pieza dedicada a esa tarea, multilingüe (inglés, alemán y árabe) y con pesos en safetensors, aunque con muy poca tracción pública (13 descargas, 0 likes) y sin documentación de rendimiento publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 307.558.693 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), alemán (de), árabe (ar) |
| Licencia | other (acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un encoder basado en transformer que sustituye la codificación posicional absoluta por RoPE (rotary positional embeddings), alterna capas con atención local y global para ampliar el contexto de forma eficiente, y emplea activaciones GeGLU junto con normalización previa. Con unos 307 millones de parámetros, el modelo está dimensionado para tareas de clasificación de tokens como NER y detección de PII, donde la latencia y el coste por token importan más que la capacidad generativa.

No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco habitual en encoders de etiquetado) ni sobre innovaciones específicas más allá de las propias de ModernBERT. Tampoco se documenta el esquema exacto de etiquetas PII/NER ni el proceso de anotación. Todo ello debe considerarse "no disponible" a partir de la información proporcionada.

## Capacidades

- Clasificación de tokens para detección de PII: identificación de entidades como nombres, direcciones, correos, teléfonos u otros datos personales, según el esquema de etiquetas del modelo (no documentado).
- Reconocimiento de entidades nombradas (NER) multilingüe en inglés, alemán y árabe.
- Soporte de tool calling / function calling: no disponible (es un encoder de clasificación, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica; el modelo emite etiquetas por token, no texto.
- Capacidades multilingües limitadas a los tres idiomas declarados (en, de, ar); no se declara cobertura de castellano.
- Capacidad especial: ninguna declarada (sin modo thinking, visión ni audio).

## Casos de uso

- Anonimización previa a LLM: usar GrootVeil para etiquetar PII en documentos antes de enviarlos a un modelo generativo externo, enmascarando las entidades detectadas y reduciendo la exposición de datos personales.
- Cumplimiento del RGPD en pipelines de datos: integrar el modelo como paso de filtrado en procesos ETL para localizar y registrar datos personales en corpus de texto en inglés, alemán o árabe.
- Redacción de documentos legales o sanitarios: detectar nombres, direcciones y otros identificadores en expedientes antes de compartirlos con terceros o de almacenarlos en repositorios menos controlados.
- Enmascarado en registros de aplicaciones (logs): procesar trazas y mensajes de error para sustituir PII por marcadores antes de enviarlos a sistemas de observabilidad.
- Preprocesado para búsqueda y analítica: etiquetar entidades en corpus multilingües para construir índices que excluyan datos sensibles o para alimentar tareas de NER posteriores.
- Moderación y revisión de contenido: detectar menciones de datos personales en textos generados por usuarios o por modelos, como paso de control de calidad antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 307 millones de parámetros, en fp32 requiere aproximadamente 1,2 GB solo para pesos; en fp16/bf16 unos 0,6 GB; en int8 unos 0,3 GB. El consumo real añade memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; A100, H100, L40S o RTX 4090 ofrecen margen de sobra para batches grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida para batches pequeños.
- Opciones de despliegue: Hugging Face Transformers (pipeline de token-classification), Text Embeddings Inference (TEI) para serving de encoders, ONNX Runtime, o exportación a GGUF para llama.cpp/Ollama si se generan dichos formatos (no se distribuyen en el repo).
- Latencia y throughput estimados: no disponibles; al ser un encoder de ~307 M de parámetros, en GPU moderna se espera un throughput alto por lote, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GrootVeil | 307,6 M | no disponible | en, de, ar | other (gated) | Hugging Face, acceso restringido |
| ModernBERT-base | ~149 M | 8.192 tokens | principalmente en | Apache 2.0 | Hugging Face, abierto |
| ModernBERT-large | ~395 M | 8.192 tokens | principalmente en | Apache 2.0 | Hugging Face, abierto |
| XLM-RoBERTa-large (NER) | ~560 M | 512 tokens | 100 idiomas | MIT | Hugging Face, abierto |

La comparativa se basa en características públicas de los modelos citados; no hay datos de rendimiento de GrootVeil que permitan una comparación cuantitativa. Frente a ModernBERT oficial, GrootVeil añade cobertura de alemán y árabe y un objetivo específico de PII, pero pierde apertura de licencia y documentación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo de NER/PII, puede heredar sesgos de sus datos de anotación (por ejemplo, menor recall en nombres de determinadas culturas o variantes dialectales del árabe).
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto libre), pero puede generar falsos positivos y falsos negativos en la etiquetación, con impacto directo en la privacidad si se usa como único filtro.
- Limitaciones de contexto o idioma: no se declara longitud de contexto; la cobertura lingüística se limita a inglés, alemán y árabe, sin soporte declarado de castellano.
- Restricciones de licencia: licencia "other" y acceso gated; es imprescindible revisar las condiciones antes de cualquier uso comercial o de redistribución.
- Caveats para producción: con 13 descargas y 0 likes, el modelo carece de validación comunitaria; no hay benchmarks, esquema de etiquetas ni guía de uso publicados, por lo que debe evaluarse en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/IDP0grootan/GrootVeil
- ModernBERT (arquitectura base, referencia): https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
