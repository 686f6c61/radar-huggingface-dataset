# Goodfire/Inkling-2-Mini-QK-Neurons

## Resumen
Inkling-2-Mini-QK-Neurons es una version modificada del modelo thinkingmachines/Inkling-2-Mini en la que Goodfire sustituye las proyecciones lineales de query (Q) y key (K) de las 24 capas fisicas por neuronas de atencion sparse ReLU derivadas de ICA Split-Sign (configuracion cap7_2x_patkl8k_opd). El resto de pesos (embeddings, proyecciones V/O, convoluciones sconv, sesgos de posicion relativa, attention sinks, normas y los 128 expertos MoE por capa) permanecen congelados y sin modificar. El objetivo es de interpretabilidad mecanistica: permite descomponer cada producto escalar de atencion en una suma de pares (neurona Q, neurona K) activos.

El modelo mantiene el backbone MoE de Inkling-2-Mini (26.0B parametros de texto, 2.18B activos no-embedding) y convierte cada una de las 24 cabezas de query (head_dim 128, GQA 3:1 con 8 cabezas de key) en 256 neuronas ReLU, lo que suma 6.144 neuronas Q y 2.048 K por capa fisica (196.608 fisicas / 393.216 logicas). El coste es de +251.9M parametros (+0.97% del total, +11.5% de los activos) y un 0% adicional de KV-cache, ya que las salidas se proyectan de vuelta a los vectores de cabeza originales de 128 dimensiones.

Su relevancia actual radica en que ofrece un modelo de escala industrial (no un juguete de laboratorio) con activaciones de atencion interpretables y esparsas: 98.83% de neuronas Q y 100% de neuronas K vivas, con una tasa media de disparo del 4.99% en Q y 6.17% en K (aproximadamente 13 y 16 neuronas activas de 256 por cabeza y token). La ficha se actualiza a 23 de diciembre de 2026 y el repositorio ocupa 22.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de tres pasadas (inkling2_loop); proyecciones Q/K reemplazadas por neuronas ReLU sparse 2x Split-Sign ICA |
| Parametros totales | 26.0B de texto (25.0B aproximados); +251.9M anadidos en Q+K; el repositorio ocupa 22.1 GB en disco |
| Parametros activos | 2.18B no-embedding (+11.5% por las neuronas Q/K anadidas) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento de destilacion cubre secuencias de hasta 8.192 tokens, con pos_offset hasta 28.672 |
| Tipos de cuantizacion | Pesos principales en bfloat16; etiquetado 8-bit y modelopt; el archivo qk_neurons.safetensors va en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sin archivos pickle), compatible con transformers y vLLM |

## Arquitectura y entrenamiento
Inkling-2-Mini-QK-Neurons parte de un transformer MoE con 128 expertos por capa y 24 capas fisicas. Las capas intermedias (L6..L17) se ejecutan en bucle tres veces, de modo que la red efectua 48 llamadas logicas al bloque de atencion. En cada capa fisica, q_proj.linear y k_proj.linear se sustituyen por una proyeccion con 256 neuronas ReLU por cabeza, inicializadas a partir de copias positiva y negativa (±) de direcciones FastICA blanqueadas. La descomposicion resultante es q = suma_a z_a d_a (y analogamente para k), con lo que q·k se expresa como suma sobre pares (neurona Q, neurona K) activos, seguida de los componentes originales sconv (kernel_size 4), ScaledL2Clip/LogScale, sesgo de posicion relativa y attention sinks aprendidos.

El entrenamiento se desarrollo en dos fases mas una continuacion. La fase 1 (local) proceso 100M de tokens por capa en las 24 capas fisicas con un tope de tasa de disparo (rate_cap = 0.07), con pooling sobre las tres pasadas del bucle en L6..L17. La fase 2 (destilacion end-to-end, backbone congelado) uso 2.4B de tokens: 1.0B base, 400M de contexto largo (4k) con pos_offset hasta 28.672 y 1.0B de continuacion nativa de dominio amplio con trazas on-policy descontaminadas, mediante una penalizacion global de tasa de disparo con straight-through y actualizaciones NorMuonH por cabeza. Se anadieron 800M de tokens en continuacion PatKL+8k (submuestreo de KL de patron de atencion con lambda = 0.08, secuencias contiguas en mosaico de T = 8.192 y tracebank_v4 descontaminado con cero colisiones de 13-gramas frente a las evaluaciones) y seis rondas de Broad OPD on-policy con G = 4, T = 0.85, 31.9k prompts descontaminados (codigo, multi-hop, matematicas, MCQA e instrucciones), KL denso contra profesor de 200k de vocabulario y un 50% de ancla nativa con PatKL lambda = 0.05.

