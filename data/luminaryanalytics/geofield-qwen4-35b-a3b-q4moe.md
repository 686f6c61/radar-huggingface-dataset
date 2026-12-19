# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-Q4MoE

## Resumen

GeoField-Qwen4-35B-A3B-Q4MoE es una version cuantizada a 4 bits de un ajuste fino (fine-tuning) del modelo Qwen/Qwen4-35B-A3B, publicado por Luminary Analytics. El modelo parte de una arquitectura MoE (Mixture of Experts) de Qwen4 con 55,5B parametros totales y 3B parametros activos, y aplica sobre el base un entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) mediante Binary-GRPO y una tecnica de auto-correccion ("Self-Correction Sleep Rescue LoRA"), fusionada antes del empaquetado a 4 bits.

El objetivo declarado es hacer viable la inferencia en una unica GPU consumer de 24 GB (RTX 4090, RTX 5090, A10G) con 16-32 GB de RAM de host, mediante una combinacion de pesos MoE cuantizados a 4 bits en GPU (21,0 GB de VRAM) y una tabla N-gram empaquetada a 4 bits en CPU (11,52 GB de RAM). Ademas, incorpora un mecanismo de KV cache constante de 11,7 MB para contexto de hasta 1M tokens y una "continual memory gate" de 40 KB.

El modelo se distribuye bajo licencia Apache-2.0 y esta pensado para generacion de texto, con soporte declarado de tool calling y cadenas de herramientas nativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4 (`qwen4_moe`) |
| Parametros totales | 55,5B (segun model card; el recuento del Hub no esta verificado) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (declarado) |
| Tipos de cuantizacion | 4-bit (Q4MoE); el repo incluye tambien tags de 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, un transformer MoE con 55,5B parametros totales y 3B activos. Sobre esa base, Luminary Analytics aplica un ajuste fino con RLVR y Binary-GRPO (un esquema de optimizacion binaria con recompensas verificables), junto con una LoRA de rango 32 denominada "Self-Correction Sleep Rescue LoRA". Segun la model card, los pesos de la LoRA se fusionan de forma sin perdida antes del empaquetado a 4 bits, de modo que el modelo final hereda el ajuste RLVR.

La innovacion principal del release es el esquema de compresion y despliegue: los pesos MoE se comprimen 3,5x desde 113,7 GB en BF16 hasta 32,52 GB totales, repartidos en 21,0 GB de VRAM en GPU y 11,52 GB de RAM de host para una tabla N-gram de 3-gramas empaquetada a 4 bits (originalmente 40,96 GB / 20,5B). La tabla se descomprime por filas en tiempo de ejecucion sin ocupar VRAM. Adicionalmente, el runtime `geofield_qwen4_runtime.py` implementa una KV cache constante de 11,7 MB para contexto de 1M tokens (frente a 21,47 GB del modelo stock), y una "continual memory gate" de 40 KB (`qwen4_intent_gate.pt`) para recuperacion de memoria.

## Capacidades

- Generacion de texto en contexto largo (hasta 1M tokens declarados).
- Razonamiento y resolucion de problemas algorítmicos (evaluado en HardAlgo(24)).
- Generacion de codigo (evaluado en LiveCodeBench-v6).
- Tool calling / function calling nativo (la model card menciona cadenas de 32/32 herramientas nativas).
- Razonamiento multi-paso y uso en agentes (soporte declarado de cadenas de herramientas).
- Modo de memoria continua mediante la "intent gate" (recuperacion con 64/64 aciertos y 0,0% de falsos disparos segun la model card).
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Capacidades de vision: el tag de pipeline incluye `image-text-to-text`, aunque la model card no detalla capacidades multimodales.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y cadenas de herramientas nativas, por lo que puede integrarse en pipelines de CI/CD para generacion y revision de codigo, con la ventaja de caber en una GPU de 24 GB.
- Asistentes de programacion en estaciones de trabajo locales: al requerir solo 21 GB de VRAM y 11,52 GB de RAM, puede ejecutarse en un PC con RTX 4090 o RTX 5090 para autocompletado y explicacion de codigo sin depender de la nube.
- Analisis de documentos largos: el contexto declarado de 1M tokens y la KV cache constante de 11,7 MB permiten procesar libros, expedientes o bases de codigo extensas sin agotar memoria.
- Agentes autonomos multi-paso: el soporte de tool calling y razonamiento multi-paso lo hace adecuado para orquestacion de tareas con llamadas a herramientas externas.
- Razonamiento algoritmico y matematico: los benchmarks de HardAlgo(24) y el ajuste RLVR lo orientan a problemas verificables de logica y algoritmia.
- Recuperacion de memoria en conversaciones largas: la "continual memory gate" permite mantener contexto persistente entre sesiones con una tasa de falsos disparos declarada del 0,0%.
- Despliegue en entornos con restricciones de privacidad: al ser autocontenido y no requerir descargas externas de modelos, es apto para entornos on-premise con datos sensibles.

