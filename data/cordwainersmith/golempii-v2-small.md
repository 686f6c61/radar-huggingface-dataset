# CordwainerSmith/GolemPII-v2-small

## Resumen

GolemPII-v2-small es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales identificables (PII) en hebreo. Lo desarrolla CordwainerSmith y se presenta como la variante intermedia de la familia GolemPII v2, que incluye también GolemPII-v2-base (277M parámetros) y GolemPII-v2-tiny (45M). El modelo parte del encoder hebreo HalleluBERT_base y cuenta con 125.418.271 parámetros, lo que lo sitúa en el rango de los 125M, menos de la mitad del modelo principal y con la misma velocidad de inferencia.

La relevancia del modelo radica en su especialización: frente a los enfoques genéricos de anonimización, GolemPII-v2-small está entrenado con 15 etiquetas de PII y ajustado específicamente para distinguir nombres de personas de organizaciones y palabras comunes en prosa hebrea, un problema clásico de los NER multilingües en hebreo. Según el autor, es el mejor de los tres modelos en esa tarea concreta, y mantiene un rendimiento comparable al modelo base en texto empresarial.

El modelo se publica bajo licencia MIT, con pesos en safetensors, y está pensado para integrarse en pipelines de privacidad y cumplimiento normativo sobre textos en hebreo, tanto en prosa como en documentos empresariales (correos, tickets, logs, JSON). La model card remite a la del modelo base para la descripción completa de etiquetas, datos de entrenamiento y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa), basado en HalleluBERT_base |
| Parametros totales | 125.418.271 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana del encoder; la model card recomienda `stride=128` para textos mas largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER de PII, 15 etiquetas) |
| Tamano del repo | 0.5 GB |
| Modelo base | HalleluBERT/HalleluBERT_base |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa afinado para clasificación de tokens, construido sobre el checkpoint hebreo HalleluBERT_base. La cabeza de clasificación emite 15 etiquetas de PII, las mismas que el resto de la familia GolemPII v2. El autor indica que small comparte los mismos datos de entrenamiento que GolemPII-v2-base, aunque con un backbone de menor tamaño (125M frente a 277M), y que la descripción detallada de etiquetas, dataset y metodología de evaluación está en la model card del modelo base.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un modelo de clasificación de tokens). La evaluación se realizó una única vez tras el entrenamiento sobre la mitad `final` del benchmark REDACT PII en hebreo, y sobre el corpus NEMO, que según el autor no formó parte del entrenamiento. La model card incluye código de ejemplo con `pipeline` de transformers, `aggregation_strategy="simple"` y `stride=128` para gestionar textos de más de 512 tokens, además de una función auxiliar para limpiar puntuación en los bordes de los spans y fusionar entidades contiguas de la misma etiqueta.

## Capacidades

- Detección de entidades PII en hebreo con 15 etiquetas, incluyendo nombres de personas, organizaciones, direcciones, números de identidad, tarjetas, cuentas bancarias, correos, teléfonos, fechas e identificadores de pedido (según el ejemplo de la model card).
- Clasificación de tokens a nivel de carácter y de entidad, con estrategias de agregación (`simple`) para reconstruir spans.
- Procesamiento de textos largos mediante ventana deslizante con `stride=128` sobre la longitud máxima de 512 tokens.
- Distinción reforzada entre nombres de persona, organizaciones y palabras comunes en prosa hebrea, que es su punto fuerte declarado frente a base y tiny.
- Integración directa con el pipeline `token-classification` de Hugging Face Transformers.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado, no generativo.
- Capacidad multilingüe limitada al hebreo; no se declaran otros idiomas.

## Casos de uso

- Anonimización de correos y tickets de soporte en hebreo: el modelo detecta nombres, direcciones, teléfonos, correos y números de identidad en hilos de conversación, y permite sustituirlos por marcadores antes de almacenar o enviar el texto a terceros. Su ventana de 512 tokens con `stride` cubre la mayoría de tickets.
- Cumplimiento de privacidad en logs y JSON de producción: al etiquetar campos como `order_id`, importes, fechas de nacimiento o números de tarjeta, se puede construir un pipeline de redacción previo al envío a sistemas de observabilidad o analítica.
- Preprocesamiento para entrenamiento de modelos: redactar PII en corpus hebreos antes de usarlos para ajuste fino o evaluación, reduciendo el riesgo de memorización de datos personales.
- Enmascarado en bases de datos y exportaciones: aplicar el modelo sobre columnas de texto libre (notas, descripciones, comentarios) para detectar y sustituir entidades antes de compartir datasets con equipos externos.
- Moderación y revisión de contenido en plataformas: identificar datos personales publicados por usuarios en hebreo y advertir o redactar automáticamente.
- Análisis de documentos legales o médicos en hebreo: extraer y clasificar entidades sensibles para tareas de revisión, con la ventaja de su bajo coste computacional (125M parámetros) frente a modelos generativos.
- Despliegue en entornos con recursos limitados: al ser un encoder de 125M, puede ejecutarse en CPU con latencia aceptable para lotes pequeños, lo que facilita su uso en servicios internos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en la model card:

