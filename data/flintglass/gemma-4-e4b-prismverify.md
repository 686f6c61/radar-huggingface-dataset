# flintglass/Gemma-4-E4B-PrismVerify

## Resumen

Flintglass Gemma-4-E4B-PrismVerify es un ajuste fino especializado del modelo multimodal google/gemma-4-e4b-it, desarrollado por el usuario flintglass. Su proposito concreto es actuar como juez de fidelidad (groundedness) en pipelines de generacion aumentada por recuperacion (RAG): recibe un contexto, una consulta y una respuesta, y determina si la respuesta es fiel al contexto o si constituye una alucinacion. El modelo devuelve un objeto JSON compacto con un veredicto (FAITHFUL o HALLUCINATED) y una justificacion breve basada en evidencia.

El interes principal reside en que un modelo de tamano Edge (etiquetado E4B, con 7.941.100.832 parametros reales en safetensors) alcanza, segun la model card, un F1 de deteccion de alucinaciones del 99,06% y una precision por pares contrafactuales del 98,12% sobre un conjunto estrictamente fuera de distribucion (PrismVerify-Hard, 1.066 filas y 533 pares). Estos numeros superan, siempre segun el autor, a modelos mucho mayores como Qwen3.8-27B, Gemma-4-31B-IT o DeepSeek-V3.2 en la tarea especifica de verificacion contrafactual.

