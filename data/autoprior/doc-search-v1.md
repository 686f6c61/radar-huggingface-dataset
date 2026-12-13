# Autoprior/doc-search-v1

## Resumen

Autoprior/doc-search-v1 es un modelo encoder compacto de clasificación documental y extracción de evidencia, desarrollado por la organización Autoprior. Se construye mediante fine-tuning de answerdotai/ModernBERT-large (28 capas, dimensión oculta 1024, 16 cabezas de atención, contexto de 2048 tokens) y está diseñado para el triaje estructurado de documentos legislativos y administrativos: legislación federal, informes de apropiaciones del Congreso, avisos de contratación de SAM.gov, entradas del Federal Register y convocatorias de financiación de NSF/NIH.

El modelo resuelve un problema de coste y latencia: en lugar de enviar miles de secciones legislativas a APIs de LLM frontera, realiza en una sola pasada de encoder una clasificación estructurada de cinco cabezas más la señalización de evidencia a nivel de frase, ejecutándose localmente en un portátil Apple Silicon. La arquitectura combina un backbone híbrido de atención local/global con cabezas MLP en cascada condicionadas por acción y un puntero de evidencia basado en prefix-sum.

Con 394.781.696 parámetros y licencia Apache 2.0, es relevante para pipelines de retrieval y triaje documental que requieren inferencia offline, determinista y de baja latencia. El autor reporta una mejora del +68,4% en la puntuación compuesta de selección sobre Frozen Test y paridad exacta de decisiones en FP16 sobre Apple MPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large), atención local/global híbrida, con cabezas MLP en cascada y puntero de evidencia por prefix-sum |
| Parametros totales | 394.781.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor reporta FP16 en Apple MPS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es ModernBERT-large: 28 capas, hidden_size 1024, intermediate_size 2624, 16 cabezas de atención, atención local de 128 tokens con atención global cada 3 capas, global_rope_theta 160.000 y longitud máxima de 2048 tokens. El pooling documental (`cls_mean`, 2048-d) calcula la media enmascarada de tokens mediante una única reducción `torch.bmm(mask, hidden) / count` sin materializar copia enmascarada, la concatena con el token [CLS] y aplica LayerNorm(2048) más Dropout(0.1).

Sobre ese vector se montan cabezas MLP en cascada condicionadas por acción: la etapa 1 predice la acción primaria de triaje (5 clases) con un MLP 2048 → 512 → GELU → 5; la etapa 2 concatena los logits de acción al vector normalizado (2053-d) para condicionar las cuatro cabezas restantes (mechanism, urgency, entity, lane), evitando combinaciones contradictorias entre acción y metadatos. La extracción de evidencia usa un puntero de frases O(1) en FP32: suma acumulada sobre la secuencia para obtener medias de span sin máscaras por frase, y puntuación con características de interacción [sentence_mean, cls, sentence_mean ⊙ cls] (3072 → 1024 → GELU → 1). La calibración incluye temperature scaling post-hoc (T = 1.5) y offsets de log-prior por clase ajustados solo en dev (n=1.258, best_epoch=3). No se detalla en la información disponible el volumen ni la composición exacta del dataset de entrenamiento, ni si hubo RLHF/DPO.

## Capacidades

- Clasificación documental multi-cabeza: acción primaria de triaje (5 clases) más cuatro cabezas downstream (mechanism, urgency, entity, lane).
- Extracción de evidencia a nivel de frase: devuelve las frases textuales salientes que justifican la clasificación.
- Clasificación multi-etiqueta con umbrales calibrados independientes por etiqueta.
- Procesamiento de documentos largos hasta 2048 tokens por sección.
- Inferencia offline local en Apple Silicon con paridad exacta FP16 en MPS.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio).

## Casos de uso

