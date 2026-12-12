# DavidAU/Qwen4-35B-A3B-Heavy-Deckard-Turbo-Brilliance-2.0-200x-GGUF

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-Turbo-Brilliance-2.0-200x-GGUF es una cuantizacion GGUF publicada por DavidAU sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 56.376.690.560 parametros totales segun safetensors. El autor aplica un fine-tune de una sola etapa orientado a mejorar la comprension del lenguaje y a anadir "caracter", y empaqueta ademas un sistema propietario de modos de operacion denominado Turbo-Brilliance V2.0 200x, con 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento "xhigh", mas una coleccion de "constructos" (Agent, Coder, Brainstorm, Universal Teacher, entre otros).

El modelo resuelve el problema de disponer de un LLM MoE de gran tamano con contexto muy largo (hasta 1 millon de tokens) en formatos ejecutables localmente, con cuantizaciones que caben en GPUs de consumo. La relevancia actual radica en que combina un modelo base multilingue de 16 idiomas con un sistema de perfiles de comportamiento activables mediante la palabra "help" en el chat, y en que el autor publica cuatro checkpoints distintos de la misma tanda de entrenamiento para que la comunidad los evalue.

La ficha se centra en lo que la informacion disponible permite afirmar: arquitectura MoE, licencia Apache 2.0, tamanos de cuantizacion, requisitos de VRAM declarados por el autor y el mecanismo de modos. Los datos de benchmarks estandar no estan publicados; el autor solo reporta perplejidad y perdida de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre indica 35B-A3B; el autor reporta 36.469.720.048 parametros en el checkpoint de entrenamiento, sin desglose de activos) |
| Longitud de contexto | 1.000.000 tokens (maximo del modelo); se recomienda minimo 32.000 y 100.000+ para casos complejos |
| Tipos de cuantizacion | GGUF; esta publicacion es Q4_K_M (con ngram en q5_0); el autor indica Q6/Q8 como minimo para tool calling |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 144,3 GB con multiples versiones) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts, etiquetado como `qwen4_moe`, con 56,4 mil millones de parametros totales y una denominacion comercial de 35B-A3B que sugiere un subconjunto de parametros activos por token (el dato exacto de parametros activos no se detalla en la informacion disponible). El autor senala que entrenar un MoE disperso difiere del entrenamiento de un modelo denso y que los MoE aprenden mas rapido y son mas faciles de "sobrecocinar", lo que motiva la publicacion de varios checkpoints.

El fine-tune es de una sola etapa y se centra en mejorar la comprension del lenguaje, con el objetivo declarado de elevar el rendimiento en todos los niveles y aportar "caracter" al modelo. Segun el autor, se entrenaron 985.541.760 parametros de 36.469.720.048 (2,70 % entrenado), con un tiempo de 6 horas para el grupo 1 y 1,5 horas para el grupo 2 en dos GPUs, mas 40 minutos de construccion y 20 minutos de GGUF por cada una de las cuatro versiones, sumando algo menos de 12 horas. No se detalla la composicion del dataset ni si hubo RLHF o DPO. El sistema Turbo-Brilliance V2.0 200x se instala en todas las cuantizaciones pero debe activarse explicitamente; si no se activa, el modelo opera como un "Qwen4 afinado".

## Capacidades

- Generacion de texto conversacional y conversaciones multi-turno con contexto largo.
- Razonamiento en cuatro niveles: instruct, low, high y xhigh, cada uno con 54 modos.
- Modo "thinking" y etiquetas think para razonamiento explicito.
- Tool calling y function calling (recomendado con temperatura 0,6-0,7 y cuantizaciones Q6/Q8).
- Soporte de agentes y razonamiento multi-paso mediante los constructos Agent y AGI (21 AGI Constructs, 5 Super AI Constructs, 15 AI Constructs).
- Generacion de codigo a traves del constructo Coder.
- Escritura creativa, narrativa, ficcion y roleplaying en todos los generos.
- Capacidades multilingues en 16 idiomas.
- Capacidad image-text-to-text segun el pipeline declarado en Hugging Face (sin detalle adicional en la model card).
- Constructos especializados: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 100.000 tokens o mas, suficiente para arrastrar historial de tickets, politicas de producto y datos de cuenta sin truncar; se usaria en modo instruct con temperatura en torno a 1,0.
- Generacion de codigo en produccion: el constructo Coder y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores, usando cuantizacion Q6 o Q8 para preservar precision en las llamadas a herramientas.
- Agentes autonomos de varios pasos: los constructos Agent y AGI estan pensados para tareas que requieren planificacion, uso de herramientas y verificacion; el autor advierte que el constructo Agent "007" puede reducir la velocidad y debe probarse con cuidado.
- Escritura creativa y narrativa larga: con contexto de 100.000+ tokens se pueden mantener arcos narrativos, fichas de personaje y estilo consistente a lo largo de novelas o guiones, en modo high o xhigh para tramas complejas.
- Asistencia educativa: el constructo Universal Teacher AI permite generar explicaciones adaptadas a nivel, ejercicios y correcciones, aprovechando el multilingue para aulas con alumnado de distintos idiomas.
- Brainstorming de negocio: el constructo Brainstorm Business AI sirve para generar hipotesis, planes de producto y analisis de escenarios, con el modo xhigh para razonamiento profundo sobre decisiones estrategicas.
- Despliegue local en estacion de trabajo: la cuantizacion Q4_K_M ocupa 24 GB de VRAM con 100.000 tokens de contexto, lo que permite ejecutarla en una GPU de consumo de gama alta para prototipado y evaluacion sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta perplejidad y perdida de entrenamiento sobre la cuantizacion Q4_K_M con ngram q5_0 y ajustes por defecto de llama.cpp:

