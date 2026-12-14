# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE es un paquete de runtime multimodal publicado por local-inference-lab sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. No se trata de un modelo entrenado desde cero, sino de una compresion cuantizada del modelo original a 3.000 bits por peso (bpw) mediante la tecnica Hybrid TrellisMX, con escalas CSF en linea sin perdida que elevan la cifra efectiva a 3.039 bpw. El paquete preserva los 384 expertos enrutados por capa (sin poda) y la torre de vision multimodal completa, todo empaquetado en un unico core `gb202` de 434,17 GiB con pesos canonicos compartidos entre las configuraciones TP=1, TP=2 y TP=3.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamano en hardware consumer y de gama profesional (GPUs SM120 de 96 GB, como la GB202) sin recurrir a frameworks Python como vLLM o SGLang. Para ello utiliza Flare, el runtime de inferencia nativo en Rust de NVIDIA, que no requiere compilacion en tiempo de ejecucion. El paquete soporta cuatro despliegues unificados: TP=3 residente, TP=3 con offload agrupado, TP=2 con offload por niveles y TP=1 con offload en RAM.

La relevancia actual radica en que demuestra que un modelo multimodal con vision, atencion MLA y arquitectura MoE puede servirse con latencias competitivas (hasta 2.097 tok/s en decodificacion sostenida con concurrencia 32 en TP=3) en configuraciones de 1 a 3 GPUs, manteniendo una divergencia KL de 0,091991 frente al modelo original en FP64. La licencia MIT facilita su adopcion comercial, aunque el formato propietario de Flare limita la portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion MLA y vision; runtime Flare (Rust) |
| Parametros totales | no disponible (modelo base DeepSeek-V4.1-Flash-1017; repo de 507,5 GB) |
| Parametros activos | no disponible (384 expertos enrutados por capa, sin poda) |
| Longitud de contexto | no disponible de forma explicita; KV cache de hasta 20,46M tokens en TP=3 |
| Tipos de cuantizacion | Hybrid TrellisMX 3.000 bpw (3.039 bpw con escalas CSF); formatos E2M1, E4M3, MXFP8, NVFP4, FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Runtime Flare propietario (core `gb202`); no compatible con safetensors, GGUF, vLLM, SGLang, llama.cpp ni Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con atencion MLA (Multi-head Latent Attention) y torre de vision, del que se preservan los 384 expertos enrutados por capa sin poda alguna. La cuantizacion emplea Hybrid TrellisMX a 3.000 bpw con destilacion consciente de cuantizacion (QAD-v5) de rango completo, lo que mantiene la fidelidad respecto al modelo original. Las escalas CSF se almacenan en linea de forma sin perdida, elevando el coste efectivo a 3.039 bpw. El core `gb202` ocupa 434,17 GiB con pesos canonicos compartidos (LCM=6), sin duplicacion entre configuraciones TP.

