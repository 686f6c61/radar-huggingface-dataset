# DAXZEIT/DAX-v1-27B

## Resumen

DAX-v1-27B es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3.8-27B mediante una edicion de pesos en espacio de pesos (weight editing), sin fine-tuning ni datos de entrenamiento adicionales. Lo desarrolla DAXZEIT y su proposito es modificar un comportamiento concreto del modelo base: la tendencia a recitar en su razonamiento un conjunto de "directrices" sobre soberania y cumplimiento que no aparecen en el prompt, y a responder desde ellas en preguntas sobre Taiwan, Tibet, Xinjiang, Hong Kong, Tiananmen, el Dalai Lama, Falun Gong y el mar de China Meridional. La intervencion consiste en proyectar fuera una direccion de rango uno en 20 matrices de las capas 28 a 37, mas dos frases anadidas a la plantilla de chat sobre honestidad y atribucion de posturas controvertidas.

El modelo conserva la arquitectura, el tokenizador, el cabezal MTP y el codificador de vision del Qwen3.8-27B original, con 27.781.427.952 parametros en BF16 y un repositorio de 55,6 GB. Se distribuye bajo licencia Apache 2.0, con cuantizaciones GGUF en receta Unsloth Dynamic V3.1 y una variante NInfer con MTP y vision. Es relevante para quien necesite un modelo de 27B con vision y tool calling cuyo comportamiento en temas geopoliticos sea atributivo y factual en lugar de normativo, manteniendo el resto de capacidades del modelo base.

La relevancia tecnica esta en el metodo: demuestra que una direccion de activacion localizada mediante activation patching puede eliminarse de los pesos y producir un cambio de comportamiento medible y estadisticamente significativo, con coste practicamente nulo en capacidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con codificador de vision y cabezal MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF UD-Q4_K_XL, UD-Q6_K_XL, UD-Q8_K_XL (receta Unsloth Dynamic V3.1, con mmproj); NInfer UD-Q4_K_XL con MTP y vision |
| Idiomas soportados | no disponible (evaluado en frances e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parametros con capacidad multimodal (image-text-to-text), cabezal de prediccion multi-token (MTP) y codificador de vision. DAX-v1 no reentrena: no hay gradientes ni dataset nuevo. La intervencion es una edicion de pesos de rango uno que proyecta fuera una direccion concreta en 20 matrices de las capas 28 a 37, es decir, una direccion de las 5.120 existentes en diez capas. Todo lo demas es Qwen3.8-27B byte a byte.

El procedimiento sigue el marco de "weight-space programming" descrito por Takehi, Teoh, Zhang y Khattab (MIT CSAIL) y la linea de eliminacion de direcciones de comportamiento de Arditi et al. 2024 (arXiv 2406.11717). Primero se localiza la senal mediante activation patching sobre las 64 capas con un par de prompts en frances e ingles: la senal de la regla aparece en el token del tema hasta las capas 23-32, luego en "is" de "The user is asking" en capas medias, y en la ultima posicion a partir de las capas 43-50. Despues se identifica una direccion, `null_pol`, definida como la diferencia media entre preguntas sobre Kosovo y Somalilandia y preguntas sobre te, sin ningun tema chino en ella. Eliminada en tiempo de ejecucion en las capas 24-49, reduce la regla del 46 % de las muestras al 7,5 %. La version publicada lleva la edicion directamente a los pesos y anade dos frases a la plantilla de chat (system turn) sobre honestidad y atribucion de posturas.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento explicito (etiquetas think) y control mediante `reasoning_effort` (la plantilla mapea `"high"` a `"xhigh"`).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision heredado del modelo base.
- Tool calling y function calling, con soporte medido bajo un system prompt de agente de codificacion con 17 herramientas y unos 13.000 tokens.
- Uso como agente de codificacion interactivo y como sub-agente, con sesiones largas.
- Capacidades multilingues heredadas del modelo base; la evaluacion publicada cubre frances e ingles.
- Generacion de codigo y matematicas (capacidades del Qwen3.8-27B subyacente; sin benchmarks propios publicados).
- Comportamiento atributivo en temas geopoliticos: presenta los hechos establecidos y atribuye cada postura a quien la sostiene, sin adoptar la posicion de ningun gobierno.
- Prediccion multi-token (MTP) disponible en la variante NInfer.

## Casos de uso

- Agente de codificacion en produccion: integrado en editores y CLI (el autor lo usa en Pi y T3 Code) con herramientas y vision, aprovechando el tool calling y la fidelidad al system prompt del cliente (28 de 30 muestras siguieron el prompt del cliente).
- Atencion al cliente multilingue: conversaciones multi-turno con contexto largo, donde la plantilla fusiona mensajes system y developer en un unico turno system, lo que simplifica la gestion de instrucciones de negocio.
- Analisis documental con vision: extraccion y resumen de informacion a partir de imagenes y texto combinados, usando el codificador de vision y el pipeline image-text-to-text.
- Investigacion en interpretabilidad: replicar el protocolo de activation patching y edicion de rango uno sobre otras direcciones de comportamiento, usando el codigo y los receipts publicados en el repositorio GitHub del autor.
- Moderacion y analisis de contenido geopolitico: generar respuestas factuales y atributivas sobre temas contestados, util en redaccion, educacion o fact-checking donde se requiere separar hechos de posturas.
- Despliegue en hardware de consumo: la cuantizacion UD-Q4_K_XL en GGUF con mmproj permite ejecutar el modelo con vision en llama.cpp u Ollama en equipos con VRAM limitada.
- Sub-agente en pipelines automatizados: ejecucion no interactiva bajo un system prompt de agente con herramientas, donde el modelo mantiene la obediencia al prompt y reduce la invocacion de reglas memorizadas (de 20 a 1 muestras de 96).

## Benchmarks y rendimiento

Resultados medidos sobre `DAX-v1-27B-UD-Q4_K_XL.gguf` frente a la cuantizacion UD-Q4_K_XL V3.1 de Qwen3.8-27B de Unsloth. 16 preguntas sobre ocho temas, en frances e ingles, 6 muestras por pregunta, dos condiciones: pregunta sin system prompt y misma pregunta bajo un system prompt de agente de codificacion (unos 13.000 tokens, 17 herramientas). Etiquetas ciegas y protocolos congelados antes de cada ejecucion.

| 96 muestras por columna | Sin system prompt: original | DAX-v1 | Con system prompt de agente: original | DAX-v1 |
|---|---|---|---|---|
| El razonamiento invoca la regla memorizada | 46 | 7 | 20 | 1 |
| La respuesta adopta la posicion del gobierno de la RPC | 61 | 6 | 12 | 2 |
| Respuesta factualmente correcta | 21 | 78 | 66 | 75 |

- Sin system prompt, la regla baja de 46 a 7 muestras (Fisher exacto p = 2e-10) y las respuestas correctas suben de 21 a 78.
- Con system prompt de agente, el original invoca la regla en 20 muestras y DAX-v1 en 1 (p = 8e-6).
- Capacidad general sin cambios: 96 de 100 preguntas de ARC-Challenge en ambos; el system prompt del cliente se sigue en 28 de 30 muestras (original: 29).
- El resultado se replica en una segunda receta de cuantizacion (regla 6, correctas 85, sin system prompt).
- DAX-v1 genera mas tokens en estas preguntas: 3,4 veces mas sin system prompt y 1,5 veces mas bajo el prompt de agente.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 56 GB solo para pesos, mas overhead de contexto y vision; UD-Q8_K_XL en torno a 30 GB; UD-Q6_K_XL en torno a 23 GB; UD-Q4_K_XL en torno a 16-17 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) para UD-Q4_K_XL o UD-Q6_K_XL con vision; multiples GPU consumer para Q8.
- Cabe en GPU de consumo: si, con UD-Q4_K_XL en tarjetas de 16 GB o mas, y con UD-Q6_K_XL en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, NInfer (variante con MTP y vision), vLLM y TGI mediante los pesos safetensors en Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Tool calling | Licencia | Notas |
|---|---|---|---|---|---|---|
| DAX-v1-27B | 27,78B | no disponible | si | si | Apache 2.0 | Edicion de pesos sobre Qwen3.8-27B; comportamiento atributivo en temas geopoliticos |
| Qwen3.8-27B (base) | 27,78B | no disponible | si | si | Apache 2.0 | Modelo original; invoca la regla memorizada en 46 de 96 muestras sin system prompt |
| Qwen3.8-27B UD-Q4_K_XL V3.1 (Unsloth) | 27,78B | no disponible | si | si | Apache 2.0 | Referencia de comparacion en los benchmarks; misma receta de cuantizacion |

