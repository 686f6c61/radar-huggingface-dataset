# mkvpczyk/prompt-injection-xlm-roberta-en-only

## Resumen

`mkvpczyk/prompt-injection-xlm-roberta-en-only` es un modelo de clasificación de texto basado en la arquitectura XLM-RoBERTa, publicado en Hugging Face por el usuario `mkvpczyk`. Su nombre indica que está orientado a la detección de inyección de prompt (prompt injection), un problema de seguridad cada vez más relevante en aplicaciones que integran modelos de lenguaje con herramientas externas y datos no confiables. El sufijo "en-only" sugiere que el ajuste se ha realizado únicamente con datos en inglés.

El modelo cuenta con 278.045.186 parámetros y un tamaño de repositorio de 1,1 GB, lo que es coherente con un encoder XLM-RoBERTa de tamaño base (278M parámetros en precisión completa). Se distribuye en formato safetensors y es compatible con la librería `transformers` y con `text-embeddings-inference`. La model card está generada automáticamente y no contiene información sustantiva sobre datos de entrenamiento, licencia, idiomas ni evaluación.

La relevancia de este modelo radica en su caso de uso: clasificar entradas de usuario o contenido recuperado para detectar intentos de inyección de prompt antes de que lleguen a un LLM. Sin embargo, la ausencia de documentación, benchmarks y licencia explícita limita seriamente su adopción en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, text-classification) |
| Parametros totales | 278.045.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre indica "en-only") |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a XLM-RoBERTa, un encoder transformer multilingüe preentrenado con masked language modeling sobre datos de Common Crawl en 100 idiomas (Conneau et al., 2019). El modelo tiene 278M parámetros, lo que coincide con la variante base de XLM-RoBERTa. Al tratarse de un modelo de clasificación de texto, se espera una cabeza de clasificación binaria o multiclase sobre la representación del token `[CLS]`, aunque la model card no lo confirma.

No hay información disponible sobre el procedimiento de ajuste fino: no se especifican el dataset utilizado, el número de ejemplos, la composición de las clases (prompts maliciosos frente a benignos), la estrategia de entrenamiento (fine-tuning completo, LoRA, etc.) ni si hubo aumentación de datos. Tampoco se documenta ninguna innovación técnica destacable. El nombre "en-only" sugiere que el ajuste se realizó con datos en inglés, pero no se aporta evidencia ni detalle.

## Capacidades

- Clasificación de texto para detección de inyección de prompt (según el nombre del modelo).
- Salida típica de un modelo de clasificación: etiquetas y puntuaciones de confianza por clase.
- Compatible con el pipeline `text-classification` de `transformers`.
- Compatible con `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Capacidades multilingües: no confirmadas; el nombre indica uso exclusivo en inglés.
- No se documenta ningún modo especial (thinking mode, visión, audio, etc.).

## Casos de uso

- Filtrado de entradas de usuario en aplicaciones con LLM: el modelo puede clasificar el mensaje del usuario antes de enviarlo al modelo generativo y bloquear o marcar aquellos con indicios de inyección de prompt. Es adecuado por su tamaño reducido (278M parámetros) y su baja latencia esperada como encoder.
- Protección de pipelines RAG: clasificar fragmentos recuperados de documentos externos para detectar contenido que intente manipular las instrucciones del sistema antes de incluirlo en el contexto del LLM.
- Moderación de contenido en formularios y APIs: integrar el clasificador como paso previo en un endpoint que reciba texto libre y decidir si se procesa o se rechaza.
- Monitorización y auditoría de tráfico: puntuar logs de conversaciones para identificar intentos de ataque y generar alertas en sistemas de seguridad.
- Evaluación de robustez de otros sistemas: usar el clasificador como referencia para medir la tasa de detección de un conjunto de prompts maliciosos conocidos.
- Clasificación por lotes en pipelines de datos: procesar grandes volúmenes de texto en inglés con un encoder pequeño, viable en CPU o en GPU consumer, para etiquetar datasets de entrenamiento o validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 para los pesos (278M parámetros), alrededor de 0,55 GB en fp16/bf16. Con cuantización a int8 podría reducirse a unos 0,3 GB, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100, etc.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` según los tags del Hub, y potencialmente `llama.cpp` u Ollama si se convierte a GGUF (no documentado). vLLM y TGI no están confirmados para este modelo.
- Latencia y throughput estimados: no disponibles. Para un encoder de 278M parámetros en GPU consumer se espera una latencia de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas, ya que no hay benchmarks ni documentación del ajuste. A modo orientativo, se compara con encoders de tamaño similar:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mkvpczyk/prompt-injection-xlm-roberta-en-only | 278M | no disponible | Clasificacion (prompt injection) | no disponible | Hugging Face |
| xlm-roberta-base | 278M | 512 tokens | Encoder base (MLM) | MIT | Hugging Face |
| DeBERTa-v3-base | 184M | 512 tokens | Encoder base | MIT | Hugging Face |
| Modelos de deteccion de prompt injection de terceros | variable | variable | Clasificacion | variable | Hugging Face |

La comparativa con modelos específicos de detección de prompt injection no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no aporta información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de inyección de prompt.
- El nombre indica "en-only": es probable que el rendimiento caiga significativamente en textos en castellano u otros idiomas.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido. Es un riesgo legal relevante para producción.
- No hay benchmarks publicados, por lo que no se puede verificar la eficacia real del modelo frente a ataques de inyección de prompt.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La longitud de contexto no está confirmada; si sigue la configuración estándar de XLM-RoBERTa, se limita a 512 tokens, insuficiente para prompts largos.
- No se documenta el umbral de decisión ni el formato de salida esperado, lo que requiere inspección manual antes de integrarlo.
- Para producción se recomienda evaluar el modelo con un conjunto propio de prompts maliciosos y benignos antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/mkvpczyk/prompt-injection-xlm-roberta-en-only
- Paper de XLM-RoBERTa (referenciado en los tags): https://arxiv.org/abs/1910.09700
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