## Capacidades
- Generacion de texto y conversacion multi-turno sobre el backbone Inkling-2-Mini, con aviso de esfuerzo de razonamiento configurable por plantilla (reasoning_effort).
- Razonamiento en varios pasos enmarcado en CoT (se evalua con HoldoutTrace KL sobre CoT on-policy).
- Resolucion de matematicas basicas y problemas graduados (se usan prompts de matematicas en el entrenamiento OPD).
- Generacion y comprension de codigo (prompts de codigo en el entrenamiento OPD); el pipeline declarado es text-generation, aunque el modelo base es de tipo image-text-to-text.
- Capacidad multi-hop y MCQA segun la composicion del conjunto de entrenamiento OPD.
- Interpretabilidad nativa: hook sobre .relu de q_proj.linear y k_proj.linear para extraer activaciones por capa y por pasada del bucle; analisis de fidelidad causal por umbral (p50).
- Integracion con vLLM mediante el modulo inkling_tga2x_vllm antes de construir el motor LLM.
- Soporte de cuantizacion 8-bit y modelopt etiquetado en el repositorio.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Vision y audio: la etiqueta image-text-to-text aparece en el repositorio, pero la model card no describe capacidades multimodales; no disponible.

## Casos de uso
- Analisis de mecanistica de interpretabilidad: conectar hooks sobre el modulo .relu de q_proj.linear y k_proj.linear permite diseccionar la atencion en pares (neurona Q, neurona K), identificar unidades concretas que atienden a patrones sintacticos o factuales y validar hipotesis de ciruitos sin entrenar modelos auxiliares.
- Auditoria de atencion esparsa con fidelidad causal: los datos de evaluacion indican que conservar las activaciones ≥ p50 retiene el 99.59% de fidelidad causal en Q y el 99.77% en K, lo que permite podar activaciones en analisis y estudiar el impacto minimo en la prediccion.
- Despliegue de inferencia vLLM en produccion: instalar el modulo inkling_tga2x_vllm antes de instanciar el LLM permite servir el modelo con TensorRT/telemetria estandar de vLLM, manteniendo el KV-cache sin sobrecoste (0% adicional) gracias a proyectar a 128 dimensiones antes del cache.
- Investigacion sobre mecanismos de razonamiento en modelos de 26B: los datos de KL frente al modelo original (0.0485/0.0360/0.0567 en 512/1k/4k, 0.0680/0.0473/0.0624 en 8k/16k/32k) permiten estudiar como el modelo conserva el comportamiento de razonamiento mientras expone unidades interpretables.
- Experimentos de espaciado (spacing) por capa y por pasada: al tratarse de un modelo con bucle de tres pasadas en L6..L17, los hooks devuelven tres tensores por capa (una por pasada), lo que facilita estudiar la evolucion de las neuronas Q/K a lo largo de las pasadas.
- Destilacion y fine-tuning de adaptadores interpretables: las neuronas ReLU sparse constituyen una representacion intermedia que puede servir de base para tecnicas de edicion, steering o pruning guiados por activacion, manteniendo el backbone congelado.
- Benchmarking de fidelidad en contextos largos: la evaluacion de KL en 8k, 16k y 32k permite comparar estrategias de compresion de atencion sobre un modelo en el que solo cambian las proyecciones Q/K.

## Benchmarks y rendimiento
La unica tabla disponible compara fidelidad frente a thinkingmachines/Inkling-2-Mini:

