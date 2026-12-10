# arthrod/v1-deberta_large-token_level-1-7

## Resumen

v1-deberta_large-token_level-1-7 es un modelo de reconocimiento de entidades nombradas (NER) especializado en detección de información personal identificable (PII) en textos en portugués de Brasil, desarrollado por el usuario arthrod. Se trata de un ajuste fino (fine-tune) del modelo knowledgator/gliner-pii-large-v1.0, que a su vez se basa en DeBERTa-v3-large con la arquitectura token-level de GLiNER. El modelo se entrenó sobre aproximadamente 1,03 millones de ejemplos sintéticos de PII generados internamente durante una sesión documentada en febrero de 2026.

El modelo resuelve el problema de identificar y clasificar datos personales sensibles (nombres, direcciones, documentos, teléfonos, correos, etc.) en textos en portugués brasileño, una tarea crítica para el cumplimiento de normativas de privacidad como la LGPD brasileña y el RGPD europeo. Frente a su modelo base, mejora notablemente el rendimiento en el conjunto canónico de 23 etiquetas PT-BR (F1 de 0,459 a 0,730), aunque pierde terreno en conjuntos de NER general y multilingüe.

Es relevante como referencia histórica y por su DOI (10.57967/hf/8522), pero el propio autor lo marca explícitamente como "legacy" y recomienda modelos posteriores de su suite para uso en producción. El entrenamiento se detuvo manualmente en el paso 8.000 de los 15.000 previstos (1,44 épocas), por lo que se trata de un checkpoint intermedio, no de un modelo final optimizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large con cabeza GLiNER token-level (token classification) |
| Parametros totales | no disponible (DeBERTa-v3-large tiene ~435M en el encoder; el total del modelo GLiNER no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos PyTorch y ONNX; no se listan cuantizaciones GGUF) |
| Idiomas soportados | Portugués de Brasil (pt-BR) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX (tamaño del repo: 31,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER aplicada a un encoder DeBERTa-v3-large. GLiNER es un enfoque de NER de tipo "zero-shot" que combina un encoder de texto con representaciones de etiquetas (label embeddings), permitiendo detectar entidades definidas en tiempo de inferencia sin necesidad de reclasificar. En esta variante "token-level", la clasificación se realiza a nivel de token, lo que facilita la extracción de spans exactos. El modelo base es knowledgator/gliner-pii-large-v1.0, ya especializado en PII.

El ajuste fino se realizó sobre aproximadamente 1,03 millones de ejemplos sintéticos de PII generados internamente, en una sesión documentada del 24 de febrero de 2026 (run `gliner-pii-large-full-v1`, configuración `vanilla_f`). El entrenamiento se detuvo manualmente en el paso 8.000 de los 15.000 planificados, lo que equivale a 1,44 épocas. No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO u otras innovaciones adicionales más allá del ajuste supervisado estándar de token classification. El repositorio se publicó originalmente como `arthrod/gliner-pii-large-full-v1`, URL que redirige al actual.

## Capacidades

- Detección de PII en textos en portugués de Brasil: identificación de entidades personales como nombres, direcciones, documentos, teléfonos, correos electrónicos y otras categorías del conjunto canónico de 23 etiquetas.
- Clasificación de entidades a nivel de token con extracción de spans exactos (exact span + label).
- NER zero-shot mediante etiquetas definidas en inferencia, gracias a la arquitectura GLiNER.
- Soporte bilingüe limitado: portugués de Brasil e inglés (según los tags del modelo).
- Capacidad de umbral de confianza configurable (los benchmarks usan threshold 0,5).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente de token classification.
- No se documenta modo "thinking" ni etiquetas think; no aplica a este tipo de modelo.

## Casos de uso

- Anonimización y redacción de documentos: el modelo detecta spans de PII en textos en portugués de Brasil para que un pipeline posterior los enmascare o elimine antes de almacenar o compartir documentos, apoyándose en su recall relativamente alto (0,857 en el conjunto canónico).
- Cumplimiento de LGPD en atención al cliente: integración en el preprocesado de conversaciones y tickets para identificar datos personales antes de que se registren en sistemas o se envíen a terceros.
- Filtrado de datos en pipelines de entrenamiento: detección de PII en corpus en portugués antes de usarlos para entrenar otros modelos, reduciendo el riesgo de memorización de datos personales.
- Enriquecimiento de registros con etiquetado de entidades: extracción estructurada de campos (nombre, documento, dirección) a partir de texto libre para alimentar bases de datos o formularios.
- Auditoría de textos legales o sanitarios: revisión de documentos que contienen datos sensibles para verificar su correcta seudonimización antes de su publicación o archivo.
- Prototipado e investigación en NER de PII: al ser un checkpoint legacy con métricas publicadas y DOI, sirve como referencia reproducible para comparar enfoques de detección de PII en portugués, aunque para producción el autor recomienda modelos más recientes de su suite.
- Despliegue en entornos con requisitos de formato ONNX: al incluir pesos ONNX, puede integrarse en runtimes de inferencia sin PyTorch, útil en servicios de moderación o preprocesado de bajo nivel.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente), tarea token-classification con exact span + label y threshold 0,5:

