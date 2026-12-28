# Haverbex/Robust-PII-Guard-Nano-P150

## Resumen

Robust-PII-Guard-Nano-P150 es un port del modelo de deteccion de datos personales (PII) `kalyan-ks/Robust-PII-Guard-Nano` al acelerador Tenstorrent Blackhole P150 mediante la pila TT-NN. El modelo realiza token classification (NER) con 79 etiquetas BIO que cubren 39 categorias de PII, y cuenta con 16.883.535 parametros. Su base es el encoder `jhu-clsp/ettin-encoder-17m`, de arquitectura ModernBERT con 7 capas, dimension oculta 256 y 4 cabezas de atencion.

El problema que resuelve es la identificacion automatica de informacion personal sensible en texto en ingles, una tarea habitual en pipelines de anonimizacion, cumplimiento normativo y proteccion de datos. La relevancia de este repositorio concreto es que demuestra la ejecucion completa del encoder y la cabeza de clasificacion sobre el hardware Tensix de Tenstorrent, con el modelo original FP32 sin modificar.

Es importante senalar que toda la verificacion se ha realizado exclusivamente en el simulador oficial `tenstorrent/ttsim` configurado como P150 (rejilla Tensix 12x10 y 8 bancos GDDR6), sin tarjeta fisica. Los tiempos de ejecucion son tiempos de simulador y no deben citarse como latencia o rendimiento reales de una P150.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (7 capas, hidden 256, 4 cabezas, head_dim 64, GeGLU intermediate 384, atencion completa 1 : sliding local=128 2, RoPE theta 160.000) |
| Parametros totales | 16.883.535 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de hasta 2048 tokens segun el conjunto de verificacion (buckets 128, 256, 512, 1024, 2048); longitud maxima oficial del modelo base no disponible |
| Tipos de cuantizacion | El port usa FP32 (fp32_eager) durante toda la verificacion; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32 sin modificar del modelo upstream) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 7 capas con dimension oculta de 256, 4 cabezas de atencion de 64 dimensiones cada una, capa intermedia GeGLU de 384 y RoPE con theta 160.000. Alterna atencion global completa con atencion local de ventana 128, lo que permite procesar secuencias largas con coste reducido en las capas locales. Sobre el encoder se anade una cabeza de token classification con 79 etiquetas BIO para 39 categorias de PII.

El port a Tenstorrent ejecuta el encoder completo y la cabeza de clasificacion en el dispositivo Tensix; el codigo host solo gestiona la tokenizacion, la recopilacion de filas de embeddings, la construccion de tablas de RoPE, mascaras e indices, y el post-procesado de spans. Se usa precision FP32 en pesos y activaciones, incluida la atencion en FP32 eager (sin downcast a BF16 SDPA), con matematicas HiFi4 y acumulacion FP32. Todas las operaciones emplean tensores interleaved en DRAM y configuraciones de programa TT-NN por defecto, sin rejillas de nucleos ni sharding fijados, lo que facilita la adaptacion a una tarjeta fisica.

Los datos de entrenamiento del modelo upstream no se detallan en la informacion disponible. Se referencia el conjunto `kalyan-ks/Robust-PII-Dataset` (licencia MIT) para la evaluacion. No se documenta si hubo RLHF, DPO u otras tecnicas de ajuste en el modelo original.

## Capacidades

- Token classification y reconocimiento de entidades nombradas (NER) orientado a deteccion de PII.
- 79 etiquetas BIO que cubren 39 categorias de informacion personal.
- Procesamiento de documentos en ingles con ventanas de hasta 2048 tokens.
- Agregacion de spans mediante la clase `RobustPIIGuard` del modelo upstream con umbral 0,5.
- Ejecucion determinista: logits y spans identicos bit a bit entre ejecuciones repetidas en un mismo proceso.
- Despliegue sobre Tenstorrent Blackhole P150 mediante TT-NN y tt-metal.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Anonimizacion de registros sanitarios: el modelo identifica entidades PII en notas clinicas en ingles y permite sustituirlas por marcadores antes de almacenar o compartir los datos, reduciendo el riesgo de exposicion.
- Cumplimiento de RGPD y normativas equivalentes: integrado en un pipeline de ingestion que analiza documentos antes de su archivado, genera un inventario de campos personales detectados y alimenta auditorias de tratamiento de datos.
- Filtrado de correos y tickets de soporte: deteccion de nombres, direcciones, telefonos y numeros de identificacion en mensajes entrantes para redactar automaticamente antes de reenviarlos a herramientas de analitica.
- Enmascarado previo al entrenamiento de modelos: preprocesado de corpus para eliminar PII antes de usar los textos en tareas de entrenamiento o ajuste, evitando memorizacion de datos personales.
- Proteccion de logs y trazas de aplicaciones: analisis de campos de texto libre en registros de aplicacion para localizar y redactar datos personales antes de enviarlos a sistemas de observabilidad.
- Evaluacion de hardware de IA: validacion de la exactitud numerica y determinismo de un port a Tenstorrent Blackhole P150 en tareas de token classification, sirviendo como referencia para portar otros encoders a TT-NN.

