# kimseunguk/converge-slot-extractor

## Resumen

converge-slot-extractor es un conjunto de tres modelos GGUF publicados por el usuario kimseunguk, especializados en una tarea muy concreta: extraer informacion estructurada en formato JSON a partir de frases en coreano que describen la coordinacion de un encuentro o desplazamiento de equipo. El dominio cubierto son dos escenarios profesionales: mantenimiento de buques (ship_maintenance) y despliegue de sistemas de informacion (si_deploy). No es un modelo conversacional general, sino un extractor de ranuras (slot filling) afinado para producir un esquema JSON fijo de once claves de primer nivel.

El repositorio contiene tres variantes cuantizadas en Q4_K_M sobre tres modelos base distintos: Qwen3-0.6B, Kanana-1.5-2.1B-Instruct y Qwen3-1.7B. Los pesos del modelo mayor suman 2.086.984.704 parametros segun los safetensors del repo, aunque el artefacto distribuido es el GGUF cuantizado. El entrenamiento se realizo con QLoRA de 4 bits en una GPU Colab T4 y la publicacion es de septiembre de 2026.

La relevancia es acotada pero clara: demuestra que un modelo pequeno (0,6B a 2,1B) afinado con pocos cientos de ejemplos sinteticos y restringido con una gramatica GBNF puede alcanzar un exact match del 85% en una tarea de extraccion de esquema, con latencias de generacion de 8-10 segundos en T4. Es un caso practico de destilacion de tarea sobre modelos abiertos con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen3-0.6B, Qwen3-1.7B y Kanana-1.5-2.1B-Instruct) |
| Parametros totales | 2.086.984.704 (variante mayor, safetensors); variantes de 0,6B y 1,7B segun base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de uso; max_seq_length de entrenamiento 1152 |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen3_0.6b-Q4_K_M.gguf, kanana_2.1b-Q4_K_M.gguf, qwen3_1.7b-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

Cada variante parte de un transformer decoder-only distinto. Qwen3-0.6B y Qwen3-1.7B son modelos densos de la familia Qwen3, mientras que Kanana-1.5-2.1B-Instruct es el modelo instructivo de Kakao. Sobre cada base se aplico un ajuste QLoRA de 4 bits (nf4, doble cuantizacion, calculo en fp16) con gradient checkpointing. La configuracion LoRA es rank 16, alpha 32, dropout 0.05, aplicada a las proyecciones q/k/v/o/gate/up/down_proj. Se entrenaron 3 epocas con learning rate 2.0e-4, warmup del 3%, scheduler lineal, batch efectivo de 16, max_seq_length de 1152 y semilla 42. Las revisiones de los modelos base estan fijadas (Qwen3-0.6B c1899de2, kanana-1.5-2.1b-instruct-2505 7df4bc35, Qwen3-1.7B 70d244cc).

Los datos de entrenamiento son 591 ejemplos sinteticos generados con plantillas y un diccionario de vocabulario mediante gen_dataset.py, sin generacion por LLM. Se dividieron en 551 de entrenamiento y 40 de validacion, sin duplicados de frases de entrada. Las categorias cubren si_deploy_night (70), ship_regular (70), ship_emergency (60), ship_reschedule (53), follow_up (50), out_of_scope (50), si_hq_gather (50), si_client_meeting (49), missing (44), pickup (40), kakao (35) y unfamiliar (20). La innovacion tecnica destacable es el uso de una gramatica GBNF que restringe la salida al esquema JSON esperado, combinada con un fichero .prompt.json que fija prefijo, sufijo, temperatura, max_new_tokens y tokens de parada por modelo.

## Capacidades

- Extraccion de ranuras en coreano a partir de frases de coordinacion de desplazamientos y reuniones.
- Generacion de JSON estructurado con once claves de primer nivel: preset, datetime, purpose, destination, participants, rendezvous, access, schedule_confirmed, constraints, missing y out_of_scope.
- Clasificacion del dominio en ship_maintenance o si_deploy, con deteccion de peticiones fuera de alcance (out_of_scope).
- Extraccion por participante de siete campos: name, origin, transport, pickup, pickup_at, unfamiliar y role.
- Identificacion de restricciones como equipaje o material (luggage) y de valores desconocidos en la lista missing.
- Salida restringida por gramatica GBNF, lo que garantiza JSON valido segun el esquema.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.
- Capacidad multilingue limitada al coreano; no se documenta soporte de otros idiomas.

## Casos de uso

- Extraccion de datos de coordinacion logistica: el modelo convierte mensajes de texto libre en un JSON con origen, transporte y punto de recogida de cada participante, adecuado para alimentar un sistema de planificacion de rutas de equipo.
- Automatizacion de partes de mantenimiento de buques: a partir de mensajes de operarios sobre turnos y traslados, genera registros estructurados con destino, hora y restricciones, utiles para un ERP de mantenimiento.
- Preprocesado de mensajes de mensajeria (categoria kakao) en un pipeline de gestion de proyectos: el modelo normaliza conversaciones informales a un esquema comun antes de persistirlas en base de datos.
- Deteccion de informacion faltante en solicitudes: la clave missing permite identificar que datos no se han proporcionado y activar un flujo de peticion de aclaracion al usuario.
- Clasificacion y filtrado de peticiones fuera de alcance: la clave out_of_scope permite derivar mensajes no relacionados con el dominio a otro sistema sin procesamiento adicional.
- Despliegue en entornos con recursos limitados: las variantes Q4_K_M ocupan entre 0,37 y 1,30 GiB, por lo que pueden ejecutarse en CPU con llama.cpp en un servidor modesto, segun el smoke test del autor.
- Extraccion de puntos de recogida individuales frente al punto de encuentro comun: la distincion entre pickup_at y rendezvous permite modelar logistica de vehiculos compartidos en despliegues de campo.

