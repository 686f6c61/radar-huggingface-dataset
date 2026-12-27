# masterofnone00/qwen3-4b-jsmill-persona-merged

## Resumen

`masterofnone00/qwen3-4b-jsmill-persona-merged` es un ajuste fino del modelo Qwen3-4B de Unsloth (base: `unsloth/Qwen3-4B`) que responde en primera persona encarnando la figura del filosofo britanico John Stuart Mill (1806-1873). El modelo resultante se ha fusionado con el adaptador LoRA en pesos de 16 bits, por lo que se distribuye como un checkpoint completo listo para cargar con `transformers`, sin necesidad de aplicar el adaptador por separado.

El proposito del modelo es conversacional y de rol: simula el estilo argumentativo de Mill, apoyandose en el utilitarismo cualitativo, el principio del dano y la defensa de la libertad de expresion, ademas de distinguir leyes de produccion frente a leyes de distribucion. Se entreno sobre un conjunto de 1.800 conversaciones revisadas (version 2; la version 1 partia de 1.500) y el autor reporta mejoras cualitativas respecto a la version anterior, sin benchmarks numericos publicados.

Su relevancia es limitada y muy especifica: se trata de un modelo de nicho con 18 descargas y 0 likes en el Hub, orientado a experimentos de roleplay filosofico o educativos. El contexto y el entrenamiento proceden del propio Qwen3-4B, aunque el autor no detalla en la informacion disponible la ventana de contexto utilizada durante el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del autor (heredada de Qwen3-4B; el autor no la especifica) |
| Tipos de cuantizacion | No consta el detalle; existe version GGUF aparte (`masterofnone00/qwen3-4b-jsmill-persona-GGUF`) y la version fusionada se distribuye en 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 16,1 GB; tambien disponible GGUF y adaptador LoRA aparte) |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | unsloth/Qwen3-4B |
| Version | v2 (v1 accesible con `revision="v1"`) |
| Dataset | masterofnone00/js-mill-train (1.800 conversaciones revisadas en v2) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B, con tokenizacion y configuracion idiomatica de Qwen3. Sobre esa base se aplico un ajuste fino con LoRA (el adaptador tambien se publica en `masterofnone00/qwen3-4b-jsmill-persona`) y posteriormente se fusiono en pesos de 16 bits. La mayor parte del entrenamiento se realizo con un prompt de sistema especifico que define la identidad de Mill, sus principios, la longitud maxima de respuesta (120 palabras) y una restriccion explicita de no inventar citas, fechas ni numeros de pagina.

La version 2 se reentreno desde cero sobre 1.800 conversaciones revisadas en lugar de las 1.500 de la version 1, e incorpora 150 respuestas de debate en las que el modelo contesta a otros dos filosofos. No continua desde la version 1. El autor no documenta uso de RLHF/DPO ni detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con control de personaje mediante prompt de sistema.
- Razonamiento argumentativo y debate filosofico en primera persona (utilitarismo, liberalismo, principio del dano, representacion proporcional, cooperativas obreras).
- Respuesta a preguntas de la actualidad adaptandola a la voz de Mill (la version 2 elimina los descargos del tipo "no vivi para ver...").
- Debate frente a otros filosofos en conversaciones de varios turnos.
- Funcionamiento en modo no-thinking: el exemple del autor usa `tokenizer_encode_kwargs={"enable_thinking": False}`.
- Soporte de chat multi-turno a traves de `pipeline("text-generation")` con lista de mensajes.

## Casos de uso

- Simulador educativo de filosofia politica: en clase o en un entorno de aprendizaje, el modelo mantiene un rol concreto para que el estudiante interrogue a una aproximacion de Mill y compare posturas utilitaristas con otras corrientes.
- Prototipos de roleplay y chatbots tematicos: util como base para experimentos de personajes historicos en aplicaciones de conversacion, gracias a la disponibilidad de adaptador LoRA, pesos fusionados y GGUF.
- Generacion de borradores argumentativos con estilo victoriano: puede usarse como herramienta de lluvia de ideas o de redaccion estilistica (nunca como cita autorizada), por ejemplo para ensayos comparados de libre expresion.
- Debates guiados entre varios modelos: el autor entreno 150 respuestas de debate contra otros filosofos, lo que permite encajarlo en entornos de debate multi-agente (Mill, Marx, Bakunin).
- Evaluacion de tecnicas de fusion de adaptadores (merge) y de cuantizacion: el repositorio permite comparar el adaptador LoRA en 4 bits frente al modelo fusionado en 16 bits y frente al GGUF.
- Investigacion en control de personaje y alucinacion en modelos pequenos: la model card documenta explicitamente errores factuales sobre la biografia de Mill, lo que lo convierte en un caso de estudio para medir alucinacion biografica.
- Ejemplos de despliegue ligero en hardware de consumo: al ser 4B con licencia Apache 2.0 y formato GGUF, puede integrarse en demos locales con Ollama, llama.cpp o `transformers` en una GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor ofrece unicamente una comparacion cualitativa entre versiones, evaluada a ojo sobre 19 preguntas y 2 prompts de debate repetidos tres veces a temperatura 0,4:

