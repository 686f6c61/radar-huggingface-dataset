# johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-Basalt

## Resumen

OrcaRouter Qwen4-35B-A3B abliterated Basalt es un paquete de inferencia autocontenido derivado de `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez parte de `Qwen/Qwen4-35B-A3B`. Se distribuye como un unico fichero de 34,4 GB (32,0 GiB) para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo conserva la arquitectura MoE del Qwen4 original (35B parametros totales, 3B activos por token) y anade una torre de vision, por lo que el pipeline es image-text-to-text.

La particularidad del paquete es la combinacion de tres elementos: la desalineacion de seguridad del modelo base (abliterated, con el subespacio de rechazo proyectado fuera de las activaciones residuales), la integracion de un LoRA de correccion multilingue (Multilingual Fix v3.1) fusionado unicamente en `lm_head.weight`, y un formato de pesos especifico de Basalt con expertos en NVFP4, proyecciones densas en int8, cabeza de salida en int8 y filas de hiperconexion en FP8. Incorpora ademas dos drafters de decodificacion especulativa: el MTP propio del modelo y DFlash 2 de RadixArk.

Es relevante ahora porque demuestra un patron de empaquetado todo-en-uno para despliegue local en una sola tarjeta Blackwell, con contexto de hasta 1.048.576 tokens, soporte de imagenes y video, y hasta 64 peticiones concurrentes. La licencia Apache-2.0 y la disponibilidad del fichero lo hacen directamente utilizable, aunque la reduccion de alineamiento de seguridad exige capas de proteccion propias antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con vision tower, hiperconexiones y drafters especulativos (MTP y DFlash 2) |
| Parametros totales | 35B (denominacion del modelo) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); por defecto 8.192 |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, cabeza de salida int8, filas de hiperconexion FP8, tabla n-gram IQ4_NL, drafter cuantizado Q8_0; KV cache opcional en int8 (`--kv int8`) |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 declarados; el LoRA de correccion cubre 60+ idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico autocontenido: pesos, tokenizer, protocolo de chat, torre de vision y drafters) |
| Tamano del fichero | 34,4 GB (32,0 GiB) |
| SHA-256 | `635ee905986c6783c8621eab3f34ff8e5adeb2560e61f2779b4c6347ae41099c` |
| Libreria / motor | Basalt 0.7.0 o superior |
| Hardware objetivo | NVIDIA Blackwell (sm_120); una sola tarjeta, con expertos en RAM del sistema si no caben en VRAM |
| Protocolo de chat | `qwen4` |
| Sampling por defecto | temperature 1.0, top-p 0.95, top-k 20 |
| Descargas / likes | 996 / 5 |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos: 35B parametros totales de los que se activan 3B por token, lo que reduce el coste computacional por paso manteniendo la capacidad total del modelo. Incluye una torre de vision que habilita el pipeline image-text-to-text, con soporte de imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto (ampliable a 262.144 con `--video-max-tokens`). El checkpoint incorpora hiperconexiones (filas almacenadas en FP8 en este paquete) y un drafter MTP propio con su vocabulario de borrador.

El proceso de construccion del paquete parte del BF16 de `orcarouter/Qwen4-35B-A3B-abliterated`, sobre el que se fusiona el LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.1 (rank 37, alpha 37, escala 1.0) exclusivamente en `lm_head.weight`, reescribiendo solo el shard que contiene esa matriz (`model-00032-of-00033.safetensors` en el layout oficial). La conversion posterior aplica la receta Qwen4 de Basalt en cuatro pasos: expertos NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8` con el drafter apuntando a DFlash 2 de RadixArk, y finalmente `--one-copy`. Basalt no carga adaptadores PEFT en tiempo de ejecucion, por lo que la correccion queda horneada en el fichero.

