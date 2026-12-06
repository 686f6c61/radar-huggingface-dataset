# ConwayResearch/Underdog-Poodle-4B-DFlash

## Resumen

Underdog Poodle 4B DFlash es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por ConwayResearch como acelerador del modelo generador Underdog Poodle 4B. No es un modelo de lenguaje autonomo: su funcion es proponer bloques de hasta 15 tokens que el modelo principal verifica en una sola pasada forward, manteniendo intacta la distribucion de salida del generador. Con aproximadamente 634 millones de parametros en bf16, actua como un acelerador de inferencia que se sirve junto al modelo base.

La arquitectura sigue el estilo Qwen3 con seis capas decoder, tamano oculto de 2560 y una mezcla de atencion deslizante de 4096 tokens (cinco capas) y atencion completa (una capa). Una de sus particularidades tecnicas es que no dispone de tabla de embeddings ni de cabeza de salida propias: reutiliza las del modelo Poodle y consume sus estados ocultos intermedios de las capas 1, 5, 9, 13, 17, 21, 25 y 29 para rellenar un bloque de posiciones enmascaradas en una unica pasada.

Su relevancia actual reside en el ahorro de latencia en cargas de trabajo de agentes y tool calling, donde el modelo base pasa mas tiempo generando. Segun la model card, en una H100 con una sola peticion y vLLM 0.31, acelera el modelo Poodle entre 1,8x y 4,2x segun el tipo de tarea, con mejoras del 32-36% frente al draft Qwen3.5-4B-DFlash con el que comparte arquitectura. La licencia CC BY-NC 4.0 restringe el uso comercial sin licencia separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3 (6 capas), draft model para decodificacion especulativa DFlash |
| Parametros totales | 634.425.856 (aprox. 634M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como modelo autonomo; ventana deslizante de 4096 tokens en 5 de las 6 capas, atencion completa en 1 capa |
| Tipos de cuantizacion | bf16 (unico formato referenciado en la model card); no se detallan otros |
| Idiomas soportados | no disponibles (heredados del modelo Poodle) |
| Licencia | CC BY-NC 4.0 (uso comercial requiere licencia separada) |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo es un draft de seis capas decoder con estilo Qwen3, tamano oculto de 2560 y aproximadamente 634M parametros en bf16. Cinco de las seis capas emplean atencion deslizante con ventana de 4096 tokens, mientras que una capa mantiene atencion completa, un esquema hibrido habitual en los modelos Qwen recientes para equilibrar coste y capacidad de contexto. El draft carece de embedding table y de output head propios: reutiliza los del modelo Poodle, lo que reduce drasticamente su huella de parametros y explica que con 634M pueda operar como acelerador.

El mecanismo de generacion es DFlash: el draft lee los estados ocultos de Poodle en las capas 1, 5, 9, 13, 17, 21, 25 y 29 y rellena en una unica pasada un bloque de posiciones enmascaradas con tamano de bloque 16, proponiendo hasta 15 tokens por paso. El modelo principal verifica y acepta o rechaza cada token, de modo que la distribucion de salida no se altera respecto a la inferencia sin draft. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base de referencia es z-lab/Qwen3.5-4B-DFlash, del que hereda arquitectura y sobre el que se entrena como finetune.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone hasta 15 tokens por paso que el modelo Poodle verifica en una sola pasada forward.
- Preservacion de la distribucion de salida: al ser el modelo principal quien acepta o rechaza cada token, la calidad del texto generado no se degrada.
- Optimizacion especifica para cargas de agentes multi-turno con herramientas y para tool calling (BFCL), donde se observan las mayores ganancias.
- Soporte de razonamiento en modo thinking, segun la configuracion de referencia con vLLM (reasoning-parser qwen3).
- Integracion con parsers de tool calling y auto tool choice de vLLM (tool-call-parser qwen3_coder).
- No soporta generacion autonoma de texto, vision, audio ni capacidades multilingues propias: todas ellas dependen del modelo Poodle con el que se sirve.
- Ajuste del numero de tokens especulativos segun carga: 15 para latencia de un solo usuario y 7 para alto numero de peticiones concurrentes.

## Casos de uso

- Despliegue de agentes conversacionales multi-turno con herramientas: el draft acelera las rondas de agente donde el modelo base dedica mas tiempo a generar, con 462 tokens/s frente a 210 sin draft en la prueba de referencia en H100.
- Servicio de tool calling en produccion: en BFCL alcanza 621 tokens/s frente a 213 sin draft (2,9x), lo que reduce la latencia percibida en asistentes que invocan APIs de forma frecuente.
- Razonamiento matematico interactivo: en GSM8K logra 677 tokens/s (3,0x), adecuado para tutores o asistentes de resolucion de problemas con respuestas largas.
- Generacion de codigo asistida: en HumanEval alcanza 925 tokens/s (4,2x), util para autocompletado o generacion de funciones en entornos de desarrollo.
- Evaluacion de instrucciones y cumplimiento de formato: en IFEval obtiene 451 tokens/s (2,0x), apropiado para pipelines que validan respuestas estructuradas.
- Despliegue con alto numero de peticiones concurrentes: con 32 peticiones en vuelo, configurar 7 tokens especulativos por paso ofrece mas throughput total que 15, segun la model card.
- Aceleracion de chatbots de proposito general: en MT-Bench mejora a 395 tokens/s (1,8x), un incremento menor pero estable para conversacion general.

## Benchmarks y rendimiento

Resultados de velocidad (tokens de salida por segundo) en una sola peticion, H100 80GB, vLLM 0.31, thinking activado, temperatura 0.6, top_p 0.95, top_k 20, hasta 2048 tokens de salida, 12 prompts por carga de trabajo:

| Carga de trabajo | Sin draft | Cabeza MTP integrada (3 tokens) | Qwen3.5-4B-DFlash (15 tokens) | Este draft (15 tokens) |
|---|---|---|---|---|
| Episodios de agente multi-turno con herramientas | 210 | 386 | 350 | 462 (2,2x) |
| Llamadas de herramienta BFCL | 213 | 455 | 456 | 621 (2,9x) |
| IFEval | 222 | 404 | 376 | 451 (2,0x) |
| GSM8K | 222 | 460 | 655 | 677 (3,0x) |
| HumanEval | 222 | 499 | 950 | 925 (4,2x) |
| MT-Bench | 222 | 380 | 401 | 395 (1,8x) |

Con 32 peticiones concurrentes, la metrica pasa a tokens aceptados por paso de verificacion: este draft promedia 4,20 en episodios de agente, 6,01 en BFCL y 3,98 en IFEval, frente a 3,33, 4,22 y 3,84 del draft Qwen3.5-4B-DFlash. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval de correccion, etc.) en la informacion disponible, ya que al ser un draft la calidad la determina el modelo Poodle.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB solo para los pesos del draft en bf16 (634M parametros), a los que hay que sumar la memoria del modelo Poodle 4B y las caches KV del sistema completo.
- GPU recomendadas: la model card reporta mediciones en una H100 80GB; el sistema completo (Poodle 4B mas draft) es viable en GPUs con suficiente VRAM para el modelo principal, como A100, H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo: los pesos del draft por si solos caben en cualquier GPU consumer moderna; el conjunto con Poodle 4B requiere comprobar el presupuesto de VRAM del modelo base.
- Opciones de despliegue: vLLM 0.31 o superior con configuracion `--speculative-config` y metodo `dflash`. No se documentan soportes para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 1,8x a 4,2x de aceleracion en una sola peticion sobre H100 segun la carga de trabajo; con 32 peticiones concurrentes conviene reducir a 7 tokens especulativos por paso para maximizar throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens especulativos | Enfoque | Licencia | Contexto |
|---|---|---|---|---|---|
| Underdog Poodle 4B DFlash (este) | 634M | Hasta 15 | Draft DFlash con reutilizacion de embeddings y estados ocultos de Poodle | CC BY-NC 4.0 | Ventana deslizante 4096 en 5 capas |
| Qwen3.5-4B-DFlash (z-lab) | no disponible | Hasta 15 | Draft DFlash del que este modelo es finetune | Apache 2.0 | no disponible |
| Cabeza MTP integrada en Poodle | no disponible | 3 | Multi-token prediction nativa del modelo base | no disponible | no disponible |

