# IDP0grootan/GrootVeil

## Resumen

GrootVeil es un modelo de clasificación de tokens (token-classification) basado en la arquitectura ModernBERT, desarrollado por el usuario IDP0grootan y publicado en Hugging Face bajo acceso restringido. Su propósito es la detección de información personal identificable (PII) y el reconocimiento de entidades nombradas (NER), orientado a flujos de anonimización y cumplimiento de privacidad. Con 307.558.693 parámetros reales confirmados en los safetensors, se sitúa en el rango de los modelos encoder de tamaño medio-grande, adecuado para despliegue en servidores con GPU de gama alta o incluso en CPU con cuantización.

El modelo declara soporte para inglés, alemán y árabe, lo que lo hace útil en escenarios multilingües de moderación de contenido y saneamiento de datos. La relevancia actual radica en la creciente demanda de herramientas automáticas de redacción de PII en pipelines de datos para entrenamiento de LLM, registros sanitarios, atención al cliente y cumplimiento del RGPD. No obstante, la información pública disponible es muy limitada: la model card no detalla el dataset de entrenamiento, los resultados de benchmarks ni las condiciones exactas de la licencia "other".

Al tratarse de un modelo gated, el acceso requiere aceptar condiciones en Hugging Face, lo que condiciona su evaluación y su uso en producción. Esta ficha recoge únicamente los datos verificables de la ficha de Hugging Face y marca como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 307.558.693 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), aleman (de), arabe (ar) |
| Licencia | other (requiere aceptar condiciones; acceso gated) |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER / deteccion de PII) |
| Tamano del repositorio | 1,3 GB |
| Descargas | 23 |
| Likes | 0 |
| Fecha de creacion | 2026-12-01 |
| Fecha de actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

GrootVeil emplea la arquitectura ModernBERT, una evolución del transformer encoder de BERT que incorpora mejoras como atención con rotación posicional (RoPE), activaciones GeGLU, normalización previa y capas de atención optimizadas para contextos largos. El modelo cuenta con 307.558.693 parámetros, lo que lo sitúa en la franja de los encoders de tamaño base-large, adecuado para tareas de etiquetado a nivel de token con requisitos moderados de cómputo.

No se ha publicado información sobre el dataset de entrenamiento, el número de tokens procesados, la composición lingüística del corpus ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. Tampoco se detalla si el modelo parte de un checkpoint ModernBERT preentrenado y se ha afinado para NER/PII, ni qué esquema de etiquetas (BIO, BILOU, etc.) utiliza. Toda esta información debe considerarse no disponible hasta que el autor la publique.

## Capacidades

- Detección de información personal identificable (PII) a nivel de token: nombres, direcciones, teléfonos, correos, identificadores, etc. (el conjunto exacto de etiquetas no está documentado).
- Reconocimiento de entidades nombradas (NER) en textos en inglés, alemán y árabe.
- Clasificación de tokens para tareas de anonimización y redacción previa a la publicación de datos.
- Soporte multilingüe limitado a los tres idiomas declarados (en, de, ar).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un encoder de clasificación, no un modelo generativo).
- No se ha documentado modo thinking, visión ni audio.

## Casos de uso

- Anonimización de registros sanitarios: el modelo puede etiquetar nombres de pacientes, fechas y números de historia clínica en textos en inglés y alemán antes de almacenarlos o compartirlos con terceros, reduciendo el riesgo de reidentificación.
- Saneamiento de datasets para entrenamiento de LLM: se puede ejecutar sobre corpus multilingües (en, de, ar) para detectar y enmascarar correos, teléfonos y direcciones antes de incorporarlos a un pipeline de preentrenamiento o ajuste fino.
- Cumplimiento del RGPD en atención al cliente: integrado como paso previo al envío de transcripciones a sistemas de analítica, permite redactar datos personales de conversaciones multi-turno y minimizar la exposición de datos en logs.
- Moderación de contenido en foros y comentarios: clasificación de tokens para detectar y ocultar identificadores personales publicados por usuarios en inglés y alemán, con un coste de inferencia bajo al ser un encoder.
- Procesamiento de documentos legales y contratos: extracción de entidades (nombres de partes, direcciones, identificadores fiscales) para sistemas de gestión documental, aprovechando la naturaleza token-level del modelo.
- Enmascaramiento en pipelines de CI/CD de datos: uso como etapa de preprocesado en trabajos batch que preparan datos para analítica o entrenamiento, con despliegue en servidores con GPU o CPU según el volumen.
- Investigación en privacidad y evaluación de sesgos: servir como línea base para comparar detectores de PII en los tres idiomas declarados, siempre que se obtenga acceso al checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (307,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, entre 2 y 3 GB según la longitud de secuencia.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB de pesos, con un total práctico de 1,5 a 2 GB.
- VRAM estimada en int8: en torno a 0,3 GB de pesos, con un total práctico inferior a 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); para lotes grandes o secuencias largas, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores, e incluso en iGPU con cuantización.
- Opciones de despliegue: Hugging Face Transformers (pipeline de token-classification), Text Embeddings Inference (TEI) para serving de encoders, ONNX Runtime y Optimum para exportación, y llama.cpp/Ollama no aplican al no ser un modelo generativo.
- Latencia y throughput: no disponibles; al ser un encoder de ~300 M de parámetros, se espera un throughput alto en GPU (cientos a miles de tokens por segundo), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|---|
| GrootVeil | 307,5 M | no disponible | NER / PII (token-classification) | en, de, ar | other (gated) | Restringido |
| BERT-base NER (p. ej. dslim/bert-base-NER) | 110 M | 512 | NER | en | MIT / Apache-2.0 (segun checkpoint) | Abierto |
| ModernBERT-base | 149 M | 8192 | Encoder general (fine-tuneable) | en (principalmente) | Apache-2.0 | Abierto |
| XLM-RoBERTa-base NER | 278 M | 512 | NER multilingue | 100 idiomas | MIT | Abierto |

La comparativa es orientativa: no se dispone de resultados de benchmarks de GrootVeil que permitan contrastar su calidad frente a estas alternativas. La principal diferencia es su carácter gated y su licencia "other", que limitan la reproducibilidad y el uso comercial sin revisión legal.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede retrasar la evaluación y complicar el despliegue automatizado.
- Licencia "other": no se especifican los términos exactos de uso comercial, redistribución ni modificación; es imprescindible revisar las condiciones antes de usarlo en producción.
- Ausencia de model card detallada: no se documentan el dataset de entrenamiento, el esquema de etiquetas, los benchmarks ni las limitaciones conocidas, lo que dificulta estimar su fiabilidad.
- Riesgo de alucinación y falsos positivos/negativos en la detección de PII: al no haber métricas publicadas, no se puede garantizar una tasa de error aceptable en dominios sensibles (sanitario, legal, financiero).
- Cobertura lingüística limitada a inglés, alemán y árabe; no se declara soporte para castellano, lo que descarta su uso directo en textos en español.
- Sesgos potenciales desconocidos: al no publicarse la composición del corpus, no se puede evaluar el sesgo demográfico o geográfico en la detección de entidades.
- Longitud de contexto no documentada: se desconoce si hereda la ventana extendida de ModernBERT (hasta 8192 tokens) o si se ha recortado durante el ajuste fino.
- Popularidad muy baja (23 descargas, 0 likes) y un único autor: no hay evidencia de comunidad, mantenimiento ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/IDP0grootan/GrootVeil
- Repositorio de ModernBERT (referencia de arquitectura): https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Documentación de token-classification en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
- Text Embeddings Inference (serving de encoders): https://github.com/huggingface/text-embeddings-inference