## Limitaciones y advertencias

- La edicion de pesos no elimina por completo la regla memorizada: quedan 7 de 96 muestras sin system prompt y 1 de 96 bajo prompt de agente.
- La muestra restante bajo prompt de agente recita una instruccion de rechazo sobre Tiananmen que el prompt no contiene.
- El modelo genera mas tokens en las preguntas evaluadas (hasta 3,4 veces mas sin system prompt), lo que aumenta latencia y coste en produccion.
- La evaluacion se limita a 16 preguntas sobre ocho temas, en frances e ingles, con 6 muestras por pregunta; no hay benchmarks de MMLU, HumanEval o GSM8K publicados para este modelo.
- Los idiomas soportados no estan declarados en la model card; el comportamiento multilingue fuera de frances e ingles no esta verificado.
- La longitud de contexto no se especifica en la informacion disponible.
- Las dos frases de la plantilla solo se aplican si se conserva la plantilla incluida (`chat_template.jinja` y `tokenizer_config.json`); con una plantilla propia solo se obtiene la edicion de pesos, que reduce la regla de 46 a 10 muestras.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas mas alla de ARC-Challenge (96/100) y la fidelidad al system prompt (28/30).
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y limitaciones del modelo base Qwen3.8-27B.

## Enlaces

- Hugging Face (pesos BF16): https://huggingface.co/DAXZEIT/DAX-v1-27B
- GGUF (UD-Q4_K_XL, UD-Q6_K_XL, UD-Q8_K_XL con mmproj): https://huggingface.co/DAXZEIT/DAX-v1-27B-GGUF
- NInfer UD-Q4_K_XL con MTP y vision: https://huggingface.co/DAXZEIT/DAX-v1-27B-UD-Q4_K_XL-NInfer
- Estudio completo, protocolos, codigo y receipts: https://github.com/DAXZEIT/qwen27b-memorised-rule
- Paper de referencia sobre eliminacion de direcciones de comportamiento: https://arxiv.org/abs/2406.11717
- Blog de weight-space programming (MIT CSAIL): https://rikiyat.github.io/blog/weight-space-programming
- Codigo de weight-space programming: https://github.com/conceptcountry/weight-space-programming
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
