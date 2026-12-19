# Davizig10jojo/qwen2.5-0.5b-sft-v5

## Resumen

qwen2.5-0.5b-sft-v5 es un ajuste fino supervisado (SFT) en portugues de un Qwen2.5-0.5B previamente sometido a entrenamiento continuo (CPT) con unos 209 millones de tokens en portugues. Lo publica el usuario Davizig10jojo en Hugging Face y esta orientado a ejecutarse en moviles modestos, como un Moto G34 5G con 4 GB de RAM, con pesos en fp32 y una cuantizacion GGUF Q4_K_M de unos 398 MB.

El modelo resuelve el problema de disponer de un asistente conversacional en portugues de Brasil con huella de memoria minima y respuestas breves (mediana de 18 tokens en las pruebas locales del autor), evitando la verbosidad de iteraciones anteriores. Su relevancia actual es acotada: se trata de un experimento personal de ajuste en un modelo de 494 millones de parametros, sin benchmarks publicados y con licencia "other" que restringe el uso comercial por la inclusion de datos CC-BY-NC-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (familia Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible; pesos fp32 en el repo |
| Idiomas soportados | Portugues (pt) |
| Licencia | other (uso personal/gratuito; fuentes con CC-BY-NC-4.0) |
| Formato de pesos | safetensors (fp32) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

Modelo denso Qwen2 de 0,5B parametros partido de un checkpoint de CPT en portugues (`Davizig10jojo/qwen2.5-0.5b-cpt-shard-4`, Qwen2.5-0.5B base mas ~209 millones de tokens de CPT en PT). Sobre esa base se aplica un SFT de una epoca (~7 h 04 min, 53,45 millones de tokens de entrenamiento) con el dataset `SFT-Mix-PT-BR-v5`: 136.202 ejemplos de entrenamiento y 200 de validacion, 53,99 millones de tokens, con un 59,2 % de respuestas cortas.

El formato de entrenamiento es ChatML multi-turno con loss unicamente en la respuesta del asistente y terminador `<|endoftext|>` (token 151643) con peso 10x en el loss. El loss de validacion paso de 1,4799 a 1,0739. La mezcla combina datos de gigaverbo v3 reamostrado (general, matematicas, instrucciones, reescritura/traduccion, codigo, salida estructurada, resumen y rechazos cortos), replay (canarim, wiki_chat, dolci_aya, dolci_precise_if_en), destilacion filtrada propia, ejemplos escritos a mano, identidad variada y saludos. Parte de los datos provienen de destilacion via NVIDIA NIM con profesores `qwen/qwen4-35b-a3b` y `thinkingmachines/inkling-2-small`.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil con formato ChatML.
- Conversacion multi-turno: el autor reporta que recuerda nombre y ciudad en el contexto.
- Respuestas breves y controladas (mediana de 18 tokens en pruebas locales).
- Salida estructurada y resumen (presentes en la mezcla de entrenamiento).
- Rechazo corto ante peticiones daninas (categoria "harmful" del mix).
- Identidad variada sin citar empresa y sin declararse ChatGPT.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en movil de gama baja: con GGUF Q4_K_M (~398 MB) y 4 GB de RAM, el modelo cabe en un Moto G34 5G mediante PocketPal, con temperatura ~0,6, top_p 0,95, top_k 30 y limite de generacion de 150-200 tokens.
- Chat multi-turno en portugues de Brasil: el entrenamiento con ChatML multi-turno y loss solo en la respuesta del asistente permite mantener contexto de conversacion (nombre, ciudad) en intercambios sucesivos.
- Generacion de respuestas cortas para interfaces de mensajeria: la mediana de 18 tokens y el terminador con peso 10x reducen la verbosidad, util en bots de mensajeria con pantallas pequenas.
- Resumen de texto en portugues: la mezcla incluye ejemplos de summarization, adecuado para resumenes breves de mensajes o notas.
- Salida estructurada sencilla: el mix contiene ejemplos de structured_output, util para extraer campos de texto en portuguess con plantillas ChatML.
- Rechazo de peticiones daninas: la categoria harmful del mix entrena recusas cortas, aplicable como filtro conversacional ligero.
- Prototipado y experimentacion de SFT en portugues: el dataset y la receta (ChatML, loss en asistente, peso del terminador) sirven de referencia para ajustes de modelos de 0,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta verificaciones locales cualitativas del 2026-12-19: 19/19 generaciones detenidas via token 151643 en fp32, 10/10 limpias con llama-cli en GGUF Q4_K_M y mediana de 18 tokens por respuesta. Se trata de sondas con muestra pequena, no de un benchmark.

## Requisitos de hardware

- VRAM estimada: ~0,4 GB con GGUF Q4_K_M; ~2 GB con pesos fp32 (494M parametros).
- GPU recomendadas: no requiere GPU; disenado para CPU en movil (Moto G34 5G, 4 GB de RAM). En escritorio cabe en cualquier GPU consumer, incluso integradas.
- Cabe en GPU consumer: si, en cualquier GPU con 1-2 GB de memoria disponible, y en CPU.
- Opciones de despliegue: llama.cpp (llama-cli con el GGUF Q4_K_M), PocketPal en Android, y carga directa de safetensors fp32 en frameworks compatibles con Qwen2.
- Latencia y throughput: no disponibles. El autor indica ~7 h 04 min de entrenamiento en su entorno, sin datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-sft-v5 | 494M | No disponible | Sin benchmarks; sondas locales | other (uso personal/gratuito) | Hugging Face, GGUF Q4_K_M |
| Qwen2.5-0.5B (base) | ~494M | No disponible | Benchmarks oficiales de Qwen no incluidos en la informacion | Apache-2.0 (segun familia Qwen2.5, no confirmado en esta ficha) | Hugging Face |
| Davizig10jojo/qwen2.5-0.5b-cpt-shard-4 | ~494M | No disponible | Sin benchmarks | other | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para cuantificar diferencias de rendimiento frente a Qwen2.5-0.5B base u otros modelos de 0,5B.

## Limitaciones y advertencias

- Contenido debil y repetitivo en cultura y cotidiano segun las propias pruebas del autor; el consejo sobre moviles sigue siendo malo.
- Recepcion de bolo incompleta (~129 tokens) y desliz factual puntual en GGUF (capital "no estado de Sao Paulo").
- Con decodificacion greedy, el saludo degenera en formula unica y las respuestas largas pueden escapar hasta el limite de generacion.
- Ventana de contexto no documentada; no se recomienda para tareas que dependan de contexto largo.
- Licencia "other" con datos de entrenamiento bajo CC-BY-NC-4.0 (Canarim): restringe el uso comercial; el autor indica uso personal/gratuito.
- Riesgo de alucinacion propio de un modelo de 0,5B y de un SFT sin RLHF/DPO documentado.
- Sin soporte documentado de tool calling, agentes ni capacidades multimodales.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v5
- Dataset de SFT: https://huggingface.co/datasets/Davizig10jojo/SFT-Mix-PT-BR-v5
- Checkpoint base de CPT: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-4
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
