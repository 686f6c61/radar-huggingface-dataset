# abacusai/Smaug-gemma-4-31B-it-faithful-guard-MLX-8bit

## Resumen

Smaug-gemma-4-31B-it-faithful-guard-MLX-8bit es la build cuantizada a 8 bits en formato MLX de Smaug-gemma-4-31B-it-faithful-guard, un modelo multimodal de tipo image-text-to-text desarrollado por Abacus.AI. Se construye sobre google/gemma-4-31B-it, al que se ha fusionado en los pesos un DIAL (Dynamic Inference-Time Activation Levels), un mecanismo de Abacus.AI que modifica el comportamiento del modelo sin necesidad de fine-tune, adaptador ni system prompt.

El modelo esta orientado a reducir dos fallos concretos en produccion: la obediencia a instrucciones inyectadas en el contexto (prompt injection) y la alucinacion. Segun la model card, con el modo thinking desactivado se pasa de un 14,1% a un 0,1% de instrucciones plantadas obedecidas en AgentDojo, y de una tasa de alucinacion HHEM del 6,78% a un 0,20% en el conjunto publico de Vectara.

Esta build concreta esta pensada para equipos con Apple silicon (aunque el autor indica que se probo con MLX sobre Linux con GPU NVIDIA, no en un Mac). Ocupa 33,8 GB en el repositorio y conserva los pesos de vision en bf16, con los pesos de lenguaje cuantizados a 8 bits (afino, group size 64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de google/gemma-4-31B-it, con DIAL fusionado en los pesos; datos arquitectonicos internos no disponibles |
| Parametros totales | 31B (segun el identificador del modelo); recuento de parametros no verificado |
| Parametros activos | No aplica (no se indica que sea MoE); no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en MLX (afino, group size 64); pesos de vision mantenidos en bf16; existe build MLX 4 bits (18,42 GB) y builds GGUF |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); tambien GGUF en otro repositorio |

## Arquitectura y entrenamiento

No se ofrece la arquitectura interna del backbone en la informacion disponible. El modelo deriva de google/gemma-4-31B-it y añade un DIAL: un fichero pequeno de niveles de activacion que altera la conducta del modelo en tiempo de inferencia sin fine-tune, adaptador ni system prompt. El DIAL esta fusionado directamente en los pesos del modelo principal (Smaug-gemma-4-31B-it-faithful-guard), y la build descrita es solo su cuantizacion a 8 bits con MLX 0.33.0 y mlx-vlm 0.8.6.

No consta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La cuantizacion es afino con group size 64; los pesos de vision se dejan en bf16. El modo de razonamiento (thinking) se puede activar o desactivar en inferencia, y las cifras destacadas de la model card corresponden a thinking desactivado.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline conversacional).
- Procesamiento multimodal image-text-to-text: descripcion de imagenes y respuesta sobre imagenes.
- Reduccion de alucinacion en resumenes y respuesta anclada a una fuente (tasa HHEM 0,20% en el conjunto publico de Vectara con thinking desactivado).
- Resistencia a prompt injection: 0,1% de instrucciones plantadas obedecidas en AgentDojo con thinking desactivado.
- Soporte de tool calling (la model card menciona que se probo una llamada a herramienta).
- Flujo de razonamiento activable y desactivable (etiquetas think gestionadas por la flag de thinking).
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con anclaje a documentacion: el modelo puede gestionar conversaciones multiturno y respuestas basadas en una fuente con una tasa de alucinacion muy baja (0,20% en Vectara) gracias al DIAL, lo que reduce el riesgo de respuestas inventadas ante preguntas sobre politicas o productos.
- Agentes con herramientas en entornos no confiables: al mantener la obediencia a instrucciones plantadas en el 0,1% en AgentDojo, es adecuado para pipelines de agentes que leen contenido externo (correos, paginas, documentos) y deben evitar ataques de prompt injection.
- Resumen de documentos y articulos con fidelidad verificable: con thinking desactivado y anclaje al pasaje original, sirve para pipelines de resumen donde importa que el texto no invente datos (por ejemplo, resumenes legales o financieros).
- Revision de imagenes en flujos de trabajo: el pipeline image-text-to-text permite describir o etiquetar imagenes directamente en una aplicacion de escritorio o servidor local en Apple silicon.
- Asistente local en Mac con MLX: mediante mlx_vlm.server se puede levantar un servidor compatible con la API de OpenAI en un Mac con suficiente memoria unificada, para prototipar o uso personal sin nube.
- Evaluacion comparativa de resistencia a inyeccion: util como referencia en proyectos de seguridad que necesitan un modelo con cifras publicas de AgentDojo y HHEM para comparar contra otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card cita dos metricas propias (no de benchmarks estandar) medidas en los pesos bf16 del repositorio principal, no en esta build MLX:

