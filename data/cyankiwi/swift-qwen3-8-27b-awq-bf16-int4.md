# cyankiwi/Swift-Qwen3.8-27B-AWQ-BF16-INT4

## Resumen

Swift-Qwen3.8-27B-AWQ-BF16-INT4 es una cuantizacion AWQ de 4 bits del modelo Swift-Qwen3.8-27B, publicado por el usuario cyankiwi sobre el modelo base de UkisAI. El modelo original es un derivado de Qwen3.8-27B orientado a la eficiencia de razonamiento: segun su model card, reduce el consumo de tokens de pensamiento en un 58,3 % manteniendo una perdida de rendimiento inferior al 1 %, lo que se traduce en una aceleracion de hasta 1,95x en varias tareas. Esta version cuantizada reduce el peso del repositorio a 28,85 GB, lo que la hace desplegable en hardware mas modesto que el modelo BF16 original.

La arquitectura subyacente es de tipo transformer multimodal (pipeline image-text-to-text), con 27.781.427.952 parametros totales segun los safetensors del repositorio. El modelo incorpora capacidades de razonamiento con etiquetas think, y esta etiquetado como eficiente en tokens y compatible con endpoints. La cuantizacion AWQ se calibro sobre un dataset de dominios STEM y agenticos, lo que orienta la fidelidad de la cuantizacion hacia cargas de trabajo tecnicas.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo de ~27B con vision, razonamiento eficiente en tokens y una cuantizacion de 4 bits lista para produccion. No obstante, la informacion publica es escasa: no se detallan idiomas soportados, no hay benchmarks de la version cuantizada y la licencia es una licencia propia (swift-open-license-1.0) con acceso restringido (gated), lo que exige revision antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.8; tag qwen3_5 / qwen3_8 |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ INT4 con activaciones BF16 (repo etiquetado AWQ-BF16-INT4); existe GGUF del modelo base |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (acceso restringido, gated) |
| Formato de pesos | safetensors con compressed-tensors (libreria transformers) |
| Tamano del repositorio | 28,85 GB (28,9 GB en Hugging Face) |
| Calibracion AWQ | dataset STEM y agentico (cyankiwi/calibration) |
| Version de cuantizacion | cyankiwi 26.05.01 |
| Modelo base | ukisai/Swift-Qwen3.8-27b (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo base Swift-Qwen3.8-27B es un ajuste fino de Qwen3.8-27B realizado por UkisAI. Segun la model card, el entrenamiento consistio en identificar tokens marcadores de razonamiento que, en su analisis, provocan sobrepensamiento (overthinking) en los rollouts de Qwen, y penalizar su uso durante el razonamiento mediante ajuste fino. El resultado son trazas de razonamiento mas cortas y, segun el autor, menos errores de sobrepensamiento. Ademas, el modelo incorpora un componente de transferencia derivado de BottleCap AI ThinkingCap-Qwen3.6-27B, y se distribuye como adaptador LoRA (tag lora) sobre el modelo base.

La cuantizacion de esta ficha aplica AWQ (Activation-aware Weight Quantization) a 4 bits con calibracion en dominios STEM y agenticos, empaquetada con compressed-tensors para su carga via transformers. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Tampoco se detalla la innovacion de atencion o decodificacion especulativa mas alla del enfoque de eficiencia de tokens descrito.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), optimizado para producir trazas mas cortas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun el pipeline_tag del repositorio.
- Razonamiento eficiente en tokens: reduccion del 58,3 % en tokens de pensamiento con perdida inferior al 1 % segun el autor.
- Capacidades de codigo y matematicas inferidas del uso de LiveCodeBench v6 en la demo y de la calibracion STEM; no hay benchmarks publicados en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: la calibracion agentica sugiere orientacion a estos flujos, pero no se documenta formalmente.
- Capacidades multilingues: no disponible.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue via transformers.

## Casos de uso

