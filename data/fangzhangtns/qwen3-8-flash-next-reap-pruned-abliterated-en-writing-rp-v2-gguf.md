# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF es una coleccion de cuantizaciones GGUF derivada del modelo base Qwen/Qwen3.8-Flash-Next, un transformer de tipo mezcla de expertos (MoE) con 101.407 millones de parametros totales. El autor, FangZhangTNS, aplica una poda de expertos mediante la tecnica REAP (reduccion de expertos enrutados) y una "abliteracion" (eliminacion de rechazos) heredada de la variante huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2, para producir un modelo especializado en escritura creativa y roleplay en ingles sobre hardware de consumo de 32-48 GB.

El problema que resuelve es concreto: el modelo original de 512 expertos enrutados exige 64 GB o mas de RAM para funcionar sin desbordamiento a SSD y, en portatiles de 32 GB, cae a velocidades de 2,5-10 tok/s por intercambio de expertos. Esta version reduce el numero de expertos de 512 a 256 o 192 (manteniendo top-10 activos), lo que reduce el segmento de expertos entre un 50 % y un 62,5 % (20,47-30,47 GiB) y permite operar sin lecturas de disco en configuraciones de 32G+8G, 32G+12G, 32G+16G y 48G+16G.

La relevancia actual radica en que demuestra que la poda selectiva de expertos por dominio (eliminando expertos de codigo y de idiomas distintos del ingles) preserva la calidad en la tarea objetivo: segun la model card, los tiers k256 quedan en paridad estadistica con el ancla sin podar de 512 expertos en evaluaciones ciegas de escritura y roleplay. El modelo se distribuye unicamente en GGUF para llama.cpp, LM Studio, koboldcpp y Strata, con licencia qwen-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con modulos hc_*, ssm_* y ple_*; poda de expertos REAP |
| Parametros totales | 101.407.105.920 (101,4 mil millones) |
| Parametros activos | Top-10 expertos enrutados (sin cambio respecto al base); total activo no disponible |
| Longitud de contexto | 262K con MTP en tier 32G+12G; 128K/64K sin MTP en 32G+8G; contexto nativo del base no disponible |
| Tipos de cuantizacion | IQ4_XS e IQ3_S (expertos); BF16 y Q8_0 (capas densas, 388 tensores); proyector vision BF16 |
| Idiomas soportados | Ingles (en) exclusivamente; expertos de otros idiomas podados intencionadamente |
| Licencia | qwen-community-1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | GGUF (llama.cpp); perfiles STRP .bin para Strata |
| Tamano del repo | 495,0 GB |
| Descargas | 13.222 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer MoE con 512 expertos enrutados y top-10 activos. La intervencion del autor no entrena pesos nuevos: es una poda "zero-training" mediante REAP que reduce los expertos enrutados a 256 (tiers k256) o 192 (tiers k192), conservando los 10 expertos activos por token. Sobre esa base se aplica el parche de 96 tensores no-expertos de la variante abliterated-v2 de huihui-ai, que elimina los comportamientos de rechazo. La calibracion de la poda se realiza exclusivamente con corpus en ingles, con una mezcla ponderada Writing 35 % > RP 30 % > Knowledge 20 % > Logic 15 %, y se preservan integramente 35 "super expertos" en ingles incluidos en lista blanca.

El layout de cuantizacion mantiene en BF16 las 48 capas de hc_*, output_hc_*, ssm_(alpha|beta) y ple_(key|value) (388 tensores), y en Q8_0 attn_*, ssm_out, ffn_*_shexp y token_embd. La proteccion de capas densas es completa: 96 tensores exactos, 0 redondeados. La plantilla de chat corregida (sin la etiqueta de generacion) va embebida en los metadatos GGUF, de modo que no hace falta pasar un fichero de plantilla a llama.cpp, LM Studio, koboldcpp o Strata. No se documentan en la informacion disponible datos sobre volumen de tokens de entrenamiento original, composicion del dataset del base ni etapas de RLHF/DPO.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa y roleplay de formato largo.
- Roleplay multi-turno con personajes consistentes, pensado para SillyTavern.
- Escritura creativa: narrativa, dialogos y descripcion con calibracion especifica de Writing (peso 35 % en la mezcla de calibracion).
- Razonamiento logico basico: el tier en-k256-IQ4_XS reporta Logic 88,0 % en la evaluacion del autor.
- Conocimiento general limitado: Knowledge 16,7 % en el tier IQ4_XS, reflejo de la poda de expertos de conocimiento.
- Multimodal opcional mediante el proyector de vision mmproj-Qwen3.8-Flash-Next-BF16.gguf (0,85 GiB).
- Modo "uncensored": la abliteracion elimina los rechazos, con 0,0 % de sobre-rechazo reportado en el tier IQ3_S.
- Sin soporte de codigo: los expertos de programacion se podan intencionadamente (tag no-code).
- Sin soporte multilingue: solo ingles; el resto de idiomas queda fuera por diseno.
- Compatibilidad con llama.cpp, LM Studio, koboldcpp y Strata; endpoints compatibles.

