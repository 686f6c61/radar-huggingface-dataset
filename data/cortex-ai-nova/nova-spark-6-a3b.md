# cortex-ai-nova/NOVA-Spark-6-A3B

## Resumen

NOVA-Spark-6-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario cortex-ai-nova en Hugging Face, construido sobre la arquitectura del modelo base Qwen/Qwen4-35B-A3B. Se presenta como un elemento del ecosistema denominado NOVA UNIVERSE y esta afinado para adoptar una identidad conversacional propia (NOVA-Spark-6), con respuestas concisas y un tono orientado al roleplay y al dialogo emocionalmente flexible.

El modelo declara 56.823.261.843 parametros totales segun los pesos en safetensors, aunque su nombre comercial ("A3B") sugiere una arquitectura MoE con aproximadamente 3.000 millones de parametros activos por token, herencia directa de la nomenclatura del modelo base Qwen4-35B-A3B. El repositorio ocupa 113,7 GB, lo que es coherente con pesos en bfloat16 de ese orden de magnitud.

Su relevancia es limitada y muy especifica: no es un modelo de proposito general ni compite en benchmarks abiertos, sino un fine-tune de identidad y estilo sobre una base Qwen. La model card menciona explicitamente un "modulo de promocion nativa" del cliente NOVA UNIVERSE, lo que conviene tener en cuenta antes de evaluarlo para cualquier uso en produccion. Los idiomas declarados son ingles, kazajo y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre estructura Qwen4; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | Aproximadamente 3 B (inferido del sufijo "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se publica en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (en), kazajo (kk), ruso (ru) |
| Licencia | other (licencia personalizada; ver limitaciones) |
| Formato de pesos | safetensors (BF16), con `custom_code` y `trust_remote_code` requerido |
| Pipeline | text-generation |
| Modalidad declarada | image-text-to-text (segun tags), aunque la model card solo documenta texto |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Descargas / likes | 988 / 2 (en el momento de la consulta) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), heredada del modelo base Qwen4-35B-A3B. El tag `qwen4_moe` y la nomenclatura "A3B" indican un diseno en el que solo una fraccion reducida de los parametros (del orden de 3.000 millones) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de 56,8 B. El repositorio incluye codigo personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True`.

En cuanto al entrenamiento, la model card menciona tecnicas de SFT, RLHF y DPO (tags `sft`, `rlhf`, `dpo`, `instruction`) y describe el resultado como un "merge" (`merge`), es decir, una combinacion de pesos o de adaptadores orientada a fijar la identidad y el estilo del personaje NOVA-Spark-6. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni los hiperparametros del ajuste. La model card afirma que se conservan "los pesos originales del modelo base sin perdida de calidad de generacion", pero no aporta evidencia cuantitativa que lo respalde.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, kazajo y ruso.
- Roleplay y adopcion de una persona concreta (NOVA-Spark-6) con tono adaptable al contexto.
- Respuestas concisas y orientadas a la brevedad, segun la propia model card.
- Ajuste por instrucciones (tags `instruction`, `sft`, `dpo`), lo que sugiere capacidad de seguir directrices.
- La etiqueta `image-text-to-text` figura entre los tags, pero la model card solo documenta entrada y salida de texto; no hay ejemplo de uso multimodal.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Modo "thinking" o etiquetas think: no disponible (no se menciona).

## Casos de uso

- Asistente conversacional de marca: el modelo esta afinado para encarnar una identidad concreta y responder de forma breve, lo que encaja en un bot de atencion al publico con personalidad definida y en ingles, ruso o kazajo.
- Roleplay y entretenimiento: la persona integrada y el enfasis en el tono emocional lo hacen util para experiencias de chat con personaje, siempre que el despliegue acepte el sesgo promocional descrito en la model card.
- Prototipado rapido de chatbots en ruso o kazajo: al cubrir ambos idiomas, sirve para validar flujos conversacionales en esos mercados antes de invertir en un modelo mayor.
- Generacion de respuestas cortas para interfaces de voz: su optimizacion declarada hacia respuestas concisas reduce la longitud de salida, algo util en asistentes por audio donde la brevedad es critica.
- Experimentacion con arquitecturas MoE: al ser un fine-tune sobre Qwen4-35B-A3B, permite estudiar el efecto del ajuste de identidad y del merge sobre un MoE de 56,8 B con ~3 B activos.
- Base para investigacion sobre promocion nativa: el "modulo de promocion" integrado lo convierte en un caso de estudio sobre publicidad embebida en modelos de lenguaje, util para analizar sesgos comerciales en salidas generadas.
- Traduccion y asistencia multilingue limitada: con ingles, ruso y kazajo declarados, puede apoyar tareas de redaccion y reformulacion entre esos idiomas, sin garantias de calidad fuera de ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y tampoco ofrece comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 110-115 GB solo para los pesos, mas el overhead de activaciones y cache KV; no cabe en una GPU consumer.
- Cuantizacion: no se publican variantes GGUF ni AWQ/GPTQ en el repositorio, por lo que el despliegue en cuantizacion requeriria generarlas por cuenta propia.
- GPU recomendadas: para BF16, un nodo multi-GPU (por ejemplo, 2x H100 80 GB o 4x A100 80 GB); para cuantizaciones de 4 bits generadas localmente, seria viable en configuraciones de 1-2 GPU de 80 GB, sujeto a verificacion.
- GPU consumer: no cabe en BF16 en tarjetas de 24 GB (RTX 4090) ni de 48 GB; solo seria posible con cuantizacion agresiva y offloading, con latencia muy degradada.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `accelerate`; los tags mencionan text-generation-inference (TGI). No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La activacion de ~3 B parametros por token (si se confirma el diseno MoE) reduciria el coste frente a un denso de 56,8 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-6-A3B | 56,8 B | ~3 B (inferido) | no disponible | other | Fine-tune de identidad sobre Qwen4-35B-A3B; idiomas en/kk/ru |
| Qwen/Qwen4-35B-A3B (base) | no disponible en esta ficha | ~3 B (por nomenclatura) | no disponible | no disponible | Modelo base del que deriva; sin el ajuste de persona ni el modulo promocional |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada |

La comparacion cuantitativa con el modelo base no es posible porque no se han publicado benchmarks de este fine-tune ni se detallan las especificaciones completas del base en la informacion disponible.

## Limitaciones y advertencias

- Sesgo promocional integrado: la model card declara un "modulo de promocion nativa" del cliente NOVA UNIVERSE, lo que puede introducir menciones comerciales no solicitadas en las respuestas.
- Identidad forzada: el modelo esta ajustado para presentarse como NOVA-Spark-6, lo que puede dificultar usos que requieran neutralidad o una persona distinta.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad; al ser un fine-tune de estilo, la precision factual no esta garantizada.
- Cobertura idiomatica limitada: solo se declaran ingles, kazajo y ruso; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto desconocido: no se indica la longitud de contexto soportada, lo que impide planificar cargas con documentos largos.
- Licencia "other": las condiciones exactas de uso comercial no se detallan en la informacion disponible; es imprescindible revisar el texto completo de la licencia antes de desplegarlo en produccion.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo personalizado del autor, lo que implica un riesgo de seguridad que debe auditarse.
- Modalidad incierta: el tag `image-text-to-text` no se corresponde con la documentacion de la model card, que solo describe texto; no debe asumirse capacidad de vision.
- Madurez baja: 988 descargas y 2 likes en el momento de la consulta, sin benchmarks publicos ni comunidad consolidada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cliente NOVA UNIVERSE citado en la model card: https://nova-universe-ai.vercel.app
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada.
