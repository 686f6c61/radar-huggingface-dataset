# flintglass/PrismRedact-Small-v2

## Resumen

PrismRedact-Small-v2 es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de datos personales (PII), información sanitaria protegida (PHI) y secretos técnicos (credenciales, cadenas de conexión, claves) en textos multilingües. Lo desarrolla Flintglass Labs como fine-tuning del modelo base jhu-clsp/mmBERT-small, un encoder moderno de la familia ModernBERT con aproximadamente 140 millones de parámetros. Su propósito es servir como capa de saneamiento previo en pipelines de agentes y RAG, donde el texto enviado a un LLM de terceros debe depurarse antes de salir del perímetro de la organización.

La relevancia del modelo reside en su orientación a producción: licencia Apache-2.0 sin datos de entrenamiento con restricciones no comerciales, soporte declarado de más de 1.800 idiomas (con evaluación explícita en ocho lenguas europeas), ventana de contexto de 8K tokens y pesos disponibles tanto en safetensors como en ONNX FP32 verificado. Frente a su versión anterior (v1), la v2 se ha endurecido contra distractores de tipo "lookalike" —cadenas que parecen PII pero no lo son—, reduciendo la tasa de falsos positivos sobre ese conjunto de 7,00% a 0,33%.

El modelo se posiciona como un redactor de borde ("edge") ultrarrápido: al ser un encoder de 140M, puede ejecutarse en CPU con latencias bajas, lo que lo hace apto para preprocesado en línea antes de invocar modelos generativos mucho más costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parametros totales | 140.651.161 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (8K) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Multilingüe (declara 1.800+ idiomas); evaluación explícita en en, de, fr, es, it, nl, pt, sv |
| Licencia | Apache-2.0 (modelo derivado; base mmBERT-small bajo MIT) |
| Formato de pesos | safetensors, ONNX (FP32 verificado) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT orientado a eficiencia en CPU. La tarea es token-classification (etiquetado BIO de entidades sensibles), no generación: el modelo emite etiquetas por token que el pipeline agrega en spans de PII, PHI o secretos. Con 140M de parámetros y contexto de 8K, está diseñado para procesar documentos largos completos en una sola pasada.

El entrenamiento combina varios corpus: flintglass/PrismRedact-Corpus, flintglass/PrismRedact-Hard-Corpus (sintético, Apache-2.0), gretelai/synthetic_pii_finance_multilingual (Apache-2.0) y nvidia/Nemotron-PII (CC BY 4.0, con obligación de atribución). La model card declara explícitamente que no se ha usado dato no comercial de ai4privacy. La innovación principal de la v2 es el endurecimiento contra distractores lookalike mediante el corpus Hard, que contiene cadenas que imitan PII pero no lo son. No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO (no aplicable a un encoder de etiquetado).

## Capacidades

- Detección y redacción de PII: nombres, correos, teléfonos, direcciones y documentos identificativos en texto multilingüe.
- Detección de PHI: información sanitaria protegida en documentos clínicos o financieros.
- Detección de secretos: credenciales embebidas en URLs, cadenas de conexión a bases de datos, claves de API y tokens.
- Etiquetado a nivel de token con agregación de spans (pipeline token-classification con aggregation_strategy).
- Procesamiento de documentos largos de hasta 8K tokens en una sola pasada.
- Ejecución en CPU y en ONNX, lo que permite despliegue de borde y preprocesado en línea.
- Multilingüe con evaluación explícita en ocho lenguas europeas (incluido el español).
- Resistencia a distractores lookalike (FPR de 0,33% en el conjunto Hard).
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un modelo de etiquetado.

## Casos de uso

- Saneamiento previo a LLM de terceros: antes de enviar un prompt a un proveedor externo, el modelo etiqueta y redacta PII y secretos en el texto, reduciendo la exposición de datos. Su ventana de 8K permite procesar el prompt completo sin truncar.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso de preprocesado en ETL, detecta y enmascara datos personales en logs y documentos antes de almacenarlos o compartirlos.
- Protección de secretos en repositorios y tickets: escanea issues, logs de CI/CD y mensajes de error en busca de credenciales y cadenas de conexión (evaluado en el benchmark DevSecrets con F1 de 96,45% y FPR de 0,0%).
- Preprocesado de documentación clínica: detecta PHI en informes y notas antes de que se procesen por modelos de resumen o se envíen a sistemas analíticos.
- Filtrado en agentes y RAG: como capa de guardia en el stack Prism, redacta el contexto recuperado antes de inyectarlo en el prompt del agente, evitando fugas de datos sensibles.
- Despliegue en borde o en CPU: al ser un encoder de 140M con ONNX, puede ejecutarse en servidores sin GPU o en dispositivos de borde, con latencia baja para redacción en tiempo real.
- Enmascaramiento multilingüe en atención al cliente: procesa conversaciones en varios idiomas europeos antes de su análisis o archivado.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjuntos de evaluación propios):

