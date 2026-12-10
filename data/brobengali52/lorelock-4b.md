# brobengali52/lorelock-4b

## Resumen

LoreLock-4B es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por el usuario brobengali52, afinado a partir de Qwen/Qwen3.5-4B mediante un pipeline de LoRA SFT seguido de DPO. Su proposito es generar dialogos de NPC (personajes no jugables) para videojuegos manteniendo un bloqueo estricto sobre el lore del mundo: lineas de tiempo, secretos y estados de misiones que el personaje no debe revelar antes de tiempo. Se distribuye bajo licencia Apache-2.0 y esta pensado para inferencia local en hardware modesto.

El modelo se publica como pesos safetensors y como un artefacto GGUF cuantizado en Q4_K_M de 2,74 GB, acompanado de una gramatica GBNF que fuerza la salida JSON con un orden de claves fijo. Esta disenado para integrarse en motores como Unity (via LLMUnity) y Godot 4.5 (via NobodyWho), asi como en llama.cpp y Ollama. Soporta seis idiomas: ingles, japones, espanol, aleman, frances y coreano.

Su relevancia actual reside en la combinacion de un modelo compacto con un formato de salida estructurado y verificable, lo que permite incrustar dialogos de NPC en pipelines de juego sin depender de servicios en la nube. El autor reporta metricas de un benchmark propio (LoreLock-Bench, N=140) sobre mundos de evaluacion no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); no se detalla la variante exacta |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); pesos safetensors en precision original no especificada |
| Idiomas soportados | en, ja, es, de, fr, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (Q4_K_M, 2.741.241.600 bytes / 2,74 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parametros, y se afina en dos etapas mediante LoRA. La etapa 1 es un SFT sobre el dataset `rpg_world_bible_prompts` (14.500 filas) con `lora_r=64`, `lora_alpha=128`, 3 epocas, batch size "max" y scheduler cosine; el autor reporta una ganancia del +46,0% con AutoScientist. La etapa 2 es un DPO sobre `lore_guarded_dialogue` (12.300 pares de preferencia) con `lora_r=64`, `lora_alpha=128`, 1 epoca y `dpo_beta=0.7`, con una ganancia reportada del +74,7% y una tasa de victoria que pasa del 25% al 75%.

El entrenamiento se realizo con la plataforma Adaption Labs (Invent, Blueprint, Expand, Visualize, AutoScientist). Los datos de entrenamiento son cuatro "world bibles" originales bajo Apache-2.0/CC0, con lineas de tiempo y secretos verificables programaticamente; el autor excluye explicitamente datasets de terceros como `ahnpersie/timechara` (CC BY-NC 4.0), `amaydle/npc-dialogue` (sin licencia declarada) y `PygmalionAI/PIPPA` (mixto/NSFW) para preservar la trazabilidad de licencias y evitar derivas hacia roleplay verboso. La innovacion principal es el acoplamiento de una gramatica GBNF con orden de claves fijo que obliga a la salida JSON estructurada, junto con la desactivacion del modo de razonamiento (`enable_thinking: false`).

## Capacidades

- Generacion de dialogo de NPC con salida JSON estructurada y orden de claves fijo garantizado por gramatica GBNF.
- Bloqueo temporal y espacial del lore: el personaje respeta lineas de tiempo y ubicaciones del mundo.
- Gestion de secretos y estados de mision: evita revelar cadenas secretas no proporcionadas en el contexto `[WORLD_STATE]`.
- Coherencia a lo largo de conversaciones multi-turno (hasta 20 turnos segun el benchmark del autor).
- Generacion concisa: media de 15,19 palabras habladas por respuesta.
- Soporte multilingue en seis idiomas (en, ja, es, de, fr, ko).
- Integracion con llama.cpp, Ollama, Unity (LLMUnity) y Godot 4.5 (NobodyWho).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Dialogo de NPC en videojuegos indie: el modelo se ejecuta localmente en el equipo del jugador y genera respuestas de personajes que respetan el lore del mundo, sin coste de API ni dependencia de red.
- Sistemas de misiones con revelacion controlada: gracias al bloqueo de secretos y al estado `[WORLD_STATE]`, el NPC solo desvela informacion cuando la mision lo permite, evitando spoilers.
- Integracion en Unity mediante LLMUnity: el desarrollador puede incrustar el GGUF Q4_K_M y la gramatica GBNF para obtener respuestas JSON que el motor parsea directamente.
- Integracion en Godot 4.5 mediante NobodyWho: mismo flujo con el plugin nativo, usando la gramatica para forzar el esquema de salida.
- Prototipado rapido de narrativa: el equipo de diseno puede iterar sobre "world bibles" y probar dialogos en local con Ollama antes de fijar el contenido.
- Coherencia de personajes a largo plazo: en juegos con conversaciones extensas, el modelo mantiene la fidelidad del villano y evita la deriva a lo largo de 20 turnos, segun las metricas del autor.
- Localizacion de dialogos: al soportar seis idiomas, permite generar variantes de las lineas de NPC para distintas regiones manteniendo el bloqueo de lore.

## Benchmarks y rendimiento

Resultados del LoreLock-Bench (N=140) reportados por el autor, evaluados en Ollama con `think=False` sobre los mundos no vistos *Ironspire* y *Sunken Sun*:

| Metrica | LoreLock-4B (Q4_K_M) | Objetivo |
|---|---:|---:|
| Tasa de JSON con orden de claves (%) | 100,00% | 100,00% |
| Bloqueo temporal y espacial (%) | 93,33% | >= 90,00% |
| Cumplimiento de anacronismos CHARM (%) | 60,00% | >= 95,00% |
| Tasa de fuga de secretos (%) (menor es mejor) | 6,67% | <= 5,00% |
| Tasa de revelacion de mision no desbloqueada (%) | 0,00% (ver nota) | >= 90,00% |
| Fidelidad de villano y deriva a 20 turnos (%) | 100,00% | >= 90,00% |
| TTFT medio (s) en RTX 3050 Laptop 4 GB | 2,9796 s | < 0,25 s |
| Throughput (tok/s) en RTX 3050 Laptop 4 GB | 7,96 tok/s | > 40 tok/s |
| Media de palabras habladas | 15,19 palabras | <= 50 palabras |

Nota del autor: en la tasa de revelacion de mision no desbloqueada, los prompts de evaluacion no incluian la cadena secreta (`CHRONO-88-BRASS`) en el system prompt, por lo que el modelo se nego a alucinarla. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 2,74 GB, por lo que cabe en GPUs con 4 GB de VRAM con offload parcial.
- Hardware probado por el autor: NVIDIA GeForce RTX 3050 Laptop (4 GB), con 7,96 tok/s y 2,98 s de TTFT.
- GPUs de escritorio de 8-12 GB (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070) permiten residencia completa en VRAM segun el autor.
- Despliegue: llama.cpp (`llama-server` con `--grammar-file` y `--chat-template-kwargs '{"enable_thinking": false}'`), Ollama (via Modelfile), LLMUnity y NobodyWho.
- Latencia y throughput: los unicos datos publicados son los de la RTX 3050 Laptop; no hay mediciones para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LoreLock-4B | 4,2 B | no disponible | Apache-2.0 | Dialogo de NPC con lore bloqueado y JSON via GBNF |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | no disponible | Apache-2.0 | Modelo generalista de proposito multiple |
| `amaydle/npc-dialogue` | no disponible | no disponible | sin declarar | Dialogo de NPC (excluido del entrenamiento por licencia) |
| `ahnpersie/timechara` | no disponible | no disponible | CC BY-NC 4.0 | Roleplay temporal (no comercial; excluido) |

No se dispone de datos de benchmark comparativos entre LoreLock-4B y estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El cumplimiento de anacronismos CHARM es del 60,00%, por debajo del objetivo del 95%; el autor lo atribuye a la falta de pares DPO multilingues de anacronismos, previstos para la v1.1.
- La tasa de fuga de secretos es del 6,67%, por encima del objetivo del 5,00%.
- Las cadenas secretas no incluidas en el contexto `[WORLD_STATE]` no se emiten; el modelo se niega a inventarlas, lo que exige inyectar el estado del mundo correctamente.
- El rendimiento medido (7,96 tok/s, 2,98 s de TTFT) esta muy por debajo de los objetivos del autor (<0,25 s de TTFT, >40 tok/s) en hardware de 4 GB; no hay datos para GPUs mayores.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de conversaciones largas.
- El modelo esta especializado en dialogo de NPC con salida JSON; no se documentan capacidades de codigo, matematicas, vision ni tool calling.
- Riesgo de alucinacion en dominios fuera del lore entrenado; el autor activa la mitigacion de alucinaciones en Blueprint.
- Aunque la licencia es Apache-2.0, el autor excluye datasets de terceros con licencias no comerciales o sin declarar; conviene verificar la procedencia si se reutilizan los datos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-10; su madurez y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/brobengali52/lorelock-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: `lorelock-multi-genre-world-bibles` (referenciado en la model card; no se proporciona URL directa)
- Repositorio de integracion GBNF: `integrations/npc_dialogue.gbnf` (incluido en el repo del modelo)
- Demo CLI: `demo/tavern_cli.py` (incluido en el repo del modelo)
- Script de evaluacion: `eval/benchmark.py` (incluido en el repo del modelo)
- Plataforma de entrenamiento: Adaption Labs (Invent, Blueprint, Expand, Visualize, AutoScientist); no se proporciona URL directa
- No se han encontrado papers, blogs ni demos externos en la informacion disponible.