- Triaje de legislación federal: clasificar secciones de proyectos de ley por acción, urgencia y entidad afectada antes de derivarlas a revisión humana, aprovechando el contexto de 2048 tokens por sección.
- Monitorización de avisos de contratación (SAM.gov): detectar oportunidades relevantes y extraer la frase concreta que justifica la relevancia, con inferencia local sin coste por token.
- Seguimiento de convocatorias NSF/NIH: filtrar feeds de financiación por lane y entidad, reduciendo el volumen que llega a analistas.
- Procesamiento de informes de apropiaciones del Congreso: extraer mecanismos y entidades de secciones presupuestarias para construir índices estructurados.
- Clasificación de entradas del Federal Register: asignar etiquetas multi-etiqueta calibradas y señalar evidencia verificable para auditoría.
- Pipelines de retrieval documental: usar las salidas estructuradas y los spans de evidencia como capa de filtrado previa a un LLM generativo, reduciendo coste de API.
- Despliegue en portátil para analistas: ejecución offline en Apple Silicon con latencia reportada de 452 ms/sección.

## Benchmarks y rendimiento

El autor reporta una puntuación compuesta de selección (selection_score) sobre splits bloqueados. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Split | Secciones (n) | Baseline inicial | Iteración previa | v1.0 | Ganancia relativa |
|---|---|---|---|---|---|
| Holdout | 374 | no disponible | 1.2447 | 1.8486 | +48,5% vs. previa |
| Frozen Test | 453 | 1.2390 | 1.6760 | 2.0870 | +68,4% vs. baseline |
| Frozen Gold | 100 | 1.5600 | 2.1490 | 2.6410 | +69,3% vs. baseline |

Métricas por cabeza en Frozen Gold (n=100): Macro 0.6040, Outreach 0.8750, Mandate 0.8205, Pitch 0.6154. El resto de valores por cabeza no está disponible en la información proporcionada. El autor reporta paridad exacta de decisiones en FP16 sobre Apple MPS (0 decisiones cambiadas, delta de selection_score = 0.0000) con una aceleración de 1,53× y 452 ms/sección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 394,8 M de parámetros, en FP16 los pesos ocupan aproximadamente 0,79 GB, y en FP32 unos 1,58 GB, a lo que hay que sumar activaciones para contexto de 2048 tokens.
- GPU recomendadas: el autor valida Apple Silicon con MPS en FP16; por tamaño, cabe en GPUs consumer (RTX 4090, RTX 3090, RTX 4060 Ti) y en A100/H100 sin problema.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no se documentan explícitamente; al ser un encoder con safetensors es compatible con librerías estándar de transformers, y el autor menciona inferencia local en Apple Silicon.
- Latencia y throughput: 452 ms/sección reportados en Apple MPS FP16 con aceleración de 1,53× respecto a la configuración de referencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para enfrentar este modelo con alternativas de la misma categoría. Como referencia estructural, el modelo base ModernBERT-large (answerdotai) es el punto de partida del fine-tuning y comparte arquitectura y contexto de 2048 tokens. No se dispone de datos de rendimiento de terceros para una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Autoprior/doc-search-v1 | 394,8 M | 2048 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-large (base) | no disponible en la información | 2048 | no disponible en la información | Hugging Face |
| Alternativas de clasificación documental | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en dominios legislativos y administrativos estadounidenses (legislación federal, SAM.gov, Federal Register, NSF/NIH); su rendimiento fuera de esos dominios no está documentado.
- No se documentan los idiomas soportados; no hay evidencia de capacidades multilingües.
- Contexto limitado a 2048 tokens por sección, lo que obliga a segmentar documentos largos.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos o negativos en clasificación y en la selección de frases de evidencia; los umbrales están calibrados sobre dev y pueden no transferir a otras distribuciones.
- Las métricas reportadas son del propio autor y sobre splits propios; no hay validación independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ModernBERT-large.
- El modelo no genera texto libre ni soporta tool calling; no debe emplearse como sustituto de un LLM generativo.
- Solo 19 descargas y 0 likes en el momento de la ficha: ecosistema de validación muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Autoprior/doc-search-v1
- Organización Autoprior: https://huggingface.co/Autoprior
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
