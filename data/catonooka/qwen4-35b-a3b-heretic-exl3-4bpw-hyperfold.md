# catonooka/Qwen4-35B-A3B-Heretic-EXL3-4bpw-HyperFold

## Resumen

Qwen4-35B-A3B-Heretic-EXL3-4bpw-HyperFold es un repositorio de adaptadores "sidecar" (no un modelo completo) publicado por el usuario catonooka para ejecutar el modelo base Qwen4-35B-A3B, cuantizado en EXL3 a 4 bits por peso, sobre una unica NVIDIA RTX 3090 de 24 GB de VRAM mediante el motor de serving HyperFold (C++20/CUDA, repositorio Dspine-senorita/hyperfold). El paquete contiene unicamente dos adaptadores ligeros (~230 MiB en total) y requiere que el usuario aporte por separado los pesos del modelo base.

El primer adaptador, PHOTON v3, aplica compresion de prefill (8x) para acelerar el procesamiento de contextos largos; el segundo, DFly2, es una cabeza de decodificacion especulativa de 130M parametros con overhead de KV nulo. La propuesta es relevante porque aborda dos cuellos de botella clasicos del despliegue local de modelos grandes: el coste de prefill en ventanas de contexto muy largas y la latencia de decodificacion, todo ello sin salir de una GPU de consumo.

El modelo base es un MoE con 35B parametros totales y 3B activos (segun la nomenclatura A3B), aunque la model card no detalla su arquitectura interna, datos de entrenamiento ni idiomas. La licencia declarada es Apache 2.0. El repositorio se creo el 7 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MoE (35B totales / 3B activos, segun nomenclatura); adaptadores sidecar sobre motor HyperFold C++20/CUDA |
| Parametros totales | 35B (modelo base); adaptadores: ~230 MiB (112,46 MiB + 116,14 MiB) |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 454K tokens exactos en VRAM (modo A); 2,3M+ con spillover a DRAM del host (Tier-2) |
| Tipos de cuantizacion | EXL3 4 bits por peso (modelo base); Q4 en la cabeza FlashHead-48K del draft DFly2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores en HFP5 (PHOTON v3) y HFD (DFly2); pesos base en EXL3 (formato de fichero no especificado) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de novo, sino dos adaptadores pre-destilados que se acoplan al modelo base Qwen4-35B-A3B cuantizado en EXL3 4bpw. PHOTON v3 es un adaptador de compresion de prefill en formato HFP5 (Post-L2, C=8) que reduce el coste computacional del prefill en un factor de 8, con una perdida de fidelidad medida en tail_cos de 0,87 a 0,90 y KL de 0,11 a 0,17. DFly2 es una cabeza de decodificacion especulativa de 130M parametros con arquitectura de 3 capas Cross-QSA y FlashHead-48K en Q4, disenada para no anadir overhead al KV cache.

