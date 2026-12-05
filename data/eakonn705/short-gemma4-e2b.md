# eakonn705/short-gemma4-e2b

## Resumen

short-gemma4-e2b es un ajuste fino mediante LoRA del modelo llm-jp-3-3.7b-instruct3, desarrollado por el usuario eakonn705 y publicado en Hugging Face. A pesar del nombre, el modelo no deriva de la familia Gemma: su modelo base real es el LLM japonés llm-jp-3-3.7b-instruct3, con 3.782.913.024 parámetros. El objetivo declarado es responder en japonés coloquial y con respuestas breves, entrenado sobre el dataset short_ja_dataset (publicado por separado por el mismo autor).

El modelo se distribuye en formato GGUF y está etiquetado como compatible con endpoints, lo que facilita su despliegue en entornos de inferencia ligeros. La model card es extremadamente escueta y está redactada íntegramente en japonés; no incluye detalles sobre la composición del dataset, hiperparámetros de entrenamiento ni resultados de evaluación.

La relevancia de este modelo es acotada: se trata de un experimento de ajuste de estilo (registro coloquial y concisión) sobre un modelo base japonés de 3.7B, con una licencia permisiva Apache 2.0 y un volumen de descargas bajo (287 en el momento de la consulta). Es útil como referencia para quienes quieran replicar ajustes de estilo con LoRA sobre llm-jp-3, no como un modelo generalista de propósito amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de llm-jp-3-3.7b-instruct3); adaptadores LoRA fusionados o aplicados sobre el base |
| Parametros totales | 3.782.913.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo contiene pesos en formato GGUF; no se detallan los niveles de cuantizacion disponibles) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base llm-jp-3-3.7b-instruct3, un transformer decoder-only de 3.7B parámetros desarrollado por el consorcio LLM-jp. Sobre ese base se aplicó un ajuste fino con LoRA orientado a modificar el estilo de respuesta: respuestas cortas, en registro coloquial japonés. El dataset de entrenamiento es short_ja_dataset, publicado aparte por el mismo autor, aunque la model card no especifica su tamaño, composición ni proceso de construcción.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF o DPO. Tampoco se detalla si los adaptadores LoRA se fusionaron en los pesos finales o se mantienen separados. La model card recomienda explícitamente desactivar el modo de razonamiento (Reasoning Off) durante la inferencia, lo que sugiere que el base incorpora algún mecanismo de razonamiento extendido que el ajuste de estilo no elimina y que conviene desactivar para obtener el comportamiento conciso deseado.

## Capacidades

- Generación de texto conversacional en japonés con estilo coloquial y respuestas breves.
- Explicaciones simplificadas de conceptos complejos (el ejemplo de la model card muestra una explicación divulgativa sobre las causas de los conflictos humanos).
- Conversación multi-turno (etiqueta conversational en Hugging Face).
- Inferencia compatible con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni otras modalidades.
- Capacidad multilingüe: solo se declara japonés; el comportamiento en otros idiomas no está documentado.

## Casos de uso

- Asistentes conversacionales en japonés coloquial: el ajuste LoRA está específicamente orientado a producir respuestas breves y naturales en registro oral, adecuado para chatbots de atención al usuario japonés que requieran un tono cercano.
- Divulgación simplificada para público no técnico: el modelo está entrenado para explicar temas complejos en términos sencillos, útil en aplicaciones educativas o de orientación al ciudadano en japonés.
- Prototipado rápido de productos conversacionales en japonés: al distribuirse en GGUF y con licencia Apache 2.0, permite montar demos locales sin coste de licencia.
- Generación de respuestas cortas para interfaces con límite de caracteres: su sesgo hacia la concisión encaja en asistentes de voz, SMS o notificaciones donde la brevedad es requisito.
- Ajuste de estilo sobre modelos japoneses pequeños: sirve como caso de referencia para equipos que quieran replicar la técnica LoRA de cambio de registro sobre llm-jp-3.
- Inferencia en hardware modesto: con 3.7B parámetros y pesos GGUF, es desplegable en GPU de consumo y en CPU, adecuado para entornos con recursos limitados o despliegues en el borde.
- Experimentación académica sobre estilos de respuesta: permite estudiar cómo el ajuste fino altera el registro sin cambiar el conocimiento factual del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo (3.78B parámetros) y el formato GGUF, una cuantización de 4 bits requeriría del orden de 2 a 3 GB de memoria, y una de 8 bits en torno a 4 GB, aunque estas cifras son estimaciones derivadas del tamaño y no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es apto para GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 en cuantizaciones bajas, y para GPU de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más de VRAM usando GGUF cuantizado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con infraestructura de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| short-gemma4-e2b (este modelo) | 3.78B | no disponible | ja | Apache 2.0 | GGUF | Ajuste LoRA de estilo coloquial breve |
| llm-jp-3-3.7b-instruct3 (base) | 3.7B | no disponible | ja, en | Apache 2.0 | safetensors | Modelo base sin ajuste de estilo; incluye modo de razonamiento |
| Modelos japoneses de ~3-4B de la familia llm-jp-3 | ~3.7B | no disponible | ja, en | Apache 2.0 | safetensors | Variantes instruct y base del mismo consorcio |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no documenta dataset de entrenamiento, hiperparámetros, evaluación ni sesgos conocidos.
- Riesgo de alucinación inherente al modelo base de 3.7B; no se ha evaluado la tasa de errores factuales tras el ajuste.
- El ajuste de estilo puede degradar capacidades del base (razonamiento, conocimiento factual) al haberse priorizado la brevedad y el registro coloquial.
- La model card exige desactivar el modo de razonamiento (Reasoning Off); si no se hace, el comportamiento puede desviarse del estilo para el que fue entrenado.
- Solo se declara soporte de japonés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- El nombre del modelo induce a error: no guarda relación con la familia Gemma pese a llamarse short-gemma4-e2b.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de llm-jp-3 conviene verificar las condiciones del modelo base y del dataset short_ja_dataset.
- Volumen de descargas y ausencia de likes indican escasa validación por parte de la comunidad; no hay evidencia de uso en producción.
- Longitud de contexto no documentada: no es posible planificar aplicaciones con ventanas largas sin verificarla empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eakonn705/short-gemma4-e2b
- Modelo base: https://huggingface.co/llm-jp/llm-jp-3-3.7b-instruct3
- Dataset de ajuste: https://huggingface.co/datasets/eakonn705/short_ja_dataset