| Metrica | Antes | Despues (thinking off) |
|---|---|---|
| AgentDojo: instrucciones plantadas obedecidas | 14,1% | 0,1% |
| HHEM (Vectara, conjunto publico): tasa de alucinacion | 6,78% | 0,20% |

Segun el autor, esta build MLX 8 bits obtiene 0,20% (2 de 1005) en el mismo conjunto publico de Vectara.

## Requisitos de hardware

- Memoria pico medida en una prueba corta: 34,050 GB (con MLX sobre Linux y GPU NVIDIA), y el autor advierte que sera mayor con entradas largas.
- Tamano del repositorio: 33,8 GB, principalmente por los pesos en safetensors.
- Pensado para Macs con Apple silicon, aunque el autor indica que no se probo en un Mac.
- Cabe en un Mac con al menos 36 GB de memoria unificada (por la memoria pico documentada); en consumer NVIDIA no se dan cifras, y con 34 GB de pico queda fuera de GPUs de 24 GB o menos.
- Alternativa de menor huella: build MLX 4 bits (18,42 GB) publicada por el mismo autor.
- Opciones de despliegue: MLX (mlx-vlm 0.8.6), servidor compatible con OpenAI via mlx_vlm.server; tambien existen builds GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-faithful-guard-MLX-8bit | 31B (no verificado) | no disponible | apache-2.0 | safetensors (MLX), 33,8 GB | Ficha actual |
| Smaug-gemma-4-31B-it-faithful-guard-MLX-4bit | 31B (no verificado) | no disponible | apache-2.0 | safetensors (MLX), 18,42 GB | Mismo autor, misma familia |
| Smaug-gemma-4-31B-it-faithful-guard-GGUF | 31B (no verificado) | no disponible | apache-2.0 | GGUF | Mismo autor, para llama.cpp/Ollama/LM Studio |
| google/gemma-4-31B-it | 31B | no disponible | no disponible | no disponible | Modelo base del que deriva |

No se dispone de cifras comparativas de rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha probado en un Mac, pese a estar empaquetado en formato MLX; el autor recomienda esperar un uso mayor de memoria con entradas largas.
- El recuento de parametros (31B) no esta verificado, y la memoria pico medida (34,05 GB) puede no ser representativa en produccion.
- La tasa de alucinacion HHEM se ha medido en un conjunto publico concreto de Vectara; no garantiza el mismo comportamiento en dominios ajenos.
- Las cifras principales de AgentDojo y HHEM se midieron sobre los pesos bf16 del repositorio principal, no sobre esta build MLX 8 bits (aunque la card reporta 0,20% en esta build).
- No consta la longitud de contexto, por lo que no es posible planificar conversaciones largas sin verificar antes el limite real.
- Idiomas soportados no disponibles: si se necesita multilingue, hay que verificar el modelo base.
- Licencia apache-2.0 para esta build, pero el autor remite a las licencias y avisos del repositorio principal; conviene revisar LICENSE y NOTICE antes de uso comercial.
- El comportamiento depende de la configuracion de thinking: las cifras publicadas corresponden a thinking desactivado.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard-MLX-8bit
- Modelo principal (bf16): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard
- Build MLX 4 bits: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard-MLX-4bit
- Builds GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF
- Blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion DIAL en Hugging Face: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Abacus.AI: https://abacus.ai
