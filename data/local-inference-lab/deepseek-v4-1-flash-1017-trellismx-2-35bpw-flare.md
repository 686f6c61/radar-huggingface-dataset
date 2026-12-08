# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE es un paquete de ejecucion cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1017, publicado por el colectivo local-inference-lab. No se trata de un modelo entrenado desde cero, sino de una compresion agresiva a 2,35 bits por peso (bpw) en formato Hybrid TrellisMX, con destilacion consciente de cuantizacion (QAD-v5) para preservar la fidelidad respecto al modelo original. El paquete conserva los 384 expertos enrutados por capa sin poda y el codificador de vision completo.

La relevancia de esta publicacion es operativa: demuestra que un modelo de gran escala con vision puede servirse en configuraciones de 1 o 2 GPU Blackwell de 96 GB (RTX PRO 6000, arquitectura SM120) manteniendo una divergencia KL baja respecto al modelo de referencia (KLD de 0,106979 en el conjunto sellado de 128x8.192). Incluye un runtime propio, Flare, escrito en Rust por NVIDIA, que no depende de Python ni de compilacion en tiempo de ejecucion.

El paquete se distribuye como nucleo de runtime firmado en la revision `gb202`, con pesos canonicos compartidos entre los despliegues TP=1 y TP=2 para evitar duplicacion. El repositorio ocupa 397,9 GB y no publica los checkpoints cuantizados en bruto ni los scripts de cuantizacion, solo el artefacto de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MoE con 384 expertos enrutados por capa) + codificador de vision DeepSeek-V4.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (KV cache de hasta 6,86 M tokens en TP=2 resident) |
| Tipos de cuantizacion | Hybrid TrellisMX 2,350 bpw (2,389 bpw con escalas CSF inline sin perdida); tipos e2m1, e4m3, mxfp8, nvfp4, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime propietario Flare; no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos (MoE) de 384 expertos enrutados por capa, segun la model card. El paquete cuantizado aplica Hybrid TrellisMX a 2,350 bpw con destilacion consciente de cuantizacion (QAD-v5) de rango completo, lo que significa que el proceso de compresion se entreno para minimizar la divergencia respecto al modelo original en lugar de aplicar una cuantizacion post-entrenamiento ingenua. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

