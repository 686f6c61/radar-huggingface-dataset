# IteraCompute/IteraCoder-9B-v3-FP8

## Resumen
IteraCoder-9B-v3-FP8 es la versión cuantizada en FP8 (bloques de 128x128) de IteraCoder-9B-v3, un modelo afinado por IteraCompute sobre Qwen/Qwen3.5-9B orientado a generación de código, uso de herramientas y conversación multimodal. El modelo base tiene 9.653.104.368 parámetros y el repositorio en FP8 ocupa 12,4 GB, con un ahorro del 35,8 % frente a BF16 y una SQNR de 31,55 dB según la model card. La cuantización busca reducir huella de memoria y facilitar el despliegue en vLLM y SGLang sin perder calidad apreciable.

La relevancia de esta ficha radica en que la propia model card publica benchmarks de terceros que muestran pérdidas de precisión frente a Qwen/Qwen3.5-9B en HumanEval+ (-6,10 pp) y BFCL v3 (-4,92 pp), pero también una reducción del 29,5 % y del 22,6 % en tokens de razonamiento respectivamente. Para quien evalúe modelos de código locales, estos datos permiten sopesar si el ahorro de memoria y de tokens compensa la caída de precisión.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica si MoE o densa); familia qwen3_5 |
| Parametros totales | 9.653.104.368 (pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 blockwise (128x128) sobre el base en BF16; el modelo base se distribuye en BF16 |
| Idiomas soportados | no disponible (no se enumeran idiomas en los metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 12,4 GB; peso FP8 de 11,54 GiB) |

## Arquitectura y entrenamiento
La información disponible indica que IteraCoder-9B-v3 deriva de Qwen/Qwen3.5-9B y que IteraCoder-9B-v3-FP8 es una cuantización blockwise FP8 del anterior, publicada con bloques de 128x128 y un valor de SQNR de 31,55 dB. No se detalla en los datos proporcionados si el modelo base emplea arquitectura densa o MoE, ni la longitud de contexto nativa, ni la composición del dataset de entrenamiento.

La model card del proyecto IteraCompute menciona una pipeline de tres fases "SFT + ORPO + KL-RLVR" para la familia IteraCoder, así como el uso de decodificación con modo thinking (etiquetas think) y una métrica de cierre de la etiqueta de cierre. Las cifras de benchmarks indican que el modelo de esta familia emplea reasoning interno antes de responder, y que esta versión reduce la longitud media de dichos tokens respecto al base. No se especifican detalles adicionales sobre la arquitectura ni sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades
- Generación de código y resolución de problemas de programación: la model card evalúa el modelo con EvalPlus HumanEval y HumanEval+ y lo describe como modelo de coding.
- Uso de herramientas y function calling: evaluado en BFCL v3 (tool-use AST) con resultados cercanos a los del modelo base (82,42 % de precisión), lo que indica soporte para "tool calling" y llamadas estructuradas.
- Razonamiento en modo "thinking": la model card referencia etiquetas think con longitudes medias de cientos de tokens y una tasa de cierre superior al 96 %.
- Multimodalidad de tipo image-text-to-text: el pipeline del Hub es image-text-to-text, aunque la información disponible no desarrolla su alcance (visión y vídeo).
- Conversación multi-turno: etiquetas y descripción conversacional en los metadatos del Hub.
- Compatibilidad con despliegue: soporte declarado para vLLM y SGLang; también se etiqueta como "endpoints_compatible".
- Idiomas: no disponible en los metadatos.
- Capacidades de agente: no se detallan explícitamente en la información proporcionada más allá de las funciones de tool-use.

## Casos de uso
- Migración local de asistente de programación: desplegar el modelo con `vllm serve` para autocompletar o revisar código dentro del IDE, aprovechando su formato FP8 para reducir el consumo de VRAM frente a la versión BF16.
- Integración en pipelines de CI/CD con llamadas a herramientas: usar la compatibilidad con BFCL y tool-use para orquestar scripts que consultan APIs y servicios internos con respuestas estructurales.
- Agentes de automatización de tareas de desarrollo: combinar el modo thinking con la reducción de tokens de razonamiento (-22,6 % en BFCL) para disminuir coste de cómputo y latencia en flujos multi-paso.
- Análisis de imágenes y texto en tareas de soporte técnico: el pipeline image-text-to-text permite procesar capturas o diagramas junto a descripciones textuales, por ejemplo en triaje de incidencias de software.
- Prototipado de aplicaciones conversacionales en local: al caber en el ecosistema vLLM con un único nodo de GPU de clase A100-80GB (evaluado por el autor), es adecuado para demos y pruebas de conversaciones multi-turno.
- Evaluación comparativa de cuantizaciones FP8: el propio autor libera el harness de evaluación EvalPlus y BFCL, por lo que el modelo sirve también como banco de pruebas de pipelines de cuantización FP8 128x128 en entornos de investigación.

## Benchmarks y rendimiento
La model card publica resultados oficiales de terceros con decodificación greedy determinista (do_sample=False, max_new_tokens=4096, vllm_bfloat16 sobre NVIDIA A100-SXM4-80GB, enable_thinking=True):

| Benchmark | Tareas | Qwen/Qwen3.5-9B (base) | IteraCoder-9B-v3 | Delta | Avg. think (base -> cand) | Cierre think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 87,80 % | 81,70 % | -6,10 pp | 690,5t -> 486,9t (-29,5 %) | 97,6 % -> 96,3 % |
| BFCL v3 (Tool-Use AST) | 1240 | 87,34 % | 82,42 % | -4,92 pp | 163,0t -> 126,1t (-22,6 %) | 99,8 % -> 99,7 % |

Otros datos incluidos en la model card:
- HumanEval (base 164): Qwen/Qwen3.5-9B 93,30 % frente a IteraCoder-9B-v3 84,10 % (-9,20 pp).
- Desglose BFCL v3: simple 89,8 % -> 89,0 %; multiple 91,0 % -> 93,5 % (+2,5 pp); parallel 86,0 % -> 84,5 %; parallel_multiple 83,5 % -> 79,0 %; irrelevance 84,6 % -> 63,3 % (-21,2 pp).
- Calidad de la cuantización FP8 frente a BF16: 11,54 GiB totales, -35,8 %, SQNR de 31,55 dB, Pass@1 del 72,22 % (la métrica corresponde a la cuantización y no se especifica en qué benchmark concreto).

No se proporcionan resultados de MMLU, GSM8K ni otros benchmarks generales.

## Requisitos de hardware
- VRAM estimada: el autor indica un peso FP8 de 11,54 GiB; a eso hay que sumar la memoria de activaciones y KV cache, que no cuantifica. La guía proporcionada usa `--gpu-memory-utilization 0.90` y `--dtype bfloat16`.
- GPU recomendadas: NVIDIA A100-SXM4-80GB es la plataforma empleada por el autor para evaluar y servir el modelo con vLLM.
- GPU de consumo: no se confirma compatibilidad con RTX (por ejemplo, RTX 4090 con 24 GB); no hay datos de FP8 en consumer card en el material proporcionado.
- Opciones de despliegue: vLLM (comando explícito en la model card) y SGLang (etiqueta declarada). No se mencionan llama.cpp, Ollama ni TGI para este formato FP8.
- Latencia y throughput: no disponible. Tan solo se indica que el modelo produce menos tokens de razonamiento que el base en los benchmarks (reducción del 29,5 % y del 22,6 %), lo cual sugiere menor tiempo de generación, pero sin cifras de latencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (HumanEval / BFCL) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-9B-v3-FP8 | 9,65 B (FP8) | no disponible | mismo base que IteraCoder-9B-v3: HumanEval+ 81,70 %, BFCL v3 82,42 % | Apache-2.0 | safetensors, FP8, Hugging Face |
| Qwen/Qwen3.5-9B | ~9 B BF16 (no exacto en la info) | no disponible | HumanEval+ 87,80 %, BFCL v3 87,34 % | no disponible | Transformers, Hugging Face |
| IteraCoder-9B-v3 (BF16) | 9,65 B | no disponible | HumanEval+ 81,70 %, BFCL v3 82,42 % | Apache-2.0 | safetensors, BF16, Hugging Face |
| IteraCoder-27B-v4 | no disponible exacto (27 B) | no disponible | no disponible en esta ficha; la model card reporta -61,4 % think y 15,84 GiB GGUF | no disponible | BF16 / FP8 / GGUF |

## Limitaciones y advertencias
- Pérdida de precisión frente al modelo base Qwen3.5-9B en HumanEval+ (-6,10 pp) y BFCL (-4,92 pp), lo que debe valorarse antes de sustituir al base en producción.
- Caída notable en el subconjunto `irrelevance` de BFCL (-21,2 pp), lo que puede traducirse en menor tasa de rechazo de llamadas a herramientas irrelevantes.
- Modo thinking: aunque más corto, sigue generando tokens de razonamiento; si el caso de uso exige respuestas rápidas, conviene medir latencia real.
- Cuantización FP8: requiere hardware con soporte nativo FP8 (A100/H100/L40 y superiores); no hay datos sobre degradación en GPUs sin aceleración FP8.
- Licencia Apache-2.0 del modelo, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia no detallada en la información proporcionada, por lo que conviene verificar sus términos antes de uso comercial.
- Idiomas y sesgos: no se documentan; no puede garantizarse cobertura multilingüe más allá de lo que herede del base.
- Riesgo de alucinación: no se han publicado estudios específicos de alucinación o mecánica de refusal.
- Datos incompletos: no hay información sobre longitud de contexto ni sobre el tipo de arquitectura (densa/MoE), lo que limita la planificación de deployments de largo contexto.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-FP8
- Modelo base afinado: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Portada del modelo: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-FP8/resolve/main/assets/iteracompute-cover.png
- Plataforma IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de la API: https://iteracompute.com/docs.html
- Repositorio del toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio del pipeline IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de skills y MCP: https://github.com/IteraCompute/agent-skills-mcp
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
