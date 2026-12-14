# IDP0grootan/GrootVeil-tiny-de

## Resumen

GrootVeil-tiny-de es un modelo de clasificación de tokens (token classification) especializado en detección de información personal identificable (PII) y reconocimiento de entidades nombradas (NER) en alemán. Lo desarrolla el usuario IDP0grootan y se distribuye a través de Hugging Face con acceso restringido. El modelo parte de GeistBERT/GeistBERT_base, un encoder de la familia BERT adaptado al alemán, y se afina para la tarea de etiquetado BIO de entidades sensibles.

Con 82.895.653 parámetros, se sitúa en la categoría de modelos "tiny/base" dentro del ecosistema de detección de PII, lo que lo hace apto para despliegues con requisitos moderados de cómputo. Su relevancia radica en cubrir la necesidad de anonimización y cumplimiento normativo (RGPD) en pipelines de texto en alemán, donde los modelos multilingües genéricos suelen rendir peor que un encoder específicamente afinado.

La ficha se basa únicamente en los metadatos públicos del Hub: la model card no está disponible en la información proporcionada, por lo que muchos detalles técnicos (datos de entrenamiento, hiperparámetros, benchmarks) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (RoBERTa-style), base GeistBERT/GeistBERT_base |
| Parametros totales | 82.895.653 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (GeistBERT_base suele soportar 512 tokens, dato no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a int8/fp16 factible por ser encoder) |
| Idiomas soportados | alemán (de) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, construido sobre GeistBERT/GeistBERT_base. GeistBERT es un modelo de lenguaje enmascarado entrenado específicamente para alemán, lo que proporciona una base léxica y morfológica adecuada para el idioma. Sobre esa base, GrootVeil-tiny-de se afina como clasificador de tokens con una cabeza de token classification, típicamente una capa lineal sobre las representaciones contextuales para predecir etiquetas BIO de entidades.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de las etiquetas PII/NER, ni si se aplicaron técnicas de RLHF, DPO o aumentación de datos. Tampoco se documentan innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.); al tratarse de un encoder BERT estándar, no incorpora mecanismos de generación. El nombre "tiny" sugiere una variante compacta, aunque el recuento de parámetros (82,9 M) corresponde más bien a un BERT-base reducido o a un modelo con vocabulario alemán específico.

## Capacidades

- Clasificación de tokens para detección de PII: identificación de nombres, direcciones, números de teléfono, correos, identificadores fiscales y otras entidades sensibles en texto alemán.
- Reconocimiento de entidades nombradas (NER): personas, organizaciones, localizaciones y entidades misceláneas, según el esquema de etiquetas del afinamiento.
- Etiquetado BIO a nivel de token, apto para pipelines de anonimización y redacción.
- Salida de logits por token y etiqueta, integrable en flujos de posprocesado (agregación de entidades, normalización).
- Soporte monolingüe alemán; no se documenta capacidad multilingüe.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo, no generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Anonimización de documentos legales y contratos en alemán: el modelo etiqueta nombres, direcciones y números de identificación para su sustitución por placeholders antes de almacenar o compartir el texto, cumpliendo con requisitos del RGPD.
- Redacción de historiales clínicos: detección de datos de pacientes (nombre, fecha de nacimiento, número de seguro) en informes médicos en alemán para su seudonimización previa a la investigación.
- Cumplimiento en atención al cliente: filtrado de PII en transcripciones de chats y correos electrónicos antes de enviarlos a sistemas de analítica o de terceros.
- Preparación de datasets para entrenamiento: limpieza de corpus alemanes eliminando información personal antes de publicarlos o reutilizarlos en modelos de lenguaje.
- Enmascarado en logs y telemetría: procesado por lotes de registros de aplicaciones para detectar correos, teléfonos e IPs asociadas a usuarios.
- Preprocesado en pipelines de extracción de información: como primer paso NER que alimenta sistemas de extracción de entidades y relaciones en documentos empresariales alemanes.
- Moderación de contenido y protección de datos en foros: detección automática de datos personales publicados por usuarios para su ocultación o alerta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,33 GB de pesos (82,9 M de parámetros × 4 bytes), más overhead de activaciones; en la práctica cabe en cualquier GPU con 1-2 GB libres.
- En fp16: alrededor de 0,17 GB de pesos; en int8: aproximadamente 0,08 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1660) es suficiente; también A100/H100 para despliegues de alto throughput por lotes.
- Cabe en GPU consumer y en CPU: el modelo es lo bastante pequeño para ejecutarse en CPU con latencias aceptables en lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (pipeline de token-classification), ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque vLLM está orientado a generativos; para encoders es más habitual TGI o un servicio FastAPI con Transformers).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU (miles de tokens por segundo), pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| GrootVeil-tiny-de | 82,9 M | no disponible | de | other (gated) | Restringido en HF |
| GeistBERT_base (base) | ~110 M (estimado, no confirmado) | 512 (típico BERT) | de | no disponible | Público |
| XLM-RoBERTa-base (NER/PII) | ~278 M | 512 | 100 idiomas | MIT | Público |
| German BERT (deepset) | ~110 M | 512 | de | MIT | Público |

La comparativa se limita a alternativas de la misma categoría (encoders para NER/PII en alemán). No se dispone de datos de rendimiento comparado para GrootVeil-tiny-de, por lo que la elección frente a XLM-RoBERTa o German BERT debe basarse en evaluación propia sobre el dominio objetivo.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es un modelo de descarga libre, lo que puede complicar su uso en producción o su inclusión en pipelines automatizados.
- Licencia "other": no se especifican los términos exactos de uso comercial; es imprescindible revisar las condiciones antes de desplegarlo en entornos productivos.
- Modelo monolingüe alemán: no cubre otros idiomas, por lo que no sirve para corpus multilingües sin un modelo complementario.
- Riesgo de falsos negativos y positivos en PII: al no publicarse métricas de evaluación, no se puede garantizar la cobertura de todas las categorías de datos personales; conviene auditar con un conjunto de validación propio.
- Posible sobreajuste al esquema de etiquetas del afinamiento: si las etiquetas de entrenamiento no coinciden con las necesidades del usuario, el rendimiento puede degradarse.
- Sin datos de sesgo documentados: no se conocen sesgos específicos del modelo ni del corpus de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de etiquetado erróneo en contextos ambiguos o en texto con ruido (OCR, abreviaturas).
- Longitud de contexto no confirmada: si se limita a 512 tokens, los documentos largos deben segmentarse, con el riesgo de perder entidades en los límites de fragmento.
- Fecha de creación futura en los metadatos (2026): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/IDP0grootan/GrootVeil-tiny-de
- Modelo base: https://huggingface.co/GeistBERT/GeistBERT_base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