La innovacion tecnica principal esta en el runtime Flare: microfusiones de decodificacion para SM120, solapamiento PDL, empaquetado plano de VRAM en tiempo de exportacion, sustitucion de copias D2D por `dma_sm_copy` local y un predictor de expertos V3 aprendido para el offload en tres niveles del modo TP=1. El paquete incluye decodificacion especulativa mediante MTP (multi-token prediction) con verificacion adaptativa y un presupuesto maximo de 64 tokens de verificacion. El codificador de vision usa grafos de parches de 576, 1.152, 2.304, 4.608 y 9.216 tokens.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline `image-text-to-text`, con codificador de vision y alineador espacial nativos.
- Razonamiento sobre imagenes: verificado en 12/12 pruebas, incluido razonamiento sobre graficos de barras en 0,20 s en TP=2.
- Procesamiento de imagenes en multiples resoluciones mediante grafos de parches escalables.
- Decodificacion especulativa con MTP y verificacion adaptativa para reducir latencia por token.
- Servicio concurrente: hasta 16 peticiones simultaneas con throughput agregado medido.
- Cache de prefijos (`--prefix-cache-memory`) para reutilizacion de contexto en conversaciones multi-turno.
- Muestreo con paralelismo de vocabulario en configuracion TP=2.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes en produccion: el modelo procesa diagramas, graficos y capturas junto con texto, con grafos de parches de hasta 9.216 tokens, adecuado para extraccion de datos de informes tecnicos o financieros.
- Asistente de soporte con contexto largo: la configuracion TP=2 resident admite 6,86 M tokens de KV cache (1.622 instantaneas), lo que permite mantener conversaciones multi-turno muy extensas sin reencodificar el historial.
- Servicio de inferencia en infraestructura limitada: el modo TP=1 tiered offload permite servir el modelo en una sola GPU de 96 GB con 256-384 GiB de RAM de host, util para equipos con un unico acelerador Blackwell.
- Despliegue de alta concurrencia: con 1.092-1.112 tok/s agregados a C=16 en TP=2 resident, es viable para APIs internas con decenas de usuarios simultaneos.
- Procesamiento por lotes de vision: la concurrencia de imagenes configurable y la prefill de 6.144 tokens por fragmento permiten clasificar o describir lotes de imagenes con latencia controlada.
- Evaluacion de cuantizacion extrema: util como referencia para investigadores que estudian el impacto de 2,35 bpw en calidad (KLD de 0,106979) frente a alternativas de mayor precision.
- Prototipado con presupuesto de VRAM ajustado: el modo pooled offload con `--pool-vram 60G` ofrece 37,0 GiB de KV cache (22,28 M tokens) cuando la prioridad es capacidad de contexto sobre velocidad.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD FP64 B200 (128x8.192) | 0,106979 (Top-1 90,34%) |
| KLD FP64 B200 (512x2.048) | 0,067734 (Top-1 91,10%) |
| Mejora KLD vs 2,25 bpw TP=2 (128x8.192) | -15,4% |
| Mejora KLD vs 2,25 bpw TP=2 (512x2.048) | -14,3% |
| Prefill en frio TP=2 (RAM) | 29.886 tok/s |
| Prefill TP=2 (disco 112G) | 27.963 tok/s |
| Decodificacion TP=2 C=1 | 332,7-338,4 tok/s (8,11-8,28 ms/ronda) |
| Decodificacion TP=2 C=4 | 569,4 tok/s |
| Decodificacion TP=2 C=8 | 756,1 tok/s |
| Decodificacion TP=2 C=16 | 1.092,2 tok/s (pico 1.111,7) |
| Prefill TP=1 tiered offload | 10.630-10.754 tok/s |
| Decodificacion TP=1 C=1 | 120,0 tok/s |
| Decodificacion TP=1 C=16 | 118,8-129,7 tok/s |
| Reduccion de latencia C=1 (microfusiones) | -11,3% (9,33 a 8,28 ms/ronda) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 370,58 GiB de pesos canonicos compartidos; TP=2 resident requiere 2 GPU de 96 GB (192 GB totales) con 11,5 GiB adicionales de KV cache.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (SM120) en configuracion de 1 o 2 unidades; arquitectura `gb202`. No se mencionan A100 ni H100.
- Configuracion consumer: no cabe en GPU de consumo (RTX 4090 de 24 GB queda muy lejos de los 370 GiB de pesos).
- RAM de host: 70-150 GiB en TP=2 con engrama en disco; 320 GiB o mas en TP=2 con engrama en RAM; 256-384 GiB en TP=1 tiered offload.
- Despliegue: exclusivamente mediante el runtime Flare (`ghcr.io/local-inference-lab/flare:release`, v0.7.0) en Docker. No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Latencia: 8,11-8,28 ms por ronda en TP=2 C=1; 115,5 tok/s a 9K de contexto en TP=1.
- Throughput: hasta 1.111,7 tok/s agregados en TP=2 C=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-TrellisMX 2.35bpw (este) | 384 expertos/capa, total no disponible | no disponible (KV hasta 6,86 M tokens) | 2,35 bpw Hybrid TrellisMX | MIT | Flare (Rust, propietario) |
| DeepSeek-V4.1-Flash-1017 (base) | 384 expertos/capa | no disponible | original (fp8/fp16 segun base) | MIT | ecosistema estandar |
| Baseline 2,25 bpw TP=2 (mencionado en la card) | no disponible | no disponible | 2,25 bpw | no disponible | Flare |
| Pre-QAD 4-card K4 (mencionado en la card) | no disponible | no disponible | no disponible | no disponible | Flare |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada; los unicos puntos de referencia son variantes del mismo modelo base.

## Limitaciones y advertencias

- El formato de pesos es propietario: solo el runtime Flare puede cargarlo. Esto impide usar el ecosistema estandar de inferencia y ata el despliegue a una imagen Docker concreta.
- El repositorio no publica los checkpoints cuantizados en bruto ni los scripts de cuantizacion, lo que limita la reproducibilidad y la auditoria del proceso QAD-v5.
- Requiere hardware Blackwell SM120 especifico (RTX PRO 6000 96 GB); no hay soporte declarado para A100, H100 ni GPU de consumo.
- La cuantizacion a 2,35 bpw, aunque preserva calidad medida por KLD, implica perdida de fidelidad respecto al modelo original (Top-1 de 90,34% en el conjunto de 128x8.192).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe evaluarse en el dominio de despliegue.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- La licencia MIT aplica al paquete, pero conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1017 para uso comercial.
- El rendimiento medido corresponde a configuraciones concretas de host RAM y flags de despliegue; variaciones en RAM o en `--pool-vram` alteran drasticamente la latencia y el throughput.
- El modo TP=1 tiered offload depende de un predictor de expertos aprendido; su comportamiento fuera de las cargas verificadas no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE
- Revision `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Imagen del runtime Flare: ghcr.io/local-inference-lab/flare:release (v0.7.0)