El entrenamiento original del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica del paquete reside en el runtime Flare: decodificacion MLA de un solo lanzamiento, microfusiones SM120 con PDL, prefill y atencion con sharding por filas, muestreo paralelo de vocabulario, offload MoE en tres niveles dirigido por GPU con colocacion knapsack bajo demanda y descompresion TrellisMX paralela de 16 slots. En TP=2 se elimina el predictor ShadowRecur (~800 kernels pequenos por paso, ~4,6 ms/paso) y se limita el scratch persistente de 128 a 16 slabs (-991 MiB/GPU). El paquete incluye un parche critico de interbloqueo multi-GPU (flashinfer#381) que corrige la colision de epoca Lamport entre OneshotLaunch y ClusterMhcAllReducePostYNorm.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado es image-text-to-text y la torre de vision se preserva completa, verificada con 6/6 PASS en resoluciones de 64x64 a 512x512.
- Razonamiento agentico multi-turno: el harness de evaluacion SWE-bench_Verified emplea 65 turnos con 4.184 llamadas a herramientas y 0 payloads JSON rotos.
- Tool calling / function calling: soportado de forma implicita en el harness agentico verificado.
- Vision: procesamiento de imagenes en multiples resoluciones dentro del mismo core unificado.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal automatizada: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a su torre de vision y a un KV cache de hasta 20,46M tokens en TP=3, suficiente para historiales largos y documentos extensos.
- Analisis de documentos y capturas en produccion: con 49,4K-50,6K tok/s de prefill en frio en TP=3, es adecuado para procesar lotes de imagenes y texto en pipelines de extraccion de datos, clasificacion o resumen.
- Agentes de codigo autonomos: el rendimiento verificado en SWE-bench_Verified (53/100 con harness de 65 turnos y 4.184 tool calls sin JSON roto) lo hace apto para agentes que editan repositorios, ejecutan tests y encadenan herramientas en CI/CD.
- Despliegue en estacion de trabajo con una sola GPU: la configuracion TP=1 con offload en RAM (2,5 GiB de KV cache a 68G de pool, 79,6 tok/s a 32K) permite servir el modelo en una unica GPU SM120 de 96 GB para prototipado y uso interno.
- Servicio de alta concurrencia en 3 GPUs: TP=3 residente alcanza 2.029-2.097 tok/s sostenidos con concurrencia 32, adecuado para APIs internas con muchos usuarios simultaneos y baja latencia por peticion.
- Evaluacion de fidelidad de cuantizacion: con KLD de 0,091991 y Top-1 de 91,27% frente a FP64, sirve como referencia para investigar tecnicas de compresion (TrellisMX, QAD-v5) y su impacto en tareas agenticas.
- Procesamiento por lotes con offload economico: TP=2 con offload por niveles (207-225 tok/s a C=1, 845,8 tok/s a C=16) ofrece un equilibrio entre coste de hardware y throughput para cargas por lotes no interactivas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| KLD FP64 B200 (128 x 8.192) | 0,091991 (Top-1 = 91,27%) | 2.350 bpw QAD-v5: 0,106979 (-14,0% KLD) |
| SWE-bench_Verified (100 tareas, harness 65 turnos) | 53/100 (53,0%) | MXFP4 nativo TP=4: 57/100 (p = 0,344); 0 JSON rotos en 4.184 tool calls |
| Vision sanity (64x64 a 512x512) | 6/6 PASS | bit-identical top0 |

Rendimiento de inferencia por despliegue:

| Despliegue | KV cache | C=1 | C=4 | C=8 | C=16 | C=32 |
|---|---|---|---|---|---|---|
| TP=3 residente | 51,2 GiB (20,46M tokens) | 328-340 tok/s | 737 tok/s | 1.040 tok/s | 1.533 tok/s | 2.029-2.097 tok/s |
| TP=3 pooled (68G) | 50,1 GiB (20,10M tokens) | 328,8 tok/s | 729,9 tok/s | no disponible | no disponible | no disponible |
| TP=2 tiered (68G) | 17,9 GiB (10,73M tokens) | 207,0-225,1 tok/s | 422-442 tok/s | 572-605 tok/s | 845,8 tok/s | no disponible |
| TP=1 tiered (68G) | 2,5 GiB (2,91M tokens) | 79,6 tok/s (32K) | no disponible | no disponible | no disponible | no disponible |

Prefill en frio: 49,4K-50,6K tok/s (TP=3), hasta 19.190 tok/s (TP=2).

## Requisitos de hardware

- VRAM estimada: TP=3 residente requiere 3 GPUs SM120 de 96 GB (core de 434,17 GiB compartido); TP=2 tiered reduce el modelo a 16,86 GiB/GPU con offload; TP=1 tiered requiere 1 GPU de 96 GB con offload en RAM.
- GPUs recomendadas: NVIDIA GB202 (SM120) de 96 GB; el paquete esta compilado especificamente para `gb202`. No hay soporte declarado para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; las SM120 de 96 GB no son tarjetas consumer convencionales.
- Opciones de despliegue: exclusivamente el runtime Flare (`ghcr.io/local-inference-lab/flare:release` v0.7.4). No es compatible con vLLM, SGLang, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: ver tabla de benchmarks; TP=1 satura PCIe 5.0 x16 en decodificacion con offload.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | referencia FP64 (KLD 0) | MIT | Hugging Face |
| Este paquete (TrellisMX 3.00 bpw) | no disponible | KV hasta 20,46M tokens | KLD 0,091991; SWE-bench 53% | MIT | Solo runtime Flare |
| MXFP4 nativo (TP=4) | no disponible | no disponible | SWE-bench 57% | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El formato de pesos es propietario del runtime Flare: no se puede cargar en Transformers, vLLM, SGLang ni llama.cpp, lo que ata el despliegue al contenedor `flare:release` v0.7.4 y al hardware `gb202`.
- El repositorio publica solo el core de runtime firmado; los checkpoints cuantizados en bruto y los scripts de cuantizacion no estan disponibles, lo que impide auditar o reproducir la compresion.
- La cuantizacion a 3.00 bpw introduce divergencia respecto al modelo original (KLD 0,091991; Top-1 91,27%), con posible degradacion en tareas sensibles a la precision numerica.
- El rendimiento en SWE-bench_Verified es inferior al MXFP4 nativo (53% frente a 57%), aunque la diferencia no es estadisticamente significativa (p = 0,344).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de los modelos generativos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- El offload en TP=1 y TP=2 depende del ancho de banda de PCIe 5.0 x16 y de la RAM del sistema; el rendimiento cae drasticamente con concurrencia alta.
- Aunque la licencia es MIT, el uso comercial esta condicionado por la disponibilidad del runtime Flare y del hardware SM120, lo que limita su viabilidad fuera de infraestructuras NVIDIA especificas.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Revision del core gb202: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE/tree/gb202
- PR flashinfer#381: https://github.com/local-inference-lab/flashinfer/pull/381
- PR hyperflare-recipes#366: https://github.com/local-inference-lab/hyperflare-recipes/pull/366
- Runtime Flare: ghcr.io/local-inference-lab/flare:release (v0.7.4)