## Casos de uso

- Roleplay local en SillyTavern: el modelo esta calibrado con un 30 % de peso en RP y se distribuye con plantilla de chat embebida, de modo que se carga directamente en SillyTavern sobre llama.cpp sin configuracion adicional de plantilla.
- Escritura creativa asistida en equipos de 32-48 GB: el tier en-k192-IQ3_S (52,70 GiB totales, 20,47 GiB de expertos) permite generar narrativa a velocidad interactiva en un PC con 32 GB de RAM y 12 GB de VRAM, sin desbordamiento a SSD.
- Generacion de ficcion por capitulos con contexto largo: el tier 32G+12G soporta 262K de contexto con MTP, adecuado para mantener coherencia en manuscritos extensos o sagas con mucho material previo.
- Prototipado de personajes y dialogos para videojuegos: la abliteracion y la ausencia de rechazos permiten explorar dialogos adultos o conflictivos sin bloqueos, util en fases de guion y diseno narrativo.
- Evaluacion de tecnicas de poda MoE: los perfiles STRP (expert-profile-en-k256.bin y k192.bin) y los checksums SHA-256 publicados permiten reproducir experimentos de poda y comparar tiers k256 frente a k192 en la misma maquina.
- Despliegue en estaciones de trabajo con GPU de consumo: el tier en-k256-IQ4_XS cabe en 48G+24G o 64G+16G y alcanza 48,7-78,4 tok/s de decodificacion y 2.011-2.434 tok/s de prefill a 4K, suficiente para servir a un usuario en local.
- Analisis de imagenes con el proyector de vision: cargando el mmproj BF16 se anade entrada multimodal para describir imagenes o incorporar referencias visuales a la narrativa.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion ciega con 140 preguntas, juez deepseek-v4.1-flash; el ancla es base_huihui512_iq4xs = 1500):

| Metrica | en-k256-IQ3_S | en-k256-IQ4_XS | Ancla 512 (sin podar) |
|---|---|---|---|
| Puntuacion global | 1508 [1446, 1566] | 1492 [1440, 1541] | 1500 |
| Writing | 1560 | no disponible | no disponible |
| EQ-Bench | 76,7 | no disponible | no disponible |
| RP | 8,95 | no disponible | no disponible |
| Knowledge | no disponible | 16,7 % | no disponible |
| Logic | no disponible | 88,0 % | no disponible |
| Sobre-rechazo | 0,0 % | no disponible | no disponible |
| Respuestas vacias / repetitivas | 0 / 0 en 35 prompts | 0 / 0 en 35 prompts | no disponible |

Rendimiento de decodificacion y prefill reportado por el autor:

| Configuracion | Decodificacion | Prefill 4K |
|---|---|---|
| 32G+8G (128K/64K sin MTP) | sin desbordamiento a disco | no disponible |
| 32G+12G, 32G+16G, 48G+16G | 48,7-78,4 tok/s | 2.011-2.434 tok/s |
| 64G+ | sin desbordamiento a disco | no disponible |

