# innovius/shinrai-pii-m-v1.3

## Resumen

Shinrai PII-M v1.3 es un modelo de clasificación de tokens (token-classification) especializado en detección de información personal identificable (PII) en texto multilingüe. Lo desarrolla innovius y se construye sobre el modelo base jhu-clsp/mmBERT-base, un transformer encoder multilingüe de la familia ModernBERT. Con 307.632.515 parámetros, está diseñado para integrarse en pipelines de anonimización y pseudonimización de datos, un paso previo habitual en el cumplimiento del RGPD y en la preparación de datasets para entrenamiento de modelos.

El modelo cubre catorce idiomas (alemán, inglés, francés, español, italiano, polaco, portugués, ruso, ucraniano, turco, árabe, hebreo, japonés y coreano) y se distribuye en formatos ONNX y safetensors, lo que facilita su despliegue tanto en entornos de servidor como en inferencia optimizada. Su enfoque declarado combina detección de entidades nombradas con lo que el autor denomina "semantic-encryption", orientado a la sustitución controlada de datos sensibles.

Es relevante ahora porque la demanda de herramientas de privacidad ejecutables localmente crece con la adopción de LLM en producción: filtrar PII antes de enviar texto a un modelo externo o antes de almacenarlo reduce riesgo legal. La ficha se basa únicamente en los metadatos públicos de Hugging Face; la model card completa no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.632.515 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y safetensors) |
| Idiomas soportados | de, en, fr, es, it, pl, pt, ru, uk, tr, ar, he, ja, ko |
| Licencia | innovius-open-license-1.0 (categorizada como "other" en Hugging Face) |
| Formato de pesos | safetensors, ONNX |
| Tarea | token-classification (NER / detección de PII) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT desarrollado por el grupo JHU CLSP. ModernBERT introduce mejoras sobre el BERT clásico: atención con rotatory positional embeddings (RoPE), alternancia de capas con atención local y global, y un preentrenamiento sobre un volumen de datos mayor que el de modelos anteriores de su clase. Sobre esa base, innovius ha realizado un ajuste fino supervisado para etiquetado de tokens orientado a PII.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco habitual en un modelo de clasificación) ni detalles sobre la estrategia de anotación de entidades. Tampoco se documentan innovaciones técnicas específicas más allá de la base ModernBERT y la mención a "semantic-encryption" en las etiquetas del repositorio, cuyo funcionamiento no está descrito en los metadatos disponibles.

## Capacidades

- Detección de información personal identificable mediante etiquetado a nivel de token (nombres, direcciones, identificadores y otras categorías, según la taxonomía del modelo, no detallada en la información disponible).
- Clasificación de entidades nombradas (NER) multilingüe en catorce idiomas.
- Soporte para anonimización y pseudonimización como paso posterior a la detección.
- Inferencia en formato ONNX, adecuada para despliegues optimizados y entornos sin GPU.
- No se documenta soporte de tool calling, razonamiento multi-paso ni modo thinking: es un modelo discriminativo, no generativo.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Saneamiento de datos antes de entrenamiento: ejecutar el modelo sobre corpus multilingües para localizar y enmascarar PII antes de incorporarlos a pipelines de entrenamiento o a almacenes analíticos, reduciendo exposición legal.
- Cumplimiento del RGPD en ingesta de datos: integrar el clasificador como etapa de filtrado en un ETL para detectar datos personales en textos de clientes y decidir su tratamiento (borrado, seudonimización o retención justificada).
- Preprocesado previo a APIs de LLM: colocar el modelo delante de una llamada a un modelo generativo externo para sustituir PII por marcadores antes de enviar el texto, y restaurarla después en la respuesta.
- Anonimización de registros clínicos o legales: procesar documentación con nombres, direcciones y números de identificación en varios idiomas europeos, aprovechando la cobertura de de, fr, es, it, pl, pt y en.
- Enmascarado en herramientas de soporte al cliente: filtrar conversaciones multi-idioma antes de almacenarlas o de pasarlas a sistemas de analítica, con cobertura de árabe, hebreo, japonés y coreano además de las lenguas europeas.
- Despliegue en el borde o en CPU: gracias a los pesos ONNX y a un tamaño de 307 M de parámetros, puede ejecutarse en servidores sin GPU o en entornos con requisitos de latencia moderados para preprocesar flujos de texto.
- Construcción de datasets públicos: usar el modelo para auditar y limpiar corpus que vayan a publicarse, verificando que no se filtran datos personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6 GB solo para pesos (307 M de parámetros); en FP32, alrededor de 1,2 GB. Con overhead de activaciones y tokenizador, un presupuesto de 1-2 GB es suficiente.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- GPU de servidor recomendadas para alto throughput: A100, H100, L4 o T4; también funciona bien en CPU gracias al formato ONNX.
- Despliegue: ONNX Runtime, Transformers con pipeline de token-classification, y potencialmente servidores de inferencia compatibles con modelos encoder (por ejemplo, Text Embeddings Inference o endpoints personalizados). No se documenta soporte específico para vLLM o llama.cpp, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Shinrai PII-M v1.3 | 307,6 M | no disponible | 14 | innovius-open-license-1.0 | Acceso restringido; ONNX y safetensors |
| jhu-clsp/mmBERT-base (base) | no disponible en la información | no disponible | multilingüe | no disponible | Modelo base sin ajuste para PII |
| Microsoft Presidio (con modelos spaCy/Transformers) | variable | no disponible | variable según modelo | MIT (componentes) | Framework de anonimización, no un modelo único |
| Modelos NER multilingües tipo XLM-R base | ~278 M | 512 tokens típicamente | ~100 | MIT/Apache-2.0 según variante | Referencia común para NER; requiere ajuste para PII |

La comparación con alternativas concretas de detección de PII no puede completarse con los datos disponibles; las filas de referencia se incluyen solo como contexto de categoría y sus cifras no provienen de la información proporcionada para este modelo.

## Limitaciones y advertencias

- El acceso está restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de despliegues.
- La licencia innovius-open-license-1.0 no está detallada en la información disponible; es imprescindible revisar sus términos antes de cualquier uso comercial.
- No se documentan métricas de precisión, recall ni F1, por lo que no es posible evaluar su fiabilidad sin pruebas propias.
- La taxonomía de entidades PII no está descrita en los metadatos; hay que verificarla contra los requisitos del caso de uso.
- Riesgo de falsos negativos en categorías poco representadas o en dominios especializados (texto jurídico, médico, jerga), habitual en modelos NER ajustados.
- La cobertura de catorce idiomas no garantiza el mismo rendimiento en todos ellos; los idiomas con menos datos de entrenamiento suelen degradarse.
- No se dispone de información sobre sesgos demográficos o culturales del ajuste fino.
- Al ser un modelo discriminativo, no genera texto: cualquier flujo de anonimización requiere lógica adicional para la sustitución o pseudonimización.
- No se documenta la longitud máxima de secuencia soportada; conviene validarla empíricamente antes de procesar documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/innovius/shinrai-pii-m-v1.3
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Perfil del autor: https://huggingface.co/innovius
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