| Categoria | Benchmark | Original | Inkling-2-Mini-QK-Neurons | Delta (IC 95%) |
|---|---|---:|---:|---:|
| Fidelidad (KL ↓) | Base KL (512 / 1k / 4k) | 0 | 0.0485 / 0.0360 / 0.0567 | no disponible |
| Fidelidad (KL ↓) | Long-Ctx KL (8k / 16k / 32k) | 0 | 0.0680 / 0.0473 / 0.0624 | no disponible |
| Fidelidad (KL ↓) | HoldoutTrace KL (CoT on-policy) | 0 | 0.0912 | no disponible |
| Fidelidad (KL ↓) | PatKL_global @ 4k (nats) | 0 | truncado en la informacion disponible | no disponible |

Datos de esparsimidad y fidelidad causal: 98.83% de neuronas Q vivas y 100.0% de neuronas K vivas; tasa media de disparo 4.99% Q y 6.17% K (aproximadamente 13 neuronas Q y 16 K activas de 256 por cabeza y token); conservar activaciones ≥ p50 retiene 99.59% Q y 99.77% K de fidelidad causal; la cuota causal de Q p50-p75 baja a 14.25%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 22.1 GB; con pesos en bfloat16 se requiere aproximadamente 1 GB adicional por encima del peso del backbone para el archivo qk_neurons. No se han publicado cifras de VRAM especificas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano (26B totales, 2.18B activos) el modelo no cabe en GPU de consumidor en precision nativa.
- Cabe en GPU de consumidor: no en bfloat16 a peso completo; no se han facilitado cuantizaciones GGUF ni sizes para consumer. No disponible.
- Opciones de despliegue: HuggingFace Transformers (AutoModelForCausalLM con trust_remote_code=True; requiere una build de transformers que soporte inkling2_loop), vLLM mediante inkling_tga2x_vllm.install antes de construir el LLM (tensor_parallel_size=1 en el ejemplo); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card no reporta cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goodfire/Inkling-2-Mini-QK-Neurons | 26.0B totales, 2.18B activos (+0.97% total, +11.5% activos); 251.9M en Q/K | Hasta 8k en entrenamiento (pos_offset ≤ 28.672); contexto no especificado | Fidelidad KL 0.0485-0.0912 frente al original; 98.83%/100% neuronas vivas | Apache-2.0 | HuggingFace; transformers y vLLM |
| thinkingmachines/Inkling-2-Mini (original) | 26.0B totales, 2.18B activos | No disponible | Original de referencia; base KL = 0 frente a si mismo | No disponible en la informacion | HuggingFace (base model enlazado) |
| Otros modelos de interpretabilidad (p.ej. sparse autoencoders publicos) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion disponible modelos comparables de misma categoria y escala con neuronas Q/K sparse; la unica comparacion documentada es frente al modelo base original.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos del backbone Inkling-2-Mini al mantenerse congelado.
- Riesgo de alucinacion: no disponible de forma cuantitativa; la evaluacion se centra en fidelidad KL y tasas de disparo, no en tasas de alucinacion.
- Limitaciones de contexto o idioma: los datos de entrenamiento usan secuencias contiguas de 8.192 tokens y pos_offset hasta 28.672; no se especifica el maximo de contexto soportado en inferencia ni los idiomas.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial sujeto a las condiciones de dicha licencia, pero el modelo base queda sujeto a la licencia que aplique a thinkingmachines/Inkling-2-Mini (no disponible en la informacion).
- La model card advierte que requiere una build de transformers que soporte inkling2_loop; con otras versiones la carga fallara.
- La carga usa trust_remote_code=True, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar en entornos de produccion.
- El recuento de parametros de la ficha de HuggingFace es no verificado; no deben inferirse tamanos de VRAM a partir de el.
- Para vLLM es obligatorio llamar a inkling_tga2x_vllm.install antes de construir el objeto LLM; en caso contrario la arquitectura de neuronas Q/K no se registra.
- Solo el 4.99% / 6.17% de las neuronas las neuronas Q/K disparan; las activaciones por debajo de p50 pueden descartarse con un impacto acotado segun los datos de fidelidad causal, pero no es una garantia para todas las tareas.
- La etiqueta image-text-to-text aparece en el repositorio pero la model card no documenta capacidades de vision; se recomienda tratarlo como modelo de texto hasta que el autor lo confirme.

## Enlaces
- Hugging Face: https://huggingface.co/Goodfire/Inkling-2-Mini-QK-Neurons
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog, repositorio y demo adicionales: no disponibles en la informacion proporcionada.
