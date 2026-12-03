# janghaneul/Qwen3.8-Flash-Next-3.76bpw-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha describe la cuantizacion GGUF de 3.76 bits por peso (bpw) publicada por el usuario janghaneul, que parte de los pesos BF16 originales del modelo base. El modelo completo cuenta con 176.943.899.520 parametros totales (unos 176,9 mil millones), de los cuales una fraccion se activa por token al tratarse de una arquitectura MoE con 48 capas.

La relevancia de esta publicacion radica en su estrategia de asignacion de bits por capa y por rol: elimina las capas de "cuello de botella" de 2 bits (IQ2_S) que degradan el razonamiento y la generacion de codigo en otras cuantizaciones compactas, y refuerza simetricamente las capas de borde (primeras y ultimas cuatro) con IQ3_S, ademas de mantener en Q8_0 toda la atencion y los expertos compartidos. El resultado es un cuerpo de 55,00 GiB (125,74B parametros a 3,76 bpw de media) que cabe en GPUs de consumo alto, mas una tabla PLE separada de 50,66 GiB que se transmite desde SSD.

La cuantizacion incluye un proyector de vision F16 opcional (mmproj) y esta pensada para motores de inferencia de alta velocidad para MoE como Strata y llama.cpp. Se distribuye bajo licencia qwen-community-1.0 y el repositorio ocupa 114,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: 36 capas GDN (Gated Delta Net) + 12 capas QSA (atención con compuerta) |
| Parametros totales | 176.943.899.520 (aprox. 176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: IQ3_XXS (3,06 bpw), IQ3_S (3,44 bpw), IQ4_NL (4,50 bpw), Q8_0 (8,50 bpw), Q6_K (6,56 bpw), F32/BF16 para normas y router; media del cuerpo 3,76 bpw |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (licencia "other" segun metadatos) |
| Formato de pesos | GGUF (3 shards + mmproj F16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con 48 capas que combina dos mecanismos de atencion: 36 capas GDN (Gated Delta Net, un mecanismo de atencion lineal con estado recurrente) y 12 capas QSA (atencion con compuerta). Cada capa incluye expertos enrutados (gate/up/down) y expertos compartidos (ffn_gate/up/down_shexp). La cuantizacion conserva en Q8_0 todas las capas de atencion, los expertos compartidos y el token embedding, y en Q6_K la cabeza de salida (lm_head), mientras que degrada selectivamente solo los expertos enrutados.

El proceso de cuantizacion parte directamente de los pesos BF16 originales y utiliza una matriz de importancia (imatrix) de 4.000 chunks procedente de AtomicChat/Qwen3.8-Flash-Next-GGUF, lo que maximiza la precision de los codebooks IQ3_XXS e IQ3_S. La estrategia de asignacion de bits se inspira en la cuantizacion EXL3 de turboderp (3.18bpw_h6_ng8), adaptada a GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

Una innovacion destacable es la separacion de la tabla PLE (per_layer_token_embd) en un shard independiente en Q8_0 que se transmite desde SSD mediante `--ple-io direct`, sin consumir RAM ni VRAM. El autor indica que esta tabla Q8_0 presenta una diferencia despreciable en KLD y perplejidad frente a BF16, reduciendo a la mitad el espacio en disco.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Generacion de codigo en multiples lenguajes, con resultados destacados en el conjunto MultiPL-E (MBPP y HumanEval-C++).
- Capacidades matematicas y de resolucion de problemas (inferidas del benchmark de codigo y del tipo de modelo; sin datos especificos publicados).
- Entrada multimodal de imagen mediante el proyector de vision F16 opcional (mmproj).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Generacion de contenido interactivo complejo (HTML/WebGL), demostrada en el ejemplo "Voxel Pagoda" de un solo disparo.
- Modo de razonamiento extendido ("xhigh") presente en la version cloud original del modelo base.

## Casos de uso

- Generacion de codigo en produccion: el modelo obtiene un 94,1% en HumanEval-C++ y un 76,6% en MBPP en la suite MultiPL-E, por lo que es adecuado para asistentes de programacion y generacion de funciones completas con contexto de hasta 32.768 tokens de salida.
- Desarrollo de contenido web interactivo: la demostracion "Voxel Pagoda" (1,3 millones de voxels, 60 FPS en un HTML autonomo de 72 KB) muestra su utilidad para generar escenas 3D y visualizaciones WebGL a partir de una sola instruccion.
- Asistencia conversacional multi-turno: al ser un modelo conversacional (pipeline text-generation), puede gestionar dialogos de varios turnos, aunque la longitud de contexto no esta confirmada en la informacion disponible.
- Analisis de imagenes: con el proyector mmproj F16 (0,84 GiB) puede procesar entradas visuales para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes.
- Razonamiento y resolucion de problemas tecnicos: las capas de borde reforzadas (IQ3_S) y la eliminacion de cuantizaciones de 2 bits preservan mejor el razonamiento y la convergencia final de logits, lo que lo hace apto para tareas de analisis y depuracion.
- Despliegue en hardware de consumo: con un cuerpo de 55,00 GiB que cabe en GPUs de 24 GB (con descarga parcial de capas o uso de memoria unificada), es viable para prototipado local y entornos de desarrollo sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados de la suite MultiPL-E de 85 problemas (MBPP 41 + HumanEval-C++ 44, 5 ejecuciones por problema, temperatura 1,0, max_tokens 32.768):

| Modelo | Max tokens | MBPP (%) | HE-C++ (%) | Global (%) | Tokens medios | Tiempo medio (mediana) |
|---|---:|---:|---:|---:|---:|---:|
| q376 (esta build, cuerpo 3,76 bpw) | 32.768 | 76,6 | 94,1 | 85,6 | 7.400 | 109,9 s (48,8 s) |
| Build anterior (AD-404bpw / at530hc) | 32.768 | 69,8 | 84,5 | 77,4 | 7.392 | 120,2 s (62,7 s) |
| Qwen Cloud Original (xhigh) | 32.768 | 66,3 | 80,5 | 73,6 | 8.002 | 134,0 s (54,7 s) |

Bootstrap pareado por problema (10.000 remuestreos, IC 95%): q376 frente a la build anterior at530hc, +8,2 pp [+4,0, +12,5] (victoria estadisticamente significativa); q376 frente a Qwen Cloud Original xhigh, +12,0 pp [+6,1, +18,1] (victoria estadisticamente significativa); at530hc frente a Qwen Cloud Original xhigh, +3,8 pp [-0,9, +8,7] (empate estadistico). Nota del autor: las ejecuciones locales se evaluaron con Strata + PLE BF16; el PLE Q8_0 incluido tiene una diferencia despreciable en KLD/PPL frente a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el cuerpo (shards 1 y 2) ocupa 55,00 GiB; la tabla PLE (shard 3, 50,66 GiB) se transmite desde SSD y no consume RAM/VRAM con `--ple-io direct`. El proyector de vision anade 0,84 GiB.
- GPU recomendadas: el autor menciona una GPU de 24 GB de VRAM como hardware objetivo (la model card se corta en ese punto; no se detalla el modelo concreto). Para el cuerpo completo de 55 GiB se requiere una GPU de 48-80 GB (A100 80GB, H100) o descarga parcial de capas.
- GPU de consumo: cabe en GPUs de 24 GB solo con descarga parcial de capas o memoria unificada; no cabe entero en una RTX 4090 de 24 GB sin offloading.
- Opciones de despliegue: Strata y llama.cpp (motores recomendados por el autor); se apunta directamente al primer shard sin necesidad de symlinks ni conversion.
- Latencia y throughput: en la suite MultiPL-E, tiempo medio de 109,9 s y mediana de 48,8 s por problema con 7.400 tokens medios generados (entorno Strata + PLE BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MultiPL-E (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q376 (esta build) | 176,9B totales (125,74B cuerpo) | no disponible | 85,6% | qwen-community-1.0 | GGUF en HF |
| Build anterior at530hc (AD-404bpw) | mismo modelo base | no disponible | 77,4% | qwen-community-1.0 | GGUF en HF |
| Qwen Cloud Original (xhigh) | mismo modelo base | no disponible | 73,6% | qwen-community-1.0 | API cloud |
| Otras GGUFs compactas (~52-55 GiB) | mismo modelo base | no disponible | no disponible (el autor reporta degradacion por IQ2_S) | qwen-community-1.0 | GGUF en HF |

## Limitaciones y advertencias

- Al ser una cuantizacion de 3,76 bpw, existe una perdida de precision frente a los pesos BF16 originales; el autor la mitiga pero no la elimina.
- Los expertos enrutados de las 40 capas centrales usan IQ3_XXS (3,06 bpw), el nivel mas bajo de la build; tareas muy sensibles a la precision pueden degradarse.
- La tabla PLE (50,66 GiB) requiere almacenamiento SSD rapido y el flag `--ple-io direct`; sin el, el consumo de memoria aumenta considerablemente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base en la informacion proporcionada.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; debe revisarse el texto completo en el enlace de licencia antes de desplegar en produccion.
- Los benchmarks presentados son de codigo (MultiPL-E) y no cubren razonamiento general, matematicas ni multilingueismo.
- El autor indica que la build esta pensada para Strata y llama.cpp; otros motores pueden no soportar la separacion de shards ni el PLE transmitido desde SSD.
- No se confirma soporte de tool calling ni de agentes en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/janghaneul/Qwen3.8-Flash-Next-3.76bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Imatrix de referencia: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-GGUF
- Build anterior: https://huggingface.co/janghaneul/Qwen3.8-Flash-Next-AD-gateup-GGUF
- Cuantizacion EXL3 de referencia: turboderp/Qwen3.8-Flash-Next-exl3 (3.18bpw_h6_ng8)
- Demo interactiva: demos/voxel-pagoda-q376.html (incluida en el repositorio)
