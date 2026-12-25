# master-is-six/QunYou-v6.1-Gemma-4-12B-GGUF

## Resumen

QunYou-v6.1-Gemma-4-12B-GGUF es un ajuste fino (finetune) en formato GGUF del modelo multimodal google/gemma-4-12B-it, publicado por el usuario master-is-six. Esta orientado a conversacion de estilo informal en chino (persona de "grupo de chat"), con enfasis en roleplay, acompanamiento visual de imagenes (ilustraciones anime/ACG) y manteniendo capacidad de respuesta tecnica en programacion.

El modelo se presenta como una version "uncensored" orientada a jerga y cultura de foros chinos, con una supuesta preservacion total del vision encoder nativo de Gemma 4 y un procedimiento de ajuste en dos etapas (Muon-NSP + SimPO sobre BF16). Se distribuye en cuantizaciones GGUF Q4_K_M (7,38 GB) y Q6_K (9,79 GB), mas un fichero de proyeccion visual mmproj en BF16 (175,1 MB).

Su relevancia es limitada y muy nicho: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los datos de evaluacion proceden unicamente de la propia model card del autor, sin verificacion independiente ni benchmarks publicos estandar. Resulta util como ejemplo de post-entrenamiento de preferencias sobre un VLM pequeno ejecutable en local, pero no como modelo generalista de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de google/gemma-4-12B-it; no se detalla si es denso o MoE |
| Parametros totales | 11.907.350.576 (aproximadamente 11,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en metadatos; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K; proyeccion visual mmproj en BF16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) y mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un VLM de aproximadamente 11,9 mil millones de parametros, y aplica un ajuste fino en dos fases segun indica el autor: `Muon-NSP` (descrito como "Differential-NSP 零空间护盾", es decir, un mecanismo de proteccion por subespacio nulo para preservar capacidades) y `SimPO` sobre 484 pares de datos de preferencia. No se proporcionan detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni hiperparametros.

Se afirma que el vision tower nativo se mantiene "congelado al 100 % a nivel de bits" y que la proyeccion visual se distribuye como `mmproj` BF16 de 175,1 MB. El autor menciona tambien que el ajuste busca eliminar "EOS 续写" (continuacion tras EOS) y el tono de "asistente academico" o "servicio al cliente". No hay informacion disponible sobre la arquitectura interna de Gemma 4 (atencion, posible decodificacion especulativa, etc.) mas alla de lo derivado del modelo base.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con estilo informal de chat.
- Procesamiento de imagenes (image-text-to-text) mediante el modulo mmproj: descripcion y comentario de ilustraciones.
- Respuesta a preguntas tecnicas de programacion (el autor cita ejemplos de SQLite, configuracion de VRAM en GPUs como la RTX 4060 y Git).
- Modo "razonamiento" desactivable: la model card menciona desactivar el modo de pensamiento con `--reasoning-budget 0`; las etiquetas think no se detallan mas alla.
- Soporte de tool calling y function calling: no disponible (no se menciona).
- Capacidades de agente o razonamiento multi-paso: no disponible (no se documenta).
- Multilingue: limitado a zh y en segun los metadatos.
- Capacidad especial: tono "uncensored" y persona de "grupo de chat" con jerga ACG y emoticonos.

## Casos de uso

- Chatbot de personaje local (roleplay): el modelo esta ajustado con SimPO para mantener una voz informal y constante; puede desplegarse con llama-server o LM Studio para conversaciones de persona fija en chino.
- Asistente de comunidad o grupo de mensajeria: la model card lo orienta a grupos de chat con respuestas cortas y directas, lo que encaja en bots de QQ/Discord con turnos rapidos.
- Comentario automatico de ilustraciones: con el mmproj BF16 carga imagenes y genera descripcion o comentario sobre detalles visuales; util para catalogado o etiquetado informal de ilustraciones anime.
- Explicacion tecnica rapida en un chat: el ajuste preserva ("零空间护盾") respuestas de programacion segun el autor; puede servir como asistente de dudas de SQLite, Git o configuracion de GPU en entornos de hobby.
- Prototipado de evaluacion de post-entrenamiento: la inclusion de `eval_v61_gemma4.json` y `gguf_smoke_test.json` permite reproducir pruebas de preferencia y de estabilidad ante EOS en un modelo pequeno.
- Inferencia local en portatil con GPU consumer: las cuantizaciones Q4_K_M (7,38 GB) y Q6_K (9,79 GB) permiten ejecutarlo en equipos con 12-16 GB de VRAM usando llama.cpp u Ollama.
- Generacion de contenido creativo en chino con estilo de foro: la persona ajustada puede emplearse para textos de roleplay o narrativa breve con jerga ACG, siempre con revision humana por el caracter "uncensored".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente evaluaciones internas del autor sobre 20 preguntas de texto y 3 imagenes no vistas:

