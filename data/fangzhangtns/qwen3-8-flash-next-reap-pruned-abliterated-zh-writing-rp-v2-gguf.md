# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF es una coleccion de cuatro cuantizaciones GGUF derivadas de Qwen/Qwen3.8-Flash-Next, un modelo de arquitectura Mixture-of-Experts (MoE) de aproximadamente 101.400 millones de parametros totales. El autor, FangZhangTNS, aplica una poda de expertos sin reentrenamiento (tecnica REAP) reduciendo el numero de expertos enrutados de 512 a 256 o 192, manteniendo el top-10 de activacion, y superpone 96 tensores no-expertos del modelo abliterado huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2. El resultado es un modelo sin censura orientado exclusivamente a escritura creativa y roleplay en chino.

La motivacion es practica: el modelo completo de 512 expertos ocupa entre 72 y 104 GiB en Q3/Q4, lo que obliga a volcado a SSD (2,5-10 tok/s) o a cuantizaciones de 1-2 bits que degradan la calidad literaria. La poda reduce el segmento de expertos un 50-62,5 %, hasta 20,47-30,47 GiB, permitiendo que un equipo de 32-48 GB de RAM mas 8-16 GB de VRAM mantenga el 100 % de los expertos residentes sin lectura de disco.

Es relevante para quienes despliegan inferencia local en hardware de consumo: el autor reporta 48,7-78,4 tok/s de generacion y 2.011-2.434 tok/s de prellenado a 4K en Windows 11 con Strata 0.1.63. La licencia es qwen-community-1.0, con restricciones que deben verificarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM (tensores `ssm_*`) y atencion hibrida; 48 capas |
| Parametros totales | 101.407.105.920 (~101,4 B) |
| Parametros activos | no disponible (top-10 expertos activos por token; numero exacto de parametros activos no publicado) |
| Longitud de contexto | 262.144 tokens (262K) con MTP activado; 128K/64K con MTP desactivado |
| Tipos de cuantizacion | IQ4_XS, IQ3_S, IQ4_NL (expertos); Q8_0 (atencion, ssm_out, ffn_shexp, token_embd); Q6_K (output); BF16 (hc_*, output_hc_*, ssm_alpha/beta, ple_key/value) |
| Idiomas soportados | Chino (zh); capacidades de otros idiomas podadas deliberadamente |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); proyector visual multimodal en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con 48 capas que combina tensores de atencion (`attn_*`), componentes de espacio de estados (`ssm_alpha`, `ssm_beta`, `ssm_out`) y un segmento de expertos enrutados (`ffn_*_shexp`) con 512 expertos y activacion top-10. Incluye ademas un modulo PLE (probablemente embedding posicional o de longitud extendida) con tensores `ple_key` y `ple_value`, y soporte de decodificacion especulativa MTP (Multi-Token Prediction). El repositorio incluye un proyector visual BF16 de 0,85 GiB que habilita entrada multimodal.

El proceso de creacion no implica entrenamiento: es una poda REAP (Router-weighted Expert Activation Pruning) que selecciona los expertos mas activados para escritura, roleplay, conocimiento del mundo y razonamiento en chino, descartando expertos dedicados a codigo y otros idiomas. Se preservan 47 "Super Experts" en lista blanca y se mantienen intactos 96 tensores no-expertos en BF16/Q8_0. Sobre esta base se aplican 96 tensores del modelo abliterado v2 de huihui-ai, que elimina los rechazos de contenido. La calibracion se realizo con pesos ponderados: escritura 35 %, roleplay 30 %, conocimiento 20 %, logica 15 %.

## Capacidades

