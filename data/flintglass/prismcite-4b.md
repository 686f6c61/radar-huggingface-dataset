# flintglass/PrismCite-4B

## Resumen

PrismCite-4B es un ajuste fino del modelo Qwen/Qwen3.5-4B desarrollado por Flintglass Labs, especializado en generacion de respuestas con citas verificables en entornos RAG (retrieval-augmented generation) multi-documento. El modelo aborda tres problemas concretos que los LLM generalistas resuelven mal: atribuir cada afirmacion a la fuente correcta, detectar contradicciones entre documentos y abstenerse de responder cuando la evidencia disponible no permite sostener una respuesta. Con 4.539 millones de parametros, esta pensado para despliegue en el borde (edge) o en infraestructura modesta.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico PrismCite-Hard-Corpus (3.600 escenarios en 13 dominios), generado y verificado por modelos open-weight con licencia Apache-2.0, lo que permite una trazabilidad completa de procedencia sin dependencia de datos de terceros. El autor publica una evaluacion comparativa contra el modelo base identico bajo el mismo script y configuracion de decodificacion greedy, con una mejora de 26,14 puntos en la metrica compuesta.

La relevancia actual del modelo reside en su enfoque: en lugar de competir en conocimiento general, se posiciona como un componente especializado para pipelines RAG que exigen groundedness estricta, salida JSON valida y bajo consumo de tokens. Su licencia Apache-2.0 y su tamano lo hacen atractivo para integracion en produccion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0 (repo separado); BF16 en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo PrismCite-4B-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.5-4B, un transformer denso de 4.539 millones de parametros. El ajuste fino se realizo exclusivamente sobre el split `train` de PrismCite-Hard-Corpus, compuesto por 3.600 escenarios sinteticos distribuidos en 13 dominios. El corpus fue generado y verificado a ciegas por modelos open-weight con licencia Apache-2.0 (google/gemma-4-31b-it y openai/gpt-oss-120b), sin incorporar datasets de terceros. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de especializacion: el modelo esta optimizado para producir respuestas con citas estructuradas, detectar conflictos entre fuentes y abstenerse cuando la evidencia es insuficiente. La evaluacion se realizo con decodificacion greedy (`do_sample=False`), thinking desactivado (`enable_thinking=False`) y `max_new_tokens=768`, lo que sugiere que el modelo funciona en modo no-reasoning y genera salidas JSON. El autor reporta una reduccion del 24% en tokens generados respecto al base (135,5 frente a 178,4 de media), indicando una salida mas concisa.

## Capacidades

- Generacion de texto con citas verificables: atribuye afirmaciones a documentos fuente concretos.
- Deteccion de conflictos entre documentos: identifica contradicciones en el corpus recuperado (Conflict F1 de 96,77% en la evaluacion del autor).
- Abtencion calibrada: se niega a responder cuando la evidencia no sostiene una respuesta (Abstain Acc de 100% en la evaluacion del autor).
- Salida JSON valida: 100% de validez JSON en la evaluacion reportada.
- Reduccion de citas fantasma (phantom citations): 2,67% en la evaluacion, frente al 7,00% del base.
- Especializacion en RAG multi-documento: disenado para operar sobre contextos recuperados, no como modelo de conocimiento general.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona que la evaluacion se ejecuto con thinking desactivado, pero no se detalla soporte explicito de modo thinking.

## Casos de uso

- Asistentes de documentacion tecnica con trazabilidad: el modelo recibe fragmentos recuperados de manuales o especificaciones y genera respuestas donde cada afirmacion lleva asociada su fuente, permitiendo auditar la respuesta. Adecuado por su Citation F1 de 99,12% en la evaluacion del autor.

- Verificacion de contradicciones en bases documentales: en entornos con multiples versiones de politicas, contratos o normativas, el modelo senala donde dos documentos discrepan. Su Conflict F1 de 96,77% lo hace util como capa de control de calidad documental.

- Atencion al cliente con base de conocimiento: el modelo puede gestionar consultas sobre FAQs y articulos de ayuda, absteniendose cuando la base no cubre la pregunta en lugar de alucinar. La abtencion calibrada evita respuestas inventadas en produccion.

- Analisis de literatura cientifica o legal: dado un conjunto de papers o sentencias recuperados, el modelo sintetiza hallazgos citando cada fuente y marcando discrepancias entre estudios o jurisprudencia.

- Pipelines RAG en produccion con requisito de salida estructurada: al generar JSON valido en el 100% de los casos evaluados, se integra directamente en sistemas que consumen respuestas parseables (APIs, orquestadores, validadores).