## Benchmarks y rendimiento

| Variante | VRAM GPU | RAM CPU (N-gram) | WT2-4K PPL | HardAlgo(24) | LiveCodeBench-v6 (80) | Cabe en 24 GB |
|---|---|---|---|---|---|---|
| Stock Qwen/Qwen4-35B-A3B (bf16) | 70,08 GB | 40,96 GB | 6,3959 | 12/24 (50,00%) | 51/80 (63,75%) | No |
| GeoField-v8-Qwen4-35B-A3B (bf16 merged) | 70,08 GB | 40,96 GB | 6,3759 | 13/24 (54,17%) | 54/80 (67,50%) | No |
| GeoField-v8-Qwen4-35B-A3B-Q4MoE (este repo) | 21,0 GB | 11,52 GB | 6,5833 | 10/24 (41,67%) | Derivado de v8 merged | Si (carga en frio 9,85 s) |

Datos adicionales de la model card: la version v8 reporta mejoras de +3,75 pp en LiveCodeBench-v6 (Hard 2,0x), +4,17 pp en HardAlgo(24), mejor PPL en WT2-4K y cadenas de herramientas nativas un 21% mas rapidas. La KV cache constante obtiene 46/48 (95,8%) en RULER-MK16 sobre WikiText-2 no repetitivo de 16K-64K.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,0 GB en GPU (pesos MoE cuantizados a 4 bits) mas 11,52 GB de RAM de host para la tabla N-gram.
- GPU recomendadas: RTX 4090, RTX 5090 o A10G (24 GB); el modelo stock en BF16 requiere 70,08 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores.
- Opciones de despliegue: el repo proporciona `run_geofield_q4moe.py` y `geofield_qwen4_runtime.py` sobre transformers>=5.27.0, safetensors, xgrammar, tiktoken y huggingface_hub. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frio declarada de 9,85 s; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cabe en 24 GB | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (stock, bf16) | 55,5B totales / 3B activos | 1M | Apache-2.0 | No (70,08 GB VRAM) | Base sin ajuste RLVR |
| GeoField-v8-Qwen4-35B-A3B (bf16 merged) | 55,5B totales / 3B activos | 1M | Apache-2.0 | No (70,08 GB VRAM) | Mejor PPL y benchmarks que stock, pero no cabe en 24 GB |
| GeoField-Qwen4-35B-A3B-Q4MoE (este repo) | 55,5B totales / 3B activos | 1M | Apache-2.0 | Si (21,0 GB VRAM + 11,52 GB RAM) | Cuantizado a 4 bits; PPL ligeramente peor (6,5833 vs 6,3759) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada el rendimiento respecto a la version BF16: HardAlgo(24) baja de 13/24 a 10/24 y WT2-4K PPL empeora de 6,3759 a 6,5833.
- El recuento de parametros del Hub no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Los datos de benchmarks proceden de la model card del autor y no de una evaluacion independiente.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- El modelo depende de un runtime propio (`geofield_qwen4_runtime.py`) y de un esquema de memoria N-gram en CPU; no se documenta compatibilidad con servidores de inferencia estandar como vLLM o TGI.
- Riesgo de alucinacion: no se documenta; como modelo generativo de texto, aplica el riesgo habitual.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo base Qwen4 puede tener sus propios terminos que conviene revisar.
- El tag de pipeline incluye `image-text-to-text`, pero la model card no detalla capacidades multimodales; no asumir vision sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-Q4MoE
- Adaptadores BF16: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v8-Adapters
- Repositorio GitHub: https://github.com/LA-Rich/GeoField (release v1.0.0: https://github.com/LA-Rich/GeoField/releases/tag/v1.0.0)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