| Conjunto de evaluación | Muestras | Precision | Recall | F1 |
|---|---|---|---|---|
| gliner_canonical_ptbr_pii_v1 (23 etiquetas PT-BR) | 5.000 | 0,6358 | 0,857 | 0,730 |
| ptbr_pii_val_19k | 19.164 | 0,4184 | 0,3534 | 0,3831 |
| nvidia/Nemotron-PII | 5.000 | 0,6555 | 0,6008 | 0,6269 |
| synthetic-pii-ner-mistral-v1 | 5.000 | 0,2895 | 0,2147 | 0,2465 |

Según la model card, en el conjunto canónico PT-BR el F1 sube de 0,459 (modelo base knowledgator) a 0,730, y en Nemotron-PII de 0,581 a 0,627. El modelo pierde rendimiento en conjuntos de NER general y multilingüe respecto al base. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un encoder DeBERTa-v3-large (~435M parámetros) más la cabeza GLiNER, la inferencia en FP32 requiere del orden de 2-4 GB, y en FP16 aproximadamente la mitad. El tamaño del repo (31,7 GB) incluye múltiples checkpoints y formatos, no el peso de un único modelo en memoria.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; A100, H100 o RTX 4090 sobran para este tamaño. Una GPU consumer como RTX 3060 o superior debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs consumer modernas con 8 GB o más, aunque el dato exacto no está confirmado en la información disponible.
- Opciones de despliegue: la librería indicada es GLiNER; al incluir pesos ONNX, puede desplegarse con ONNX Runtime. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos generativos, no a este encoder de clasificación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (canónico PT-BR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v1-deberta_large-token_level-1-7 (este) | DeBERTa-v3-large (~435M encoder) | no disponible | 0,730 | Apache 2.0 | Hugging Face (legacy) |
| knowledgator/gliner-pii-large-v1.0 (base) | DeBERTa-v3-large | no disponible | 0,459 | no disponible en la información | Hugging Face |
| arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1 | mmBERT-small | no disponible | no disponible en la información | no disponible en la información | Hugging Face (recomendado por el autor) |
| arthrod/gliner-opf-ptbr-pii-v1 | no disponible | no disponible | no disponible en la información | no disponible en la información | Hugging Face (suite actual) |

El autor indica que los dos modelos de su suite actual son la opción recomendada para detección de PII en PT-BR, con resultados publicados en el dataset de benchmark arthrod/gliner-opf-ptbr-pii-bench-v1. Los datos concretos de esos modelos no se detallan en la información disponible.

## Limitaciones y advertencias

- Modelo marcado como legacy por el propio autor: recomienda no usarlo en producción y migrar a arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1 o arthrod/gliner-opf-ptbr-pii-v1.
- Checkpoint intermedio: el entrenamiento se detuvo en el paso 8.000 de 15.000 (1,44 épocas), por lo que no es un modelo completamente convergido.
- Rendimiento irregular: el F1 cae a 0,383 en ptbr_pii_val_19k y a 0,247 en synthetic-pii-ner-mistral-v1, lo que indica poca generalización fuera del conjunto canónico.
- Precisión moderada (0,636 en el canónico): genera falsos positivos que pueden provocar sobreanonimización en pipelines de redacción.
- Pérdida de rendimiento en NER general y multilingüe respecto al modelo base, según la propia model card.
- Entrenado principalmente con datos sintéticos: puede no reflejar la distribución real de PII en textos de producción.
- Idiomas limitados a portugués de Brasil e inglés; no se garantiza comportamiento en otras variantes del portugués.
- Riesgo de sesgos y alucinaciones no documentado en la información disponible; al ser un modelo de clasificación, el riesgo principal es de falsos positivos y negativos, no de generación.
- Licencia Apache 2.0 permite uso comercial, pero el estado legacy y el rendimiento limitado desaconsejan su uso en producción sin evaluación adicional.
- El sufijo "1-7" del nombre no está explicado en el repositorio, lo que dificulta la trazabilidad de la versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/v1-deberta_large-token_level-1-7
- DOI: https://doi.org/10.57967/hf/8522
- Modelo base: https://huggingface.co/knowledgator/gliner-pii-large-v1.0
- Modelo recomendado actual (mmBERT-small): https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Fine-tune OpenAI Privacy Filter: https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Benchmark de la suite actual: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Dataset de revisión comparativa: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- Demo interactiva: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
- Registro del experimento: https://huggingface.co/arthrod/attempt_vanilla
- Modelos Ettin de la suite: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1 y https://huggingface.co/arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1
- Modelo legacy relacionado (mDeBERTa-base): https://huggingface.co/arthrod/c3750-mdeberta_base-vanilla-1-2
- Modelo legacy relacionado (DeBERTa-base): https://huggingface.co/arthrod/c5k-deberta_base-token_level-1-2
- Modelo legacy relacionado (Ettin-68M LoRA): https://huggingface.co/arthrod/v0-ettin68m-token_level-0-3