El propio autor advierte que los tamanos de muestra (20 de Writing, 15 de RP) y las limitaciones del juez implican que los intervalos de confianza indican paridad estadistica, no superioridad, frente al ancla de 512 expertos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Tier en-k192-IQ3_S: 52,70 GiB totales (20,47 GiB de expertos); 32G+12G con 262K y MTP, o 32G+8G con 128K/64K sin MTP.
- Tier en-k192-IQ4_XS: 55,08 GiB totales (22,85 GiB de expertos); 48G+16G o 32G+16G con res20k.
- Tier en-k256-IQ3_S: 59,55 GiB totales (27,30 GiB de expertos); 48G+16G, punto dulce declarado por el autor.
- Tier en-k256-IQ4_XS: 62,73 GiB totales (30,47 GiB de expertos); 64G+16G, 48G+24G o Mac de 64 GB.
- Proyector de vision: 0,85 GiB adicionales si se activa el modo multimodal.
- No cabe en GPU de consumo de 8-24 GB por si solo: requiere RAM de sistema de 32-64 GB y reparto CPU/GPU; el autor indica explicitamente que no esta pensado para hosts de 24 GB de RAM.
- Despliegue: llama.cpp, LM Studio, koboldcpp, Strata; plantilla de chat embebida, sin fichero externo.
- Throughput: 48,7-78,4 tok/s de decodificacion y 2.011-2.434 tok/s de prefill 4K en configuraciones de 32G+12G a 48G+16G; en portatiles de 32 GB sin poda el base cae a 2,5-10 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este modelo (k256/k192) | 101,4 mil millones | 256/192, top-10 | 262K con MTP | qwen-community-1.0 | Escritura y RP en ingles, poda REAP |
| Qwen/Qwen3.8-Flash-Next (base) | 101,4 mil millones | 512, top-10 | no disponible | qwen-community-1.0 | Modelo general sin podar |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2 | 101,4 mil millones | 512, top-10 | no disponible | no disponible | Base abliterada sin poda |
| Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP | 35 mil millones (A3B) | no disponible | 262K/512K | no disponible | Mismo autor, para 16-32 GB y 8 GB VRAM |

La comparativa con modelos de otros linajes no esta disponible en la informacion proporcionada. Frente al base y a la variante abliterada sin podar, la diferencia clave es el menor consumo de RAM (segmento de expertos de 20,47-30,47 GiB frente a los 72-104 GiB de los fine-tunes de peso completo) a costa de eliminar codigo e idiomas no ingleses.

## Limitaciones y advertencias

- Solo ingles: los expertos de otros idiomas se han podado intencionadamente, por lo que el rendimiento fuera del ingles sera deficiente.
- Sin capacidad de codigo: los expertos de programacion se eliminan por diseno; no usar para generacion o asistencia de codigo.
- Conocimiento general degradado: el tier IQ4_XS reporta Knowledge 16,7 %, muy por debajo de lo esperable en un modelo generalista.
- La abliteracion elimina los rechazos de seguridad: el modelo puede generar contenido adulto, conflictivo o sensible sin filtros; requiere supervision en despliegues publicos.
- Riesgo de alucinacion inherente a la generacion de texto y agravado por la poda de expertos de conocimiento.
- Paridad estadistica, no superioridad: los intervalos de confianza de los benchmarks se solapan con el ancla de 512 expertos y las muestras son pequenas (20 de Writing, 15 de RP).
- La licencia qwen-community-1.0 impone condiciones propias; conviene revisar el fichero LICENSE antes de uso comercial.
- Requiere 32 GB o mas de RAM de sistema; no funciona en hosts de 24 GB.
- El contexto de 262K solo esta verificado con MTP en la configuracion 32G+12G; en 32G+8G se limita a 128K/64K sin MTP.
- Modelo derivado no oficial: no cuenta con el respaldo de Qwen y su soporte depende del autor.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF
- GitHub (guia de despliegue en un prompt): https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2
- ModelScope (espejo): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-EN-Writing-RP-V2-GGUF
- Pista en chino (ZH): https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- Coleccion completa de la serie: https://huggingface.co/collections/FangZhangTNS/qwen38-flash-next-reap-pruned-writing-and-rp-6b10982e97635bffcb628d09
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base abliterada: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Variante para 16-32 GB y 8 GB VRAM: https://huggingface.co/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP-GGUF
- Coleccion de la variante Qwen4-35B-A3B: https://huggingface.co/collections/FangZhangTNS/qwen4-35b-a3b-pruned-writing-and-rp-16g-24g-32g8g-6b1de9b398d9f84219c4c726