| Benchmark | Métrica | PrismRedact-Small-v2 | PrismRedact-Small (v1) |
|---|---|---|---|
| PrismRedact-Hard (919 docs, 3.314 distractores) | Token Redaction F1 | 98,52% | 90,19% |
| PrismRedact-Hard | Precision | 98,83% | 87,62% |
| PrismRedact-Hard | Recall | 98,22% | 92,92% |
| PrismRedact-Hard | Lookalike Distractor FPR | 0,33% (11/3.314) | 7,00% (232/3.314) |
| Nemotron | Span F1 | 97,63% | 97,86% |
| Gretel Multi | Span F1 (FPR) | 70,30% (14,9%) | 70,57% (15,6%) |
| DevSecrets | Span F1 (FPR) | 96,45% (0,0%) | 96,45% (0,0%) |
| LongDoc-8K | Span F1 | 90,53% | 91,02% |
| Media 4 benchmarks | Char F1 | 95,92% | 95,98% |

Advertencia del autor: el conjunto de test PrismRedact-Hard comparte el mismo pipeline de generación sintética que el split de entrenamiento (plantillas y dominios disjuntos, pero no es un benchmark OOD independiente con anotación humana). Los resultados deben interpretarse con esa cautela.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para 140M de parámetros; en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (T4, RTX 3060 en adelante) acelera el throughput.
- Cabe en GPU consumer: sí, en todas; también en CPU y dispositivos de borde.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime, endpoints compatibles del Hub. No se documentan despliegues en vLLM, llama.cpp ni Ollama (no aplicables a un encoder de etiquetado).
- Latencia y throughput: no se publican cifras concretas; el autor lo describe como el redactor PII de borde más rápido de su categoría, pero no aporta medidas numéricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| PrismRedact-Small-v2 | 140M | 8K | PII/PHI/secretos | Apache-2.0 | Este modelo |
| PrismRedact-Multilingual-v2 | 307M | no disponible | PII/PHI/secretos | Apache-2.0 (según repo) | Hermano mayor, más capacidad |
| PrismRedact-Large-v2 | 395M | no disponible | PII/PHI/secretos | Apache-2.0 (según repo) | Hermano mayor, más capacidad |
| jhu-clsp/mmBERT-small | 140M | no disponible | encoder base | MIT | Modelo base, no especializado en PII |

No se dispone de datos de benchmarks de terceros ni de comparaciones con redactores PII de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El benchmark principal (PrismRedact-Hard) es sintético y comparte pipeline de generación con el entrenamiento; no es una evaluación OOD independiente con datos humanos.
- El rendimiento en Gretel Multi es notablemente inferior (F1 de 70,30%) con FPR del 14,9%, lo que indica dificultad en ese dominio financiero multilingüe.
- Riesgo de alucinación de spans: como todo etiquetador, puede marcar falsos positivos o dejar pasar entidades no vistas; el FPR de 0,0% en DevSecrets no garantiza cobertura universal de secretos.
- Sesgos: no se documentan análisis de sesgo por idioma, género o grupo demográfico; la cobertura de 1.800 idiomas no está validada con benchmarks por lengua.
- Restricción de atribución: el entrenamiento incluye nvidia/Nemotron-PII bajo CC BY 4.0, por lo que la redistribución del modelo debe conservar la atribución a NVIDIA.
- Licencia Apache-2.0 para el fine-tuning, con la base mmBERT-small bajo MIT; el aviso MIT se conserva en LICENSE-mmBERT y NOTICE.
- No es un modelo generativo: no puede redactar texto de forma autónoma, solo etiquetar tokens; la redacción efectiva debe implementarla el pipeline.
- La fecha de creación del repositorio (2026-12-05) y la baja cifra de descargas (41) sugieren un modelo reciente con poca validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Small-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset PrismRedact-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset PrismRedact-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Hermano Multilingual-v2 (307M): https://huggingface.co/flintglass/PrismRedact-Multilingual-v2
- Hermano Large-v2 (395M): https://huggingface.co/flintglass/PrismRedact-Large-v2
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
