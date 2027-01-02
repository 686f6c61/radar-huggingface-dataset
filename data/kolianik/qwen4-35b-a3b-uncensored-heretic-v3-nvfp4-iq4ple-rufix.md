# KoliaNik/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix es un empaquetado listo para ejecutar en formato Basalt v2 del modelo Qwen4-35B-A3B, un transformer MoE de 35 mil millones de parametros totales con 3 mil millones activos, desarrollado originalmente por Alibaba (Qwen). El autor KoliaNik ha fusionado los pesos "uncensored" de Heretic v3 con una LoRA de correccion ortografica y estilistica del ruso (Russian-Fix LoRA, rango 1) directamente en la cabeza de salida, y ha cuantizado el conjunto a NVFP4 (expertos enrutados) y dense_i8 (proyecciones densas) para servir en inferencia. Resuelve un problema muy concreto: ofrecer un modelo sin filtros de contenido reputado, con buena calidad en ruso, empaquetado en un unico archivo de 31,75 GiB que cabe en una GPU consumer de 12 GB mediante offloading automatico a RAM.

Es relevante ahora porque demuestra que los empaquetados de un solo archivo con cuantizacion FP4 nativa para Blackwell (RTX 5070, sm_120) son viables en hardware domestico con 32 GB de RAM, y porque incluye soporte multimodal imagen-texto y modo de razonamiento (reasoning efforts configurables), con una ventana de contexto declarada de 524.288 tokens. El pack se distribuye bajo licencia Apache-2.0, igual que el modelo base y la LoRA, lo que lo hace apto para uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos, top-8) |
| Parametros totales | 35B (nombre del modelo; desglose exacto no disponible) |
| Parametros activos | 3B (nombre del modelo; desglose exacto no disponible) |
| Longitud de contexto | 524288 tokens (configuracion de referencia `max-context: 524288`) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados (GPTQ error-feedback calibrated); dense_i8 para proyecciones densas; head_i8 (248,320 x 2,048 int8 + escalas fp32) |
| Idiomas soportados | ru, en |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (16 secciones, archivo `.basalt` unico de 34,094,859,346 bytes / 31.753 GiB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 40 capas de 256 expertos y activacion top-8. Los expertos enrutados se cuantizaron a NVFP4 con calibracion GPTQ con retroalimentacion de error, provenientes de la variante comprimida de Delamain21 y, en ultimo termino, de los expertos de `jesdga/Qwen4-35B-A3B-Basalt`. Las proyecciones densas usan cuantizacion dense_i8 e incorporan 44 ediciones Heretic v3 aplicadas en los bloques blk.18 a blk.39 del modelo `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`. La cabeza de salida (`head_i8`) parte del `lm_head` BF16 original de `Qwen/Qwen4-35B-A3B`, fusiona en BF16 la LoRA de rango 1 con alpha 1.0 del autor `0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA` y posteriormente se redondea a int8; segun la model card, 213.844 de 248.320 filas cambiaron respecto al empaquetado original.

No se documenta en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base. Si consta que el autor elimina las restricciones adicionales de seguridad (culto uncensored) y mantiene la configuracion de pensamiento y muestreo original de Alibaba para Qwen4: `reasoning-effort: high`, temperatura 1,0, top_p 0,95, top_k 20, min_p 0, presence 0 y repetition 1,0, con un presupuesto de razonamiento de 16.384 tokens. El empaquetado incorpora tambien DFlash 2 y vision en motor, con cache de conversacion de 256 MiB en RAM y 4 GiB en disco.

## Capacidades

- Generacion de texto en ruso e ingles con correccion estilistica y ortografica del ruso mediante la LoRA integrada.
- Redaccion y analisis de imagen a texto (pipeline `image-text-to-text`, vision dinamica en motor).
- Modo de razonamiento configurable con etiquetas think: niveles off, low, high y xhigh; presupuesto de 16.384 tokens de razonamiento y limite de 256 tokens por bucle de pensamiento.
- Conversaciones multi-turno de contexto largo de hasta 524.288 tokens, con cache de conversacion persistente en RAM o disco.
- Servidor compatible con APIs OpenAI y Anthropic para chat completions.
- Soporte de streaming y cola de hasta dos peticiones en marcha (`max-running: 2`).
- Formato de pesos optimizado para carga en GPU Blackwell; no se documenta tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente en ruso con historial extenso: la ventana de 524.288 tokens y la cache de conversacion (256 MiB en RAM) permiten mantener conversaciones muy largas sin recomputar el prefijo, algo util en asistencia tecnica B2C en Rusia.
- Generacion y correccion de textos en ruso: la LoRA Russian-Fix aplicada en la cabeza de salida mejora la naturalidad y la ortografia, lo que resulta adecuado para redaccion editorial, correos y documentos con terminologia local.
- Analisis de imagenes con preguntas en ruso o ingles: la vision en motor permite describir capturas, facturas o pantallas desde una API local compatible con OpenAI, sin enviar datos al exterior.
- Asistente personal local en GPU consumer: un pack de 31,75 GiB con cuantizacion NVFP4 cabe en una RTX 5070 de 12 GB con offloading de expertos a RAM y 32 GB de DDR5, sin necesidad de instalar CUDA toolkit (cuBLAS 13 incluido en el build).
- Procesamiento de video: el build recomendado incluye FFmpeg 9 con soporte de video, lo que permite transcribir o resumir material audiovisual en local con DFlash 2.
- Servidor multi-cliente en red local: la API OpenAI/Anthropic en `http://127.0.0.1:18100/v1` y `max-running: 2` facilitan desplegar dos usuarios concurrentes para prototipos y pruebas internas.
- Razonamiento extendido para analisis tecnico: los niveles xhigh con presupuesto de razonamiento de 16.384 tokens permiten tareas de comparacion, diagnostico de codigo o analisis de documentacion larga, a costa de mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| MT-Bench | no disponible |

## Requisitos de hardware

- VRAM: el autor prueba el pack en una RTX 5070 de 12 GB (Blackwell sm_120) con Ryzen 7 7700 y 32 GB de DDR5. El motor reserva automaticamente un complemento de expertos en RAM bajo el limite WDDM (en una maquina de 32 GB el techo automatico queda alrededor de 12,5 GiB), por lo que la GPU no necesita alojar los 31,75 GiB completos.
- GPU recomendadas: RTX 5070 (Blackwell sm_120, requiere cuBLAS 13 del build recomendado); en GPU Ampere o Ada la cuantizacion NVFP4 puede no ser compatible nativamente y no se ha documentado. No hay pruebas publicadas en A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en RTX 5070 de 12 GB con 32 GB de RAM del sistema. El motor pide al menos 256 MiB de VRAM libre tras la carga; si el escritorio consume mas, el autor sugiere `"vram-reserve-mib": 512` o `700`.
- Opciones de despliegue: Basalt v0.12.0 (go `origin/main`, commit 92f363924) con Python 3.14.11 y cuBLAS 13 embebidos; servidor HTTP compatible con OpenAI/Anthropic. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: la model card midio caching de conversacion de 9,2k tokens: aparcado en RAM en 21 ms (188 MiB) y restauracion en 9 ms; en disco, aparcado en 95 ms (131 MB) y restauracion en 38,5 ms, con una continuacion total de 0,16 s frente a 0,67 s en prefill en frio. Throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoliaNik/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix (este) | 35B totales / 3B activos | 524288 | Benchmarks no disponibles | Apache-2.0 | Basalt v2, 34,1 GB, 3700 descargas |
| Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt | 35B totales / 3B activos | no disponible | Benchmarks no disponibles | Apache-2.0 | Basalt NVFP4, fuente de los expertos de este pack |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B totales / 3B activos | no disponible | Benchmarks no disponibles | Apache-2.0 | Pesos densos base Heretic v3 |
| Qwen/Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | Benchmarks no disponibles | Apache-2.0 | Original BF16 de Alibaba |

## Limitaciones y advertencias

- Modelo "uncensored": las ediciones Heretic v3 eliminan parte de los filtros de seguridad, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal sin aviso. En produccion conviene aplicar una capa de moderacion propia.
- Riesgo de alucinacion intrínseco a los MoE de 3B activos; no se han publicado evaluaciones de fidelidad en ruso ni en tareas multimodal.
- Formato empaquetado propietario Basalt v2: la carga solo esta verificada con la version v0.12.0 (commit 92f363924) y Python 3.14.11 incluidos en el build del autor; otras versiones del motor no estan validadas.
- Soporte NVFP4 orientado a Blackwell (sm_120); el rendimiento o la compatibilidad en GPU anteriores no se ha documentado, lo que limita su despliegue en A100, H100 o RTX 4090 sin pruebas adicionales.
- El autor solo ha probado el pack en Windows 11 x64; no hay evidencia publicada de despliegue en Linux.
- Idiomas limitados a ruso e ingles en la model card aunque el modelo base pueda manejar mas; la calidad fuera de ruso e ingles no esta verificada.
- La cache de conversacion en disco puede crecer hasta 4 GiB por identidad, reservando 4 GiB libres en el volumen.
- La cuantizacion NVFP4 y dense_i8 reduce precision; no hay benchmarks comparativos que cuantifiquen la perdida frente al modelo BF16 original.

## Enlaces

- [Hugging Face: KoliaNik/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix](https://huggingface.co/KoliaNik/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix)
- [OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3](https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3)
- [Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt](https://huggingface.co/Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt)
- [0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA](https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA)
- [jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- [Repositorio de Basalt](https://github.com/jesdga95/basalt)
- [Build de referencia para Windows x64 (v0.12.0, commit 92f363924)](https://github.com/kolianik/basalt/releases/tag/qwen4-rufix-win64-92f363924)
- [Pull request basalt#5066: limite de memoria pinada via WDDM](https://github.com/jesdga95/basalt/pull/5066)