## Benchmarks y rendimiento

Los resultados de verificacion del port proceden del simulador `tenstorrent/ttsim` y comparan la salida del dispositivo con la referencia CPU FP32 eager de `transformers 5.27.1`. No son medidas de rendimiento en silicio real.

| Metrica | Resultado |
|---|---|
| Logits PCC minimo | 0,999959 |
| Concordancia de argmax minimo | 99,75% |
| Micro span F1 | 0,9963 (tp=133, fp=1, fn=0) |
| Determinismo | PASS (logits y spans identicos bit a bit) |
| Verificacion en silicio real | No (`real_silicon_verified=false`) |
| Benchmark upstream (referencia) | Char-F2 91,19%, Strict F1 73,03%, PII-Detect 86,71 |

Compatibilidad P150 medida en el simulador:

| Comprobacion | Requisito P150 | Medido | Resultado |
|---|---|---|---|
| Arquitectura | Blackhole | BLACKHOLE | PASS |
| Rejilla Tensix | 12x10 (120 nucleos) | 12x10 | PASS |
| DRAM | 32 GB GDDR6, 8 bancos | 8 bancos, 34,22 GB asignables | PASS |
| Residencia de pesos | Modelo completo en dispositivo | 7/7 capas en dispositivo (embeddings en host) | PASS |
| Huella de pesos | Debe caber en DRAM | 0,017 GB (0,05% de DRAM) | PASS |
| Region L1 pequena | Por debajo de L1 no reservada por nucleo | 32 KiB < 1495 KiB | PASS |

## Requisitos de hardware

- Dispositivo objetivo: Tenstorrent Blackhole P150 (variantes p150a, p150b, p150c) con `ttnn 0.85.0`.
- Huella de pesos en DRAM del dispositivo: 0,017 GB sobre 34,22 GB asignables (0,05%), por lo que el modelo cabe con amplio margen.
- Los embeddings se mantienen en el host; el encoder (7 capas) y la cabeza se ejecutan en el dispositivo.
- Region L1 pequena utilizada: 32 KiB por nucleo, por debajo del limite de 1495 KiB.
- Requisitos de VRAM, GPU consumer y opciones de despliegue en GPU (vLLM, llama.cpp, Ollama, TGI) no disponibles: el port esta orientado a TT-NN y tt-metal.
- Latencia y throughput reales no disponibles; los tiempos registrados proceden del simulador y no representan el rendimiento de una P150 fisica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust-PII-Guard-Nano-P150 | 16.883.535 | Ventanas hasta 2048 en la verificacion | Token classification (PII) en Blackhole P150 | MIT | Repositorio en Hugging Face |
| kalyan-ks/Robust-PII-Guard-Nano | 17M (aprox., 16.883.535 pesos completos) | No disponible | Token classification (PII) | MIT | Modelo upstream en Hugging Face |
| jhu-clsp/ettin-encoder-17m | No disponible | No disponible | Encoder base | MIT | Modelo base en Hugging Face |

No se han identificado en la informacion disponible otros modelos de deteccion de PII portados a Tenstorrent para comparar directamente.

## Limitaciones y advertencias

- Solo verificado en simulador: `real_silicon_verified=false`; los tiempos wall del simulador no deben presentarse como latencia o FPS de una P150 fisica.
- Idioma unico: el modelo esta orientado a ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- Datos de entrenamiento no disponibles: no se conoce la composicion del dataset, el numero de tokens ni el proceso de ajuste del modelo upstream.
- Precision: el port verificado usa FP32 eager sin downcast a BF16; no se documentan configuraciones cuantizadas ni su impacto en la exactitud.
- Riesgo de falsos positivos y negativos inherente a la clasificacion de entidades; en la verificacion se observo al menos un falso positivo (fp=1) en un documento.
- La concordancia de argmax minima fue del 99,75%, con un documento que mostro discrepancia de spans (10 frente a 9), por lo que en produccion conviene aplicar supervivision o umbrales ajustados.
- Licencia MIT: permite uso comercial con atribucion, pero deben conservarse los avisos de copyright.
- El modelo es un encoder de clasificacion; no genera texto ni ejecuta agentes, y no dispone de soporte documentado de tool calling.
- El codigo de despliegue depende de `ttnn 0.85.0` y de tt-metal; cambios de version pueden afectar la compatibilidad de operaciones y el determinismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Haverbex/Robust-PII-Guard-Nano-P150
- Modelo upstream: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Nano
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Script de comprobacion de compatibilidad P150: `code/p150_compat_check.py` (en el repositorio)
- Resultados de verificacion: `verification/p150_compat.json` (en el repositorio)
- Simulador Tenstorrent: `tenstorrent/ttsim` (no se proporciona URL en la informacion disponible)
