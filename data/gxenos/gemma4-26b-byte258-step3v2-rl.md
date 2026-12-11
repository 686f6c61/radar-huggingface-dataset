# gxenos/gemma4-26b-byte258-step3v2-rl

## Resumen

gxenos/gemma4-26b-byte258-step3v2-rl es un checkpoint de ajuste fino por refuerzo (GRPO) construido sobre google/gemma-4-26B-A4B-it, un modelo Gemma 4 de arquitectura Mixture-of-Experts con 25.806.834.992 parametros totales (etiquetado A4B, es decir, aproximadamente 4.000 millones de parametros activos por token segun la convencion de nomenclatura de Google, aunque el dato exacto de parametros activos no se detalla en la informacion disponible). Lo desarrolla el usuario gxenos en el contexto de la competicion "white-circle-halo-competition" y esta especializado en una tarea muy concreta: escribir binarios ELF64 x86-64 validos y ejecutables en Linux, generados byte a byte mediante un vocabulario extendido en 258 tokens de byte (vocab_size=262464) y una cadena de pensamiento inline-byte.

El modelo parte de un SFT intermedio (gxenos/gemma4-26b-byte258-stage2c-sft) que ensena al modelo a razonar copiando bytes con la sintaxis <b:XX>, y sobre el se aplica un entrenamiento GRPO de senal alta con G=16 sobre 1.380 prompts filtrados por curriculum (ficheros de hasta 350 bytes, dificultad easy+medium). La evaluacion se realiza ejecutando realmente los binarios generados dentro de sandboxes Modal gVisor sin red, lo que convierte el reward en una senal verificable y no en una heuristica de similitud textual.