Frente al draft Qwen3.5-4B-DFlash, este modelo mejora entre un 32% y un 36% en tool calls y turnos de agente, aunque queda ligeramente por debajo en HumanEval (925 frente a 950 tokens/s) y MT-Bench (395 frente a 401). La cabeza MTP integrada de Poodle es mas lenta en todas las cargas evaluadas, con la excepcion relativa de MT-Bench, donde la diferencia se reduce.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto por si mismo y debe servirse junto a Underdog Poodle 4B con la configuracion de decodificacion especulativa adecuada.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia separada (contacto en license@conway.tech).
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del draft; estas caracteristicas dependen del modelo Poodle.
- El rendimiento reportado se limita a vLLM 0.31 en H100; no hay datos sobre otras GPUs, frameworks o versiones de vLLM.
- El numero optimo de tokens especulativos varia con la concurrencia (15 para un usuario, 7 para 32 peticiones), por lo que requiere ajuste por despliegue.
- El modelo depende de la version y arquitectura concretas de Poodle y del draft z-lab/Qwen3.5-4B-DFlash; cambios en el modelo base pueden romper la compatibilidad.
- Requiere `custom_code` para cargar los pesos, lo que implica ejecutar codigo del repositorio y revisar su procedencia antes de usarlo en produccion.
- Solo 76 descargas y 2 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Poodle-4B-DFlash
- Modelo principal Underdog Poodle 4B: https://huggingface.co/ConwayResearch/Underdog-Poodle-4B
- Draft base z-lab/Qwen3.5-4B-DFlash: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Contacto para licencia comercial: license@conway.tech
