# hstolte/Inkling-2-Mini-HTR-SO4

## Resumen

Inkling-2-Mini-HTR-SO4 es un checkpoint cuantizado en formato HTR-XDNA-SO4 a 3.000 bits por peso (BPW) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario hstolte. Se trata de una derivacion orientada a inferencia sin GPU sobre aceleradores AMD XDNA2 (Strix Halo) combinados con nucleos Zen 5, mediante el motor HTR-NPU-Engine y el cuantizador HTR del mismo autor. El objetivo es claro: ejecutar un modelo MoE disperso de forma local en hardware de PC con NPU integrada, sin tarjeta grafica dedicada.

La arquitectura del modelo base es un transformer MoE con 24 capas fisicas que se recorren en bucle hasta 48 capas logicas (looped layers), 128 expertos con top-8 activos, atencion con BlockAttnRes y MessageGate, y una mezcla de convolucion corta estatica/dinamica con atencion SWA/global GQA. El checkpoint pesa 10.6 GiB e incluye pesos densos, slabs MoE, embeddings en BF16 y metadatos de escalas y sumas VNNI para el despacho en NPU.

La relevancia actual es la viabilidad de servir modelos de este tipo en plataformas consumer con NPU (Strix Halo), con decodificacion especulativa sin perdida, cache KV INT8 paginada y un servidor compatible con la API OpenAI. El repo no tiene descargas ni likes en el momento de la consulta, lo que sugiere un artefacto muy reciente o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 24 capas fisicas / 48 logicas en bucle, 128 expertos top-8, BlockAttnRes, MessageGate, ShortConv hibrida y SWA/global GQA |
| Parametros totales | no disponible (checkpoint de 10.6 GiB en 3.000 BPW) |
| Parametros activos | top-8 de 128 expertos (numero absoluto no disponible) |
| Longitud de contexto | 8.192 tokens en la configuracion de servicio del motor; cache KV INT8 para 32.768 tokens |
| Tipos de cuantizacion | HTR-XDNA-SO4-3.00 (3.000 BPW, L=11, LUT vldb.4x32 de 16 KiB); embeddings y normas en BF16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | binarios propios HTR (weights_moe_L*.bin, weights_dense_so4.bin, embed_tokens.bf16.bin, params_inkling2.npz) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea un diseno MoE disperso con 128 expertos y enrutamiento top-8, dimension oculta H=2304, dimension intermedia de experto I_moe=1152 y vocabulario V=200.704. La innovacion estructural principal es el bucle de capas: 24 capas fisicas se ejecutan en dos pasadas para dar 48 capas logicas efectivas, lo que reduce el coste de memoria sin renunciar a profundidad funcional. A esto se suman BlockAttnRes para la atencion residual por bloques, MessageGate como mecanismo de control de flujo entre capas y una combinacion de convolucion corta estatica/dinamica con atencion de ventana deslizante y atencion global con GQA.

El checkpoint publicado no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion no esta disponible en la model card. Lo que si se detalla es el proceso de cuantizacion: el autor aplica el codec HTR-XDNA-SO4 con escalas por canal (su, sv, rs) y sumas de filas precalculadas para instrucciones VNNI, alineando los slabs MoE a filas de 2048 para despacho sin copia en la NPU XDNA2. La fidelidad medida frente a la referencia BF16 es cos_sim = 0.996785 con coincidencia exacta en top-1 y determinismo del 0.000000 en NPU.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activable mediante etiquetas think.
- Tool calling y function calling, con soporte de streaming SSE en los endpoints /v1/chat/completions y /v1/completions.
- Razonamiento multi-paso y uso como agente, segun las capacidades declaradas del modelo base.
- Decodificacion especulativa sin perdida (M=8) para cargas de trabajo verbatim o de alta repeticion.
- Cache de prefijo Radix de 16 tokens con snapshots de ShortConv para reutilizacion de contexto.
- Batching continuo de B=1 a B=8 y prefill por lotes multi-slot.
- Capacidades multimodales, de audio o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en estaciones de trabajo con Strix Halo: el modelo corre integramente en NPU XDNA2 y CPU Zen 5, sin GPU, lo que permite desplegar un asistente conversacional privado en un equipo de sobremesa con 10.6 GiB de checkpoint.
- Servicio compatible con OpenAI en entornos sin GPU: el motor expone /v1/chat/completions y /v1/completions con streaming SSE, de modo que herramientas existentes pueden apuntar a :8101 sin cambios de codigo.
- Procesamiento por lotes de documentos en ingles: con 8.192 tokens de contexto y prefill de hasta 722 tok/s en frio, es adecuado para resumir o clasificar lotes de textos cortos y medianos.
- Agentes con tool calling en automatizacion interna: el soporte de function calling y razonamiento multi-paso permite encadenar llamadas a APIs en flujos de backoffice sin depender de servicios en la nube.
- Generacion de texto repetitivo o verbatim a alta velocidad: la decodificacion especulativa sin perdida alcanza 52.3 tok/s en cargas de alta repeticion, util para plantillas, informes o extraccion estructurada.
- Inferencia concurrente ligera: con batching continuo hasta B=8 y 59.2 tok/s agregados, sirve para pequenos equipos o demos internas con varios usuarios simultaneos.
- Reutilizacion de contexto en sesiones multi-turno: la cache Radix con snapshots reduce el TTFT a 102.6 ms en repeticiones, lo que mejora la experiencia en chat con historial largo.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del motor sobre AMD Strix Halo, no benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K no estan publicados).

