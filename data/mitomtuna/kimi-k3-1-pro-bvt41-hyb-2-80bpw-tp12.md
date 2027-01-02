# mitomtuna/Kimi-K3.1-Pro-BVT41-HYB-2.80bpw-TP12

## Resumen

Kimi-K3.1-Pro-BVT41-HYB-2.80bpw-TP12 es una cuantizacion de punto flotante de posentrenamiento (PTQ) del modelo multimodal moonshotai/Kimi-K3.1-Pro, publicada por el usuario mitomtuna. Emplea el metodo BVT v4.1 HYB-E4M3 con un bitrate efectivo de 2,8083 bpw sobre los expertos enrutados de una arquitectura MoE, manteniendo las capas de atencion, routers, expertos compartidos, embeddings, LM head y el codificador de vision MoonViT en BF16.

El checkpoint esta disenado para servir en hardware Blackwell (SM120 / GB202) con una topologia de sharding fija de 12 particiones de tensor (EP=4 intercalado por TP=3), lo que da 1.104 shards BVT y 224 expertos locales por rango. Frente a la version previa BVT v3.3 a 2,75 bpw, reduce la KLD real de cuantizacion un 37 % (de 0,0153 a 0,0109 en prefill) y elimina todos los expertos a 1,5 bpw.

Su relevancia actual radica en que demuestra que un modelo MoE de gran escala —997,03 GiB de checkpoint crudo, distribuido en 12 rangos de 74,13-74,21 GiB— puede comprimirse por debajo de 3 bits por peso manteniendo una precision Top-1 del 97,43 % en prefill, lo que hace viable su despliegue en clusters de GPU Blackwell de gama profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion KDA (69 capas), DSA sparse MLA con indexer (24 capas) y codificador de vision MoonViT; base moonshotai/Kimi-K3.1-Pro |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalua prefill con 128k tokens) |
| Tipos de cuantizacion | BVT v4.1 HYB-E4M3, PTQ, bitrate efectivo 2,8083 bpw (menu R200-R400, R150=0%); pesos BF16 en embeddings, LM head, MLP denso de capa 0, atencion, expertos compartidos, routers y vision |
| Idiomas soportados | no disponibles (corpus de calibracion en 36 idiomas) |
| Licencia | kimi-k3.1-pro-license (other) |
| Formato de pesos | safetensors con custom_code (1.104 shards BVT, formato bvt_v4_n32k64) |

## Arquitectura y entrenamiento

El modelo base es un MoE con dos mecanismos de atencion diferenciados: 69 capas KDA y 24 capas DSA sparse MLA con indexer, ademas de 92 capas MoE en total y un codificador de vision MoonViT para la tarea image-text-to-text. La cuantizacion se aplica exclusivamente a los expertos enrutados (82.432 expertos en total, ninguno muerto, con Gini medio de 0,2792), y deja en BF16 el resto de componentes. La topologia de sharding es tp_degree=12 (EP=4 interleaved x TP=3), con local_intermediate=1024 y rango de capas de 2,300 a 3,920 bpw segun sensitividad KLD.

El proceso de calibracion combina el corpus EidoCal-PTQ v1.2.2 (raw_text multilingue de 36 idiomas, 82k tokens en 7 dominios) con trazas on-policy de Kimi K3.1 Pro assistant (173k tokens) y agentic_reasoning (236k tokens), totalizando 985.061 tokens reales en 551 secuencias. La receta del codificador incluye block-32 FP64-damped LDLQ, scale_iters=2, post-activacion H_mid sin acoplar, shrinkage Empirical-Bayes selectivo (n0=512/256, max_count=256), --rr8-snake, --lw-eta-w2 0.28, --output-fisher analitico con SiTU y --beta-fold. Los presupuestos de bits por capa se asignan mediante optimizacion KKT por sensitividad KLD directa en 18 grupos disjuntos, con un suelo duro de 2,30 bpw y pisos DFlash2 en L51 y L67 (>= 2,90). Se verifico un roundtrip circular de 0,0e+00 en las 92 capas.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text (pipeline declarado: image-text-to-text).
- Vision: codificador MoonViT incluido en BF16, sin cuantizar.
- Razonamiento agentico: el corpus de calibracion emplea trazas de tipo agentic_reasoning, lo que indica soporte de razonamiento multi-paso en el modelo base.
- Soporte de decodificacion especulativa: las trazas y presupuestos citan DFlash2 y taps DFlash2 en capas L51 y L67.
- Inferencia sobre hardware Blackwell SM120 / GB202 (compatibilidad declarada por tags).
- Despliegue con Pure-CuTeDSL Wave 3.2 (kernel hyb_n32k64 + SiTU) segun la evaluacion del autor.
- Idiomas: la model card no documenta idiomas soportados explicitamente; el corpus de calibracion cubre 36 idiomas.

## Casos de uso

- Servicio de modelo multimodal de gran contexto en cluster Blackwell: el checkpoint esta empaquetado en 12 rangos con TP=12 fija, adecuado para despliegue en nodos de 12 GPU Blackwell Max-Q donde se sirva image-text-to-text con prefill de 128k tokens a 5.563 tok/s en frio.
- Inferencia interactiva de baja latencia en produccion: con 649,4 tok/s sostenidos en decode C=16, es apto para atender a varios clientes concurrentes mediante un pool de 16 slots sobre la misma instancia TP12.
- Analisis de documentos largos y agentes: el modelo base combina atencion KDA y sparse MLA con indexer, y la calibracion incluye trazas agentic_reasoning, lo que encaja con tareas de razonamiento multi-paso sobre contexto extenso.
- Investigacion de cuantizacion de MoE: el checkpoint publica metadatos completos (codebook hyb_n32k64, R150=0%, NSE por capa, KLD exacta) y sirve como referencia reproducible para comparar recetas PTQ BVT contra BF16.
- Benchmark de calidad de cuantizacion: el autor proporciona predicciones a nivel de token contra el teacher de 16 GPU (top_k=20, protocol_hash), util para validar pipelines de evaluacion KLD internos.
- Pipeline de vision en produccion sobre Blackwell: al mantener MoonViT en BF16, permite tareas image-text-to-text sin perdida adicional por cuantizacion en el codificador visual.

