# casperhansen/Qwen3.5-0.8B-W8A8

## Resumen

Qwen3.5-0.8B-W8A8 es una cuantizacion INT8 del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario casperhansen. Se trata de un modelo multimodal de tipo image-text-to-text (acepta imagenes y texto como entrada) que conserva la arquitectura original del modelo base y reduce el peso de los pesos lineales del decodificador a int8 mediante el formato compressed-tensors. El objetivo es doble: reducir el espacio en disco y la memoria de inferencia, y acelerar el despliegue en vLLM sin necesidad de kernels personalizados ni transformaciones en linea.

El modelo base Qwen3.5-0.8B es un transformer pequeno (1.127.718.464 parametros totales segun los safetensors) que combina atencion estandar con capas de atencion lineal, ademas de un codificador visual y una capa MTP (multi-token prediction). Esta version cuantizada mantiene intactos en bfloat16 el codificador visual, el embedding, el lm_head, las proyecciones auxiliares de la atencion lineal y la capa MTP, mientras que cuantiza las 150 capas lineales del decodificador.

La relevancia actual de esta ficha radica en que demuestra un flujo de cuantizacion W8A8 listo para produccion con vLLM, con una evaluacion de calidad explicita (EAR y likelihood kept) frente al modelo BF16 de referencia. Es una opcion interesante para entornos con recursos limitados que necesitan un modelo multimodal pequeno con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion estandar y atencion lineal, codificador visual y capa MTP |
| Parametros totales | 1.127.718.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8: pesos int8 por canal (simetrico) y activaciones int8 dinamicas por token (simetrico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors int-quantized |

## Arquitectura y entrenamiento

El modelo base es un transformer de 24 capas que alterna mecanismos de atencion estandar con capas de atencion lineal (con proyecciones in_proj_qkv, in_proj_z, out_proj, in_proj_a, in_proj_b y conv1d). Incorpora ademas un codificador visual (model.visual.*) que habilita la entrada de imagenes, y una capa MTP (multi-token prediction) que puede aprovecharse para decodificacion especulativa. El lm_head esta desacoplado del embedding (tie_word_embeddings: false).

La cuantizacion afecta a 150 capas lineales del decodificador: todas las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), las de atencion lineal (in_proj_qkv, in_proj_z, out_proj) y las del MLP (gate_proj, up_proj, down_proj). Los pesos se almacenan como int8 sin empaquetar con una escala bfloat16 simetrica por canal de salida, y las activaciones se cuantizan dinamicamente por token. Permanecen en bfloat16 el embedding, el lm_head, las normas, A_log, dt_bias, in_proj_a, in_proj_b, conv1d, la capa MTP y el codificador visual; las queries de atencion y la cache KV tambien se mantienen en bfloat16. No se han publicado detalles sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagenes junto con texto (image-text-to-text) gracias al codificador visual.
- Razonamiento y matematicas, segun la evaluacion de calidad realizada sobre respuestas de math, coding, competitive programming, software engineering, instruction following, knowledge y chat.
- Generacion de codigo y resolucion de problemas de programacion.
- Modo thinking configurable: la plantilla de chat admite el parametro enable_thinking (se puede activar o desactivar).
- Decodificacion especulativa potencial mediante la capa MTP conservada en bfloat16.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional ligero: el modelo puede gestionar dialogos multi-turno con plantilla de chat y modo thinking desactivable, adecuado para chatbots de bajo coste en entornos con poca VRAM.
- Descripcion y analisis de imagenes: al aceptar entradas image-text-to-text, sirve para generar pies de foto, responder preguntas sobre imagenes o extraer informacion visual en pipelines automatizados.
- Generacion de codigo en herramientas de desarrollo: su evaluacion incluye coding y competitive programming, por lo que puede integrarse en asistentes de autocompletado o revision de codigo donde el coste por token es critico.
- Razonamiento matematico asistido: util para tutoria automatica o resolucion de problemas paso a paso en aplicaciones educativas, con la ventaja de un modelo pequeno y cuantizado.
- Despliegue en vLLM para servicios de inferencia: el formato compressed-tensors int-quantized funciona directamente con vLLM sin kernels personalizados, lo que simplifica el serving en produccion.
- Prototipado e investigacion: al ser Apache 2.0 y de tamano reducido, es apropiado para experimentar con cuantizacion, decodificacion especulativa (capa MTP) y evaluacion de calidad (EAR, likelihood kept) en laboratorios con recursos limitados.
- Filtrado y clasificacion de contenido multimodal: puede emplearse para tareas de instruction following y knowledge sobre texto e imagenes en sistemas de moderacion o enriquecimiento de datos.

## Benchmarks y rendimiento

La model card proporciona una evaluacion de calidad frente al modelo BF16 de referencia, con 448 respuestas generadas por el profesor (533.741 tokens de respuesta) en dominios de matematicas, codigo, programacion competitiva, ingenieria de software, instruction following, conocimiento y chat.

| Modelo | EAR [IC 95%] | Likelihood kept [IC 95%] |
|---|---:|---:|
| BF16 (referencia, techo top-64) | 98,24% [97,93; 98,51] | 100,00% [100,00; 100,00] |
| Qwen3.5-0.8B-W8A8 | 95,16% [94,74; 95,52] | 99,19% [99,13; 99,25] |

EAR (Expected Acceptance Rate) mide la coincidencia media por token entre las distribuciones del modelo cuantizado y el de referencia sobre el top-64 de tokens. Likelihood kept es la ratio de perplejidad PPL(P)/PPL(Q) sobre los tokens generados por la referencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,8 GB; con pesos int8 y overhead de activaciones, cache KV y codificador visual en bfloat16, se puede estimar un consumo en torno a 2-3 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: al ser un modelo de ~1,1 mil millones de parametros cuantizado a int8, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; para serving de mayor throughput se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: vLLM es la opcion documentada y recomendada (soporta compressed-tensors int-quantized); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-W8A8 | 1.127.718.464 | no disponible | W8A8 int8 | Apache 2.0 | Hugging Face (este repo) |
| Qwen/Qwen3.5-0.8B (BF16) | 1.127.718.464 | no disponible | bfloat16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W8A8 introduce una perdida de calidad medible: EAR del 95,16% frente al 98,24% del BF16 de referencia, y likelihood kept del 99,19%. Aunque la degradacion es moderada, no es un modelo identico al original.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos; el tamano de 0,8B limita la fiabilidad en tareas de conocimiento complejo.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar casos de uso con documentos largos.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento multilingue equilibrado.
- La capa MTP, el codificador visual y el lm_head permanecen en bfloat16, por lo que el ahorro de memoria no es total y el codificador visual puede dominar el consumo en entradas con imagenes.
- El autor es un particular (casperhansen), no el equipo oficial de Qwen; conviene validar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3.5-0.8B por si hubiera condiciones adicionales.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/casperhansen/Qwen3.5-0.8B-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Paper EAR (arXiv:2605.02404): https://arxiv.org/abs/2605.02404
