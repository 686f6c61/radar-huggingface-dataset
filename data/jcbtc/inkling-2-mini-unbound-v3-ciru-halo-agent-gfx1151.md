# jcbtc/Inkling-2-Mini-Unbound-v3-CIRU-Halo-Agent-gfx1151

## Resumen

Inkling 2 Mini Unbound v3 · CIRU Halo Agent (gfx1151) es un paquete de despliegue publicado por el usuario jcbtc que combina el modelo base nokeepai/Inkling-2-Mini-Unbound v3 (derivado a su vez de thinkingmachines/Inkling-2-Mini) con un runtime de inferencia optimizado para hardware AMD Strix Halo. Se trata de un modelo MoE multimodal de aproximadamente 26.400 millones de parametros, con vision, tool calling nativo y una ventana de contexto de 1.048.576 tokens, empaquetado junto con un runtime ROCm/vLLM especifico para la iGPU Radeon 8060S (gfx1151).

El checkpoint incorpora dos modificaciones principales sobre el modelo base: por un lado, conserva intactas las 20 capas MoE nativas en NVFP4 y los pesos de atencion en BF16, junto con el vision tower y el tokenizer; por otro, sustituye las capas finales L20-L23 por bancos de cuantizacion 4-bit denominados Coda C1 v3, que reducen el ancho de banda de memoria de los 512 expertos finales. Ademas, el bundle incluye el runtime CIRU Halo v1.7.0 con decodificacion especulativa DFlash 2 nativa, cache de prefijos y soporte de hasta 8 secuencias concurrentes.

