# AhmedIbrahim491/qwen2.5-0.5b-urdu-cpt

## Resumen

AhmedIbrahim491/qwen2.5-0.5b-urdu-cpt es un modelo de lenguaje compacto de 494 millones de parametros derivado de Qwen/Qwen2.5-0.5B, desarrollado por el usuario AhmedIbrahim491 como proyecto de asignatura universitaria. El objetivo es disponer de un LLM bilingue urdu-ingles de tamano reducido, capaz de mantener conversaciones en urdu y en ingles con un coste computacional minimo.

El modelo se construye en dos fases: un preentrenamiento continuado (continual pre-training, CPT) sobre texto en urdu limpio y deduplicado mezclado con un buffer de repeticion en ingles (FineWeb-Edu y Wikipedia) para mitigar el olvido catastrofico, seguido de un ajuste supervisado (SFT) con plantilla ChatML sobre una mezcla bilingue de instrucciones. La arquitectura base es un transformer decoder-only de Qwen2.5, con 494.032.768 parametros y licencia Apache 2.0.

Su relevancia radica en que cubre un nicho poco atendido: modelos conversacionales pequenos con soporte real de urdu, desplegables en hardware de consumo. No obstante, al tratarse de un modelo de 0,5B sin evaluacion publicada, sus capacidades factuales y de razonamiento son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 (aproximadamente 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only con atencion causal estandar, y se somete a un preentrenamiento continuado sobre un corpus de urdu propio (Assignment-1) combinado con FineWeb-2 en subconjunto `urd_Arab` y Wikipedia en urdu. Para reducir el olvido catastrofico se intercala un buffer de repeticion en ingles compuesto por FineWeb-Edu y Wikipedia en ingles.

Tras el CPT se aplica un ajuste supervisado (SFT) con la plantilla ChatML y perdida calculada solo sobre los turnos del asistente (assistant-only loss). La mezcla de instrucciones es bilingue e incluye los datasets large-traversaal/urdu-instruct, CohereLabs/aya_dataset y yahma/alpaca-cleaned. No se menciona el uso de RLHF, DPO ni decodificacion especulativa, ni se detalla el numero de tokens de entrenamiento ni la composicion exacta de la mezcla.

## Capacidades

- Generacion de texto conversacional en urdu e ingles con formato ChatML (roles system, user, assistant).
- Instrucciones bilingues: el prompt de sistema sugerido indica que responda en el idioma de la peticion del usuario salvo que se solicite traduccion.
- Traduccion urdu-ingles y viceversa de forma implicita, segun el prompt de sistema de la model card.
- Conversacion multi-turno mediante la plantilla de chat de Qwen.
- Capacidades de razonamiento, codigo y matematicas: no evaluadas ni documentadas; en un modelo de 0,5B son previsiblemente muy limitadas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional en urdu para atencion al cliente de bajo coste: el modelo puede gestionar dialogos multi-turno con la plantilla ChatML y responder en el idioma del usuario; su tamano permite desplegarlo en una unica GPU de consumo o incluso en CPU.
- Traduccion basica urdu-ingles en pipelines internos: util como primer paso para normalizar texto en urdu antes de pasarlo a un modelo mayor o a un sistema de busqueda; requiere validacion humana por la tasa de errores esperada.
- Prototipado academico y docencia: sirve como referencia reproducible de un pipeline CPT + SFT bilingue con datasets publicos, ideal para cursos de NLP.
- Generacion de respuestas cortas en aplicaciones de chat con presupuesto de inferencia minimo: al ocupar menos de 1 GB en pesos sin cuantizar, encaja en entornos con recursos muy restringidos.
- Experimentos de investigacion sobre olvido catastrofico: el uso de un buffer de repeticion en ingles permite estudiar el equilibrio entre adaptacion al urdu y retencion del ingles.
- Filtrado o etiquetado ligero de texto en urdu: clasificacion de intenciones o generacion de respuestas plantilla en un sistema mayor, siempre con revision posterior.
- Base para ajuste fino posterior (LoRA/SFT) en dominios concretos en urdu, aprovechando que ya dispone de competencia linguistica inicial en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para pesos (494M parametros) mas overhead de activaciones y cache KV, en torno a 1,5-2 GB en funcion de la longitud de secuencia.
- En cuantizacion de 8 bits: aproximadamente 0,5-0,7 GB; en 4 bits: aproximadamente 0,3-0,5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); tambien viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama media o superior.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AhmedIbrahim491/qwen2.5-0.5b-urdu-cpt | 494M | No disponible (heredado de Qwen2.5-0.5B) | ur, en | Apache 2.0 | CPT + SFT en urdu; sin benchmarks publicados |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 tokens (segun documentacion de Qwen2.5, no verificada en esta ficha) | Multilingue amplio | Apache 2.0 | Modelo base; mejor cobertura multilingue pero menos especializado en urdu |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | Multilingue amplio | Apache 2.0 | Version instruct del base; referencia directa de calidad conversacional |

No se dispone de datos de rendimiento comparativos publicados para el modelo especializado en urdu.

## Limitaciones y advertencias

- Con 0,5B de parametros, los errores factuales y las alucinaciones son frecuentes, especialmente en urdu, segun reconoce el propio autor.
- El modelo no ha sido ajustado en seguridad (not safety-tuned); puede generar contenido inapropiado o sesgado.
- El tokenizador de Qwen consume aproximadamente 3 tokens por palabra en urdu frente a 1,1 en ingles, lo que reduce de forma efectiva la ventana de contexto disponible para texto en urdu.
- No se han publicado evaluaciones cuantitativas (benchmarks, tasas de alucinacion, comparativas), por lo que el rendimiento real es desconocido.
- La model card indica "Urdu continually pre-trained base model (no SFT)" en la descripcion inicial pero describe una fase de SFT posterior; esta inconsistencia debe tenerse en cuenta al integrar el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no exime de la responsabilidad sobre los sesgos y errores del modelo.
- Para produccion se recomienda validacion humana, filtros de salida y, si el caso de uso exige precision factual, un modelo mayor o tecnicas de recuperacion aumentada (RAG).

## Enlaces

- Hugging Face: https://huggingface.co/AhmedIbrahim491/qwen2.5-0.5b-urdu-cpt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset urdu-instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Alpaca cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
