# ktquant/muse-glimmer-1.5-30b-uncensored-ktq

## Resumen

Muse-Glimmer-1.5-30B-Uncensored en formato KTQ-v1 es una cuantizacion mixta de precision del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por ktquant. El objetivo es ejecutar un modelo de 30 000 millones de parametros con torre de vision y video en GPUs AMD RDNA 4 de consumo y gama profesional (RX 9070 de 16 GiB y R9700 de 32 GiB), algo inviable en BF16, donde el modelo ocupa 55,46 GiB.

La cuantizacion emplea KTQ-v1 (Knapsack Trellis Quant), un esquema de trellis hibrido `cub` + `mad` con pasos fraccionales de 1/8 bit por peso, que preserva en BF16 los 609 tensores de las torres de vision y video, el `token_embd` y las 104 proyecciones GQA `attn_k`/`attn_v`. Se distribuye en siete niveles de calidad entre 18,99 GiB y 29,85 GiB, e incluye el drafter especulativo DFlash-2 de 1,94 GiB.

Su relevancia actual reside en que demuestra inferencia multimodal de 30B con ventanas de contexto de hasta 1M tokens en hardware AMD mediante ROCm, con perdidas de fidelidad distribucional muy bajas (delta KLD de +0,00058 a +0,02783 frente a BF16 en wikitext-2) y aceleracion de prefill con `i8g128` sobre WMMA de RDNA 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion GQA y torres de vision y video; base derivada de Muse-Glimmer 1.5 |
| Parametros totales | 30 000 millones (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens con KV en BF16 (tier m695 en 2x 32 GiB TP2); ~475K con KV i8 en 1x 32 GiB; ~256K en 1x 24 GiB |
| Tipos de cuantizacion | KTQ-v1 hibrido `cub` (K4.5..K8.0, FP16 continuo) + `mad` (K <= 4.375), pasos fraccionales de 1/8 bpw; activaciones `ktq.act.*` en f16; prefill opcional `i8g128` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` para Radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B con atencion GQA (104 proyecciones `attn_k`/`attn_v` conservadas en BF16 en la cuantizacion) y torres independientes de vision y video (609 tensores en BF16). Sobre esa base, ktquant aplica KTQ-v1, un esquema de cuantizacion trellis con asignacion de precision por capa resuelta como problema de mochila (knapsack), combinando un codebook `cub` de precision continua FP16 (K4.5..K8.0) para capas sensibles y `mad` (K <= 4.375) para el resto. La cabeza LM usa un trellis en orden natural `cub + hout` con `pad=202240`, que reduce la distorsion de la cabeza de salida hasta 10,6x y permite sharding por filas en TP1, TP2 y TP4 sin `all_gather` entre rangos.

La decodificacion se realiza en f16 exacto con verificacion especulativa mediante el drafter DFlash-2 incluido (1,94 GiB), mientras que el prefill puede acelerarse con `RADIANCE_KTQ_PREFILL=i8g128` sobre WMMA de RDNA 4 (+18%..+19% en prompts TP2, 188,7 TFLOP/s). No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se emplearon RLHF o DPO; la variante "Uncensored" implica un ajuste que elimina rechazos, pero no se detalla su procedimiento.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Comprension de video: torre de video conservada en BF16.
- Razonamiento con modo thinking (las pruebas de silicon incluyen `thinking_on_off` con etiquetas think).
- Tool calling / function calling (verificado en las puertas de silicon `tool_call`).
- Contexto largo: recuperacion tipo needle en 32K verificado; ventana nominal de hasta 1M tokens con KV BF16.
- Decodificacion especulativa integrada con DFlash-2 (paridad greedy 3/3 verificada).
- Multilingue: no disponible (no se declaran idiomas).
- Variante sin censura: el ajuste "Uncensored" reduce rechazos en contenidos sensibles.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en conversaciones multi-turno, aprovechando ventanas de contexto de cientos de miles de tokens para mantener historial extenso en un unico servidor de 32 GiB.
- Analisis de documentos y facturas: combina vision y contexto largo (~475K tokens con KV i8 en 1x 32 GiB) para procesar lotes de imagenes de documentos y extraer campos estructurados mediante tool calling.
- Agentes automatizados con function calling: las puertas `tool_call` y `needle_32k` verificadas lo hacen apto para pipelines de agentes que consultan APIs y mantienen estado en contextos largos.
- Revision de video en produccion: la torre de video en BF16 permite tareas de descripcion y control de calidad sobre clips, ejecutandose en una R9700 de 32 GiB con el tier m650 o m595.
- Despliegue en estaciones de trabajo AMD: entornos donde no hay CUDA pero si GPUs RDNA 4 (RX 9070 de 16 GiB o R9700 de 32 GiB) pueden servir el modelo con Radiance y ROCm, incluyendo TP2 en dos RX 9070.
- Generacion de codigo asistida con imagen: entrada de diagramas o capturas de errores y generacion de codigo con llamadas a herramientas, en un unico nodo de 32 GiB con el tier m595.
- Investigacion sobre cuantizacion: los siete niveles publicados con recetas y la escalera de KLD permiten estudiar el compromiso fidelidad/tamano en modelos multimodales de 30B.

## Benchmarks y rendimiento

Evaluacion en wikitext-2-raw-v1 (488 chunks, 287 883 posiciones, top-512 + cola, KV BF16, 0 tokens especulativos, referencia BF16 con PPL 7,8566):

| Tier | Tamano | Top-1 | Delta KLD vs BF16 | PPL | Delta Top-1 |
|---|---:|---:|---:|---:|---:|
| Radiance BF16 | 55,46 GiB | 100,00% | 0,00000 | 7,8566 | 0,00 pp |
| m695 | 29,85 GiB | 99,05% | +0,00058 | 7,8585 | -0,95 pp |
| m650 | 28,38 GiB | 98,73% | +0,00078 | 7,8589 | -1,27 pp |
| m595 | 26,68 GiB | 98,55% | +0,00132 | 7,8613 | -1,45 pp (calculado) |
| m545 | 25,25 GiB | 98,06% | +0,00209 | 7,8638 | no disponible |
| m470 | 22,99 GiB | 97,15% | +0,00493 | 7,8780 | no disponible |
| m405 | 21,02 GiB | 95,68% | +0,01160 | 7,9056 | no disponible |
| m335 | 18,99 GiB | 93,22% | +0,02783 | 7,9907 | no disponible |

Rendimiento adicional: prefill `i8g128` en TP2 alcanza 188,7 TFLOP/s (+18%..+19% en prompts). No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM segun tier: de 18,99 GiB (m335) a 29,85 GiB (m695), incluyendo el drafter DFlash-2 de 1,94 GiB.
- GPU objetivo: AMD RDNA 4, RX 9070 (16 GiB) y R9700 (32 GiB); con ROCm.
- Configuraciones recomendadas: 1x 16 GiB con m335 (embed y vision en RAM); 2x 16 GiB TP2 con m470; 1x 24 GiB con m545 o m470; 1x 32 GiB con m650 (embed en RAM) o m595 (todo en VRAM con KV i8); 2x 32 GiB TP2 con m695 y KV BF16 hasta 1M tokens.
- Cabe en GPU de consumo: si, en RX 9070 de 16 GiB con el tier m335 (embed/vision en RAM) y en 2x RX 9070 con m470.
- Despliegue: Radiance 2.13.0 o superior con el plugin `ktquant/radiance-ktq` (minimo ktq-2.13.0-r0.7.9). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (formatos `.rad`, no GGUF).
- Latencia y throughput: no se proporcionan cifras de tokens por segundo; solo 188,7 TFLOP/s de prefill en TP2 con `i8g128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ktquant Muse-Glimmer-1.5-30B KTQ-v1 (este) | 30B multimodales | hasta 1M (KV BF16) | KTQ-v1, 18,99–29,85 GiB, formato `.rad` | Apache 2.0 | Hugging Face, 6973 descargas, 5 likes |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B multimodales | no disponible | BF16 (55,46 GiB de referencia) | Apache 2.0 | Hugging Face |
| Otros modelos comparables de 30B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere el runtime Radiance y GPUs AMD RDNA 4 con ROCm; no es compatible con safetensors estandar ni GGUF, y no hay soporte declarado en vLLM, llama.cpp u Ollama.
- El formato `.rad` es especifico de Radiance y depende de versiones minimas del plugin (`ktq-2.13.0-r0.7.9`); versiones antiguas pueden fallar.
- Algunos tiers dependen de mover embeddings o la torre de vision a RAM (m650, m545, m335), lo que penaliza latencia.
- La variante "Uncensored" reduce los rechazos, lo que implica mayor riesgo de generar contenido danino; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la perdida de fidelidad crece en tiers bajos (delta KLD +0,02783 y Top-1 93,22% en m335).
- Idiomas soportados no declarados; no se puede asumir calidad multilingue.
- Licencia Apache 2.0 permisiva para uso comercial, pero la procedencia del ajuste "Uncensored" y los datos del modelo base no se documentan.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) ni mediciones de latencia real.

## Enlaces

- Hugging Face: https://huggingface.co/ktquant/muse-glimmer-1.5-30b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Releases del plugin: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/releases
- Configuracion TP1: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- Configuracion TP2/TP4: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