- Generacion de texto en chino con enfasis en prosa literaria y escritura creativa de formato largo.
- Roleplay multi-turno para SillyTavern y frontends compatibles, con plantilla de chat embebida que no requiere fichero externo.
- Razonamiento logico basico (el autor reporta 60,0 % en su evaluacion interna de logica para la variante k256-IQ4_XS).
- Conocimiento del mundo en chino (40,0 % en la evaluacion interna de la variante k256-IQ3_S).
- Entrada multimodal de imagenes mediante el proyector `mmproj-Qwen3.8-Flash-Next-BF16.gguf` (vision, no audio).
- Sin censura: el merge abliterado elimina rechazos (el autor reporta 0,0 % de sobre-rechazo en su set de prueba).
- Decodificacion especulativa MTP para acelerar la generacion.
- Perfilado de expertos STRP mediante ficheros `.bin` para el runtime Strata.
- No soporta generacion de codigo de forma fiable: los expertos de programacion fueron podados deliberadamente.

## Casos de uso

- Escritura literaria en chino: el modelo mantiene contexto de 262K tokens y esta calibrado al 35 % para prosa, lo que permite generar novelas por capitulos con coherencia de personajes y tramas a lo largo de decenas de miles de tokens.
- Roleplay en SillyTavern: la plantilla de chat embebida y la ausencia de rechazos permiten sesiones de rol sin friccion, con 48,7-78,4 tok/s en hardware de 48 GB + 16 GB, suficiente para respuestas fluidas en tiempo real.
- Generacion de ficcion interactiva: con 262K de contexto se puede mantener un estado de mundo extenso (localizaciones, inventario, relaciones) sin truncamiento.
- Traduccion y adaptacion literaria chino-chino (reescritura de estilo, resumen, expansion): el modelo esta especializado en registro literario chino y conserva el conocimiento del mundo al 20 % de peso de calibracion.
- Asistencia a guionistas y novelistas: generacion de dialogos, descripciones y variantes de escena con control de temperatura; el autor documenta 0 truncamientos y 0 repeticiones en 35 pruebas de produccion.
- Despliegue en equipos de consumo: con la variante k192-IQ3_S cabe en 32 GB de RAM + 8 GB de VRAM (contexto 128K/64K sin MTP) o 32 GB + 12 GB (262K con MTP), lo que permite inferencia local sin GPU de datacenter.
- Procesamiento de imagenes con contexto narrativo: el proyector visual permite describir o continuar una escena a partir de una imagen, util para fichas de personaje o ilustraciones de referencia.

## Benchmarks y rendimiento

Evaluacion interna del autor (5 modelos, 140 preguntas, juez externo deepseek-v4.1-flash, ancla 1500, intervalos de confianza al 95 %):

| Variante | Puntuacion global | Logica | Escritura | Conocimiento | Sobre-rechazo |
|---|---|---|---|---|---|
| zh-k256-IQ4_XS | 1525 [1467, 1585] | 60,0 % | no disponible | no disponible | 0,0 % |
| zh-k256-IQ3_S | 1503 [1451, 1556] | no disponible | 1594 | 40,0 % | no disponible |

Rendimiento de inferencia medido en Windows 11 con Strata 0.1.63 (`k8v4`):