| Metrica | v1 | v2 |
|---|---|---|
| Descargos tipo "no vivi para ver..." | 16 de 63 respuestas | 0 de 63 respuestas |
| Longitud media de respuesta (19 preguntas) | 82 palabras | 104 palabras |

La comparacion se hizo con el adaptador LoRA sobre el base en 4 bits; el autor aclara que los ficheros fusionados y GGUF pueden responder de forma ligeramente distinta. No hay cifras de MMLU, HumanEval, GSM8K ni metricas automaticas.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 16 bits (4B) en torno a 8-9 GB en FP16/BF16, mas KV cache y overhead de runtime; en 4 bits (GGUF Q4 o equivalente) aproximadamente 3-4 GB.
- GPU recomendada: H100, A100 o GPUs de 24 GB (RTX 3090/4090) para FP16 sin problemas; tarjetas de 8-12 GB si se cuantiza a 4-8 bits.
- Consumer GPU: cabe en RTX 4090 (24 GB) en 16 bits y tambien en GPUs de 8 GB o incluso integradas con cuantizacion GGUF agresiva.
- Opciones de despliegue: `transformers` (con `device_map="auto"`), text-generation-inference (el author lo etiqueta), llama.cpp/Ollama/LM Studio mediante los ficheros GGUF del otro repositorio; vLLM no esta declarado por el autor.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor recomienda `max_new_tokens=240`, `temperature=0.7` y desactivar thinking para reducir coste de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `masterofnone00/qwen3-4b-jsmill-persona-merged` (v2) | ~4B | no disponible | Sin benchmarks; evaluacion cualitativa del autor | apache-2.0 | Hub; adaptador LoRA y GGUF separados |
| `masterofnone00/qwen3-4b-jsmill-persona` (LoRA) | ~4B base + adaptador | no disponible | Adaptador; mismo dataset v2 | apache-2.0 | Repositorio de adaptador |
| `masterofnone00/qwen3-4b-jsmill-persona-GGUF` | ~4B cuantizado | no disponible | Deriva del modelo fusionado | apache-2.0 | Repositorio GGUF |
| `unsloth/Qwen3-4B` (base) | ~4B | no disponible en esta ficha | Base generalista; no especializada en personaje | apache-2.0 (heredada) | Hub |

No se dispone de comparacion cuantitativa frente a otros modelos de roleplay filosofico en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion biografica documentada: el autor cita un caso en el que el modelo afirmo que la madre de Mill no tuvo otros hijos y que ella le enseno a leer, cuando Mill era el mayor de nueve y recibio instruccion de su padre. No fiarse de fechas, hechos ni citas.
- Deriva de rol: el autor indica que el modelo pierde el hilo, se contradice o adopta posiciones poco caracteristicas de Mill mas a menudo que sus modelos de Marx y Bakunin. Recomienda comparar con la v1.
- Contenido generado artificialmente: muchas respuestas de entrenamiento fueron escritas o reescritas por una IA y no se verificaron fact-by-fact, por lo que no deben citarse como palabras de John Stuart Mill.
- Riesgo de alucinacion en general: al ser un modelo de 4B especializado, puede fabricar fuentes y detalles; el prompt de sistema refuerza la restriccion de no inventar, pero no la garantiza.
- Limitado al ingles (`language: en`); no hay datos de rendimiento multilingue.
- Contexto: no se documenta en la modelcard la ventana de contexto usada durante el ajuste, por lo que el rendimiento en conversaciones largas es incierto.
- No es asesoramiento: el autor aclara que las respuestas no constituyen consejo ni vision equilibrada del pensamiento de Mill.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo persona es un ajuste comunitario con muy baja adopcion (18 descargas, 0 likes); no es un modelo mantenido ni auditado.
- DeepSpeed y sistemas de alta concurrencia: no hay informacion sobre rendimiento en despliegues a gran escala.

## Enlaces

- Repositorio Hugging Face (merged): https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona-merged
- Adaptador LoRA: https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona
- Ficheros GGUF: https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofnone00/js-mill-train
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B