Su relevancia es doble: por un lado es un caso practico de RL verificable sobre una tarea extremadamente dificil (generacion de codigo maquina ejecutable), y por otro demuestra que un modelo de ~26B puede alcanzar un 9,23% de Pass@1 global y un 97,31% de binarios ELF64 validos en un conjunto held-out de 260 tareas con un 64% fuera de distribucion. Es un modelo de investigacion, no un asistente generalista, y su uso esta acotado a experimentacion con generacion de binarios y estudio de tecnicas de CoT a nivel de byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4, variante A4B) con vocabulario extendido en 258 tokens de byte |
| Parametros totales | 25.806.834.992 (~25,8B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints intermedios preservados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 262.464 tokens (base + 258 tokens de byte) |
| Modelo base | gxenos/gemma4-26b-byte258-stage2c-sft (a su vez sobre google/gemma-4-26B-A4B-it) |
| Framework de entrenamiento | Halo 1.3.0 (EP=4, DP=4, use_peft=false, fp32_experts=true) |
| Algoritmo de RL | GRPO con loss_type=dapo, beta=0.0, G=16, lr=1.0e-6 |
| Checkpoint principal | checkpoint-90 (tag best) |
| Tamano del repo | 51,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en su variante A4B, un transformer con capas Mixture-of-Experts en el que solo se activa una fraccion de los parametros por token (de ahi la nomenclatura A4B). Sobre esa base se anaden 258 tokens de byte al vocabulario, elevandolo a 262.464, lo que permite al modelo emitir cualquier byte de un binario ELF64 directamente como token en lugar de depender de una codificacion textual intermedia. El entrenamiento se realiza con Halo 1.3.0 en configuracion de expert parallelism 4 y data parallelism 4, sin PEFT y con expertos en fp32 para estabilidad numerica.

El pipeline tiene tres fases. La Stage 2c es un SFT de CoT inline-byte en el que el modelo aprende a razonar copiando bytes con la sintaxis <b:XX> antes de emitir el binario final. La Stage 3v2 es un GRPO de senal alta, single-turn, con G=16 muestras por prompt, loss tipo DAPO, beta=0.0 (sin KL penalty), importance sampling ratio geometrico en banda [0.95, 1.05], lr=1.0e-6 y scale_rewards_std_floor=0.1. El dataset de RL es gxenos/halo-binary-step1c-eval-rl filtrado por curriculum: solo ficheros de hasta 350 bytes y dificultad easy+medium, lo que deja 1.380 prompts. La senal de recompensa no es textual: cada binario generado se ejecuta nativamente en un sandbox Modal gVisor sin red, y se puntua por validez ELF64, ejecucion limpia y fraccion de tests superados.

La innovacion tecnica principal es la combinacion de vocabulario de bytes con CoT inline-byte y grading por ejecucion real. Esto evita el problema clasico de los modelos que "escriben" binarios en base64 o hex y fallan al decodificar, y convierte el RL en una senal objetiva y no explotable mediante similitud de superficie.

## Capacidades

- Generacion de binarios ELF64 x86-64 validos y ejecutables en Linux, emitidos byte a byte mediante tokens de byte dedicados.
- Razonamiento inline-byte: produce cadenas de pensamiento que copian bytes con la sintaxis <b:XX> antes de la salida final, con una fidelidad de copia del 99,18% y una precision de byte del 99,92%.
- Escritura de codigo maquina de bajo nivel: instrucciones x86-64, cabeceras ELF, secciones, segmentos y syscalls.
- Razonamiento matematico basico preservado del modelo base (89,0% en una sonda GSM8K de 100 items).
- Generacion de texto general y conversacion multi-turno heredadas de Gemma 4 (no evaluadas especificamente en este checkpoint).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento RL es explicitamente single-turn.
- Capacidades multilingues: no disponible.
- Modo thinking: si, mediante CoT inline-byte (no etiquetas think clasicas, sino emision de bytes con <b:XX>).
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en RL verificable: el modelo sirve como banco de pruebas para estudiar GRPO con recompensas basadas en ejecucion real de codigo, aislando el efecto de la senal verificable frente a rewards heuristicos.
- Generacion de stubs y payloads ELF minimos: util para experimentar con binarios de menos de 350 bytes en entornos controlados, por ejemplo pruebas de concepto de shellcode o cabeceras ELF minimas en laboratorios de seguridad.
- Estudio de tokenizacion a nivel de byte: permite analizar como un vocabulario extendido con 258 tokens de byte afecta a la fidelidad de copia y a la generacion de secuencias binarias largas.
- Evaluacion de tecnicas de CoT estructurado: la sintaxis <b:XX> es un caso concreto de CoT con verificacion de copia, util para comparar con CoT en lenguaje natural en tareas de baja entropia.
- Benchmark de sandboxing y grading: el pipeline de ejecucion en Modal gVisor sin red es reutilizable como infraestructura de evaluacion para cualquier modelo que genere codigo ejecutable.
- Educacion en sistemas y compilacion: el modelo puede generar ejemplos minimos de binarios ELF64 para ilustrar la estructura de un ejecutable Linux en cursos de sistemas operativos.
- Pruebas de robustez OOD: con un 64% de tareas fuera de distribucion en el conjunto de evaluacion, es util para medir degradacion de modelos especializados ante entradas no vistas.

## Benchmarks y rendimiento

Resultados held-out en step1c_eval (260 tareas, 64% OOD, greedy temp=0.0, max_tokens=5120), comparando el checkpoint principal con las fases anteriores:

| Metrica | Step 3 RL antiguo | Stage 2c SFT (ep2) | Step 3v2 ckpt-30 | Step 3v2 ckpt-60 | Step 3v2 ckpt-90 (main/best) |
|---|---:|---:|---:|---:|---:|
| Pass@1 global | 4,62% (12/260) | 8,46% (22/260) | 7,69% (20/260) | 9,23% (24/260) | 9,23% (24/260) |
| Pass@1 procedural (100) [ID 12 / OOD 88] | 12,0% | 22,0% [100% / 11,36%] | 20,0% [100% / 9,09%] | 24,0% [100% / 13,64%] | 24,0% [100% / 13,64%] |
| Codex exec_clean / pass_frac / obj (160) | — / — / — | 8,75% / 6,08% / 0,1444 | 15,00% / 6,41% / 0,1549 | 14,37% / 5,52% / 0,1499 | 18,75% / 8,73% / 0,1755 |
| valid_elf64 global | 81,5% | 95,38% | 96,15% | 97,69% | 97,31% (procedural: 100,0%) |
| exec_clean global | 13,5% | 20,77% | 28,46% | 34,23% | 35,38% (hidden: 39,23%) |
| pass_frac medio global | 6,60% | 14,35% | 17,66% | 20,67% | 21,91% |
| Objetivo RL medio (obj) | 0,1461 | 0,2251 | 0,2559 | 0,2859 | 0,2953 (hidden: 0,2815) |
| Fidelidad copia inline-byte CoT -> <b:XX> | — | 100,0% | 98,79% | 100,0% | 99,18% (precision byte: 99,92%) |
| Tasa de truncamiento (max_tokens=5120) | — | 0,77% | 1,54% | 1,15% | 1,15% |
| Sonda GSM8K 100 items | — | 90,0% | 89,0% | 90,0% | 89,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; los unicos datos son los de la evaluacion especifica de la competicion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 51,6 GB de pesos, mas overhead de activaciones y cache KV; en la practica requiere 2x GPU de 40 GB o 1x GPU de 80 GB para contexto corto.
- En cuantizacion de 8 bits: alrededor de 26 GB, cabe en una A100 40 GB o en una RTX 6000 Ada 48 GB.
- En cuantizacion de 4 bits: alrededor de 13-15 GB, potencialmente viable en una RTX 4090 24 GB, aunque la informacion disponible no confirma soporte de cuantizacion para este checkpoint.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para BF16; A100 40 GB o L40S 48 GB en 8 bits; RTX 4090 24 GB solo en 4 bits y con contexto reducido.
- Cabe en consumer GPU: solo en cuantizaciones agresivas (4 bits) y con limitaciones de contexto; no cabe en BF16 en ninguna consumer GPU actual.
- Opciones de despliegue: vLLM y TGI para servido en BF16/FP8; llama.cpp y Ollama si se generan GGUF (no confirmado en la informacion); el modelo requiere el vocabulario extendido de 262.464 tokens, por lo que cualquier runtime debe soportar ese vocab_size.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion disponible. La tarea (generacion de binarios ELF64 ejecutables byte a byte) es especifica de la competicion white-circle-halo-competition y no existen alternativas publicas con benchmarks equivalentes. Como referencia de categoria, se puede comparar con el modelo base y su fase SFT:

| Modelo | Parametros | Contexto | Pass@1 global | valid_elf64 | Licencia |
|---|---:|---|---:|---:|---|
| gxenos/gemma4-26b-byte258-step3v2-rl | ~25,8B | no disponible | 9,23% | 97,31% | Apache 2.0 |
| gxenos/gemma4-26b-byte258-stage2c-sft | ~25,8B | no disponible | 8,46% | 95,38% | Apache 2.0 |
| Step 3 RL antiguo (Stage 2b + 120 GRPO) | ~25,8B | no disponible | 4,62% | 81,5% | Apache 2.0 |
| google/gemma-4-26B-A4B-it | ~25,8B | no disponible | no aplica (no especializado) | no aplica | Gemma Terms |

Para alternativas generalistas de ~25B (Qwen, Mistral, Llama) no hay datos de esta tarea en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion altamente especializado: fuera de la generacion de binarios ELF64 y del CoT inline-byte, su rendimiento como asistente general no esta evaluado y puede degradarse respecto al modelo base.
- Pass@1 global de solo 9,23%: aunque es el doble del Step 3 RL anterior, la mayoria de las tareas held-out no se resuelven correctamente; no es apto para produccion en tareas de generacion de binarios sin verificacion humana o sandbox.
- Rendimiento OOD limitado: en el subconjunto OOD (88 tareas), el Pass@1 procedural cae al 13,64%, frente al 100% en el subconjunto ID (12 tareas); el modelo esta fuertemente ajustado al curriculum de entrenamiento (ficheros <=350 bytes, easy+medium).
- Riesgo de alucinacion estructural: aunque el 97,31% de las salidas son ELF64 validos, solo el 35,38% se ejecutan limpiamente y el pass_frac medio es del 21,91%; un binario valido puede ser funcionalmente incorrecto o peligroso.
- Restricciones de seguridad: el modelo puede generar codigo maquina ejecutable; su uso debe confinarse a sandboxes sin red (como el Modal gVisor del entrenamiento) y nunca ejecutarse en sistemas de produccion sin analisis.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar Gemma 4, es probable que arrastre sesgos del modelo base, pero no hay evaluacion especifica.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Requisito de runtime con vocabulario extendido: cualquier herramienta de inferencia debe soportar vocab_size=262464; un tokenizer o runtime estandar de Gemma 4 fallara al cargar los pesos.
- Licencia Apache 2.0 sobre un modelo derivado de Gemma: conviene verificar la compatibilidad con los terminos de uso de Gemma 4 para uso comercial, ya que la informacion disponible no detalla como se resuelve esa combinacion.
- Checkpoint unico verificado: main apunta a checkpoint-90; los checkpoints 30 y 60 estan preservados bajo tags git, pero no hay garantia de que otros pasos intermedios sean estables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gxenos/gemma4-26b-byte258-step3v2-rl
- Modelo base SFT: https://huggingface.co/gxenos/gemma4-26b-byte258-stage2c-sft
- Dataset de RL: https://huggingface.co/datasets/gxenos/halo-binary-step1c-eval-rl
- Dataset de SFT: https://huggingface.co/datasets/gxenos/halo-binary-stage2c-inline-sft
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Framework Halo 1.3.0: no disponible en la informacion proporcionada
- Paper o blog de la competicion white-circle-halo-competition: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
