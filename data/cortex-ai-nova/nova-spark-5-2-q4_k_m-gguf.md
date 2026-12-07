# cortex-ai-nova/NOVA-Spark-5.2-Q4_K_M-GGUF

## Resumen

NOVA-Spark-5.2 es un modelo de lenguaje de tipo transformer decoder-only con aproximadamente 20.900 millones de parametros, publicado por cortex-ai-nova dentro del ecosistema denominado NOVA UNIVERSE y atribuido al desarrollador Alexander Semenov. El repositorio concreto que nos ocupa es una cuantizacion GGUF Q4_K_M, generada mediante la herramienta gguf-my-repo, pensada para inferencia local con llama.cpp y compatible con text-generation-inference. El modelo base no se distribuye en este repositorio: solo se ofrecen los pesos cuantizados.

El modelo se presenta como un asistente conversacional afinado por instrucciones, con enfasis declarado en "inteligencia emocional", adherencia estricta al system prompt y velocidad de generacion. La model card menciona tres idiomas (ingles, kazajo y ruso) y un pipeline de entrenamiento basado en datos sinteticos propietarios, distillation de personalidad y refuerzo de seguimiento de instrucciones. No se documentan detalles de arquitectura interna, numero de tokens de entrenamiento ni resultados de evaluacion.

La relevancia practica del modelo es limitada pero concreta: ofrece un checkpoint de ~21B en formato GGUF cuantizado a 4 bits, con licencia Apache 2.0, lo que permite desplegarlo en hardware de consumo de gama alta y en entornos donde se requiere un asistente multilingue con cobertura de ruso y kazajo. La ausencia de benchmarks publicos y de documentacion tecnica detallada obliga a tratarlo con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles) |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repo solo distribuye esta cuantizacion |
| Idiomas soportados | en, kk (kazajo), ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer decoder-only de ~20,9B parametros. La model card describe un proceso de alineamiento en tres etapas: generacion de arboles de tareas sinteticas que simulan logica tecnica, programacion y dialogos creativos multi-turno; "personality distillation", consistente en filtrar respuestas secas o genericas para promover un tono mas humano; y un refuerzo de seguimiento de instrucciones (RL) orientado a respetar restricciones anidadas del system prompt sin degradar la precision de la respuesta principal. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset (el unico dataset referenciado es cortex-ai-nova/Insider-Nano) ni si se aplicaron tecnicas como DPO, PPO o decodificacion especulativa.

El unico dato verificable sobre el pipeline es la publicacion del checkpoint en formato GGUF Q4_K_M mediante gguf-my-repo, lo que sugiere que el modelo base se entreno en safetensors y se cuantizo posteriormente. No hay informacion sobre atencion lineal, SSM, mezcla de expertos ni innovaciones arquitectonicas concretas; la afirmacion de "30-40% mas rapido que arquitecturas base estandar" que aparece en la model card no viene acompanada de metodologia de medicion ni de datos reproducibles.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Seguimiento de instrucciones y adherencia al system prompt, con resistencia declarada a intentos de jailbreak.
- Estilo de respuesta orientado a empatia, humor e ironia ("inteligencia emocional" segun el autor).
- Capacidades multilingues en ingles, kazajo y ruso; la model card destaca un nivel alto de ruso idiomatico.
- Soporte de roleplay y diseno de personajes.
- Integracion declarada con el cliente NOVA UNIVERSE.
- Compatibilidad con text-generation-inference y llama.cpp por el formato GGUF.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistencia conversacional en ruso y kazajo: el modelo cubre ambos idiomas de forma nativa segun la model card, lo que lo hace util para atencion al usuario en mercados de Asia Central donde la oferta de modelos abiertos es escasa.
- Chatbot de personaje o roleplay: el entrenamiento con "personality distillation" y el enfasis en tono humano lo orientan a experiencias de conversacion con personalidad definida, como asistentes virtuales de marca o companeros de practica de idiomas.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M (~15,8 GB de repo), puede ejecutarse con llama.cpp u Ollama en equipos con 16-24 GB de VRAM, sin dependencia de la nube.
- Generacion creativa de dialogos: util para guionizacion, escritura de dialogos de videojuegos o generacion de variantes de texto con tono coloquial en ruso.
- Prototipado rapido de asistentes con restricciones de system prompt: el enfasis del autor en el cumplimiento de reglas anidadas encaja en pruebas de concepto donde se necesita que el modelo mantenga un rol fijo.
- Traduccion y adaptacion de estilo entre ingles y ruso: aunque no se documenta como modelo de traduccion, su cobertura bilingue permite tareas de reescritura y adaptacion de registro.
- Base para fine-tuning ligero: al ser Apache 2.0 y estar disponible en safetensors (modelo base) y GGUF, puede servir como punto de partida para ajustes especificos, siempre que se valide su calidad previamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, y la afirmacion de velocidad superior (30-40%) carece de metodologia y datos de soporte.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 13-15 GB para los pesos, mas overhead de contexto KV cache; en la practica se recomienda un minimo de 16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB) para contexto largo; A100/H100 solo si se necesita servir a multiples usuarios.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizaciones mas agresivas no publicadas en este repo, potencialmente en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI) y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones reproducibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-5.2 Q4_K_M | ~20,9B | no disponible | Apache 2.0 | GGUF | Multilingue en/kk/ru, sin benchmarks publicos |
| Mistral Small 3 (24B) | 24B | 32k | Apache 2.0 | safetensors, GGUF | Benchmarks publicos, amplia adopcion |
| Gemma 2 27B | 27B | 8k | Gemma license | safetensors, GGUF | Buen rendimiento en razonamiento, licencia con restricciones |
| Qwen2.5 14B | 14B | 128k | Apache 2.0 | safetensors, GGUF | Fuerte en codigo y multilingue, benchmarks publicos |

La comparacion es orientativa: NOVA-Spark-5.2 no publica evaluaciones que permitan situarlo frente a estas alternativas, y su cobertura de kazajo es un diferenciador que los modelos citados no ofrecen de forma explicita.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no hay evidencia cuantitativa de calidad en razonamiento, codigo o matematicas.
- Documentacion tecnica incompleta: se desconoce la longitud de contexto, la composicion del dataset y los detalles de alineamiento.
- Riesgo de alucinacion no evaluado; el entrenamiento con datos sinteticos propietarios puede amplificar sesgos del generador sintetico.
- La model card contiene afirmaciones no verificables (velocidad 30-40% superior, "record-breaking speed") sin metodologia.
- Cobertura limitada a tres idiomas; el castellano no esta declarado como soportado.
- El enfasis en "lealtad al creador" y resistencia a jailbreak puede derivar en respuestas rigidas o rechazos injustificados ante prompts legitimos.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion independiente desaconseja su uso en produccion sin validacion previa.
- Solo se distribuye la cuantizacion Q4_K_M en este repositorio; no hay versiones de mayor precision en el mismo.
- Riesgo de inconsistencia en la model card: la seccion rusa menciona "NOVA-Spark-5.1" en lugar de 5.2, lo que sugiere falta de revision editorial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-5.2-Q4_K_M-GGUF
- Organizacion en Hugging Face: https://huggingface.co/cortex-ai-nova
- Cliente NOVA UNIVERSE: https://nova-universe-ai.vercel.app
- Dataset referenciado: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
