# mkurman/muse-glimmer-1.5-pruned-9984-GGUF

## Resumen

Muse-Glimmer-1.5-17.5B-Pruned-9984-GGUF es un checkpoint cuantizado en formato GGUF nativo NVFP4 de un modelo de lenguaje de 17,49 mil millones de parametros desarrollado por mkurman. El modelo original es una version podada del Muse-Glimmer-1.5-30B-NVFP4 de meta-models: se reduce el ancho de las capas MLP a la mitad (de 19.968 a 9.984), se recupera el rendimiento mediante una calibracion en una sola pasada sin retropropagacion y se post-entrena con destilacion de conocimiento de un modelo de 30B, QAT de 4 bits y RL verificable.

El checkpoint concreto de esta ficha repacka los pesos NVFP4 (E2M1 con escalas de bloque UE4M3 y escalas globales F32) directamente al formato `GGML_TYPE_NVFP4` de llama.cpp, sin re-cuantizacion intermedia. El resultado ocupa 11,79 GB en disco (1.304 tensores) y conserva las ventajas de aceleracion nativa de llama.cpp en CUDA, Metal, Vulkan y CPU. El modelo esta pensado para inferencia local y despliegue con llama.cpp (builds >= b13500) con plantilla de chat Muse-Glimmer embebida que incluye soporte de modo pensamiento y de invocacion de herramientas.

Su relevancia radica en que combina poda estructural, cuantizacion 4-bit entrenada (QAT-STE) y calibracion de contexto largo hasta 256K en un archivo unico ejecutable en hardware de consumidor, con licencia Apache 2.0 y pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (13 capas Global NoPE + 39 capas SWA-2048 de ventana deslizante), MLP podado a 0,50x de ancho (19.968 → 9.984) |
| Parametros totales | 17.488.048.189 (17,49B) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 256K en calibracion; ejemplo de contexto largo con 131.072 tokens |
| Tipos de cuantizacion | NVFP4 nativo (E2M1 + escalas de bloque UE4M3 + escalas globales F32); embeddings en BF16 y norm en F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, `GGML_TYPE_NVFP4`), 1.304 tensores, 11,79 GB |

## Arquitectura y entrenamiento

El modelo base hereda la arquitectura de Muse-Glimmer-1.5-30B-NVFP4, pero con las capas MLP reducidas a la mitad de ancho. La atencion combina 13 capas Global NoPE (sin codificacion posicional) con 39 capas de atencion de ventana deslizante SWA-2048, una hibridacion pensada para mantener calidad en contexto largo con menor coste de KV cache. La poda se realiza con `llama-pruning` y se compensa con un paso unico de calibracion sin retropropagacion (backpropagation-free).

El post-entrenamiento incluye: QAT-STE de 4 bits con destilacion de vocabulario completo desde el modelo de 30B (`bc2-Sky-1M`) hasta 256K de contexto en calibracion NoPE; destilacion de conocimiento on-policy GKD sobre el 30B; y RL verificable en 7 pilares (RLVR). El GGUF de esta ficha no re-cuantiza los pesos: los repacka bit a bit desde los tensores NVFP4 de 16 elementos del checkpoint base, evitando la perdida de perplexidad (~3%) que produciria redondearlos a rejillas Q4_K de 32 elementos.

## Capacidades

- Generacion de texto conversational en ingles y razonamiento multi-turno.
- Modo de pensamiento activado con etiquetas think (`to=self`, `[Start thinking]`).
- Soporte de invocacion de herramientas mediante el parser `<atem:invoke>` de llama.cpp.
- Seguimiento de instrucciones evaluado en IFEval-64 (57,81% prompt strict, 69,61% instr strict en esta version).
- Contexto largo hasta 256K con calibracion especifica y KV cache hibrida de 4 bits.
- Capacidades de funcionamiento como agente con RL verificable entrenado sobre 7 pilares.
- Plantilla de chat Muse-Glimmer embebida en los metadatos del GGUF.

## Casos de uso

- Asistente local de contexto largo: con 131.072 tokens de ventana y KV cache hibrida (Q4_1 en capas Global NoPE, F16 en capas SWA), permite resumir o consultar documentos extensos en un portatil con <12 GB de VRAM libre usando `-ngl 28` para repartir capas entre GPU y CPU.
- Automatizacion de invocacion de herramientas: el parser `<atem:invoke>` integrado en la plantilla permite exponer el modelo via `llama-server` compatible con OpenAI y usarlo en pipelines de agentes que llaman funciones JSON sin post-procesado custom.
- Generacion de codigo asistida en IDE local: al ejecutarse en llama.cpp con aceleracion CUDA, Metal o Vulkan, puede servir de backend para extensiones de autocompletado en local sin dependencia de API externa.
- Analisis de documentos y compliance: la ventana de 128K–256K y la calidad de seguimiento de instrucciones (69,61% IFEval instruct strict) permiten tareas de extraccion estructurada y verificacion sobre expedientes largos.
- Prototipado de agentes con razonamiento recursivo: el modo de pensamiento con etiquetas think soporta cadenas multi-paso donde el modelo decide cuando razonar internamente antes de responder.
- Servicio conversacional en hub de modelos: `llama-server` expone endpoint compatible con OpenAI que permite conectarlo a frameworks de orquestacion existentes sin reescribir integraciones.
- Evaluacion de tecnicas de compresion en investigacion: el repo documenta todas las fases (stage0 a stage4) y metricas de KL respecto al 30B, util como referencia reproducible para estudios de poda y QAT.

