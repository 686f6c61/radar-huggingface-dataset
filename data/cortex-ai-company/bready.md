# Cortex-AI-Company/Bready

## Resumen

Bready es un modelo de la familia Cortex, publicado por Cortex-AI-Company, que se presenta como un personaje conversacional que responde exclusivamente mediante emojis y comandos de barra (por ejemplo `/wait`, `/joy`, `/angry`, `/write`, `/sleep`). Segun la model card, no se trata de un modelo entrenado desde cero: es un ajuste de comportamiento sobre el modelo base `cortex-ai-nova/NOVA-Spark-4-Omni`, y los pesos no han sido modificados. El comportamiento se define mediante un system prompt embebido en la plantilla de chat (`chat_template`).

El repositorio pesa 18,4 GB y contiene pesos en safetensors con 2.166.928.384 parametros (aproximadamente 2,17 mil millones), lo que lo situa en la categoria de modelos pequenos. La arquitectura declarada en los tags es `lfm3_omni`, con pipeline `any-to-any`, lo que sugiere capacidades multimodales de entrada y salida. Incluye `custom_code`, por lo que requiere `trust_remote_code=True` para cargarse con Transformers.

Su relevancia practica es limitada fuera del contexto de personajes conversacionales o demos de interaccion basada en emojis. La model card esta redactada en ruso y no aporta datos sobre datos de entrenamiento, licencia, idiomas ni benchmarks. El tag `endpoints_compatible` indica compatibilidad con Inference Endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_omni (segun tag del repositorio); no disponible en detalle |
| Parametros totales | 2.166.928.384 (~2,17 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos originales); la model card indica que no hay GGUF |
| Idiomas soportados | no disponible (la model card esta en ruso; no se declara lista de idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors; repositorio de 18,4 GB; requiere `custom_code` |

## Arquitectura y entrenamiento

La unica informacion disponible sobre la arquitectura es el tag `lfm3_omni` y el pipeline `any-to-any`, que apuntan a un transformer multimodal con soporte de entrada y salida de varios tipos de datos. No se publican detalles sobre el numero de capas, dimension del modelo, mecanismo de atencion ni tokenizador. El modelo base es `cortex-ai-nova/NOVA-Spark-4-Omni`, del que tampoco se proporcionan especificaciones en la informacion disponible.

Respecto al entrenamiento, la model card afirma explicitamente que los pesos no han sido modificados y que el comportamiento se define mediante el system prompt embebido en la plantilla de chat. Por tanto, no hay evidencia de fine-tuning, RLHF, DPO ni de un dataset propio. No se dispone de informacion sobre tokens de entrenamiento, composicion del corpus ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de respuestas mediante emojis y comandos de barra predefinidos (`/wait`, `/joy`, `/angry`, `/angry2`, `/angry3`, `/sad`, `/write`, `/shine`, `/jumpstar`, `/sleep`, `/question1`, `/question2`, `/friend`).
- Pipeline `any-to-any`, lo que implica soporte declarado de modalidades multiples de entrada y salida (sin detalle de cuales).
- Conversacion multi-turno mediante plantilla de chat estandar de Transformers.
- Comportamiento controlado por system prompt embebido en `chat_template`, aplicable con `apply_chat_template`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision o audio mas alla del tag `any-to-any`.
- Capacidades multilingues: no disponibles; la model card esta en ruso y no se declara cobertura de idiomas.

## Casos de uso

- Demos de personajes conversacionales: el modelo responde con emojis y comandos fijos, lo que encaja en prototipos de chatbots de entretenimiento o avatares con personalidad muy restringida.
- Pruebas de integracion de plantillas de chat: sirve para validar pipelines que aplican `apply_chat_template` y necesitan un modelo con system prompt embebido.
- Experimentos de investigacion sobre control de comportamiento por prompt: al no haber cambios en los pesos, permite estudiar cuanto del comportamiento depende del `chat_template` frente al modelo base.
- Evaluacion comparativa con el modelo base `NOVA-Spark-4-Omni`: util para medir el efecto de un system prompt fijo en la salida.
- Interfaces de accesibilidad o señalizacion basada en iconos: el formato de respuesta por emojis puede mapearse a pictogramas en prototipos de comunicacion aumentativa.
- Pruebas de carga de modelos con `custom_code` en entornos de Inference Endpoints, dado el tag `endpoints_compatible`.
- Generacion de respuestas cortas y acotadas en entornos donde se busca baja verbosidad, aunque no hay datos de latencia publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,3 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,2 GB de pesos; en 4 bits, alrededor de 1,1 GB, aunque no se distribuyen ficheros GGUF y habria que generarlos a partir de los safetensors.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia poder cargar los pesos en bf16; para produccion, A10G, L4 o A100 si se necesita concurrencia.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por `custom_code`); vLLM, TGI o llama.cpp no estan confirmados para esta arquitectura `lfm3_omni` y habria que verificarlos. La model card indica que no hay GGUF, por lo que Ollama no es una opcion directa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparativa rigurosa. Se incluye una comparacion estructural basica:

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bready | ~2,17 B | no disponible | any-to-any | no disponible | Hugging Face (repo propio) |
| NOVA-Spark-4-Omni (base) | no disponible | no disponible | any-to-any (declarado) | no disponible | Hugging Face |
| Alternativas de ~2 B (p. ej. Gemma 2 2B, Qwen2.5 1.5B) | 1,5-2,6 B | 8k-32k | texto | licencias abiertas conocidas | Hugging Face, GGUF, Ollama |

La comparativa con modelos de ~2 B de proposito general no es directa porque Bready no esta disenado para tareas genericas, sino para un comportamiento conversacional restringido por prompt.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no se puede asumir uso comercial permitido.
- No hay informacion sobre sesgos; al responder solo con emojis y comandos, la utilidad informativa es minima y puede inducir a error si se interpreta como asistente general.
- Riesgo de alucinacion no evaluado; el modelo base no ha sido modificado, por lo que hereda los comportamientos del mismo.
- La model card esta en ruso y no declara idiomas soportados; el comportamiento multilingue no esta verificado.
- Requiere `trust_remote_code=True` por el tag `custom_code`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar antes de desplegar en produccion.
- No se distribuyen ficheros GGUF, lo que limita el despliegue en entornos sin GPU o con llama.cpp/Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni comunidad que lo respalde.
- El comportamiento depende enteramente del system prompt embebido; cambios en la plantilla de chat o en el tokenizador pueden alterar la salida de forma impredecible.
- No hay datos de benchmarks, latencia ni throughput; no es recomendable para cargas de produccion sin una evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cortex-AI-Company/Bready
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-4-Omni
- Referencia a tokenizador alternativo citada en la model card: `cortex-ai-nova/Bready-6.3` (no se proporciona URL directa en la informacion disponible)