El modelo forma parte de la suite Flintglass Prism, que incluye variantes para guardarrailes (PrismGuard), extraccion (PrismExtract) y SQL (PrismSQL). La licencia es Apache-2.0 tanto para el modelo como para el corpus de entrenamiento, lo que facilita su uso comercial. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 7.941.100.832 (aproximadamente 7,94 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible (5,0 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it, un modelo de la familia Gemma 4 con capacidad image-text-to-text, y se ha ajustado mediante fine-tuning supervisado sobre pares contrafactuales de groundedness. El corpus de entrenamiento es flintglass/PrismVerify-Hard-Corpus, descrito como 100% Apache-2.0 y compuesto por pares que enfrentan una respuesta fiel al contexto con una version minimamente editada que introduce una alucinacion sutil: intercambio de unidades o escalas, desplazamiento de fechas o umbrales, sustitucion de entidades o inversion de negaciones. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable no es arquitectonica sino de especializacion: el ajuste se orienta a discriminar diferencias finas entre una respuesta correcta y una contrafactual casi identica, manteniendo una tasa de falsos positivos muy baja sobre respuestas fieles dificiles. La model card reporta un 99,72% de salida JSON valida, lo que indica que el entrenamiento tambien refuerza el formato estructurado de respuesta. No se dispone de informacion sobre mecanismos de atencion, decodificacion especulativa u otras optimizaciones internas.

## Capacidades

- Verificacion de fidelidad RAG: clasifica una respuesta como FAITHFUL o HALLUCINATED respecto a un contexto dado.
- Deteccion de alucinaciones contrafactuales sutiles: cambios de unidad, escala, fecha, umbral, entidad o negacion.
- Salida JSON estructurada con veredicto y justificacion basada en evidencia (99,72% de JSON valido segun el autor).
- Razonamiento de comparacion entre contexto, consulta y respuesta en un unico paso.
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque no se documenta su uso en esta variante.
- Soporte de plantilla de chat con opcion de desactivar el modo de razonamiento (enable_thinking=False en el ejemplo de uso).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Verificacion de respuestas en pipelines RAG: colocar el modelo como juez final que recibe el contexto recuperado, la consulta del usuario y la respuesta generada, y descarta o marca las respuestas no fundamentadas antes de mostrarlas.
- Moderacion de contenido factual en atencion al cliente: validar que las respuestas automaticas sobre condiciones contractuales, precios o plazos coinciden con la documentacion interna, detectando cambios sutiles de cifras o unidades.
- Auditoria de resumenes documentales: comprobar que un resumen generado no introduce datos que no aparecen en el documento fuente, gracias a su baja tasa de falsos positivos sobre respuestas fieles.
- Control de calidad en generacion de informes financieros o legales: verificar umbrales, fechas y cifras antes de publicar, donde un error de escala (millones frente a miles de millones) es critico.
- Filtrado previo en sistemas de fact-checking automatizado: clasificar pares de afirmacion y evidencia como paso de triaje antes de la revision humana.
- Despliegue en edge o entornos con recursos limitados: al existir una cuantizacion GGUF Q4_K_M de 5,0 GB, puede ejecutarse en hardware de gama consumer para verificacion local sin enviar datos a la nube.
- Evaluacion de modelos generativos: usar el modelo como juez automatico para medir la groundedness de otros LLM en procesos de evaluacion continua.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto estrictamente fuera de distribucion PrismVerify-Hard (1.066 filas, 533 pares contrafactuales):

| Modelo | Parametros | F1 alucinacion | Precision por pares | FPR fieles dificiles | JSON valido |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 27B | 98,15% | 96,25% | 3,19% | 100,0% |
| flintglass/PrismVerify-8B-v2 | 8B | 94,52% | 89,12% | no disponible | 100,0% |
| google/gemma-4-e4b-it (base) | E4B | 97,14% | 94,37% | 4,69% | 98,50% |
| flintglass/Gemma-4-E4B-PrismVerify | E4B | 99,06% | 98,12% | 0,38% | 99,72% |
| Delta frente al base | — | +1,92 pts | +3,75 pts | -4,31 pts (12 veces menor) | +1,22 pts |

El autor afirma ademas que supera a Gemma-4-31B-IT y a DeepSeek-V3.2 en precision por pares contrafactuales, aunque no se incluyen sus cifras exactas en la tabla. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bfloat16 para los 7,94 mil millones de parametros, mas overhead de activaciones y cache KV.
- Cuantizacion GGUF Q4_K_M: 5,0 GB, segun el repositorio GGUF del autor, lo que permite ejecucion en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: A100 o H100 para despliegue en bfloat16 con alta concurrencia; RTX 4090 (24 GB) para inferencia en precision completa; RTX 3060/4060 Ti (8-16 GB) con la cuantizacion Q4_K_M.
- Cabe en GPU consumer: si, especialmente con la version GGUF cuantizada.
- Opciones de despliegue: transformers (segun el quickstart de la model card), llama.cpp u Ollama con el GGUF, y potencialmente vLLM o TGI al ser compatible con endpoints, aunque no se documenta explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 alucinacion (PrismVerify-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismVerify | 7,94B (E4B) | no disponible | 99,06% | Apache-2.0 | Hugging Face |
| google/gemma-4-e4b-it (base) | E4B | no disponible | 97,14% | licencia Gemma (no confirmada en la informacion) | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | 98,15% | no disponible | Hugging Face |
| flintglass/PrismVerify-8B-v2 | 8B | no disponible | 94,52% | no disponible | Hugging Face |

La comparativa se limita a la tarea de verificacion de groundedness, ya que no hay datos de benchmarks generales. El modelo destaca por ofrecer el mejor F1 y la menor tasa de falsos positivos con el menor numero de parametros de la tabla, a costa de estar especializado y limitado al ingles.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para verificar fidelidad respecto a un contexto; su rendimiento en generacion abierta, codigo o matematicas no esta documentado y probablemente sea inferior al del modelo base.
- Idioma: solo se declara soporte de ingles, por lo que su uso en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion del propio juez: aunque la tasa de falsos positivos reportada es del 0,38%, se trata de resultados del autor sobre su propio conjunto de evaluacion; no hay validacion independiente.
- Sesgo de dominio: el corpus de entrenamiento se centra en pares contrafactuales con ediciones de unidades, fechas, entidades y negaciones; puede fallar ante tipos de alucinacion no representados.
- Contexto maximo: no disponible, lo que impide garantizar el comportamiento con contextos RAG muy largos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-e4b-it puede estar sujeto a terminos adicionales de Google que conviene revisar antes de desplegar en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni validacion de la comunidad.
- Formato de salida: el modelo espera un prompt de sistema concreto y devuelve JSON; fuera de ese formato su comportamiento no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismVerify
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismVerify-GGUF
- Variante PrismGuard: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard
- Variante PrismExtract: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- Variante PrismSQL: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