- Despliegue en el borde o en hardware modesto: con 4.539 millones de parametros y cuantizaciones GGUF Q4_K_M, puede ejecutarse en GPUs de consumo o incluso en CPU, adecuado para asistentes locales con requisitos de privacidad.

- Moderacion de contenido basada en fuentes: el modelo puede verificar si una afirmacion esta respaldada por un corpus dado, util en fact-checking automatizado o en validacion de respuestas generadas por otros modelos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `PrismCite-Hard-Corpus/hard_test` (n = 600, 5 dominios disjuntos), decodificacion greedy local:

| Modelo | Compuesta | Citation F1 | Abstain Acc | Conflict F1 | Phantom Cite | Answerable Acc | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 72,17% | 94,66% | 96,68% | 4,35% | 7,00% | 98,50% | 100,0% | 178,4 |
| flintglass/PrismCite-4B | 98,31% | 99,12% | 100,00% | 96,77% | 2,67% | 100,00% | 100,0% | 135,5 |
| Delta vs base | +26,14 pts | +4,46 pts | +3,32 pts | +92,42 pts | -4,33 pts | +1,50 pts | 0,0 pts | -42,9 (-24%) |

Baselines de referencia sin ajustar (API OpenRouter, temperature=0.0, n = 600):

| Modelo | Compuesta | Citation F1 | Abstain Acc | Conflict F1 | Phantom Cite |
|---|---:|---:|---:|---:|---:|
| openai/gpt-oss-120b | 73,55% | 95,91% | 96,21% | 4,26% | 2,17% |
| openai/gpt-oss-20b | 72,79% | 95,18% | 94,31% | 4,35% | 2,67% |
| qwen/qwen3.8-27b | 70,70% | 95,10% | 91,94% | 4,26% | 8,50% |
| qwen/qwen3.6-35b-a3b | 69,22% | 90,88% | 94,69% | 0,00% | 8,67% |

Advertencia del autor: el conjunto de test es sintetico y generado por el mismo pipeline que el de entrenamiento, por lo que las puntuaciones miden generalizacion a dominios sinteticos no vistos, no a corpus RAG redactados por humanos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos (4.539 millones de parametros a 2 bytes), mas overhead de contexto y KV cache.
- VRAM estimada en GGUF Q8_0: aproximadamente 4,8 GB.
- VRAM estimada en GGUF Q5_K_M: aproximadamente 3,2 GB.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 2,7 GB.
- GPU recomendadas: A100 o H100 para BF16 con contextos largos y alto throughput; RTX 4090, RTX 3090 o RTX 4080 para BF16 en single-GPU; GPUs de consumo con 8 GB o mas para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q5_K_M en GPUs con 4-8 GB de VRAM; en Q8_0 requiere al menos 6 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors BF16; transformers para integracion directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor reporta una reduccion del 24% en tokens generados respecto al base, lo que reduce el coste de decodificacion de forma proporcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCite-4B | 4.539 M | no disponible | RAG con citas, deteccion de conflictos, abtencion | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-4B | 4.539 M | no disponible | Modelo generalista base | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b | 20.000 M (aproximado) | no disponible | Modelo generalista con razonamiento | Apache-2.0 | Hugging Face |
| qwen/qwen3.8-27b | 27.000 M (aproximado) | no disponible | Modelo generalista | no disponible | API OpenRouter |

Frente al modelo base, PrismCite-4B mejora la metrica compuesta en 26,14 puntos y multiplica por mas de 20 el Conflict F1 (de 4,35% a 96,77%). Frente a modelos generalistas de mayor tamano evaluados como referencia, mantiene una ventaja clara en deteccion de conflictos y abtencion, aunque estos ultimos no fueron ajustados para la tarea.

## Limitaciones y advertencias

- El corpus de evaluacion es sintetico y generado por el mismo pipeline que el de entrenamiento; los resultados no garantizan el mismo rendimiento en corpus RAG redactados por humanos.
- El modelo solo soporta ingles segun la model card; su uso en castellano u otros idiomas no esta validado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar el tamano maximo de contexto recuperado.
- Riesgo de alucinacion no eliminado: aunque el Phantom Cite es bajo (2,67%), no es cero.
- Especializacion estrecha: no es un modelo de conocimiento general; su uso fuera de tareas RAG con citas puede degradar el rendimiento respecto al base.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o toxicidad.
- Sin datos de tool calling ni soporte de agentes multi-paso, lo que limita su integracion en pipelines agenticos complejos.
- El modelo fue creado en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, por lo que carece de validacion independiente de la comunidad.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el comportamiento en dominios fuera del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCite-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCite-4B-GGUF
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