| Dataset | Metrica | Valor |
|---|---|---|
| REDACT PII Benchmark (hebreo, mitad held-out) | Precision (nivel caracter) | 0.890 |
| REDACT PII Benchmark (hebreo, mitad held-out) | Recall (nivel caracter) | 0.943 |
| REDACT PII Benchmark (hebreo, mitad held-out) | F1 (nivel caracter) | 0.916 |
| REDACT PII Benchmark (hebreo, mitad held-out) | Precision (nivel entidad) | 0.867 |
| REDACT PII Benchmark (hebreo, mitad held-out) | Recall (nivel entidad) | 0.974 |
| REDACT PII Benchmark (hebreo, mitad held-out) | F1 (nivel entidad) | 0.917 |
| NEMO corpus, nombres de persona | Precision | 0.928 |
| NEMO corpus, nombres de persona | Recall | 0.956 |
| NEMO corpus, nombres de persona | F1 | 0.942 |

El autor indica que estas cifras se obtuvieron una sola vez tras el entrenamiento sobre la mitad `final` de REDACT y sobre NEMO, que no se usó en entrenamiento. No se han publicado en la información disponible resultados comparativos con otros modelos de PII en hebreo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0.5 GB de pesos, más overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16 o bf16 el peso se reduce a unos 250 MB, aunque la información disponible no detalla cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; también A100/H100 para despliegues de alto throughput por lotes.
- Cabe en GPU consumer y en CPU: al ser un encoder de 125M, es viable en portátiles y entornos sin acelerador.
- Opciones de despliegue: pipeline `token-classification` de transformers, TGI (Text Generation Inference no aplica a clasificación, pero sí servidores de inferencia de transformers), ONNX Runtime y TorchScript para producción; llama.cpp/Ollama no son el cauce habitual para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que small tiene la misma velocidad que base y que tiny es aproximadamente cinco veces más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 declarado | Licencia | Enfoque |
|---|---|---|---|---|---|
| GolemPII-v2-small | 125M | 512 tokens | 0.916 (caracter) / 0.917 (entidad) en REDACT; 0.942 en NEMO (persona) | MIT | PII en hebreo, prosa |
| GolemPII-v2-base | 277M | 512 tokens | no disponible en esta ficha | MIT | PII en hebreo, texto empresarial mixto hebreo-inglés |
| GolemPII-v2-tiny | 45M | 512 tokens | no disponible en esta ficha | MIT | PII en hebreo, prioridad velocidad/tamaño |

El autor posiciona small como la mejor opción para prosa hebrea (mejor distinción persona/organización), base para texto empresarial mixto y tiny para entornos con requisitos estrictos de latencia o tamaño. No se dispone de comparativas con otros modelos de PII en hebreo ajenos a la familia GolemPII.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en hebreo; no debe usarse con otros idiomas sin validación previa.
- Ventana máxima de 512 tokens; para documentos largos es necesario trocear con `stride` y fusionar resultados, lo que puede introducir errores en los bordes de los spans.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Menor recall que el modelo base en números de identidad, tarjetas y cuentas bancarias en texto empresarial, según la propia model card; para esos casos el autor recomienda base.
- Riesgo de falsos positivos y negativos inherente a la clasificación de entidades; en producción conviene combinar con reglas (expresiones regulares para números de tarjeta, IBAN, etc.) y revisión humana en flujos sensibles.
- No se documentan en la información disponible sesgos específicos del modelo; al estar entrenado sobre corpus hebreos, puede heredar sesgos de esos datos (por ejemplo, en la distribución de nombres).
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar la licencia del modelo base HalleluBERT_base y de los datasets de entrenamiento antes de un despliegue comercial.
- No es un modelo generativo: no puede reescribir ni anonimizar texto por sí mismo, solo etiquetar spans; la sustitución o redacción debe implementarse en el pipeline.
- El ejemplo de la model card incluye campos como números de identidad y tarjetas; la precisión en esos dominios debe validarse con datos propios antes de confiar en el modelo para cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CordwainerSmith/GolemPII-v2-small
- Modelo base de la familia: https://huggingface.co/CordwainerSmith/GolemPII-v2-base
- Variante tiny: https://huggingface.co/CordwainerSmith/GolemPII-v2-tiny
- Demo en Spaces: https://huggingface.co/spaces/CordwainerSmith/GolemPII-v2-demo
- Blog del autor: https://liranbaba.dev/blog/agent-built-hebrew-pii-model/
- Repositorio GitHub: https://github.com/cordwainersmith/golempii
- Código de evaluación: https://huggingface.co/CordwainerSmith/GolemPII-v2-base/tree/main/evaluation
- Modelo base HalleluBERT: https://huggingface.co/HalleluBERT/HalleluBERT_base
- Benchmark REDACT PII: https://huggingface.co/datasets/guneeshv/REDACT-PII-Benchmark
- Corpus NEMO: https://huggingface.co/datasets/imvladikon/nemo_corpus
- Licencia: https://huggingface.co/CordwainerSmith/GolemPII-v2-small/blob/main/LICENSE
- Web del autor: https://liranbaba.dev