## Benchmarks y rendimiento

| Metrica | BVT v3.3 2,75 bpw | BVT v4.1 2,80 bpw | Notas |
|---|---:|---:|---|
| KLD prefill (5.056 pos) | 0,015304 | 0,010892 | -28,8% |
| KLD activas no-EOS (5.184 pos) | 0,015790 | 0,011299 | -28,4% |
| KLD raw todas las posiciones (5.372 pos) | 0,028046 | 0,025177 | IC [0,0213, 0,0296] |
| KLD mediana | 0,000472 | 0,000366 | -22,5% |
| Top-1 prefill | 97,05% | 97,43% | +0,38 pp |
| Top-1 activas | no disponible | 97,32% | |
| Top-1 raw | 96,22% | 96,46% | +0,24 pp |
| KLD sobre suelo activo (0,00344) | 0,01235 | 0,00786 | -36,4% |

| Metrica NSE (92 capas MoE) | Media | Mediana | P95 | L91 / L92 |
|---|---:|---:|---:|---:|
| val_NSE_w route-weighted | 0,01961 (1,96%) | 0,01975 (1,98%) | 0,03322 | 0,00661 / 0,00473 |

Rendimiento medido en 12x RTX PRO 6000 Blackwell Max-Q: 5.563 tok/s en prefill frio a 128k y 649,4 tok/s sostenidos en decode C=16, con 0 fallos de loop-guard en las 15 celdas de decode evaluadas. Evaluacion realizada contra el teacher BF16 de 16 GPU sin MTP verificado.

## Requisitos de hardware

- VRAM estimada: el checkpoint crudo ocupa 997,03 GiB, distribuido a 74,13-74,21 GiB por rango en la configuracion TP=12 (routed experts). El resto de pesos BF16 (atencion, expertos compartidos, embeddings, vision) suma aparte sobre los 12 rangos.
- GPU recomendadas: 12x NVIDIA RTX PRO 6000 Blackwell Max-Q es la configuracion de referencia del autor; tambien se admiten GPUs Blackwell SM120 / GB202 (tags declarados).
- GPU consumer: no cabe en GPU consumer; el checkpoint requiere un cluster multi-GPU de gama profesional o datacenter.
- Opciones de despliegue: el checkpoint usa custom_code y un kernel especifico (Pure-CuTeDSL Wave 3.2, hyb_n32k64 + SiTU); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill frio 5.563 tok/s a 128k y decode sostenido 649,4 tok/s a C=16 en 12x RTX PRO 6000 Blackwell Max-Q.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro (BF16, base) | no disponible | no disponible | Teacher de referencia (0 KLD) | kimi-k3.1-pro-license | moonshotai/Kimi-K3.1-Pro |
| Kimi-K3.1-Pro BVT v3.3 2,75 bpw (previo) | no disponible | no disponible | KLD prefill 0,015304 / Top-1 97,05% | kimi-k3.1-pro-license | Release previo del mismo autor |
| Kimi-K3.1-Pro BVT v4.1 2,80 bpw (este) | no disponible | no disponible | KLD prefill 0,010892 / Top-1 97,43% | kimi-k3.1-pro-license | mitomtuna/Kimi-K3.1-Pro-BVT41-HYB-2.80bpw-TP12 |
| Otros modelos MoE cuantizados a ~2,8 bpw | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La topologia de sharding es fija (TP=12, EP=4 x TP=3, 1.104 shards): no es portable a configuraciones TP distintas sin reconstruir el checkpoint.
- Requiere hardware Blackwell SM120 / GB202 y el kernel Pure-CuTeDSL Wave 3.2; no se documenta soporte para backends habituales como vLLM, llama.cpp u Ollama.
- El checkpoint incluye custom_code, por lo que la carga requiere ejecucion de codigo remoto con --trust_remote_code y revision de ese codigo.
- Licencia kimi-k3.1-pro-license: es una licencia "other"; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- La calidad medida se basa en un conjunto acotado (316 secuencias, 5.372 posiciones) y en un protocolo KLD especifico (top_k=20, sin MTP); no se reportan benchmarks estandar como MMLU, HumanEval o GSM8K.
- El 188 de las 316 posiciones decode1_step siguen al token EOS (163586), donde incluso el BF16 sin cuantizar marca KLD 0,263; las cifras raw de 5.372 posiciones estan lastradas por ese efecto.
- La model card no documenta parametros totales ni activos del modelo base, ni la lista de idiomas soportados.
- Riesgo de alucinacion habitual en una cuantizacion por debajo de 3 bits; la KLD prefill de 0,0109 y un 2,57% de perdida de Top-1 implican deriva respecto al teacher BF16.

## Enlaces

- Hugging Face: https://huggingface.co/mitomtuna/Kimi-K3.1-Pro-BVT41-HYB-2.80bpw-TP12
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: LICENSE (archivo en el repositorio de Hugging Face)
- No se han hallado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
