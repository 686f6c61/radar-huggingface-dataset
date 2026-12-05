# LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15 es un derivado del modelo DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored, publicado por LTM-Lab. No se trata de un reentrenamiento ni de una fusión nueva: los pesos son idénticos byte a byte al modelo base. Lo que añade esta versión es una arquitectura de memoria episódica persistente implementada en código (`Qwen3_5V15ForConditionalGeneration`), junto con un `auto_map` y opciones de memoria en el `config.json`, más dos ficheros Python que contienen la lógica de almacenamiento y recuperación.

El modelo hereda la base Qwen3.8 de 27 000 millones de parámetros (27 781 427 952 según safetensors) con pipeline image-text-to-text, es decir, soporte multimodal de entrada imagen y texto. La propuesta de valor de la v15 es que, servido mediante una imagen Docker modificada de SGLang, el modelo mantiene una memoria en disco que persiste entre peticiones y sobrevive a reinicios del servidor: lo dicho en una conversación puede recuperarse en otra posterior sin que nada se añada al prompt en forma de texto.

La relevancia de esta ficha es doble: por un lado, documenta una técnica poco habitual de memoria episódica basada en claves y valores de atención con engramas de bajo rango; por otro, advierte de que se trata de un artefacto experimental de un autor individual, con 197 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados y con un ecosistema de despliegue muy restringido (una imagen Docker concreta). No es un modelo para producción sin una evaluación propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8) con extensión de memoria episódica `Qwen3_5V15ForConditionalGeneration` |
| Parametros totales | 27 781 427 952 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 disponible en repositorio separado (`...-v15-FP8`, 28,5 GB); pesos originales en safetensors sin cuantizar |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye `model-mtp-restored.safetensors` para el cabezal MTP de decodificación especulativa |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3.8, con pipeline multimodal image-text-to-text. La capa añadida por LTM-Lab no modifica los pesos: implementa un almacén de memoria episódica en disco. Durante la lectura de un prompt, las claves y valores que calculan las capas de atención se segmentan en eventos de hasta 128 tokens (el mensaje que sigue a un mensaje de sistema siempre inicia un evento, de modo que un system prompt repetido se almacena una sola vez y no se recupera en otras conversaciones). Cada evento se guarda con un engrama de bajo rango del estado que deja en las capas recurrentes del modelo. En una petición posterior, el prompt se lee una vez para determinar qué solicita; los eventos almacenados cuyas claves atraerían su atención se recuperan mediante un voto único para todas las capas y cabezales; sus engramas se componen en el estado recurrente de la petición y el prompt se relee con las claves y valores recuperados fusionados en la atención. Nada se recupera como texto ni se añade al prompt.