| Evaluacion | Resultado reportado | Metodologia |
|---|---|---|
| Paired Flip Audit (20 preguntas de texto) | 18/20 (90 %) | Prueba propia del autor |
| Continuaciones anomalas tras EOS | 0/23 (0 %) | Prueba propia del autor |
| Blind test con 3 ilustraciones no vistas | 3/3 (100 %) | Prueba propia del autor |
| Aciertos de tono "AI客服/伪学术" (slop_hits) | 0 | Prueba propia del autor |

No se reportan MMLU, HumanEval, GSM8K ni comparaciones contra otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,4 GB para Q4_K_M (tamano del fichero) y aproximadamente 9,8 GB para Q6_K; hay que sumar el mmproj BF16 de 175 MB y la KV cache del contexto (a 4096 tokens, unos pocos cientos de MB adicionales).
- GPU recomendadas: el autor indica Q4_K_M para 12 GB de VRAM y Q6_K para 16 GB o superior. RTX 4060 (8 GB) solo cabria con cuantizaciones mas bajas no publicadas; RTX 4070/4080, RTX 4090 o GPUs de datacenter (A100, H100) no se mencionan.
- Cabe en GPU consumer: si, con Q4_K_M en GPUs de 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070 12 GB). En 8 GB no se garantiza.
- Opciones de despliegue: llama.cpp (`llama-server` / `llama-cli`), Ollama y LM Studio; la model card indica ademas compatibilidad con endpoints, pero no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles. La configuracion de ejemplo usa `--temp 0.8 --min-p 0.05 --repeat-penalty 1.06` y `--reasoning-budget 0` para "respuesta inmediata"; no se indica ningun valor medido de tokens/s.
- Recomendaciones de ejecucion del autor: `-ngl 99 -c 4096`, cargando simultaneamente `--mmproj`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Estado o disponibilidad |
|---|---|---|---|---|---|
| QunYou-v6.1-Gemma-4-12B-GGUF | 11,9 mil millones | no disponible (ejemplo a 4096) | Si (mmproj) | Apache-2.0 | Repositorio recien creado, 0 descargas, 0 likes |
| google/gemma-4-12B-it (modelo base) | 11,9 mil millones | no disponible en esta ficha | Si (nativo) | no disponible en esta ficha (modelo base de Google) | Modelo oficial de Google, ampliamente desplegado |
| QunYou-v6.1-Qwen3.5-9B-GGUF (variante ligera del mismo autor) | 9 mil millones | no disponible | no disponible | Apache-2.0 (segun el autor) | Q4_K_M de 5,83 GB; orientado a GPUs de 8 GB |

No se dispone de datos comparativos de rendimiento publicados para ninguno de los tres en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo ajustado con sesgo explicito hacia una persona concreta ("uncensored", jerga ACG), lo que limita su utilidad fuera de ese nicho.
- Riesgo de alucinacion: el ajuste de preferencias no aporta datos propios; su fiabilidad en tareas factuales o de codigo solo esta respaldada por pruebas internas del autor (20 preguntas).
- Evaluaciones muy reducidas y no independientes; los porcentajes (90 %, 100 %) proceden de la propia model card sin replicacion publica.
- Contexto no especificado en metadatos; el ejemplo de uso emplea 4096 tokens, por lo que escenarios de contexto largo quedan fuera del soporte documentado.
- Idiomas: solo chino e ingles; no se documenta rendimiento en castellano ni en otras lenguas.
- Licencia Apache-2.0 declarada por el autor, pero el modelo base es google/gemma-4-12B-it; conviene verificar las condiciones de uso del modelo original antes de uso comercial.
- La etiqueta "uncensored" implica un filtrado de seguridad reducido: no es apto para produccion sin moderacion externa y puede generar contenido inapropiado.
- Proyecto de autor unico con 0 descargas y 0 likes: sin senales de mantenimiento, soporte ni auditoria comunitaria.
- Requiere cargar el fichero mmproj para tareas de vision; desplegarlo sin el mmproj elimina la capacidad multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/QunYou-v6.1-Gemma-4-12B-GGUF
- Modelo base: google/gemma-4-12B-it
- Variante ligera del mismo autor: https://huggingface.co/master-is-six/QunYou-v6.1-Qwen3.5-9B-GGUF
- Paper, blog o repositorio adicionales: no disponible (la model card no incluye enlaces a papers ni repos, solo un grupo de QQ para contacto).