| Escenario | Variante | Prellenado 4K (t/s) | Generacion T=0,7 (t/s) | Generacion T=0,0 (t/s) |
|---|---|---|---|---|
| 47 GB + 16 GB, 262K MTP Arena | zh-k192-IQ4_XS | 2.416,7 | 68,5 | 78,4 |
| 47 GB + 16 GB, 262K MTP Arena | zh-k192-IQ3_S | 2.434,1 | 68,7 | 70,9 |
| 47 GB + 16 GB, 262K MTP Arena | zh-k256-IQ3_S | 2.010,7 | 48,7 | 52,9 |
| 32 GB + 16 GB simulado, `res20k` | zh-k192-IQ4_XS | 1.379,5 | 38,1 | 46,7 |
| 32 GB + 12 GB simulado, `res20k` | zh-k192-IQ3_S | 1.465,0 | 40,9 | 45,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio para expertos residentes: entre 20,47 GiB (k192-IQ3_S) y 30,47 GiB (k256-IQ4_XS) de segmento de expertos, mas 26,8 GiB de segmento PLE en todos los casos.
- Umbral de cero volcado a disco: k192-IQ3_S en 32 GB RAM + 12 GB VRAM (262K con MTP) o 32 GB + 8 GB (128K/64K sin MTP); k256-IQ3_S en 48 GB + 16 GB; k256-IQ4_XS en 64 GB + 16 GB o 48 GB + 24 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta pruebas con 16 GB de VRAM (sin detallar modelo) y con 8-12 GB. Cualquier GPU con 8-16 GB de VRAM y soporte de offload parcial sirve como acelerador.
- Cabe en GPU de consumo: si, con reparto VRAM+RAM; no cabe integro en una unica GPU de 24 GB.
- Opciones de despliegue: llama.cpp, LM Studio, koboldcpp y Strata 0.1.63 (runtime del autor, con soporte de perfilado STRP). El repositorio incluye plantilla de chat embebida.
- Latencia y throughput: 38,1-78,4 tok/s de generacion y 1.379-2.434 tok/s de prellenado a 4K segun variante y hardware (datos del autor en Windows 11).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (V2-ZH, 4 variantes) | ~101,4 B totales, 192/256 expertos | 262K (MTP) | qwen-community-1.0 | Escritura y RP en chino, sin censura, local | GGUF en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | ~101,4 B, 512 expertos | 262K | qwen-community-1.0 | Proposito general, multilingue, codigo | safetensors/GGUF |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2 | ~101,4 B, 512 expertos | 262K | qwen-community-1.0 | Proposito general sin censura | GGUF |
| Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP (mismo autor) | ~35 B, MoE | 262K/512K | qwen-community-1.0 | Escritura y RP en chino, hardware 16-32 GB | GGUF |

Las variantes V1 del mismo autor (K128) estan pensadas para equipos de 24 GB + 8 GB, con menor retencion de expertos.

## Limitaciones y advertencias

- El modelo esta podado para chino: el rendimiento en otros idiomas no esta garantizado y los expertos multilingues fueron eliminados.
- La generacion de codigo esta deliberadamente degradada; no debe usarse para tareas de programacion.
- La abliteracion elimina los rechazos de contenido, lo que implica riesgo de generar material inapropiado, ofensivo o ilegal sin filtro; requiere moderacion externa en produccion.
- Riesgo de alucinacion en conocimiento del mundo: la evaluacion interna del autor da 40,0 % en la variante k256-IQ3_S, por debajo de modelos de proposito general.
- La evaluacion del autor usa una muestra pequena (140 preguntas, 35 de escritura/RP) y un juez externo que el propio autor califica como no especializado en escritura; los intervalos de confianza cubren el ancla 1500, por lo que no se puede afirmar mejora sobre el modelo de 512 expertos.
- Los umbrales de "cero volcado a disco" dependen del runtime Strata; en llama.cpp estandar el comportamiento de offload puede diferir y degradar el throughput.
- La licencia qwen-community-1.0 impone condiciones adicionales al uso comercial; debe revisarse el fichero LICENSE antes de desplegar en producto.
- El segmento PLE ocupa 26,8 GiB fijos en todas las variantes, lo que limita la reduccion adicional de huella.
- El uso de MTP para alcanzar 262K de contexto consume VRAM adicional y no esta disponible en todos los frontends.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- GitHub del autor: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2
- ModelScope (espejo): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-V2-GGUF
- Repositorio V2 en ingles: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF
- Coleccion de la serie: https://huggingface.co/collections/FangZhangTNS/qwen38-flash-next-reap-pruned-writing-and-rp-6b10982e97635bffcb628d09
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo abliterado de partida: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Variante V1 (K128, 24 GB + 8 GB): https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
- Serie Qwen4-35B-A3B del mismo autor: https://huggingface.co/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF
- Coleccion Qwen4-35B-A3B: https://huggingface.co/collections/FangZhangTNS/qwen4-35b-a3b-pruned-writing-and-rp-16g-24g-32g8g-6b1de9b398d9f84219c4c726
