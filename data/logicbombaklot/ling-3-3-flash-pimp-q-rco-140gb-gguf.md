# LogicBombaklot/Ling-3.3-Flash-PIMP-Q-RCO-140GB-GGUF

## Resumen
Ling-3.3-Flash-PIMP-Q-RCO-140GB-GGUF es una cuantización GGUF del modelo Ling-3.3-flash de inclusionAI, publicada por LogicBombaklot. El modelo original es un MoE híbrido de 563,9B parámetros totales (25B activos) con arquitectura que combina capas de atención lineal KDA y capas de atención completa CSA/MLA, con un contexto nativo de 1M tokens y soporte para decoding especulativo mediante el draft model DSpark.

La aportación principal de esta release es la compresión del checkpoint oficial FP8 (~566,5 GB) hasta 139,85 GB (1,98 bpw), manteniendo intactos los 512 expertos enrutados. Incluye además una calibración de eficiencia de razonamiento (GEPA-WSP v4.3) fusionada directamente en los pesos, sin LoRA externa, que reduce los tokens de pensamiento un 52,4% y elimina truncamientos en las pruebas publicadas.

Es relevante porque permite ejecutar un modelo de clase 560B con contexto de 1M tokens en un entorno con 192 GB de memoria unificada, usando llama.cpp y con el chat template incrustado, lo que simplifica el despliegue en producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido KDA (atención lineal) + CSA/MLA (atención completa), 72 capas, ratio 7:1; 4 capas FFN densas (blk.0-3); 68 capas MoE con 512 expertos (8 activos + 1 compartido) |
| Parametros totales | 563.946.483.520 (~564B; 564,5B total, 564,0B backbone de texto) |
| Parametros activos | ~25B |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | GGUF 1,98 bpw (PIMP-Q-RCO); cuantizaciones mixtas con KV cache f16; draft model DSpark en Q8_0 (6,37 GiB) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards, 139,85 GB / 130,24 GiB) |

## Arquitectura y entrenamiento
El modelo base es un MoE híbrido de 72 capas que alterna 63 capas de atención lineal KDA (Kimi Delta Attention) con 9 capas de atención completa CSA/MLA en proporción 7:1. Las primeras 4 capas (blk.0-3) son FFN densas y las 68 restantes son capas MoE con 512 expertos enrutados en grupos, activando 8 expertos más 1 experto compartido por token. Esta configuración híbrida permite gestionar un contexto nativo de 1M tokens con un coste de memoria KV cache manejable.

La release es una cuantización post-entrenamiento que comprime el checkpoint oficial FP8 (F8_E4M3 + BF16, ~566,5 GB) un factor de 4,05× sin eliminar ningún experto (los 547,61B parámetros de expertos se mantienen). Sobre los pesos cuantizados se fusionó una calibración de razonamiento (WSP / GEPA-WSP / Concept-Country) que actúa sobre la eficiencia de los tokens de pensamiento, con etiquetas think integradas y paridad exacta cuando se desactiva el modo razonamiento. Se incluye opcionalmente el draft model DSpark de 6,43B parámetros en Q8_0 para decodificación especulativa de bloques de 5 tokens. Los datos de entrenamiento del modelo original (composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto en inglés y chino con razonamiento explícito mediante etiquetas think.
- Razonamiento multi-paso y resolución de tareas técnicas complejas con calibración de eficiencia de pensamiento.
- Contexto largo nativo de 1M tokens sin pérdida de ventana.
- Decodificación especulativa mediante el draft model DSpark (bloques de 5 tokens), con aceleración medida de hasta 26,7-37,7 tok/s.
- Chat template Jinja oficial incrustado en el GGUF, sin sidecars externos.
- Compatibilidad con llama.cpp y endpoints compatibles (pipeline text-generation).
- Modo de razonamiento conmutable: paridad exacta con el comportamiento no-thinking cuando enable_thinking es false.
- Capacidades de tool calling / function calling y agentes: no disponible (no se mencionan en la información).

## Casos de uso
- Procesamiento de documentos extensos: el contexto nativo de 1M tokens permite analizar libros técnicos completos, expedientes legales o bases de código sin fragmentación, manteniendo la coherencia global en tareas de resumen y extracción.
- Razonamiento técnico con presupuesto controlado: la calibración GEPA-WSP reduce los tokens de pensamiento un 52,4% y evita truncamientos, lo que permite usar el modelo en pipelines de resolución de problemas con límites estrictos de tiempo por tarea.
- Despliegue en servidores con 192 GB de memoria unificada: al ocupar 139,85 GB los pesos, 6,37 GiB el draft model y quedar margen para la KV cache f16 de 1M tokens, es adecuado para entornos Apple Silicon de gama alta o nodos con memoria unificada grande.
- Investigación en eficiencia de cuantización: los datos de retención de perplejidad (97,15%) y acuerdo top-5 (97,42%) frente al teacher FP8 permiten usar esta release como referencia reproducible en estudios de compresión.
- Análisis de código y prosa técnica multilingüe: el modelo está validado en un split técnico de prosa y código, por lo que resulta adecuado para tareas de revisión de código, generación de documentación y traducción técnica inglés-chino.
- Evaluación de modelos con razonamiento conmutable: la paridad exacta entre modo thinking y no-thinking permite A/B testing de comportamiento y latencia sin cambiar de checkpoint.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). Los únicos datos medidos disponibles son los de fidelidad frente al teacher y las evaluaciones de calibración del razonamiento:

| Metrica | Official FP8 | PIMP-Q-RCO (140GB) |
|---|---|---|
| Acuerdo Top-5 held-out | 100,0% (teacher) | 97,42% (KL = 0,2275 nats/tok) |
| Acuerdo Top-1 argmax | 100,0% (teacher) | 82,82% |
| Perplejidad val disjoint (16×512) | 4,6831 | 4,8204 (+0,137 / +2,93%; 97,15% retención) |
| Compresión vs. FP8 | 1,00× | 4,05× |
| Huella de memoria | ~566,5 GB (~8,03 bpw) | 139,85 GB (1,98 bpw) |

Evaluación de calibración de razonamiento (12 tareas held-out, cap 8.192 tokens, sampling HF exacto, DSpark Q8_0):

| Arm | Precision held-out (8K) | Truncamientos | Tokens de pensamiento medios | Delta vs. base | Wall medio por tarea |
|---|---|---|---|---|---|
| Base sin refinar + DSpark | 50,0% (6/12) | 6/12 | 6.837,8 | 0,0% | 326,4 s |
| Control sham ortogonal | 41,7% (5/12) | 7/12 | 6.656,1 | -2,7% | 306,5 s |
| Milestone previo (WSP v3) | 91,7% (11/12) | 1/12 | 3.935,5 | -42,4% | 199,2 s |
| PIMP-Q-RCO + GEPA-WSP v4.3 | 100,0% (12/12) | 0/12 | 3.258,2 | -52,4% | 154,4 s |

En contexto completo de 1M tokens (KV cache f16 + DSpark Q8_0), la suite Discovery obtiene 6/6 (100,0%), sin truncamientos ni fugas, con 698,0 tokens de pensamiento medios (-51,0% vs. base) y 32,7 tok/s medios (hasta 37,7 tok/s).

## Requisitos de hardware
- VRAM/memoria necesaria para inferencia: 139,85 GB (130,24 GiB) de pesos; el envelope total recomendado es de 192 GB de memoria unificada, añadiendo la KV cache f16 completa de 1M tokens y el draft model DSpark Q8_0 (6,37 GiB), con ~31 GiB de margen para el sistema (~160,7 GiB en uso).
- GPU recomendadas: configuración de memoria unificada de 192 GB; no se especifican GPUs discretas concretas en la información disponible. Con modelos de 80 GB discretos no cabe en una sola tarjeta.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de consumo convencionales. Requiere un entorno de memoria unificada o múltiples aceleradores.
- Opciones de despliegue: llama.cpp (formato GGUF bailingmoe3), endpoints compatibles con la pipeline text-generation; no se mencionan vLLM, TGI ni Ollama en la información.
- Latencia y throughput estimados: 23,6-26,7 tok/s en la evaluación de 8K con DSpark Q8_0; 32,7-37,7 tok/s en la suite de 1M tokens con el mismo draft model.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.3-Flash (FP8 oficial, inclusionAI) | 563,95B (25B activos) | 1M | 100% (teacher) | MIT (heredada) | F8_E4M3 + BF16 (~566,5 GB) |
| Ling-3.3-Flash PIMP-Q-RCO 140GB (este modelo) | 563,95B (25B activos) | 1M | 97,15% retención PPL; 100% en suite de razonamiento calibrada | MIT | GGUF 1,98 bpw (139,85 GB) |
| GGUF IQ2_XS estimado | 563,95B | 1M | no disponible (estimación analítica) | MIT | GGUF (~172,6 GB) |
| GGUF Q4_K_M estimado | 563,95B | 1M | no disponible (estimación analítica) | MIT | GGUF (~307 GB) |

No se dispone de datos de otros modelos comparables de distinta familia en la información proporcionada.

## Limitaciones y advertencias
- La cuantización a 1,98 bpw conlleva una pérdida medible de fidelidad: el acuerdo top-1 argmax cae al 82,82% y la perplejidad aumenta +0,137 frente al teacher FP8. En tareas sensibles a tokens exactos puede degradarse el rendimiento.
- La calibración de razonamiento GEPA-WSP se evaluó en un conjunto reducido (12 tareas held-out y 6 tareas en contexto completo). Su comportamiento fuera de dominios técnicos no está validado.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano u otras lenguas no está documentado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se reporta una evaluación específica en la información disponible.
- Restricciones de licencia: MIT, por lo que el uso comercial está permitido con atribución; el modelo base también declara licencia MIT.
- El despliegue requiere infraestructura de memoria unificada grande (~192 GB); no cabe en GPUs de consumo convencionales.
- El rendimiento de throughput reportado (23-37 tok/s) depende del uso del draft model DSpark Q8_0 y de llama.cpp con decodificación especulativa; sin él, las cifras serán previsiblemente menores.
- Publicación de terceros (LogicBombaklot): conviene verificar la integridad de los shards y los checksums antes de su uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LogicBombaklot/Ling-3.3-Flash-PIMP-Q-RCO-140GB-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Draft model DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Paper (referencia arXiv:2605.00649): https://arxiv.org/abs/2605.00649