La relevancia de esta ficha es doble: documenta un modelo de la familia Inkling 2 con capacidades de contexto largo y vision, y muestra un ejemplo de empaquetado vertical (pesos + runtime + parches) orientado a un acelerador concreto. Es importante senalar que los pesos derivan de una variante "abliterated" sin guardarrailes de seguridad, lo que condiciona su uso a entornos de investigacion, red-teaming y flujos controlados por el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision tower + capas MoE NVFP4 + atencion BF16), con decodificacion especulativa DFlash 2 y MTP drafter |
| Parametros totales | 26.388.646.440 (26,39 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (8 secuencias concurrentes) |
| Tipos de cuantizacion | NVFP4 (capas MoE L0-L19), BF16 (atencion), MXFP8 (base original L20-L23), 4-bit Coda C1 v3 (L20-L23 en este paquete), 8-bit (tag modelopt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos (MoE) y modulo de vision, orientada a tareas image-text-to-text. Las 20 primeras capas conservan los pesos MoE nativos en NVFP4 y los pesos de atencion en BF16, mientras que las capas finales L20-L23 se han recuantizado a 4-bit mediante los bancos Coda C1 v3, que sustituyen a los MXFP8 originales. El paquete mantiene byte a byte el vision tower, el tokenizer, la plantilla de chat y el drafter MTP DSpark incluidos en el modelo base.

La innovacion tecnica mas destacable es el runtime CIRU Halo v1.7.0, implementado integramente en HIP/ROCm y adaptado a la iGPU gfx1151. Incluye decodificacion especulativa DFlash 2 con K=7, grafos HIP completos para target y draft, cache de prefijos, tool calling nativo y vision. La recuantizacion de las capas finales busca reducir a la mitad el ancho de banda de LPDDR5X en los 512 expertos finales manteniendo la fidelidad logit: el autor reporta un KL Top-20 de 0,00177, un 99,51 % de coincidencia Top-1 y un incremento de perplejidad del 0,089 % respecto a MXFP8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking (reasoning_effort configurable, incluido high).
- Capacidades de codigo y depuracion: los benchmarks del autor incluyen tareas de code decode, async debug, depuracion de tres bugs y laboratorio CTF SQLi.
- Vision e inferencia image-text-to-text mediante el vision tower conservado del modelo base.
- Tool calling / function calling nativo (flag --tools en el runtime).
- Flujos agenticos de multiples pasos con cache de prefijos.
- Decodificacion especulativa DFlash 2 con drafter MTP para acelerar la generacion.
- Soporte de hasta 8 secuencias concurrentes en el runtime empaquetado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de decenas de miles de tokens en una sola pasada gracias a su ventana de 1M de tokens, con recuperacion exacta verificada en pruebas needle de 64K y 107K.
- Agentes de codigo en local: con tool calling nativo y modo thinking, puede integrarse en bucles agenticos que editan ficheros, ejecutan tests y depuran errores; los benchmarks del autor incluyen tareas de depuracion de tres bugs y laboratorios CTF SQLi.
- Red-teaming y analisis de seguridad: al ser una variante sin guardarrailes, es adecuado para probar resistencias de sistemas, generar escenarios adversarios y analizar respuestas en entornos controlados.
- Asistencia a investigacion con vision: al conservar el vision tower, puede describir y razonar sobre imagenes junto a texto largo, util para revision de figuras, tablas o capturas en articulos cientificos.
- Despliegue en hardware de consumo de gama alta: el paquete esta afinado para AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que permite servir un MoE de 26B con contexto largo sin GPU discreta.
- Procesamiento por lotes con concurrencia: con 8 secuencias simultaneas y cache de prefijos, es viable para pipelines de clasificacion, extraccion o resumen sobre lotes de documentos.
- Ficcion interactiva y escritura creativa sin restricciones: la naturaleza abliterated del checkpoint permite explorar generos y tonos que otros modelos rechazan, siempre en entornos de usuario controlado.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del autor sobre AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151, 128 GB LPDDR5X), comparando el paquete CIRU Halo con el modelo base en MXFP8. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Carga | Base Unbound v3 (MXFP8) | CIRU Halo (Coda C1 v3) | Delta |
|---|---:|---:|---:|
| B=1 Code decode (greedy, 512t) | 73,21 tok/s | 85,07 tok/s | +16,2 % |
| B=1 Async debug (greedy, ~1K tok) | 92,50 tok/s | 105,24 tok/s | +13,8 % |
| B=1 3-bug debug (T=0,6, thinking) | 82,06 tok/s | 96,13 tok/s | +17,1 % |
| B=1 CTF SQLi lab (T=0,6, thinking) | 72,98 tok/s | 85,33 tok/s | +16,9 % |
| B=4 concurrente (greedy, 1.536t) | 121,94 tok/s agg | 144,58 tok/s agg | +18,6 % |
| B=8 concurrente (greedy, 2.048t) | 154,66 tok/s agg | 192,74 tok/s agg | +24,6 % |
| Prefill ~6,7K tokens | 2.066,3 tok/s | 2.325,9 tok/s | +12,6 % |
| Prefill ~26,9K tokens | 1.982,1 tok/s | 2.178,8 tok/s | +9,9 % |
| Prefill ~53,7K tokens | 1.800,0 tok/s | 1.955,7 tok/s | +8,7 % |
| Needle 64K | no disponible | 1.933,0 tok/s, 100 % exacto | no disponible |
| Needle 107K | 1.510,8 tok/s | 1.637,0 tok/s (parcial en la fuente) | +8,4 % aprox. |

| Metrica de fidelidad | Valor |
|---|---|
| KL Top-20 vs MXFP8 exacto | 0,00177 |
| Coincidencia Top-1 | 99,51 % |
| Perplejidad (1.225t) | 2,9664 (referencia 2,9638) |
| Incremento de perplejidad | +0,089 % |
| CPU en reposo con contexto 1M | 1,00 %-1,19 % de un nucleo |

## Requisitos de hardware

- VRAM estimada: el paquete esta pensado para memoria unificada de 128 GB (LPDDR5X) en AMD Ryzen AI Max+ 395 / Radeon 8060S; el repo ocupa 22,5 GB en safetensors, pero el contexto de 1M y las 8 secuencias requieren reservar KV cache (el autor usa --kv-mib 49152).
- GPU recomendadas: la configuracion objetivo es la iGPU gfx1151 (RDNA 3.5) con 128 GB de memoria unificada; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el sentido de que el hardware objetivo es un SoC de consumo de gama alta con memoria unificada; no se garantiza su funcionamiento en GPUs discretas de consumo con menos VRAM.
- Opciones de despliegue: runtime CIRU Halo v1.7.0 basado en ROCm/vLLM con parches HIP incluidos (scripts, overlay, patches); no se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 85-105 tok/s en B=1 segun carga, 144-193 tok/s agregados en B=4/B=8, prefill de 1.956-2.326 tok/s en el rango 6,7K-53,7K tokens; TTFT de 2,88 s a 27,45 s segun longitud.
- Requisitos de software: no requiere hipcc ni rocm-sdk-devel; el bundle incluye WEIGHTS.sha256 y MANIFEST.sha256 para verificacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoria. La comparacion disponible es interna, frente al propio modelo base en MXFP8.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Unbound v3 · CIRU Halo (este) | 26,39B | 1.048.576 | Apache 2.0 | Hugging Face | Runtime ROCm para gfx1151, 4-bit en L20-L23 |
| nokeepai/Inkling-2-Mini-Unbound (base) | 26,39B | no disponible | Apache 2.0 | Hugging Face | Pesos sin guardarrailes, MXFP8 en L20-L23 |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | no disponible | Hugging Face | Modelo de origen de la familia |
| Otras alternativas de 26B MoE | no disponible | no disponible | no disponible | no disponible | Sin datos de comparacion en la informacion disponible |

## Limitaciones y advertencias

- El checkpoint deriva de una variante abliterated (Unbound v3) sin guardarrailes de seguridad: puede generar contenido danino, ofensivo o ilegal segun el contexto, y no debe exponerse a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles.
- El rendimiento medido corresponde exclusivamente a AMD Strix Halo gfx1151 con ROCm; el comportamiento en otras GPUs o backends no esta verificado.
- La recuantizacion 4-bit de L20-L23 introduce una degradacion medida de +0,089 % en perplejidad y 99,51 % de coincidencia Top-1, aceptable pero no identica al modelo original.
- El contexto de 1M requiere reservar KV cache sustancial (49.152 MiB en la configuracion del autor) y reduce la memoria disponible para otras tareas.
- El paquete incluye parches y scripts especificos del autor: la cadena de custodia depende de verificar WEIGHTS.sha256 y MANIFEST.sha256 antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de guardarrailes hace recomendable una revision legal y etica antes de produccion.
- Solo 63 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/jcbtc/Inkling-2-Mini-Unbound-v3-CIRU-Halo-Agent-gfx1151
- Modelo base intermedio: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