## Benchmarks y rendimiento

Resultados sobre validacion de 40 ejemplos, medidos el 2026-09-18. La latencia es de generacion en T4 con fp16, no de CPU con GGUF.

| Modelo | Etapa | exact_match | slot_f1 | field_acc media | latency_p50 (s) | latency_p95 (s) |
|---|---|---|---|---|---|---|
| Qwen3-0.6B | base | 0,0% | 32,5% | 31,2% | 10,18 | 13,83 |
| Qwen3-0.6B | LoRA | 47,5% | 95,3% | 94,8% | 9,31 | 11,85 |
| Kanana-1.5-2.1B-Instruct | base | 7,5% | 47,8% | 53,8% | 8,96 | 12,52 |
| Kanana-1.5-2.1B-Instruct | LoRA | 85,0% | 99,8% | 98,8% | 8,65 | 11,95 |
| Qwen3-1.7B | base | 7,5% | 38,1% | 49,7% | 7,93 | 14,94 |
| Qwen3-1.7B | LoRA | 45,0% | 96,4% | 92,0% | 8,80 | 11,98 |

F1 por ranura tras LoRA (incluye pickup_at):

| Modelo | pickup | pickup_at |
|---|---|---|
| Qwen3-0.6B | 100,0% | 100,0% |
| Kanana-1.5-2.1B-Instruct | 100,0% | 85,7% |
| Qwen3-1.7B | 100,0% | 100,0% |

Prueba de humo en CPU con GGUF y 2 hilos (una medicion en Colab CPU):

| Modelo | Fichero | Validacion de esquema | Tiempo de generacion (s) |
|---|---|---|---|
| Qwen3-0.6B | qwen3_0.6b-Q4_K_M.gguf | correcta | 43,45 |
| Kanana-1.5-2.1B-Instruct | kanana_2.1b-Q4_K_M.gguf | correcta | 109,62 |
| Qwen3-1.7B | qwen3_1.7b-Q4_K_M.gguf | correcta | 82,18 |

## Requisitos de hardware

- VRAM estimada para inferencia: las variantes GGUF Q4_K_M ocupan 0,37 GiB (Qwen3-0.6B), 1,03 GiB (Qwen3-1.7B) y 1,30 GiB (Kanana-2.1B), por lo que caben en cualquier GPU consumer con margen.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las tres variantes; el autor entreno en una T4 y midio latencias en ella.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: llama.cpp mediante llama_cpp (ejemplo oficial del autor), y por extension cualquier runtime compatible con GGUF como Ollama o servidores basados en llama.cpp. El tag endpoints_compatible del repo sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: en T4 fp16, p50 de 8,65-9,31 s y p95 de 11,85-11,98 s por generacion tras LoRA. En CPU con 2 hilos, 43,45 s (0,6B), 82,18 s (1,7B) y 109,62 s (2,1B) por ejemplo, segun una unica medicion del autor. Requiere recalibracion en el entorno real de servicio.

## Comparativa con modelos similares

No hay modelos comparables directos publicados con la misma tarea y esquema. Se comparan las tres variantes entre si y con sus bases sin ajustar.

| Modelo | Parametros | Contexto | exact_match (valid 40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| converge-slot-extractor (Kanana-2.1B) | 2,1B | 2048 (uso) | 85,0% | Apache 2.0 | GGUF en HF |
| converge-slot-extractor (Qwen3-1.7B) | 1,7B | 2048 (uso) | 45,0% | Apache 2.0 | GGUF en HF |
| converge-slot-extractor (Qwen3-0.6B) | 0,6B | 2048 (uso) | 47,5% | Apache 2.0 | GGUF en HF |
| Qwen3-1.7B base | 1,7B | no disponible | 7,5% | Apache 2.0 | safetensors en HF |
| Kanana-1.5-2.1B-Instruct base | 2,1B | no disponible | 7,5% | Apache 2.0 | safetensors en HF |

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre las categorias ship_maintenance y si_deploy en coreano; fuera de ese ambito la salida no es fiable.
- Entrenamiento con 591 ejemplos sinteticos generados por plantillas, lo que puede provocar sobreajuste al vocabulario y a las estructuras de las plantillas y baja generalizacion a formulaciones reales no vistas.
- La validacion se realizo sobre solo 40 ejemplos, por lo que las metricas tienen alta varianza; el exact match del 85% de la mejor variante debe tomarse con cautela.
- Las latencias de CPU proceden de una unica medicion en Colab con 2 hilos; no son representativas de un servidor de produccion.
- Requiere tres artefactos adicionales por modelo (.prompt.json y grammar.gbnf) que no estan en el repositorio de Hugging Face sino en rutas de Drive del repositorio de entrenamiento, lo que complica el despliegue reproducible.
- La salida depende de la gramatica GBNF; sin ella, el modelo puede generar JSON invalido o incompleto.
- Riesgo de alucinacion en campos como datetime, purpose o destination cuando la frase de entrada es ambigua; el esquema incluye missing precisamente para marcar valores desconocidos, pero no garantiza su uso correcto.
- Soporte unicamente de coreano; no se documenta comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0 en el modelo y en las tres bases, por lo que el uso comercial esta permitido, pero conviene verificar las condiciones de los modelos base en sus repositorios originales.
- El repositorio tiene 34 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kimseunguk/converge-slot-extractor
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Kanana-1.5-2.1B-Instruct: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
