# Gregerious/Huihui-Qwen4-35B-A3B-abliterated

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Gregerious en Hugging Face. La tecnica de abliteration elimina direccionalmente la capacidad de rechazo del modelo base mediante la proyeccion de los pesos de atencion, de forma que el modelo resultante responde a practicamente cualquier peticion sin aplicar las politicas de seguridad originales. El repositorio deriva de la publicacion de huihui-ai, que a su vez parte del checkpoint oficial Qwen/Qwen4-35B-A3B.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Los metadatos del Hub indican 56.823.261.843 parametros totales en pesos, con un tamano de repositorio de 136,5 GB, lo que sugiere pesos en bfloat16 y un reparto MoE con parametros activos muy inferiores al total (la nomenclatura A3B apunta a unos 3.000 millones de parametros activos por token).

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal MoE de gran tamano; por otro, advierte de que se trata de una modificacion no oficial, sin evaluacion publicada de seguridad ni de rendimiento, y cuyo uso en produccion conlleva riesgos legales y de contenido significativos. No se han publicado resultados de benchmarks ni detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text (segun tags del Hub) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones por token, segun la nomenclatura A3B del modelo base (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repositorio incluye pesos en safetensors y parches de abliteration; existe una variante para Ollama (huihui_ai/Qwen4-abliterated) que implica cuantizaciones GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); directorio abliterated-patch-all con parches aplicables a las capas 0-39 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts y capacidad multimodal (procesa imagenes y texto). La variante abliterated no reentrena el modelo: aplica una modificacion post-hoc sobre los pesos. Segun la model card, la abliteration se realizo con la implementacion de remove-refusals-with-transformers, sin TransformerLens, y solo se ablacionaron las capas 3 a 31 (indexadas desde 0), no las 40 capas completas. El directorio abliterated-patch-all contiene ficheros de parche que permiten aplicar la ablacion sobre las capas 0-39 del modelo base y ajustar la intensidad de la ablacion manualmente; esos parches no son cargables directamente como modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineamiento en el modelo base. La model card tampoco documenta innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El codigo de ejemplo de la model card menciona el uso de etiquetas think durante la generacion, lo que sugiere que el modelo base incorpora un modo de razonamiento explicito, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag conversational del Hub.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas multimodal texto-imagen.
- Razonamiento explicito mediante etiquetas think, inferido del codigo de ejemplo de la model card (no documentado formalmente).
- Respuestas sin rechazo: la abliteration elimina los mecanismos de negativa del modelo base, por lo que responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base Qwen suele ser multilingue, pero no se confirma en esta ficha.
- Modo thinking: mencionado de forma implicita en el codigo de ejemplo (contador de tokens think y deteccion de la etiqueta de cierre), sin documentacion adicional.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como caso de estudio de como la abliteration afecta a la tasa de rechazos y a la calidad general, comparando sus respuestas con las del Qwen4-35B-A3B original en un banco de prompts controlado.
- Analisis de contenido sensible en entornos de investigacion: permite estudiar como un modelo sin filtros genera contenido sobre temas que el modelo base evita, siempre dentro de marcos eticos y legales y con revision humana.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede extraer y resumir informacion de capturas, formularios o diagramas en flujos internos donde no se requiere el filtrado del modelo original.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o dialogos que aborden temas adultos o controvertidos, donde los rechazos del modelo base interrumpirian el flujo creativo.
- Evaluacion de robustez de pipelines: probar como se comportan sistemas de moderacion, clasificadores de toxicidad o guardrails frente a un modelo que no aplica rechazos, para calibrar defensas.
- Experimentacion local con Ollama: mediante la variante huihui_ai/Qwen4-abliterated se puede desplegar en local para pruebas de concepto sin depender de APIs externas, aunque el tamano del modelo exige hardware considerable.
- Red teaming de aplicaciones: simular un adversario que dispone de un modelo sin censura para identificar puntos debiles en productos propios antes de su lanzamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones con el modelo base. Tampoco se documentan efectos cuantificados de la abliteration sobre la calidad (degradacion en tareas estandar, tasa de rechazo antes y despues, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el repositorio ocupa 136,5 GB, por lo que se necesita un nodo multi-GPU (por ejemplo, 2x H100 80 GB o 4x A100 80 GB) para cargar los pesos completos en precision nativa.
- En cuantizacion de 8 bits, la huella estimada ronda los 57-60 GB, lo que cabe en una unica H100 80 GB o A100 80 GB.
- En cuantizacion de 4 bits, la huella estimada ronda los 30-35 GB, lo que permite su ejecucion en una RTX 5090 (32 GB) o en dos RTX 4090 (24 GB cada una) con reparto de capas.
- No cabe en una unica GPU consumer de 24 GB en precision completa ni en 8 bits; en 4 bits es ajustado y dependera de la implementacion.
- Opciones de despliegue: transformers (segun la model card, con trust_remote_code=True y dtype bfloat16), Ollama mediante huihui_ai/Qwen4-abliterated, y potencialmente vLLM o TGI si soportan la arquitectura qwen4_moe (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. La model card incluye codigo para medir tokens por segundo y latencia del primer token, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gregerious/Huihui-Qwen4-35B-A3B-abliterated | 56,8 B totales (MoE) | no disponible | apache-2.0 | Variante abliterated sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales (MoE) | no disponible | apache-2.0 | Modelo original con alineamiento de seguridad; referencia para comparar el efecto de la abliteration |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 56,8 B totales (MoE) | no disponible | apache-2.0 | Publicacion original de huihui-ai de la que deriva este repositorio |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas de la misma categoria. La comparacion se limita a parametros, licencia y procedencia.

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo base, lo que implica que puede generar contenido danino, ilegal o sexualmente explicito; no es apto para aplicaciones de cara al publico sin guardrails externos.
- Solo se ablacionaron las capas 3 a 31 (de 40), por lo que el comportamiento puede ser inconsistente: algunas peticiones seguiran siendo rechazadas y otras no, con variabilidad dificil de predecir.
- No hay evaluacion publicada de la degradacion de calidad causada por la ablacion; es esperable cierta perdida de coherencia o de adherencia a instrucciones en tareas complejas.
- Riesgo elevado de alucinacion, agravado por la ausencia de benchmarks y de documentacion del modelo base en esta ficha.
- La licencia apache-2.0 permite uso comercial, pero el uso de un modelo sin filtros puede infringir normativas de contenido (por ejemplo, la Ley de Servicios Digitales de la UE) y las politicas de las plataformas de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El autor del repositorio (Gregerious) no es el autor original de la abliteration (huihui-ai); conviene verificar la integridad de los pesos antes de usarlos.
- El directorio abliterated-patch-all contiene parches que no se pueden cargar directamente como modelo; intentar hacerlo producira errores.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en produccion.
- El codigo de ejemplo de la model card esta truncado y contiene erratas (por ejemplo, la URL del modelo base en el README); no debe tomarse como referencia de integracion fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gregerious/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Publicacion original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- README de los parches de abliteration: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- Herramienta de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Variante para Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Repositorio de Ollama: https://github.com/ollama/ollama/releases
