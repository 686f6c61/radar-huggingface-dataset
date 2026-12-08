# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE es un paquete de ejecucion multimodal publicado por local-inference-lab sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. No se trata de un modelo nuevo entrenado desde cero, sino de una compresion agresiva a 3.000 bits por peso (3.039 bpw con escalas CSF en linea) mediante cuantizacion Hibrida TrellisMX con destilacion consciente de cuantizacion (QAD-v5) de rango completo. Conserva los 384 expertos enrutados por capa (sin poda) y el codificador de vision multimodal completo del modelo original.

El repositorio publica exclusivamente el nucleo de ejecucion firmado "Flare" para la revision `gb202`, un runtime de inferencia nativo en Rust desarrollado por NVIDIA que no depende de Python ni de compilacion en tiempo de ejecucion. El paquete unifica en un solo conjunto canonico de pesos (435,64 GiB, LCM=6) los despliegues con paralelismo de tensor TP=1, TP=2 y TP=3, sin duplicacion de pesos entre configuraciones. Esto permite ejecutar el modelo en una, dos o tres GPU SM120 de 96 GB (RTX PRO 6000 Blackwell) segun la VRAM disponible.

Su relevancia actual reside en que demuestra que un modelo multimodal de gran escala con arquitectura MoE puede servirse en hardware de estacion de trabajo con perdida de calidad medida y documentada (KLD de 0.091991 frente a 0.106979 del checkpoint a 2.350 bpw), manteniendo capacidades agenticas verificadas sobre SWE-bench Verified. El formato es propietario del runtime Flare: no es cargable por Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (DeepSeek-V4.1) con codificador de vision; runtime Flare en Rust |
| Parametros totales | no disponible (384 expertos enrutados por capa, sin poda) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (KV cache de hasta 21,26M tokens en TP=3 resident) |
| Tipos de cuantizacion | Hibrida TrellisMX a 3.000 bpw (3.039 bpw con escalas CSF); formatos E2M1, E4M3, MXFP8, NVFP4, FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors propietario del runtime Flare (no compatible con vLLM, SGLang, llama.cpp ni Transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con 384 expertos enrutados por capa y un codificador de vision nativo con alineador espacial (grafos de parches de 576, 1.152, 2.304, 4.608 y 9.216). Sobre este base, local-inference-lab aplica una cuantizacion Hibrida TrellisMX a 3.000 bpw combinando formatos E2M1, E4M3, MXFP8, NVFP4 y FP8, con escalas CSF sin perdida embebidas en linea. El proceso incluye destilacion consciente de cuantizacion QAD-v5 de rango completo, que ajusta los pesos cuantizados para aproximar la distribucion del modelo original.

La innovacion tecnica principal es el empaquetado de VRAM en tiempo de exportacion: los 80 grafos CUDA (trozos de prefill de 6.144 tokens) ocupan solo 2,32 GiB de VRAM reservada por rango, lo que libera espacio para cache KV. El runtime Flare implementa decodificacion especulativa MTP con verificacion adaptativa (`--mtp-draft-tokens 7`, presupuesto maximo de 64 tokens) y ejecucion verificada con `nsys` sin copias CUDA D2D (0.000 MB) ni escrituras D2H en tiempo de ejecucion. El desalojo de expertos MoE en TP=2 y TP=1 es de tres niveles, impulsado por GPU y sin copias zero-copy, con canonicalizacion en RAM al arranque para eliminar transferencias D2H en caliente.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text con vision nativa verificada (12/12 PASS en pruebas de razonamiento sobre graficos de barras, 0,177 s en TP=3).
- Razonamiento agentico multi-turno: harness de 65 turnos validado sobre SWE-bench Verified con 4.184 llamadas a herramientas y cero payloads JSON malformados.
- Tool calling / function calling: soportado y verificado en produccion por el harness agentico.
- Codigo y resolucion de tareas de ingenieria de software: 53/100 tareas resueltas en SWE-bench Verified en modo serving real.
- Decodificacion especulativa MTP con verificacion adaptativa para acelerar la generacion.
- Soporte de cache KV de gran capacidad: hasta 21,26M tokens en TP=3 resident y 5,90M en TP=1 con `--pool-vram 64G`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo resuelve tareas de SWE-bench Verified en un harness de 65 turnos con tool calling fiable (0 JSON rotos en 4.184 llamadas), lo que lo hace apto para pipelines de resolucion de issues y parcheo de codigo en repositorios reales.
- Analisis de documentos tecnicos con graficos e imagenes: el codificador de vision procesa parches de hasta 9.216 tokens y razona sobre graficos de barras en 0,177 s, adecuado para extraccion de datos de informes financieros ocientificos escaneados.
- Servicio de inferencia multi-tenant en estacion de trabajo: con TP=3 residente y 947,5 tok/s agregados a concurrencia 16, puede atender varios usuarios simultaneos desde un solo nodo de 3 GPU de 96 GB.
- Despliegue en nodos con VRAM limitada: la configuracion TP=1 con desalojo por niveles permite ejecutar el modelo completo en una sola GPU de 96 GB y 64 GiB de RAM de host, util para entornos de desarrollo o demos.
- Prefill de contextos largos: los 42.315 tok/s de prefill en frio en TP=3 permiten procesar documentos extensos y conversaciones de muchos turnos con cache KV de hasta 21,26M tokens.
- Evaluacion y benchmarking de cuantizacion: el paquete documenta KLD FP64 sobre B200 y resultados pareados de SWE-bench, lo que lo convierte en referencia para estudiar el impacto de la compresion a 3 bpw en modelos MoE multimodales.
- Atencion al cliente con contexto largo: la ventana KV de millones de tokens permite mantener historiales de conversacion extensos y documentos de referencia en memoria sin recompilar el contexto.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| KLD FP64 B200 (128 x 8.192) | 0.091991 (Top-1 91,27%) | 0.106979 a 2.350 bpw QAD-v5; 0.1097 pre-QAD 4-card K4 |
| KLD FP64 B200 (512 x 2.048) | 0.052844 (Top-1 92,11%) | 0.067734 a 2.350 bpw QAD-v5 |
| SWE-bench Verified (100 tareas pareadas) | 53/100 (53,0%) | 57/100 MXFP4 sin perdida (TP=4); 51/100 a 2.350 bpw QAD-v5 |
| SWE-bench Verified, tareas medias 15m-1h | 25/52 | 26/52 MXFP4 |
| Prefill en frio TP=3 | 42.315 tok/s | no disponible |
| Decodificacion TP=3 C=1 | 356,3 tok/s (376,3 por usuario) | no disponible |
| Decodificacion TP=3 C=16 agregada | 947,5 tok/s | no disponible |
| Decodificacion TP=2 C=1 | 184,3 tok/s (196,1 por usuario) | no disponible |
| Decodificacion TP=2 C=16 agregada | 586,1 tok/s | no disponible |
| Decodificacion TP=1 C=1 | 75,2 tok/s (88,6 por usuario) | no disponible |
| Decodificacion TP=1 C=16 agregada | 92,1 tok/s (satura PCIe 5.0 x16, 55,6 GB/s) | no disponible |
| Vision, razonamiento sobre grafico de barras | 12/12 PASS; 0,177 s en TP=3 | no disponible |

## Requisitos de hardware

- VRAM del nucleo: 435,64 GiB de pesos canonicos compartidos entre despliegues; el repositorio ocupa 892,4 GB en total.
- TP=3 residente: 3 GPU SM120 de 96 GB (RTX PRO 6000 Blackwell), 53,0 GiB de cache KV (21,26M tokens), 2,32 GiB de VRAM reservada por rango para grafos CUDA.
- TP=3 con pool: 3 GPU de 96 GB y `--pool-vram 60G` para 62,6 GiB de KV (25,11M tokens).
- TP=2 con desalojo por niveles: 2 GPU de 96 GB mas 256-512 GiB de RAM de host; 184,3 tok/s a C=1.
- TP=1 con desalojo por niveles: 1 GPU de 96 GB y `--pool-vram 64G` (4,9 GiB de KV, 5,90M tokens); 75,2 tok/s a C=1.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (SM120). No se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPU de consumo; requiere al menos una GPU profesional de 96 GB.
- Despliegue: exclusivamente contenedor `ghcr.io/local-inference-lab/flare:release` con runtime Flare (Rust). vLLM, SGLang, llama.cpp, Ollama y TGI no pueden cargar este formato.
- RAM de host: en TP=3, si el host tiene menos de 320 GiB, usar `--embedding-table-storage disk --embedding-table-cache-size 112G`.
- Latencia y throughput: ver tabla de benchmarks; saturacion de PCIe 5.0 x16 en TP=1 a C=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 TrellisMX 3.00 bpw (esta ficha) | MoE, 384 expertos/capa | KV hasta 21,26M tokens | 53/100 | MIT | Flare (Rust), solo `gb202` |
| DeepSeek-V4.1-Flash-1017 MXFP4 sin perdida | MoE, 384 expertos/capa | no disponible | 57/100 | MIT | Flare, TP=4 |
| DeepSeek-V4.1-Flash-1017 QAD-v5 2.350 bpw | MoE, 384 expertos/capa | no disponible | 51/100 | MIT | Flare |
| Modelos comparables de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Formato propietario: los pesos solo se cargan con el runtime Flare; no hay soporte en Transformers, vLLM, SGLang, llama.cpp ni Ollama, lo que limita la portabilidad y ata el despliegue al contenedor oficial.
- Solo revision `gb202`: no se publican checkpoints cuantizados en crudo ni scripts de cuantizacion en este repositorio.
- Perdida de calidad medible: el KLD de 0.091991 y los 53/100 en SWE-bench Verified suponen una degradacion frente a MXFP4 sin perdida (57/100); la diferencia no es estadisticamente significativa segun McNemar (p = 0.344), pero existe.
- Hardware muy especifico: requiere GPU SM120 de 96 GB (RTX PRO 6000 Blackwell); no se documenta compatibilidad con A100, H100 ni GPU de consumo.
- Requisitos de RAM elevados en TP=1 y TP=2 (hasta 512 GiB de host) y necesidad de `--security-opt seccomp=unconfined` en hosts con menos de 320 GiB de RAM.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue sin evaluacion propia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben evaluarse antes de uso en produccion.
- Licencia MIT declarada, pero conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017 antes de uso comercial.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE
- Revision `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime Flare (contenedor): ghcr.io/local-inference-lab/flare:release