## Benchmarks y rendimiento

| Metric | Unpruned 30B-NVFP4 (17,40 GB) | stage0-pruned (0 tok) | main / NVFP4.gguf (11,79 GB) |
|---|---:|---:|---:|
| Knowledge-4 Avg (1.056) | 59,95% | 43,73% | 51,50% (ARC-C 82,59%, MMLU 63,86%, GPQA 27,78%) |
| SFT-100M / 5-Domain Asst PPL (↓) | — | 17,20 / 13,39 | 11,29 / 9,59 |
| Asst KL vs 30B (Short / 256K) (↓) | 0,0000 | 1,0024 / — | 0,6808 / 0,0899 (98,16% Top-1 @ 256K) |
| IFEval-64 Prompt / Instr Strict | — | 45,31% / 57,84% | 57,81% / 69,61% (65,62% / 75,49% en stage3-bc2-sft-1m) |
| BFCL-24 AST / Abstain | — | 68,75% / 87,50% | 93,75% / 100,00% |
| LongBench-v2 (<=28K ctx) | — | — | 33,33% |

## Requisitos de hardware

- VRAM para inferencia: ~12 GB para el archivo NVFP4 completo en GPU (`-ngl 999`), o ~6–7 GB con `-ngl 28` repartiendo el resto en RAM del sistema.
- GPU recomendadas: Blackwell (FP4 nativo), Hopper (H100), Ada (RTX 4090) y Ampere con decodificacion NVFP4 en CUDA; Apple Silicon via Metal; GPUs AMD/Intel via Vulkan.
- Cabe en consumer GPU: si, con 12 GB o mas de VRAM libre; con menos, la carga parcial (`-ngl`) sobre RTX 3060 12GB, RTX 4070 o Mac con 16 GB unificados es viable.
- Opciones de despliegue: `llama-server` y `llama-cli` de llama.cpp (>= b13500, verificado en b13792), LM Studio y clientes locales compatibles con GGUF. No compatible con vLLM para esta variante GGUF (la base repositorio ofrece safetensors ModelOpt NVFP4 para vLLM).
- Contexto largo: para 128K+ se recomienda KV cache Q4_1 en las 13 capas Global NoPE y F16 en las 39 capas SWA-2048; en CUDA requiere compilar con `-DGGML_CUDA_FA_QUANTS` habilitando q4_1.
- Latencia y throughput: no disponible. El README no reporta numeros de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-17.5B-Pruned-9984-GGUF (NVFP4) | 17,49B | hasta 256K | Apache 2.0 | GGUF llama.cpp | NVFP4 GGUF 11,79 GB |
| Muse-Glimmer-1.5-30B-NVFP4 (original sin podar) | 30B | no disponible | no disponible en esta ficha | Hugging Face (meta-models) | ModelOpt NVFP4 |
| Muse-Glimmer-1.5-Pruned-9984 (base safetensors) | 17,49B | hasta 256K | Apache 2.0 | Hugging Face (mkurman) | safetensors ModelOpt NVFP4 para vLLM |

No se han proporcionado otros modelos directamente comparables de la misma serie o de terceros en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; el uso en otros idiomas puede degradar la calidad sin aviso.
- La poda reduce el rendimiento en conocimiento: Knowledge-4 cae de 59,95% a 51,50%, y GPQA se queda en 27,78%.
- La calibracion a 256K es de contexto, no de calidad de razonamiento largo; LongBench-v2 en <=28K da 33,33%, lo que sugiere margen de mejora en razonamiento con documentos largos.
- Riesgo de alucinacion propio de un modelo de 17B post-entrenado con destilacion: en tareas factuales abiertas conviene validacion externa.
- El GGUF NVFP4 requiere llama.cpp >= b13500; versiones anteriores pueden no reconocer el tipo de tensor.
- Para contexto >32K en CUDA hay que compilar llama.cpp con soporte de KV cuantizada (`-DGGML_CUDA_FA_QUANTS`), lo que puede ser un cuello de botella en despliegues preempaquetados.
- El uso de la plantilla de chat Muse-Glimmer embebida asume el parser `<atem:invoke>`; integraciones con clientes que inyectan su propia plantilla pueden romper el formato de herramientas.
- La licencia Apache 2.0 permite uso comercial, pero no se indica expresamente si el modelo base de meta-models impone restricciones adicionales; conviene verificar el repositorio base antes de uso en produccion.
- El modelo no dispone de benchmarks en la informacion para latencia o throughput, por lo que cualquier SLI debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984-GGUF
- Repositorio base (safetensors, fases de entrenamiento): https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984
- Modelo original sin podar: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio de poda: https://github.com/MedITSolutionsKurman/llama-pruning
- Archivo GGUF recomendado: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984-GGUF/blob/main/Muse-Glimmer-1.5-17.5B-Pruned-9984-NVFP4.gguf
