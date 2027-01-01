# FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16

## Resumen

Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16 es un checkpoint derivado de la familia Qwen4-35B-A3B (arquitectura Mixture of Experts con 35.000 millones de parametros nominales y 3.000 millones activos), encaminado a la escritura creativa y al roleplay en chino. Lo publica el usuario FangZhangTNS sobre el modelo abliterated de huihui-ai, y combina dos modificaciones: un podado de expertos (160 de 256 expertos enrutados retenidos por capa) y la eliminacion de rechazos (abliteration) heredada del modelo base.

El modelo esta pensado para generacion de ficcion, dialogo y personajes en chino, no para razonamiento general ni programacion: el propio autor advierte de posibles regresiones en otros idiomas y tareas. Su relevancia practica es que permite ejecutar un modelo de ~44.000 millones de parametros en BF16 sin cuantizar, con un recorte de expertos que reduce el coste de inferencia manteniendo la misma activacion por token (8 expertos). Es un export en 33 shards safetensors de 88,9 GB, orientado a instalaciones de Transformers con soporte de `qwen4_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con capa MTP para decodificacion especulativa |
| Parametros totales | 44.433.615.507 (metadatos Hub) |
| Parametros activos | ~3.000 millones (nombre comercial A3B; 8 expertos activados por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo); existe un export GGUF equivalente V4.4 en la misma configuracion de expertos |
| Idiomas soportados | Chino (zh); otros idiomas no garantizados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards + index, config y tokenizer) |

Detalles adicionales: 40 capas principales, 256 expertos enrutados por capa originalmente, 160 retenidos tras el podado, 8 activos por token; tabla PLE completa incluida; cabecera de borrador (draft head) y codificador visual presentes en el payload.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer Mixture of Experts de 40 capas principales con 256 expertos enrutados por capa y 8 activados por token, mas una capa MTP (multi-token prediction) destinada a decodificacion especulativa. Sobre el checkpoint abliterated de huihui-ai (`Huihui-Qwen4-35B-A3B-abliterated`, commit `ab982bc91941d8fb1404683ba9e8d3baef3ebe39`) el autor aplica podado de expertos: en cada una de las 40 capas principales conserva 160 de los 256 expertos enrutados, replicando la seleccion de expertos del GGUF V4.4 equivalente. La capa MTP reutiliza los indices retenidos de la ultima capa principal para que la configuracion exportada sea coherente.

Es un fine-tune de flujo abliterated-orientado a escritura creativa y roleplay en chino; no se documenta el corpus de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO adicionales. El checkpoint incluye codificador visual (por eso el pipeline es `image-text-to-text`), draft head y tabla PLE completa. El autor solo declara controles de integridad de shards, layout de tensores y plantilla de chat, sin benchmark end-to-end en BF16.

## Capacidades

- Generacion de texto en chino orientada a ficcion, prosa, escenas y dialogo.
- Roleplay y escritura de personajes con conversacion multi-turno.
- Modo conversacional con plantilla de chat (`apply_chat_template`).
- Entrada multimodal image-text-to-text (codificador visual incluido en el payload), aunque no se detalla calidad ni idiomas de la parte visual.
- Decodificacion especulativa via capa MTP (no evaluada segun el autor).
- Etiquetas `think` no documentadas; el modelo no describe modo de razonamiento explicito.
- Tool calling / function calling: no disponible / no documentado.
- Generacion de codigo y razonamiento general: no garantizados, con posible regresion explicita.
- Otros idiomas distintos del chino: no garantizados.

## Casos de uso

- Escritura de ficcion en chino: generar escenas, capitulos y descripciones a partir de prompts de estilo; el podado reduce coste de inferencia frente al MoE original y el abliteration evita rechazos innecesarios en contenido narrativo.
- Roleplay conversacional: mantener sesiones de personaje con plantilla de chat; adecuado por su orientacion a dialogo y tono en chino.
- Prototipado de asistentes de escritura editorial: completar dialogos, reescribir pasajes o proponer variantes estilisticas sobre un checkpoint BF16 sin cuantizar.
- Investigacion sobre podado de expertos en MoE: el checkpoint sirve como referencia reproducible (mismos indices que el GGUF V4.4) para medir el impacto del recorte 256→160 expertos.
- Evaluacion de alineacion y seguridad: al estar abliterated, se usa habitualmente en estudios sobre robustez de rechazos y sesgos en modelos derivados.
- Despliegue en entornos con requisitos de precision: sin cuantizar, el payload BF16 de 88,9 GB es adecuado cuando se requiere maxima fidelidad numerica pese al coste.
- Generacion multimodal basica de descripcion de imagen y texto en chino, gracias al codificador visual incluido (calidad no documentada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo se han verificado integridad de shards, layout de tensores y plantilla de chat, y que las mediciones de checkpoints cuantizados no sirven para establecer el rendimiento del BF16.

## Requisitos de hardware

- VRAM estimada para inferencia BF16: ~88,9 GB solo de pesos, mas overhead de activaciones, KV cache y tabla PLE; en la practica se necesita un nodo multi-GPU.
- GPU recomendadas: 2×H100 80 GB o 2×A100 80 GB como minimo para cargar todos los shards en BF16; 1×H200 141 GB en un solo dispositivo seria suficiente en cuanto a memoria.
- Consumer GPU: no cabe completo en una sola RTX 4090 (24 GB); requiere ofload o cuantizacion. Las variantes GGUF del mismo recorte de expertos son la via practica para consumer.
- Opciones de despliegue: Transformers con soporte `qwen4_moe` (libreria declarada); LLM serving tipo vLLM/TGI probable, no verificado oficialmente; llama.cpp/Ollama via el GGUF equivalente V4.4.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP no ha sido evaluada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Pruned-Abliterated ZH RP BF16) | 44,4 B totales / ~3 B activos, 160/256 expertos | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (modelo base) | ~35 B / A3B | No disponible | Sin datos en esta ficha | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35 B / A3B | No disponible | No disponible en este documento | Apache 2.0 | Hugging Face |
| Export GGUF V4.4 del mismo autor | Coincide con el recorte 160/256 | No disponible | Mediciones cuantizadas no extrapolables a BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Podado agresivo de expertos: 96 de 256 expertos enrutados eliminados por capa; el autor advierte de posibles regresiones en otros idiomas, codigo y razonamiento general.
- Es una variante abliterated: puede producir contenido que los modelos alineados rechazan; no esta pensada para produccion sin supervisión de moderacion.
- Sin benchmarks BF16 end-to-end: no hay evidencia publicada de calidad frente al modelo base.
- Decodificacion especulativa via MTP no evaluada.
- Limite de contexto no documentado; es arriesgado asumir ventanas largas sin verificar la configuracion.
- Uso en produccion con licencia Apache 2.0 permitido, pero conviene revisar `LICENSE` y `NOTICE` del autor, especialmente por la atribucion al modelo base de huihui-ai.
- Etiquetas think no documentadas en la model card; el modo de razonamiento explicito no esta confirmado.
- Metadatos inconsistentes: el ID remite a "35B-A3B" mientras los pesos suman ~44,4 B parametros (incluye vision encoder, draft head y tabla PLE); el uso de "A3B" (3 B activos) no se acompana de informe de activacion medido.
- Repositorio de 88,9 GB: descarga y carga costosas; requiere Transformers con soporte `qwen4_moe` y las 33 shards completas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16
- Modelo base (Huihui abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen (referenciado en la card): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del base citado por el autor: `ab982bc91941d8fb1404683ba9e8d3baef3ebe39`
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
