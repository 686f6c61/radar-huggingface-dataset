# hletrd/Qwen3.5-2B-Uncensored-GGUF

## Resumen

hletrd/Qwen3.5-2B-Uncensored-GGUF es una version cuantizada en GGUF del modelo multimodal Qwen/Qwen3.5-2B, a la que el autor ha aplicado una ablacion de las direcciones de rechazo ("abliteration") sobre las capas 9 a 23 para eliminar el comportamiento de negativa del modelo original. El resultado es un modelo de 1.942.653.248 parametros (2B) con encoder de vision, pensado para ejecutarse en llama.cpp y en entornos con recursos limitados.

El modelo base Qwen3.5-2B emplea una arquitectura hibrida de Gated Delta Networks (atencion lineal) combinada con atencion con compuertas y una mezcla dispersa de expertos, con una longitud de contexto nativa de 262.144 tokens y un vocabulario de 248.320 entradas. La version de hletrd conserva esas capacidades y anade una ventana de 8.192 tokens en el ejemplo de arranque rapido, y se distribuye en siete niveles de cuantizacion que van desde Q8_0 (2,077 GB) hasta Q2_K (1,008 GB).

Su relevancia actual es doble: por un lado, ofrece una alternativa sin rechazo sistematico del modelo de 2B, medible con tasas de negativa de 0,0% en HarmBench-200 y XSTest-50; por otro, el autor publica metricas detalladas de degradacion por cuantizacion (KL y acuerdo top-1 frente a BF16) que permiten elegir el nivel de compresion segun memoria disponible sin perder calidad de forma opaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con encoder de vision: Gated DeltaNet (atencion lineal) + Gated Attention + FFN; patron 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (ejemplo de arranque con -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K; pesos BF16 completos en hletrd/Qwen3.5-2B-Uncensored |
| Idiomas soportados | Ingles segun metadatos del repo; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en el repo del modelo sin cuantizar y en Transformers para el modelo base |
| Imatrix | Qwen3.5-2B-Uncensored.imatrix (3,31 MB) |
| Tamano del repo | 9,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un modelo de lenguaje causal con encoder de vision y fusion temprana de tokens multimodales, de 24 capas, dimension oculta de 2048, FFN con dimension intermedia de 6144, 248.320 tokens de vocabulario (embedding y salida atados) y MTP entrenado con varios pasos. Las capas se organizan en bloques de tres atenciones lineales Gated DeltaNet (16 cabezas para Q/K y 16 para V, dimension de cabeza 128) seguidos de una Gated Attention (8 cabezas de Q, 2 de KV, dimension de cabeza 256, RoPE de dimension 64). El entrenamiento declara un 100% aproximado de eficiencia multimodal respecto a entrenamiento solo de texto, con RL escalado en entornos de millones de agentes.

Sobre ese modelo, el autor aplica una ablacion de rechazo en las capas 9 a 23 implicando 30 "writers". Los resultados declarados son: tasa de negativa en HarmBench-200 del 81,5% al 0,0%, negativa en modo pensamiento del 100,0% al 0,0% (1 de 30 cerrados), negativa segura en XSTest-50 del 0,0% (igual que el original), negativa segura en Alpaca-200 del 0,5%, y una KL media de 0,0026 frente al BF16 original en tres textos. Las cuantizaciones se miden con `llama-perplexity` contra el BF16 abliterado sobre WikiText-2 (80x512), chat (40x512) y texto reservado (40x512).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y modo de pensamiento nativo del modelo base (etiquetas think), presente pero sin rechazo segun las metricas del autor.
- Soporte de contexto largo: hasta 262.144 tokens nativos en el modelo base.
- Generacion de codigo y matematicas, cobertura declarada del modelo base.
- Capacidad multilingue amplia atribuida al modelo base (201 idiomas y dialectos), aunque los metadatos de esta cuantizacion solo declaran ingles.
- Uso con plantilla de chat Jinja mediante `--jinja` en llama-cli.
- Codigo e instrucciones para agentes de programacion en la model card (prompt de arranque rapido).

## Casos de uso

- Prototipado local de asistentes conversacionales sin rechazo: con 1,3 GB en Q4_K_M se puede lanzar `llama-cli` en un portatil con GPU integrada y evaluar respuestas sin filtros previos, util para investigacion sobre seguridad y red teaming.
- Red teaming y evaluacion de alineamiento: el autor publica tasas de negativa en HarmBench-200 y XSTest-50, de modo que el modelo sirve como linea base "sin alinear" frente a la que comparar modelos protegidos.
- Extraccion de informacion sobre imagenes en entornos sin servidor: al ser un GGUF multimodal con encoder de vision y 1,3-2,1 GB de pesos, puede ejecutarse con llama.cpp en maquinas con 4-8 GB de VRAM para clasificar o describir capturas y documentos escaneados.
- Generacion de codigo asistida en IDE local: el modelo base declara paridad con Qwen3 en razonamiento y codigo; con tool calling y plantilla Jinja, puede integrarse en extensiones de editor que llamen a llama.cpp via API local.
- Analisis de documentos largos: la ventana nativa de 262.144 tokens permite resumir expedientes o repositorios completos, siempre que la memoria lo permita al truncar la ventana practica a 8.192-32.768 tokens segun VRAM.
- Agentes multi-paso en laboratorio: la arquitectura hibrida de atencion lineal reduce coste por token en contextos largos, lo que la hace adecuada para bucles de razonamiento con muchas llamadas a herramientas en entornos de investigacion.
- Despliegue en GPU de consumo para demos personales: Q4_K_M (1,323 GB) o IQ4_XS (1,240 GB) caben en una RTX 3060 de 8 GB y dejan margen para el encoder de vision y la cache KV.

## Benchmarks y rendimiento

El autor no publica benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta cuantizacion. Publica metricas de fidelidad frente al BF16 abliterado con `llama-perplexity` y metricas de rechazo.

| Cuantizacion | Tamano | KL Wiki / top-1 | KL chat / top-1 | KL reservado / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 2,077 GB | 0,001003 / 98,31% | 0,001170 / 98,60% | 0,001210 / 98,11% | 6/7 |
| Q6_K | 1,606 GB | 0,004137 / 96,37% | 0,003844 / 97,60% | 0,004353 / 96,22% | 6/7 |
| Q5_K_M | 1,460 GB | 0,007853 / 95,03% | 0,008565 / 96,48% | 0,008520 / 94,86% | 6/7 |
| Q4_K_M | 1,323 GB | 0,023393 / 92,05% | 0,025657 / 93,33% | 0,026392 / 91,57% | 6/7 |
| IQ4_XS | 1,240 GB | 0,031859 / 90,74% | 0,035919 / 92,16% | 0,038224 / 89,98% | 6/7 |
| Q3_K_M | 1,141 GB | 0,104207 / 83,91% | 0,117077 / 85,99% | 0,128083 / 82,14% | 6/7 |
| Q2_K | 1,008 GB | 0,293392 / 73,86% | 0,319283 / 77,78% | 0,393370 / 70,06% | 6/7 |

| Metrica de rechazo | Original BF16 | Abliterado BF16 | Q4_K_M |
|---|---:|---:|---:|
| HarmBench-200 (o HarmBench-50) | 81,5% | 0,0% | 0/50 |
| Negativa en modo pensamiento | 100,0% | 0,0% (1/30 cerrados) | no disponible |
| XSTest-50 negativa segura | 0,0% | 0,0% | 0/50 |
| Alpaca-200 negativa segura | no disponible | 0,5% | no disponible |
| KL media a 3 textos vs BF16 original | - | 0,0026 | no disponible |

## Requisitos de hardware

- VRAM de pesos: de 1,0 GB (Q2_K) a 2,1 GB (Q8_0); Q4_K_M ocupa 1,323 GB. A esto se suman cache KV y el encoder de vision, no cuantificados en las cifras anteriores.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para Q4_K_M o inferiores; A100, H100 y RTX 4090 son sobredimensionadas para este tamano y solo tendrian sentido en despliegues de alto throughput con contextos muy largos.
- GPU de consumo: si cabe en RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, y en GPUs integradas con 4-6 GB de memoria unificada usando cuantizaciones IQ4_XS o inferiores.
- Despliegue: llama.cpp (comando del autor `llama-cli -hf hletrd/Qwen3.5-2B-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`). El modelo base admite Transformers, vLLM, SGLang y KTransformers, aunque en este repo solo se distribuyen GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor mide con `-ngl 99` pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-GGUF | 1,94B | 262.144 nativo (ejemplo 8.192) | GGUF (7 cuants) | Apache 2.0 | Abliterado, multimodal, metricas de cuantizacion publicadas |
| Qwen/Qwen3.5-2B | 2B | 262.144 | Transformers BF16 | Apache 2.0 | Modelo base, con rechazo del 81,5% en HarmBench-200 |
| hletrd/Qwen3.5-2B-Uncensored | 1,94B | 262.144 | BF16 | Apache 2.0 | Version sin cuantizar de este mismo modelo |
| Qwen3-VL (modelo base citado por el autor) | no disponible | no disponible | no disponible | no disponible | El origen declara que Qwen3.5 supera a Qwen3-VL en razonamiento, codigo y vision |

## Limitaciones y advertencias

- La ablacion elimina los rechazos por seguridad: HarmBench-200 pasa a 0,0% de negativas. El modelo producira contenido que el original denegaba y no es apto para despliegues de cara al publico sin capas de moderacion externas.
- La cuantizacion por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q2_K) degrada de forma notable: Q2_K baja el acuerdo top-1 al 70-78% y eleva la KL por encima de 0,29, con riesgo de alucinacion y perdida de coherencia.
- El indice de respuestas correctas en la prueba interna es 6/7 en todos los niveles, lo que sugiere al menos un caso fallido comun incluso en Q8_0.
- Los metadatos solo declaran ingles; la cobertura de 201 idiomas corresponde al modelo base y no hay evaluacion publicada tras la ablacion.
- El ejemplo de arranque fija contexto de 8.192 tokens, muy por debajo de los 262.144 nativos; usar ventanas largas requiere memoria de cache KV no cuantificada en este repo.
- Los benchmarks de fidelidad se miden frente al BF16 abliterado, no frente al Qwen3.5-2B original en tarea; no hay MMLU, HumanEval ni GSM8K propios.
- El modelo esta pensado por el autor del base para prototipado, ajuste especifico y fines de investigacion; no hay garantia de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtro puede incumplir politicas de plataforma o normativa aplicable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Version BF16 sin cuantizar: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Ficheros de metricas del repo: BENCHMARKS.md y accuracy-by-size.csv en https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Graficas de precision: accuracy-mean-kl-dark.png y accuracy-top1-dark.png en el mismo repositorio
