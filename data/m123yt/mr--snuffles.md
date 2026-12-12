# m123yt/Mr.-Snuffles

## Resumen

Mr.-Snuffles es un adaptador LoRA publicado en Hugging Face por el usuario m123yt bajo la librería PEFT. Se trata de un ajuste fino (fine-tuning) sobre el modelo base FrostWolfAI/Spark-X2.6-4B-abliterated, un modelo de aproximadamente 4.000 millones de parámetros. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,1 GB), no el modelo completo, por lo que para su uso es necesario descargar por separado el modelo base y cargar el adaptador sobre él.

La relevancia de esta ficha es limitada desde el punto de vista técnico: la model card es la plantilla genérica de Hugging Face sin cumplimentar, sin datos de entrenamiento, hiperparámetros, evaluación ni licencia. El autor no ha documentado el propósito del ajuste, el dataset utilizado ni los resultados obtenidos. Cualquier evaluación rigurosa del modelo requiere, por tanto, pruebas empíricas por parte del usuario.

El modelo base pertenece a la familia Spark-X2.6 de FrostWolfAI, una variante "abliterated" (es decir, con los mecanismos de rechazo atenuados mediante edición de direcciones de activación) de un transformer de 4B parámetros. No se dispone de información verificada sobre la arquitectura exacta, la longitud de contexto ni los idiomas soportados del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Spark-X2.6-4B-abliterated); arquitectura exacta del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el base es de ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones que soporte su arquitectura) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador PEFT (LoRA) entrenado con PEFT 0.14.0 sobre el modelo FrostWolfAI/Spark-X2.6-4B-abliterated. No se especifican el rango del adaptador, los módulos objetivo, la tasa de aprendizaje, el número de pasos ni la composición del dataset de ajuste. La model card no incluye ninguna sección de entrenamiento cumplimentada.

El modelo base es una variante "abliterated", técnica que consiste en identificar y restar las direcciones de activación asociadas al rechazo de contenido, de modo que el modelo pierde parte de sus mecanismos de negativa. Esta modificación tiene implicaciones directas sobre la seguridad y la alineación del modelo resultante, que hereda ese comportamiento atenuado. No hay información sobre si el adaptador fue entrenado con RLHF, DPO o simple fine-tuning supervisado.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- Por herencia del modelo base (4B parámetros, variante abliterated), cabe esperar generación de texto generalista, pero no hay confirmación empírica.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con adaptadores LoRA: el artefacto sirve como ejemplo práctico de cómo se estructura un adaptador PEFT sobre un modelo de 4B, útil para quienes estudian el formato o el flujo de carga con `PeftModel.from_pretrained`.
- Investigación sobre edición de comportamiento: al partir de un base "abliterated", puede emplearse en estudios sobre alineación, rechazo y sesgos, comparando el comportamiento del base con y sin el adaptador.
- Pruebas de fine-tuning ligero en hardware de consumo: al ser un adaptador de 0,1 GB, permite iterar sobre el modelo base en GPUs de gama media sin reentrenar el modelo completo.
- Evaluación comparativa de adaptadores comunitarios: útil como caso de estudio en pipelines de evaluación automática de modelos pequeños publicados sin documentación.
- Prototipado interno de chatbots: solo si el equipo asume la falta de garantías de licencia y de seguridad, y tras validación empírica propia.
- Docencia y formación: ejemplo de model card incompleta para enseñar buenas prácticas de documentación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye sección de evaluación cumplimentada y no hay datos del autor ni del modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para el modelo base en fp16: en torno a 8 GB para un modelo de 4B parámetros; en cuantización de 4 bits, aproximadamente 2,5-3 GB.
- El adaptador LoRA en sí ocupa 0,1 GB y se carga junto al base.
- GPU recomendadas: RTX 3060 12 GB o superior para fp16; RTX 4090, A100 o H100 para despliegues con mayor throughput.
- Cabe en GPUs de consumo: sí, en modelos con 8 GB o más de VRAM en fp16, y en 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse sobre el base con la librería `peft` y `transformers`; para servir en producción puede combinarse con vLLM o TGI tras fusionar el adaptador con el base (`merge_and_unload`). llama.cpp y Ollama requerirían convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mr.-Snuffles (este) | Adaptador sobre base ~4B | No disponible | No disponible | Hugging Face, 0 descargas |
| FrostWolfAI/Spark-X2.6-4B-abliterated (base) | ~4B | No disponible | No disponible | Hugging Face |
| Qwen2.5-3B / 7B | 3B / 7B | 32K-128K | Apache 2.0 (mayoría de variantes) | Hugging Face, ampliamente documentado |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | Hugging Face, documentación completa |

La comparación con alternativas consolidadas es desfavorable en términos de documentación, licencia y garantías: los modelos citados cuentan con model cards completas, benchmarks publicados y licencias explícitas, mientras que Mr.-Snuffles carece de todos esos elementos.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no hay información sobre propósito, datos, evaluación ni uso previsto.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución. Contactar con el autor antes de cualquier uso en producción.
- El modelo base es "abliterated", lo que implica una reducción deliberada de los mecanismos de rechazo; el riesgo de generar contenido inapropiado, dañino o sesgado es mayor que en un modelo alineado convencional.
- Riesgo de alucinación no evaluado; sin benchmarks no hay forma de estimar la fiabilidad factual.
- Sin datos de sesgos: no se ha realizado ninguna evaluación de sesgo demográfico, cultural o lingüístico.
- Idiomas soportados desconocidos: no se puede asumir un buen rendimiento en castellano.
- Longitud de contexto desconocida: no apto para tareas que requieran ventanas largas sin verificación previa.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- El adaptador debe cargarse sobre el modelo base exacto; usar otro checkpoint produciría resultados incorrectos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/m123yt/Mr.-Snuffles
- Modelo base: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Librería PEFT: https://github.com/huggingface/peft
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