La versión 15 elimina el "modelo del mundo" de la v14 (pequeños predictores ajustados al almacén, único entrenamiento de esa versión, que según el autor no ayudaron de forma medible) e incorpora un mecanismo de "sueño": tras 10 minutos sin peticiones de usuario, el servidor usa el propio modelo servido a través de su API para reproducir eventos recientes, fusionar duplicados, retirar eventos corregidos por otros posteriores, generar preguntas de "sueño" y proponer puentes entre notas que nombran la misma persona, cosa o lugar. Los sueños y juicios no se escriben en memoria ni borran nada. El repositorio incluye además `chat_template_fixed.jinja` como plantilla alternativa. No hay datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO para el modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en 16 idiomas declarados.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Memoria episódica persistente entre peticiones y entre reinicios del servidor, cuando se sirve con la imagen SGLang modificada.
- Recuperación por atención sobre claves y valores almacenados, sin inserción de texto recuperado en el prompt.
- Decodificación especulativa mediante el cabezal MTP incluido (`model-mtp-restored.safetensors`).
- Soporte de CUDA graph y caché de prefijos en el servidor SGLang modificado.
- Modo "sueño" de consolidación de memoria en periodos de inactividad.
- Afinado "uncensored" y "heretic" según los tags del autor: se declara ausencia de filtros de rechazo, sin detalle técnico verificable.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes con memoria de usuario a largo plazo: el modelo puede recordar hechos dichos en conversaciones anteriores (preferencias, datos de un proyecto, nombres) y recuperarlos en sesiones nuevas sin incluirlos en el prompt, gracias al almacén en disco y a la recuperación por atención. Adecuado cuando la privacidad del almacén local es aceptable.
- Atención al cliente multi-sesión: un mismo cliente que vuelve días después puede recibir respuestas coherentes con lo tratado previamente, con consolidación automática de notas duplicadas durante el sueño del servidor.
- Documentación técnica con contexto acumulado: en entornos de soporte interno donde varias consultas giran en torno al mismo sistema, la memoria permite enlazar notas relacionadas mediante los "puentes" entre eventos que comparten entidades.
- Investigación sobre memoria en LLM: el código de `configuration_qwen_dense_v15.py` y `modeling_qwen_dense_v15.py` sirve como referencia reproducible para experimentar con recuperación de KV y engramas de bajo rango.
- Procesamiento de imágenes con texto asociado: al ser image-text-to-text, puede emplearse en tareas de descripción, extracción o diálogo sobre imágenes, combinado con la memoria para recordar imágenes o documentos tratados antes.
- Despliegue en entornos aislados: al poder ejecutarse con la imagen Docker de SGLang y almacenamiento en disco local, encaja en escenarios on-premise donde no se quiere enviar datos a servicios externos.
- Experimentación con contenido sin filtros: para investigadores que necesitan estudiar el comportamiento de modelos sin rechazos, con la advertencia de los riesgos legales y éticos que ello implica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "resultados medidos" y "limitaciones conocidas" para la memoria episódica, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de recuperación en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 55,6 GB de repositorio; en FP8 el repositorio separado declara 28,5 GB de pesos. Para inferencia en BF16 se necesitan del orden de 56 GB o más de VRAM, sin contar caché KV ni el almacén de memoria.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; una RTX 4090 (24 GB) no cabe en BF16 y requeriría cuantización adicional no documentada.
- Consumer GPU: solo viable con la variante FP8 en GPUs con 32-48 GB (por ejemplo, RTX 6000 Ada o A6000) o mediante cuantizaciones posteriores no oficiales; no se documenta soporte GGUF.
- Despliegue: la memoria episódica requiere la imagen Docker `lovewin10/sglang-v15:nightly-dev-cu13-20260924-ffac53d7-v15` (SGLang modificado). Con transformers estándar se cargaría el modelo sin la funcionalidad de memoria. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la variante FP8 decodifica más rápido y que en ella se midió la imagen V15, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-...-v15 (este) | 27,8 B | no disponible | Sí, vía SGLang modificado | Apache 2.0 | Hugging Face, 197 descargas |
| DavidAU/Qwen3.8-27B-...-Uncensored (base) | 27,8 B | no disponible | No | Apache 2.0 | Hugging Face |
| LTM-Lab/...-v14 | 27,8 B | no disponible | Sí, con modelo del mundo | Apache 2.0 | Hugging Face |
| LTM-Lab/...-v15-FP8 | 27,8 B | no disponible | Sí | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos son idénticos al modelo base: las capacidades de generación no mejoran respecto a este; solo se añade la capa de memoria.
- La memoria episódica solo funciona con una imagen Docker concreta y modificada de SGLang; no hay soporte documentado en transformers estándar, vLLM ni otros servidores.
- La recuperación es aproximada: un evento almacenado que solo se parezca a la pregunta puede superar el voto y recuperarse, con riesgo de respuestas contaminadas por contexto irrelevante.
- El mecanismo de "sueño" usa el propio modelo para juzgar correcciones y puentes; errores del modelo pueden retirar eventos válidos o crear puentes incorrectos.
- Riesgo de alucinación no cuantificado; el afiliado "uncensored"/"heretic" implica ausencia declarada de filtros, lo que aumenta el riesgo de contenido dañino, sesgado o ilegal en producción.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datasets citados (DavidAU/Polar-STRICT-Datasets, F451-STRICT-Datasets, THE-DECKARD-Datasets), no detalladas aquí.
- Proyecto de un autor individual con 197 descargas y 0 likes: sin garantías de mantenimiento, soporte ni auditoría independiente.
- El almacén de memoria en disco implica persistencia de datos de conversaciones; deben evaluarse requisitos de privacidad y RGPD antes de usarlo con datos personales.
- No hay datos publicados de benchmarks, contexto máximo ni latencia, lo que impide validar afirmaciones de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Versión anterior v14: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v14
- Variante FP8: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15-FP8
- Imagen Docker de SGLang modificado: https://hub.docker.com/r/lovewin10/sglang-v15
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Dataset THE-DECKARD: https://huggingface.co/datasets/DavidAU/THE-DECKARD-Datasets
