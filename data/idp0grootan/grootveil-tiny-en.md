# IDP0grootan/GrootVeil-tiny-en

## Resumen

GrootVeil-tiny-en es un modelo de clasificación de tokens (token classification) especializado en detección de información de identificación personal (PII) y reconocimiento de entidades nombradas (NER) en inglés. Lo desarrolla el usuario IDP0grootan y se publica como un fine-tuning del encoder jhu-clsp/ettin-encoder-68m, un transformer de tipo ModernBERT de 68 millones de parámetros. El modelo resuelve el problema de identificar y etiquetar datos sensibles (nombres, direcciones, identificadores, etc.) en texto, una tarea crítica para pipelines de anonimización, cumplimiento normativo (GDPR, CCPA) y saneamiento de datos antes de entrenar otros modelos.

La relevancia del modelo radica en su tamaño reducido (68,4 millones de parámetros, repositorio de 0,3 GB) y su arquitectura ModernBERT, que incorpora atención lineal y codificaciones posicionales rotatorias para manejar contextos largos con menor coste computacional que un transformer clásico. Esto lo hace apto para despliegue en CPU o GPU de consumo con latencia baja, algo deseable en tareas de preprocesado masivo de texto. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

El modelo está etiquetado únicamente para inglés y su licencia es "other", sin que la información proporcionada detalle los términos concretos. Con solo 12 descargas y 0 likes en el momento de la consulta, es un modelo muy reciente y de baja adopción, lo que implica que no hay evidencia comunitaria de su calidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención lineal y RoPE) |
| Parametros totales | 68.426.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta contextos largos, pero no se especifica la cifra para este fine-tuning) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a int8/fp16 posible vía tooling estándar, no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | other (términos no detallados en la información disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/ettin-encoder-68m, un encoder de la familia ModernBERT desarrollado por JHU CLSP. ModernBERT sustituye la atención cuadrática clásica por mecanismos de atención lineal y combina codificaciones posicionales rotatorias (RoPE) con capas de normalización y activaciones modernas, lo que permite procesar secuencias más largas con menor consumo de memoria. Sobre esta base, GrootVeil-tiny-en añade una cabeza de clasificación de tokens para etiquetado BIO de entidades PII y NER.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de las etiquetas, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del fine-tuning (por ejemplo, decodificación especulativa, destilación o aumentación de datos). La información disponible se limita a los metadatos del Hub: pipeline de token-classification, tarea PII/NER y modelo base.

## Capacidades

- Clasificación de tokens para detección de PII: etiquetado de entidades sensibles en texto inglés (nombres, direcciones, identificadores, etc., según el esquema de etiquetas no documentado).
- Reconocimiento de entidades nombradas (NER) en inglés.
- Procesamiento de texto a nivel de token con salida BIO (Begin, Inside, Outside) orientada a pipelines de anonimización.
- Adecuado para preprocesado por lotes gracias a su reducido tamaño (68M parámetros).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Anonimización previa a entrenamiento: el modelo etiqueta entidades PII en corpus de texto inglés antes de usarlos para entrenar otros modelos, reduciendo el riesgo de memorizar datos personales. Su tamaño de 68M permite procesar grandes volúmenes en CPU.
- Cumplimiento de GDPR/CCPA en pipelines de datos: integrado como paso de token-classification en un ETL, detecta y enmascara nombres, direcciones e identificadores antes de almacenar o compartir registros.
- Saneamiento de logs y tickets de soporte: clasifica tokens en registros de aplicaciones y conversaciones de atención al cliente para eliminar información personal antes de enviarlos a sistemas de analítica o a un LLM externo.
- Preprocesado para RAG: antes de indexar documentos en una base vectorial, el modelo detecta PII y permite redactarla, evitando que datos sensibles se recuperen en respuestas posteriores.
- Detección de entidades en textos legales o financieros: etiqueta nombres de personas y organizaciones en contratos o informes en inglés para tareas de extracción y revisión.
- Filtrado en datasets públicos: como clasificador ligero, marca documentos que contienen PII para excluirlos o revisarlos manualmente en la construcción de datasets abiertos.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPU de consumo, puede ejecutarse en el mismo host que el pipeline de ingesta sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,14 GB en fp32 (68,4M parámetros × 4 bytes); unos 0,07 GB en fp16 y unos 0,04 GB en int8, sin contar overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3060 funcionan sin problema, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de token-classification), vLLM no aplica (no es generativo), TGI no aplica; ONNX Runtime y llama.cpp no están documentados para este modelo. El despliegue natural es transformers o un servidor de inferencia de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GrootVeil-tiny-en | 68,4M | no disponible | PII/NER (token classification) | other | gated en HF |
| jhu-clsp/ettin-encoder-68m | 68M | no disponible | encoder base (fine-tunable) | no disponible | público en HF |
| Modelos NER tipo BERT-base (p. ej. dslim/bert-base-NER) | ~110M | 512 tokens | NER en inglés | MIT/Apache según variante | público en HF |

La comparación con alternativas de PII específicas no está disponible en la información proporcionada. Frente a un BERT-base NER, GrootVeil-tiny-en es más pequeño (68M frente a ~110M) y se apoya en ModernBERT, pero carece de benchmarks publicados que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos en inglés, puede tener sesgos de dominio y geográficos no evaluados.
- Riesgo de alucinación: bajo en sentido estricto (es un clasificador, no genera texto), pero puede producir falsos positivos y falsos negativos en la etiqueta de PII.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto efectiva no está documentada.
- Restricciones de licencia: licencia "other" sin términos detallados en la información disponible; es imprescindible revisar las condiciones antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Madurez: 12 descargas y 0 likes; sin benchmarks, sin model card detallada y sin validación comunitaria. No se recomienda para producción sin una evaluación propia sobre el dominio objetivo.
- Esquema de etiquetas no documentado: no se especifica el conjunto exacto de entidades PII que detecta, lo que dificulta su integración sin inspeccionar la configuración del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IDP0grootan/GrootVeil-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