| Metrica | Valor |
|---|---|
| Fidelidad de logits vs BF16 | cos_sim = 0.996785, top-1 exacto (200001), determinismo NPU 0.000000 |
| Prefill en frio (N=1.879, HTTP) | 722.0 tok/s (2.602,5 ms) |
| Prefill en frio (N=919, HTTP) | 669.8 tok/s (1.372,1 ms) |
| TTFT en repeticion caliente (832/838 en cache) | 102.6 ms (14.8x mas rapido) |
| Decodificacion monousuario (B=1, SSE) | 20.3 - 23.6 tok/s |
| Decodificacion especulativa sin perdida (M=8) | 52.3 tok/s |
| Rafaga concurrente (B=8, HTTP) | 59.2 tok/s agregados, TTFT maximo 734 ms |
| Cache KV INT8 paginada | 3.14 GiB para 32.768 tokens en 48 capas logicas (1.91x menor que BF16) |

## Requisitos de hardware

- NPU AMD XDNA2 (Strix Halo) como acelerador principal; el motor desactiva explicitamente ROCR, HIP y CUDA.
- CPU Zen 5 con AVX-512 VNNI; la configuracion de referencia usa 16 hilos OMP.
- Almacenamiento: aproximadamente 10.6 GiB para el checkpoint.
- Memoria: no se especifica el requisito total de RAM del sistema; la cache KV INT8 ocupa 3.14 GiB para 32.768 tokens.
- No cabe en GPU consumer convencionales porque el formato esta disenado para despacho en NPU XDNA2; no se documenta soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: HTR-NPU-Engine con servidor compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (20.3-23.6 tok/s en decodificacion monousuario, hasta 52.3 tok/s con especulacion, 722 tok/s de prefill en frio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Inkling-2-Mini-HTR-SO4 | no disponible (10.6 GiB en 3.000 BPW) | 8.192 tokens en servicio | Apache 2.0 | NPU XDNA2 + Zen 5 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | GPU convencional (formato original) |
| hstolte/LFM3-1.7B-HTR-SO4 | 1.7B | no disponible | Apache 2.0 | NPU XDNA2 + Zen 5 |
| hstolte/LFM3-Omni-2B-HTR-SO4 | 2B | no disponible | Apache 2.0 | NPU XDNA2 + Zen 5 |

La comparacion con alternativas de la misma categoria (modelos MoE de tamano similar en GPU) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El unico idioma declarado es ingles; el rendimiento en castellano no esta documentado.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no es posible evaluar la degradacion introducida por la cuantizacion a 3.000 BPW mas alla de la fidelidad de logits.
- El formato HTR-XDNA-SO4 es propietario del ecosistema HTR y requiere el motor HTR-NPU-Engine; no es portable a vLLM, llama.cpp ni Ollama.
- Dependencia de hardware concreto (AMD XDNA2 / Strix Halo); sin esa NPU el checkpoint no es utilizable segun la documentacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- El repositorio no registra descargas ni likes, lo que sugiere un artefacto experimental sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/Inkling-2-Mini-HTR-SO4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime y servidor OpenAI: https://github.com/HawgAuto/HTR-NPU-Engine-
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Documentacion del codec XDNA SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoint hermano LFM3-1.7B: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
- Checkpoint hermano LFM3-Omni-2B: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Checkpoint hermano d1-Omni-2B: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