- Razonamiento tecnico con presupuesto de tokens ajustado: el modelo reduce un 58,3 % los tokens de pensamiento, por lo que es adecuado para pipelines donde el coste por consulta depende de la longitud de la traza, como clasificacion de incidencias o analisis de logs.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o tablas escaneadas junto con instrucciones textuales, por ejemplo para extraer datos de informes tecnicos.
- Generacion de codigo asistida: la demo usa LiveCodeBench v6 y la calibracion incluye dominios STEM, lo que lo hace apropiado para autocompletado y revision de codigo en entornos de desarrollo.
- Agentes autonomos de varios pasos: la calibracion agentica y la eficiencia de tokens reducen el coste acumulado en cadenas largas de tool calling, aunque la compatibilidad con function calling debe validarse.
- Despliegue en infraestructura limitada: con 28,85 GB en INT4, puede servirse en una sola GPU de 48 GB o en configuraciones multi-GPU consumer, lo que facilita prototipos y entornos de investigacion.
- Evaluacion comparativa de eficiencia de razonamiento: util para investigadores que estudien el equilibrio entre longitud de traza y precision, comparando el modelo con su base Qwen3.8-27B sin el ajuste Swift.

## Benchmarks y rendimiento

La model card menciona una reduccion del 58,3 % en tokens de pensamiento, una perdida inferior al 1 % y una aceleracion de 1,95x, pero la tabla de resultados no esta disponible en la informacion proporcionada (el contenido citado se corta antes de los valores numericos). No se han publicado resultados de benchmarks completos en la informacion disponible.

| Metrica | Valor |
|---|---|
| Reduccion de tokens de pensamiento | 58,3 % |
| Perdida de rendimiento | < 1 % |
| Aceleracion | 1,95x |
| Benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.) | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 29 GB para los pesos en INT4, mas overhead de activaciones y cache KV; se recomienda un minimo de 32-40 GB para contexto corto.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB o A6000 48 GB para despliegue comodo; RTX 4090 24 GB no es suficiente para los pesos completos en una sola tarjeta.
- Consumer GPU: posible en configuraciones multi-GPU (por ejemplo, dos RTX 4090) o con cuantizaciones adicionales mas agresivas no incluidas en este repositorio.
- Opciones de despliegue: transformers con compressed-tensors; vLLM y TGI son compatibles con AWQ en general, aunque no se confirma en la informacion disponible; el modelo base dispone de GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la aceleracion de 1,95x reportada es relativa al modelo base sin cuantizar, no una medida absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| cyankiwi/Swift-Qwen3.8-27B-AWQ-BF16-INT4 | 27,78 B | no disponible | AWQ INT4 | swift-open-license-1.0 (gated) | Version cuantizada de esta ficha |
| ukisai/Swift-Qwen3.8-27b | 27,78 B | no disponible | BF16 | swift-open-license-1.0 | Modelo base sin cuantizar; mayor VRAM |
| Qwen3.8-27B | 27 B (aprox.) | no disponible | BF16 y otras | no disponible | Base original sin el ajuste de eficiencia de tokens |
| bottlecapai/ThinkingCap-Qwen3.6-27B | 27 B (aprox.) | no disponible | no disponible | no disponible | Fuente del componente de transferencia de Swift |

## Limitaciones y advertencias

- La licencia swift-open-license-1.0 es una licencia propia y el repositorio esta restringido (gated): es imprescindible revisar los terminos y solicitar acceso antes de cualquier uso comercial.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo.
- Riesgo de alucinacion inherente a los modelos de razonamiento; la reduccion de tokens de pensamiento podria aumentar errores en tareas que requieren cadenas largas, aunque el autor reporta menos errores de sobrepensamiento.
- La cuantizacion AWQ INT4 puede degradar la precision respecto al BF16, especialmente en tareas de matematicas y codigo; no se han publicado evaluaciones de la version cuantizada.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles.
- Longitud de contexto no disponible, lo que dificulta planificar cargas con documentos largos.
- La compatibilidad con tool calling y agentes no esta confirmada explicitamente en la model card.
- El numero de descargas (122) y likes (0) es bajo, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyankiwi/Swift-Qwen3.8-27B-AWQ-BF16-INT4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Version GGUF del modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b/blob/main/LICENSE
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Web de cyankiwi: https://cyan.kiwi
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- Dataset de calibracion: https://huggingface.co/datasets/cyankiwi/calibration
- ThinkingCap-Qwen3.6-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.6-27B
- Despliegue en cyan.kiwi: https://cyan.kiwi/workspace?prompt=Deploy%20cyankiwi/Swift-Qwen3.8-27B-AWQ-BF16-INT4
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