El motor HyperFold es un servidor C++20/CUDA que orquesta ambos adaptadores de forma opcional e independiente. La innovacion principal reside en la combinacion de compresion de prefill (PHOTON) con decodificacion especulativa sin coste de KV (DFly2), lo que permite alcanzar velocidades de prefill de hasta 14K tok/s en contextos de 128K sobre una RTX 3090. No se dispone de informacion sobre el dataset de entrenamiento de los adaptadores, el numero de tokens de destilacion ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B (capacidades heredadas del base, no detalladas en la model card).
- Prefill comprimido 8x mediante PHOTON v3, con velocidades de 8,7K tok/s a 16K, 10,8K tok/s a 32K y 14,0K tok/s a 128K.
- Decodificacion especulativa con DFly2 sin overhead de KV cache.
- Recuperacion multi-needle (passkey recall) en contextos de 128K: 6/6 aciertos (100%).
- Deteccion de bugs en revision de codigo denso de 18K: 4/4 (100%).
- Capacidad de contexto de 454K tokens exactos en VRAM y 2,3M+ con spillover a DRAM del host.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Revision de codigo en repositorios grandes: el adaptador PHOTON permite procesar diffs densos de 18K tokens con deteccion verificada de 4/4 bugs, adecuado para pipelines de CI/CD que necesitan analisis estatico asistido por LLM en una sola GPU.
- Analisis de documentos legales o contractuales extensos: con 454K tokens de contexto exacto en VRAM, el modelo puede ingerir contratos completos y responder preguntas multi-hop sin truncar.
- Recuperacion de informacion en corpus masivos: el spillover a DRAM del host (2,3M+ tokens) permite indexar y consultar manuales tecnicos o bases de conocimiento completas en un solo nodo.
- Asistentes de investigacion con passkey recall: la verificacion 6/6 en multi-needle a 128K lo hace apto para tareas de "aguja en pajar" sobre papers o informes largos.
- Despliegue local en estacion de trabajo con RTX 3090: el paquete completo cabe en 24 GB de VRAM, lo que permite prototipado y desarrollo sin depender de la nube.
- Serving de baja latencia para decodificacion: DFly2 acelera la generacion token a token sin consumir KV cache adicional, util para chatbots interactivos o autocompletado.
- Procesamiento batch de prefill largo: los 14K tok/s a 128K permiten ingerir grandes volumenes de texto en tareas de resumen o extraccion estructurada.

## Benchmarks y rendimiento

Datos verificados por el autor en 1x RTX 3090 (24 GB VRAM):

| Prueba | Resultado | Referencia |
|---|---|---|
| Prefill 16K | ~8,7K tok/s | 2,5x vs exact 1x; tail_cos 0,87-0,90; KL 0,11-0,17 |
| Prefill 32K | ~10,8K tok/s | 3,2x vs exact 1x |
| Prefill 128K | ~14,0K tok/s | 4,2x vs exact 1x |
| Passkey recall multi-needle 128K | 6/6 (100%) | — |
| Deteccion de bugs en codigo denso 18K | 4/4 (100%) | 4 bugs no nombrados |
| Capacidad de contexto | 454K exactos en VRAM; 2,3M+ con spillover | Modo A / Tier-2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para el modelo base EXL3 4bpw mas los adaptadores (~230 MiB adicionales); el contexto exacto de 454K cabe en VRAM, y el modo Tier-2 usa DRAM del host para alcanzar 2,3M+ tokens.
- GPU recomendada: NVIDIA RTX 3090 (24 GB), unica GPU validada por el autor.
- Cabe en GPU de consumo: si, en RTX 3090; no se confirma compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: motor HyperFold (hyperfold-server, C++20/CUDA) con flags --photon y --dfly2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 8,7K a 14K tok/s segun longitud de contexto; no se proporcionan cifras de decodificacion (tok/s) para DFly2.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de compresion de prefill o cabezas de decodificacion especulativa para MoE de 35B en GPU de consumo), ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio no contiene el modelo base: es imprescindible descargar por separado los pesos Qwen4-35B-A3B EXL3 4bpw, lo que anade complejidad y espacio en disco.
- Solo se ha validado en una RTX 3090; el comportamiento en otras GPUs, incluida la RTX 4090, no esta documentado.
- La compresion de prefill introduce perdida de fidelidad (tail_cos 0,87-0,90, KL 0,11-0,17), lo que puede degradar tareas que requieren atencion exacta a tokens concretos.
- El modo Tier-2 con spillover a DRAM del host puede incrementar la latencia de forma no cuantificada en la model card.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling del modelo base.
- La licencia Apache 2.0 se declara para el repositorio de adaptadores; las condiciones del modelo base Qwen4-35B-A3B deben verificarse en su propia model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- El motor HyperFold es un proyecto de terceros (Dspine-senorita/hyperfold); su madurez, soporte y estabilidad no estan documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/catonooka/Qwen4-35B-A3B-Heretic-EXL3-4bpw-HyperFold
- Motor HyperFold: https://github.com/Dspine-senorita/hyperfold (referenciado en la model card)
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
