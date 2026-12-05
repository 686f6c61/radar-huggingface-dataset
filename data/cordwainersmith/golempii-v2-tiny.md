# CordwainerSmith/GolemPII-v2-tiny

## Resumen

GolemPII-v2-tiny es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en hebreo. Lo desarrolla CordwainerSmith (Liran Baba) como la variante más pequeña de la familia GolemPII v2, que también incluye las versiones base (277M parámetros) y small (125M parámetros). El modelo parte de `dicta-il/dictabert-tiny`, un encoder BERT entrenado específicamente para hebreo, y se afina para etiquetar 15 categorías de PII.

El problema que resuelve es concreto: las organizaciones que procesan texto en hebreo (correos, tickets, logs, JSON) necesitan anonimizar datos personales antes de almacenarlos o enviarlos a terceros. Los detectores de PII comerciales suelen estar optimizados para inglés, y el hebreo presenta retos propios (escritura de derecha a izquierda, morfología rica, mezcla frecuente con caracteres latinos). GolemPII v2 cubre ese hueco con un modelo abierto y ligero.

La relevancia de esta variante tiny está en el coste: con 44,7 millones de parámetros y un repo de 0,2 GB, es aproximadamente cinco veces más rápida que el modelo base, a cambio de una precisión menor en texto empresarial. Está pensada para escenarios donde la latencia o el tamaño del despliegue pesan más que la exactitud máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (DictaBERT-tiny) |
| Parametros totales | 44.675.431 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana estándar BERT; el pipeline admite textos más largos con stride) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantización posible vía herramientas estándar) |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo BERT en su variante tiny, construido sobre `dicta-il/dictabert-tiny`, un checkpoint preentrenado en hebreo por Dicta. Sobre esa base se realiza un ajuste fino para token classification con 15 etiquetas de PII, empleando el mismo conjunto de datos de entrenamiento que el modelo base de la familia. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, y tampoco menciona el uso de RLHF o DPO (no aplica en un modelo discriminativo de este tipo).

La innovación principal no está en la arquitectura, sino en el enfoque de evaluación y en la familia de variantes: tres tamaños (base, small, tiny) entrenados sobre los mismos datos y con las mismas etiquetas, lo que permite elegir el compromiso entre precisión y velocidad. La evaluación se realizó sobre la mitad `final` del benchmark REDACT, puntuada una sola vez tras el entrenamiento, lo que reduce el riesgo de sobreajuste a las métricas reportadas.

## Capacidades

- Detección de PII en hebreo con 15 etiquetas (la model card remite a la del modelo base para el listado completo).
- Reconocimiento de entidades nombradas: nombres de persona, organizaciones, direcciones, correos, teléfonos.
- Identificación de números sensibles: documento de identidad, tarjetas de crédito, cuentas bancarias (IBAN), códigos postales.
- Detección de fechas y otros identificadores presentes en texto empresarial.
- Clasificación a nivel de token con agregación de entidades mediante `pipeline` de transformers y `aggregation_strategy="simple"`.
- Procesamiento de textos más largos que 512 tokens mediante `stride` en el pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente discriminativo.
- Capacidad multilingüe limitada: solo hebreo; el texto mixto hebreo-inglés se maneja mejor en la variante base según el autor.

## Casos de uso

- Anonimización previa a almacenamiento: el modelo etiqueta PII en correos y tickets antes de que se guarden en bases de datos, permitiendo sustituir o enmascarar los spans detectados. Adecuado por su bajo coste computacional en pipelines de alto volumen.
- Cumplimiento normativo (RGPD y equivalentes): integrado en un flujo de preprocesado que redacta datos personales de documentos en hebreo antes de exportarlos a terceros o a sistemas de análisis.
- Enmascarado en logs de aplicaciones: procesar líneas de log con `stride` para cubrir textos largos y eliminar identificadores (documento de identidad, tarjeta, IBAN) antes de enviarlos a un agregador de logs.
- Preprocesado para LLM: filtrar PII de prompts y contextos en hebreo antes de enviarlos a un modelo generativo, reduciendo la exposición de datos personales a servicios externos.
- Detección en tiempo real en formularios: validar o marcar campos de texto libre donde el usuario introduce datos sensibles, con latencia baja gracias a los 45M de parámetros.
- Moderación y auditoría de contenidos: revisar corpus de atención al cliente para localizar y clasificar datos personales con fines de auditoría interna.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o en GPUs de gama baja donde la variante base no cabría con el throughput requerido.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre la mitad `final` del benchmark REDACT PII para hebreo:

