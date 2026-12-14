# IDP0grootan/GrootVeil-tiny-ar

## Resumen

GrootVeil-tiny-ar es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) y reconocimiento de entidades nombradas (NER) en árabe. Lo desarrolla el usuario IDP0grootan y se distribuye a través de Hugging Face bajo acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo. El modelo parte de un ajuste fino sobre Waqf-AI/arabic-modernbert-unified, una base ModernBERT adaptada al árabe.

Con aproximadamente 32,7 millones de parámetros, se sitúa en la categoría de modelos "tiny", pensados para tareas de etiquetado secuencial con baja latencia y bajo coste computacional. Su propósito es servir como componente de anonimización y filtrado de datos sensibles en pipelines que procesan texto en árabe: detección de nombres, teléfonos, correos, identificadores y otras entidades que deben enmascararse antes de almacenar o compartir contenido.

La relevancia actual del modelo radica en la escasez de herramientas específicas para PII en árabe frente al ecosistema inglés, y en la elección de una arquitectura ModernBERT, que incorpora atención con rotación posicional y ventanas locales para manejar contextos más largos que BERT clásico con un coste menor. No obstante, la información pública disponible es muy limitada: no hay model card detallada, ni métricas, ni documentación sobre el conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base Waqf-AI/arabic-modernbert-unified) |
| Parametros totales | 32.756.389 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta hasta 8192 tokens en su configuración original; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a int8/fp16 posible vía herramientas estándar) |
| Idiomas soportados | árabe (ar) |
| Licencia | other (licencia no estándar; requiere revisión del texto en el repositorio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, la arquitectura presentada por Answer.AI y LightOn en 2024, que moderniza el BERT clásico con rotación posicional (RoPE), atención alternada global/local, activaciones GeGLU y normalización previa. El checkpoint base, Waqf-AI/arabic-modernbert-unified, es una adaptación al árabe de esa arquitectura, orientada a tareas de comprensión y etiquetado. Sobre esa base, GrootVeil-tiny-ar aplica un ajuste fino para token classification con cabecera de clasificación por token, con etiquetas orientadas a PII y NER.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (irrelevante en un encoder de clasificación) ni técnicas de aumento de datos. Tampoco se documentan hiperparámetros, precisión mixta ni estrategia de congelación de capas. La única señal estructural es el tamaño de 32,7 millones de parámetros, coherente con un ModernBERT "tiny" (frente a los ~149M de ModernBERT-base), lo que sugiere un recorte de capas y dimensión oculta respecto al modelo original.

## Capacidades

- Clasificación de tokens a nivel de secuencia para etiquetado de entidades (NER) en árabe.
- Detección de información personal identificable (PII): nombres, direcciones, teléfonos, correos y otros identificadores, según el esquema de etiquetas del ajuste (no documentado).
- Salida compatible con el pipeline `token-classification` de Transformers.
- Procesamiento monolingüe en árabe; no se declaran capacidades multilingües.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder discriminativo.
- No dispone de modo thinking, visión ni audio.
- Adecuado para integrarse como paso previo de anonimización o filtrado en pipelines de datos.

## Casos de uso

- Anonimización de registros sanitarios en árabe: el modelo etiqueta nombres de pacientes, identificadores y contactos para sustituirlos por marcadores antes de almacenar o compartir historiales, reduciendo el riesgo de reidentificación.
- Cumplimiento de protección de datos en atención al cliente: procesar transcripciones de chats y correos en árabe para enmascarar PII antes de enviarlas a sistemas de analítica o a terceros.
- Filtrado de datasets de entrenamiento: recorrer corpus árabes y eliminar o etiquetar documentos con datos personales, evitando que información sensible entre en el preentrenamiento de modelos generativos.
- Redacción de documentos legales: detectar nombres de personas físicas y datos de contacto en contratos y expedientes para generar versiones públicas o compartidas con terceros.
- Moderación y revisión de contenido en foros: identificar datos personales publicados por usuarios y activar avisos o ediciones automáticas.
- Preprocesado para búsqueda empresarial: etiquetar entidades en documentos internos árabes para construir índices que permitan búsquedas por persona u organización sin exponer el texto original.
- Investigación en NLP árabe: servir como baseline ligero para experimentos de NER y PII en árabe, dado su reducido tamaño y su coste de inferencia bajo en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (32,7M de parámetros, ~131 MB de pesos), y del orden de 65-130 MB en fp16/int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve; una T4, L4 o RTX 3060 es más que suficiente. En A100/H100 el modelo queda infrautilizado.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, `optimum`/ONNX Runtime, `text-embeddings-inference` no aplica (no es embedding), y exportación a ONNX o GGUF vía conversión manual (no hay GGUF oficial).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera procesamiento de cientos a miles de tokens por segundo en GPU y decenas en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GrootVeil-tiny-ar | 32,7M | no disponible | NER/PII en árabe | other (gated) | Hugging Face, acceso restringido |
| Waqf-AI/arabic-modernbert-unified | no disponible | no disponible | Base encoder árabe | no disponible | Hugging Face |
| CAMeL-BERT / AraBERT | ~110M-136M | 512 | NER y comprensión en árabe | MIT/Apache según variante | Hugging Face |
| XLM-RoBERTa-base | 278M | 512 | Multilingüe, NER | MIT | Hugging Face |

La comparación cuantitativa de rendimiento no es posible: no hay métricas publicadas para GrootVeil-tiny-ar ni para su base. Frente a AraBERT o XLM-R, el modelo es entre 3 y 8 veces más pequeño, lo que reduce coste de despliegue a cambio de una capacidad de representación presumiblemente menor; sin evaluación, no puede afirmarse la magnitud de esa diferencia.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan etiquetas, datos de entrenamiento, métricas ni sesgos, lo que impide una evaluación rigurosa antes de producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; la licencia "other" debe revisarse para uso comercial.
- Riesgo de alucinación de entidades: como todo clasificador, puede etiquetar falsos positivos (nombres comunes tratados como PII) y falsos negativos (PII no detectada), con impacto directo en la eficacia de la anonimización.
- Sesgos potenciales derivados del corpus árabe de entrenamiento: posible peor rendimiento en dialectos, árabe magrebí o texto con code-switching, aunque no hay datos que lo confirmen.
- Cobertura limitada al árabe; no debe usarse con otros idiomas.
- Contexto real de trabajo no confirmado: aunque ModernBERT admite ventanas largas, el ajuste puede haberse realizado con longitudes menores; conviene validar con textos largos.
- Sin soporte de generación: no es un modelo de chat ni de razonamiento; usarlo fuera de token classification no es válido.
- Popularidad nula (0 descargas, 0 likes) y fecha de creación futura en los metadatos: señales de un repositorio recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/IDP0grootan/GrootVeil-tiny-ar
- Modelo base: https://huggingface.co/Waqf-AI/arabic-modernbert-unified
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Repositorio ModernBERT (Answer.AI): https://github.com/AnswerDotAI/ModernBERT
- Documentación de token classification en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