| Checkpoint | Epoca | Loss | Perplejidad (PPL) | Cambio de loss |
|---|---|---|---|---|
| Base (sin afinar) | - | - | 7,6093 +/- 0,12727 | - |
| CP 1 (3 epocas) | 2,046 | 2,16 | 7,4104 +/- 0,11761 | -23,6 % |
| CP 2 (3 epocas) | 1,006 | 2,22 | 6,7283 +/- 0,09939 | -12,3 % |
| CP 3 (3 epocas) | 1,659 | 2,18 | 7,1517 +/- 0,11017 | -17,3 % |
| CP1-R2 (1 epoca) | 1 | 2,27 | 6,6375 +/- 0,09760 | -13,1 % |

El autor indica que una bajada de PPL de 7,6093 a 6,6375 es muy grande en ese nivel, y que el mejor checkpoint segun PPL es CP1-R2, aunque advierte que al ser una arquitectura y sistema nuevos podria no ser el caso. Tambien reporta una velocidad de 200 tokens por segundo o mas en una RTX 5090.

## Requisitos de hardware

- VRAM estimada: 24 GB para la cuantizacion Q4_K_M con 100.000 tokens de contexto (sin compresion); el componente ngram (q5_0) se carga en RAM o SSD y ocupa 14 GB adicionales.
- GPU recomendadas: RTX 5090 para la velocidad reportada de 200+ tokens/s; el autor no detalla otras GPU, aunque 24 GB de VRAM encaja en RTX 4090, RTX 3090, A100 40 GB y H100.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM para Q4_K_M; para tool calling el autor recomienda Q6 o Q8, que requieren mas memoria.
- Opciones de despliegue: llama.cpp (ajustes por defecto del autor), con compatibilidad declarada con endpoints; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 200+ tokens/s en RTX 5090 segun el autor; el constructo Agent "007" puede reducir la velocidad.
- Ajustes sugeridos por el autor: temperatura 0,5-1,0, repetition penalty 1 (desactivada), top-k 64, min-p 0,05, top-p 0,95, sin caching, contexto minimo de 32.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-Turbo-Brilliance-2.0-200x | 56,4 B | 1.000.000 | Apache 2.0 | GGUF | Fine-tune comunitario con sistema de modos; sin benchmarks estandar |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | safetensors | Modelo original sin fine-tune ni modos |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Variante del mismo autor centrada en el sistema Turbo-Brilliance |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay benchmarks estandar publicados; la unica metrica objetiva es la perplejidad de entrenamiento, que no mide calidad en tareas.
- El autor advierte que los MoE dispersos aprenden rapido y son faciles de "sobrecocinar"; los cuatro checkpoints publicados responden a esa incertidumbre y el mejor puede no ser el de menor PPL.
- El sistema Turbo-Brilliance V2.0 200x es propietario y requiere activacion manual; su comportamiento no esta documentado de forma independiente en la informacion disponible.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad factual.
- El fine-tune se declara de una sola etapa y centrado en comprension del lenguaje; no se detalla el dataset, por lo que se desconocen sesgos de composicion.
- El uso de tool calling con cuantizaciones bajas (IQ4xs, Q4_K_M) puede degradar la precision de las llamadas; el autor recomienda Q6 o Q8.
- El constructo Agent "007" y sus versiones AGI deben probarse con cuidado y pueden reducir la velocidad.
- El contexto maximo de 1 millon de tokens es teorico; el autor recomienda 32.000 como minimo y 100.000+ para casos complejos, y desaconseja caching.
- La licencia Apache 2.0 permite uso comercial, pero el sistema de modos y constructos es una capa del autor sobre el modelo base y conviene verificar su encaje en produccion.
- El repositorio ocupa 144,3 GB y contiene cuatro versiones; la descarga completa no es necesaria para usar una sola cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-Turbo-Brilliance-2.0-200x-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Turbo-Brilliance V2.0 200x NEO: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Preguntas frecuentes del autor: https://huggingface.co/DavidAU/support