| Dataset | Metrica | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| REDACT PII Benchmark (hebreo, mitad held-out) | Caracter | 0,844 | 0,927 | 0,884 |
| REDACT PII Benchmark (hebreo, mitad held-out) | Entidad | 0,797 | 0,968 | 0,874 |
| NEMO corpus (nombres de persona) | Persona | 0,856 | 0,945 | 0,899 |

El recall es notablemente alto (0,968 a nivel de entidad), lo que indica una buena cobertura de PII a costa de una precisión menor (0,797). El autor advierte que la precisión es inferior a la del modelo base en texto empresarial.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (44,7M de parámetros, repo de 0,2 GB); menos de 500 MB en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: `transformers` con `pipeline` (token-classification), ONNX Runtime, o exportación a otros runtimes de inferencia. El uso de `stride` en el pipeline permite procesar textos largos.
- Latencia y throughput: el autor indica que es aproximadamente cinco veces más rápido que el modelo base (277M), aunque no publica cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 REDACT (entidad) | Licencia | Enfoque |
|---|---:|---|---:|---|---|
| GolemPII-v2-tiny (este) | 45M | 512 | 0,874 | CC BY 4.0 | Hebreo, velocidad |
| GolemPII-v2-small | 125M | 512 | no disponible en la informacion | CC BY 4.0 | Hebreo, prosa |
| GolemPII-v2-base | 277M | 512 | no disponible en la informacion (el autor indica mejor recall en texto empresarial) | CC BY 4.0 | Hebreo mixto con inglés |

Las tres variantes comparten etiquetas y datos de entrenamiento; la elección depende del compromiso entre velocidad y precisión. No se dispone de datos de benchmarks de modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Precisión inferior a la del modelo base en texto empresarial; el autor recomienda la variante base cuando la exactitud prima sobre la velocidad.
- Solo hebreo: no está entrenado para otros idiomas, y el texto mixto hebreo-inglés se maneja mejor en la variante base.
- Ventana de contexto de 512 tokens; los textos más largos requieren gestión de `stride` en el pipeline, con el coste asociado.
- Riesgo de falsos positivos por la precisión relativamente baja a nivel de entidad (0,797): conviene revisar los spans antes de aplicar redacciones irreversibles.
- Riesgo de falsos negativos en dominios no representados en el entrenamiento; el recall alto no garantiza cobertura total.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que revisar los términos de la licencia del modelo base (`dicta-il/dictabert-tiny`) para el despliegue.
- No es un modelo generativo: no puede explicar ni justificar sus detecciones, solo etiquetar tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CordwainerSmith/GolemPII-v2-tiny
- Modelo base de la familia: https://huggingface.co/CordwainerSmith/GolemPII-v2-base
- Variante small: https://huggingface.co/CordwainerSmith/GolemPII-v2-small
- Modelo base preentrenado: https://huggingface.co/dicta-il/dictabert-tiny
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CordwainerSmith/GolemPII-v2-demo
- Blog del autor: https://liranbaba.dev/blog/agent-built-hebrew-pii-model/
- Repositorio GitHub: https://github.com/cordwainersmith/golempii
- Código de evaluación: https://huggingface.co/CordwainerSmith/GolemPII-v2-base/tree/main/evaluation
- Benchmark REDACT PII: https://huggingface.co/datasets/guneeshv/REDACT-PII-Benchmark
- Corpus NEMO: https://huggingface.co/datasets/imvladikon/nemo_corpus
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