La decodificacion especulativa se apoya en dos drafters: DFlash 2 (0,8 GB en BF16 original, almacenado con proyecciones Q8_0 en este fichero) es el predeterminado en una sola tarjeta y genera bloques de 7 tokens por pasada a partir de las capas objetivo 19, 23, 27, 31 y 35; el MTP se usa en modos multi-tarjeta o con `--drafter mtp`. Los tokens redactados se verifican, de modo que la salida greedy es identica bit a bit con o sin drafting. El LoRA multilingue es un adaptador sin entrenamiento que amortigua filtraciones de hanzi simplificado, mezclas de escrituras y apariciones injustificadas de palabras inglesas en mas de 60 idiomas, preservando ingles, codigo, chino simplificado y prestamos linguisticos intencionados.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Comprension de imagenes (image-text-to-text) con hasta 16.384 tokens fusionados por imagen.
- Comprension de video con hasta 262.144 tokens configurable.
- Generacion de codigo y matematicas, con resultados reportados por el autor del LoRA en el modelo base (MMLU-Pro 84,8%, GSM8K 97,3%).
- Capacidades multilingues en 18 idiomas declarados y correccion de filtraciones en mas de 60 idiomas mediante el LoRA fusionado.
- Decodificacion especulativa con doble drafter (DFlash 2 y MTP) para acelerar la generacion con salida verificada.
- Servidor compatible con las APIs de OpenAI y Anthropic a traves de Basalt, con hasta 64 peticiones concurrentes.
- Modo de razonamiento con etiquetas think (segun la convencion del Qwen4 original; no detallado en la informacion disponible).
- Alineamiento de seguridad reducido de forma deliberada (abliterated), lo que permite estudiar y reproducir mecanismos de rechazo.

## Casos de uso

- Investigacion de mecanismos de rechazo: el modelo permite estudiar que peticiones acepta o rechaza un modelo abliterated frente al Qwen4 original, util para red-teaming y analisis de alineamiento en entornos controlados.
- Procesamiento de documentos con imagenes: la torre de vision y el contexto de hasta 1M tokens permiten ingerir lotes de paginas escaneadas y extraer informacion estructurada en una sola pasada.
- Analisis de video de vigilancia o monitorizacion: con hasta 262.144 tokens de video configurable, se pueden resumir secuencias largas y detectar eventos concretos sin segmentar manualmente.
- Atencion al cliente multilingue: el LoRA de correccion reduce filtraciones de hanzi y cambios de escritura en conversaciones en ruso, arabe, tailandes o coreano, lo que mejora la coherencia en soporte con usuarios de 60+ idiomas.
- Despliegue local en estacion de trabajo Blackwell: un unico fichero de 34,4 GB se ejecuta en una tarjeta de 32 GB con todos los expertos en VRAM, o en una de 16 GB manteniendo el resto en RAM, sin dependencia de la nube.
- Generacion de codigo en pipelines internos: la API compatible con OpenAI permite integrar el modelo en herramientas de CI/CD y asistentes de revision de codigo que requieran contexto largo de repositorio.
- Servicio de inferencia multi-cliente: con hasta 64 peticiones concurrentes y KV cache en int8, es adecuado para entornos de prototipado donde varios equipos comparten una sola GPU.
- Estudio de cuantizacion NVFP4: el paquete sirve como referencia para evaluar la perdida de calidad de expertos en NVFP4 frente a BF16 en tareas de razonamiento y vision.

## Benchmarks y rendimiento

Los unicos datos numericos disponibles provienen de las ejecuciones pareadas del autor del LoRA sobre `Qwen4-35B-A3B-UD-IQ3_S` en llama.cpp, no sobre el BF16 abliterated ni sobre este paquete Basalt. Se reproducen como referencia, no como medicion del modelo final.

| Medida | Stock UD-IQ3_S | + Multilingual Fix |
|---|---:|---:|
| Filtraciones de ingles en aleman por 1.000 palabras (v3.0) | 1,79 | 0,64 |
| Filtraciones de ingles en otras lenguas latinas de la UE (v3.0) | 5/13 | 0/14 |
| Palabras inglesas sueltas en cirilico (v3.1) | 69 | 4 |
| Empalmes de escrituras mixtas (cirilico/griego, v3.1) | 6 | 1 |
| Terminos ingleses justificados en prompts dificiles DE/FR | no disponible | 38/38 |
| Filtraciones de hanzi en thai, tradicional TW, coreano, japones y griego | altas | 0 en esos conjuntos |
| Todos los 24 grupos asiaticos · hanzi | 48/271 | 0/269 |
| MMLU (300) | 79,0% | 78,7% |
| GSM8K (150) | 98,0% | 97,3% |
| MMLU-Pro (250) | 82,4% | 84,8% |
| Cambio de perplejidad en ingles/codigo (v3.1) | no disponible | +0,75% |

No se han publicado resultados de benchmarks del paquete Basalt completo ni del modelo abliterated en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 32,0 GiB; en una tarjeta de 32 GB caben todos los expertos. En tarjetas de 16 GB, los expertos que no caben permanecen en RAM del sistema, con la penalizacion de latencia correspondiente.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell (sm_120) con al menos 16 GB de VRAM; una tarjeta de 32 GB es el escenario optimo para mantener todos los expertos en VRAM.
- Cabe en GPU consumer: si, en tarjetas Blackwell consumer de 16 GB o 32 GB, con el matiz de los expertos en RAM en el primer caso.
- Opciones de despliegue: exclusivamente Basalt 0.7.0 o superior (motor propietario para Blackwell con API compatible con OpenAI y Anthropic). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: no disponibles. Se sabe que admite hasta 64 peticiones concurrentes y que la decodificacion especulativa con DFlash 2 genera bloques de 7 tokens por pasada, pero no se publican cifras de tokens por segundo.
- Memoria KV: reducible con `--kv int8`; el contexto por defecto es 8.192 tokens aunque el maximo sea 1.048.576, lo que sugiere que contextos muy largos requieren planificacion de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Formato / motor |
|---|---|---|---|---|---|---|
| OrcaRouter Qwen4-35B-A3B abliterated Basalt | 35B | 3B | 1.048.576 | Si (imagen y video) | Apache-2.0 | `.basalt` / Basalt (Blackwell) |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B | 3B | no disponible | Si (heredada del Qwen4) | no disponible | safetensors BF16 |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Si | no disponible | safetensors |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter 0,8 GB | no aplica | no aplica | no | Apache-2.0 | BF16 |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento del paquete Basalt frente a las alternativas para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El modelo base esta abliterated: el subespacio de rechazo se ha proyectado fuera de las activaciones residuales, por lo que aceptara muchas peticiones que el Qwen4-35B-A3B original rechazaria. Es apto para investigacion, red-teaming y estudio de mecanismos de rechazo, no para produccion sin capas de seguridad adicionales.
- Riesgo elevado de contenido danino, sesgado o inapropiado; el autor declara explicitamente que el usuario es responsable del uso y de las salidas generadas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks reportados son del modelo base con el LoRA, no del paquete final.
- Dependencia de hardware y software muy especifica: requiere GPU NVIDIA Blackwell (sm_120) y Basalt 0.7.0 o superior; no hay soporte documentado para otros motores ni para GPUs anteriores.
- En tarjetas de 16 GB, los expertos que no caben se almacenan en RAM del sistema, lo que degrada la latencia de forma no cuantificada.
- El contexto maximo de 1.048.576 tokens no implica que el modelo mantenga calidad uniforme en toda la ventana; el valor por defecto es 8.192.
- El LoRA multilingue se fusiono solo en `lm_head.weight`; no corrige sesgos o filtraciones que se originen en otras capas del modelo.
- La correccion multilingue se valido en el modelo stock en llama.cpp, no en este paquete Basalt ni en el BF16 abliterated; su efecto en el fichero final no esta medido de forma independiente.
- Licencia Apache-2.0 permite uso comercial, pero la reduccion de alineamiento puede incumplir politicas de plataformas o legislaciones sectoriales; verificar antes de desplegar.
- El formato `.basalt` es propietario y no exportable a safetensors o GGUF segun la informacion disponible, lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-Basalt
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion del LoRA (credito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Articulo del autor del LoRA: https://lost.plus/qwen4-lora?lang=en
