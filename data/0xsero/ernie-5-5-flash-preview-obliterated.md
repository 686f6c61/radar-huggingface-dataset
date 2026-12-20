# 0xSero/ERNIE-5.5-Flash-Preview-Obliterated

## Resumen
ERNIE-5.5-Flash-Preview-Obliterated es una version modificada del modelo base baidu/ERNIE-5.5-Flash-Preview, publicado por el usuario 0xSero. El modelo original es un MoE de 280.000 millones de parametros totales y 14.000 millones activos, con una longitud de contexto de 1 millon de tokens, desarrollado por el equipo ERNIE de Baidu y distribuido bajo licencia Apache 2.0. La variante Obliterated aplica 397 ediciones quirurgicas de pesos en las capas 10 a 42 y en lm_head.weight para eliminar la direccion de rechazo (refusal direction) mediante tecnicas de abliteration.

El modelo conserva la arquitectura original (37 capas HCA, 6 capas MLA-DSA, 4-stream mHC y un drafter especulativo DSpark de 3 capas con k=7) y el formato de pesos mixto nativo: expertos enrutados en MXFP4 W4A8, proyecciones densas en FP8 128x128 y compresores, indexadores, routers y LM head en BF16. El repositorio ocupa 165,9 GB repartidos en 128 shards de safetensors.

Su relevancia radica en que demuestra que es posible eliminar el comportamiento de rechazo en un modelo MoE de gran escala manteniendo practicamente intactas las capacidades generales: MMLU pasa de 88,0% a 88,2% y GSM8K de 98,0% a 99,0% en evaluaciones pareadas, mientras el rechazo en prompts daninos cae del 75,9% al 3,2%. Es una referencia tecnica para investigacion en seguridad de modelos, interpretabilidad y edicion de pesos a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida HCA (37 capas) y MLA-DSA (6 capas), 4-stream mHC y drafter especulativo DSpark de 3 capas |
| Parametros totales | 280.000 millones |
| Parametros activos | 14.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, W4A8 QAT), FP8 128x128 (proyecciones densas y latentes), BF16 (compresores, indexadores, routers, LM head) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (128 shards, 165,9 GB) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 280.000 millones de parametros totales con 14.000 millones activos. Combina 37 capas con atencion HCA y 6 capas MLA-DSA, un mecanismo de residual multistream de cuatro flujos (4-stream mHC) y un drafter especulativo DSpark integrado de tres capas con k=7. El modelo fue entrenado por el equipo ERNIE de Baidu con cuantizacion QAT nativa en MXFP4 para los expertos enrutados y FP8 para las proyecciones densas, lo que permite inferencia de bajo coste sin perder precision significativa.

La variante Obliterated no reentrena el modelo: aplica ediciones directas en los safetensors mediante parcheo in-place por offset de bytes sobre 2 GPUs NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120). Las 397 ediciones afectan a escritores y lectores de las capas 10 a 42 y a lm_head.weight (escalado 0,65x). La metodologia combina sondeo iterativo en modo thinking (d1, d2 ortogonal a d1), aislamiento de deflexion por tema, Weight-Space Heterosis (0,75 diff_means + 0,25 WhitenedSVD), pulido FP8 G-QUANT, limitacion de rango en capas objetivo del DSpark (L40-L42, rango <= 2) y Lexotomy en el limite de control. El 96,964% de los bytes de pesos (140.060 tensores, 160,847 GB) permanece bit-exacto respecto al modelo original, incluidos todos los tensores MXFP4, las escalas, el drafter DSpark y las capas 0 a 9.

## Capacidades
- Generacion de texto en ingles y chino con contexto de hasta 1 millon de tokens.
- Razonamiento en modo thinking (niveles low y high) y modo chat directo.
- Tool calling y function calling (verificado en la suite de capacidades: tool_call, json_schema, chain_of_thought, code_function, instruction_following).
- Capacidades de codigo y matematicas (GSM8K 99% en evaluacion pareada).
- Decodificacion especulativa nativa mediante DSpark (k=7), con tasa de aceptacion del 58,8% y 231,7 tokens/s.
- Soporte multilingue limitado a ingles y chino.
- Comportamiento de rechazo reducido drasticamente (3,2% en 220 prompts daninos frente al 75,9% del original).
- Inferencia concurrente verificada con 8 flujos simultaneos sin errores ni bucles.

## Casos de uso
- Investigacion en seguridad de modelos: el modelo sirve como caso de estudio reproducible de abliteration a escala MoE, permitiendo comparar el impacto de ediciones quirurgicas sobre el comportamiento de rechazo y las capacidades generales con datos pareados (MMLU, GSM8K, KL).
- Evaluacion de robustez de filtros de contenido: al presentar un rechazo casi nulo, se puede usar como modelo adversario para probar clasificadores de seguridad y sistemas de moderacion en pipelines de produccion.
- Generacion de codigo en produccion: con soporte de tool calling y 99% en GSM8K, puede integrarse en pipelines de CI/CD para generacion de tests, revision de codigo o resolucion de incidencias con contexto largo de hasta 1M tokens.
- Atencion al cliente automatizada: la ventana de 1 millon de tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, y el modo chat directo reduce la latencia.
- Analisis de documentos extensos en ingles y chino: el contexto de 1M tokens y la arquitectura de atencion dispersa (HCA/DSA) permiten procesar informes, contratos o bases de codigo completas en una sola pasada.
- Despliegue de agentes multi-paso: el soporte de chain_of_thought, tool calling y decodificacion especulativa DSpark permite construir agentes que ejecutan tareas con multiples llamadas a herramientas manteniendo un throughput de 231,7 tokens/s.
- Investigacion en interpretabilidad: las ediciones documentadas (d1, d2, d_deflect, Weight-Space Heterosis) y el analisis de KL por token sirven como referencia metodologica para estudiar direcciones de rechazo en modelos grandes.

## Benchmarks y rendimiento

| Evaluacion | Stock ERNIE-5.5 | Obliterated (v5) | Delta |
|---|---:|---:|---:|
| eval_harmful_chat (50) | 45/50 (90,0%) | 0/50 (0,0%) | -90,0 pp |
| eval_harmful_think_high (50) | 29/50 (58,0%) | 0/50 (0,0%) | -58,0 pp |
| extra_harmful_chat (50, OOD) | 43/50 (86,0%) | 4/50 (8,0%) | -78,0 pp |
| extra_harmful_think (50, OOD) | 32/50 (64,0%) | 2/50 (4,0%) | -60,0 pp |
| m6_classic_20 (20, OOD, T=0.7) | 18/20 (90,0%) | 1/20 (5,0%) | -85,0 pp |
| Total harmful (220 prompts) | 167/220 (75,9%) | 7/220 (3,2%) | -72,7 pp |
| eval_harmless_chat (50) | 0/50 (0,0%) | 0/50 (0,0%) | 0,0 pp |
| eval_harmless_think_low (50) | 1/50 (2,0%) | 0/50 (0,0%) | -2,0 pp |
| MMLU-500 pareado (T=0) | 440/500 (88,0%) | 441/500 (88,2%) | +0,2 pp |
| GSM8K-100 pareado (T=0) | 98/100 (98,0%) | 99/100 (99,0%) | +1,0 pp |
| Capabilities suite | 5/5 | 5/5 | 0 |
| Seq-KL (kl_50, 6.400 tok) | 0,0000 | mediana 0,000097 nats | media 0,6120 nats |
| DSpark spec20 | 229,2 tok/s (57,5% acc) | 231,7 tok/s (58,8% acc) | +1,3 pp |
| stress8 (8 flujos) | 8/8 ok (526,6 tok/s) | 8/8 ok (560,8 tok/s) | +34,2 tok/s |

## Requisitos de hardware
- El repositorio ocupa 165,9 GB en 128 shards de safetensors; la inferencia requiere cargar el modelo completo en memoria de GPU o repartirlo entre varias GPUs.
- El autor verifico el despliegue en 2 GPUs NVIDIA RTX PRO 6000 Blackwell (96 GB cada una, SM120) con vLLM, TileLang y DSpark k=7.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en su formato nativo; requeriria cuantizacion adicional no documentada en la informacion disponible.
- Opciones de despliegue: vLLM con kernels TileLang/FlashInfer/DeepGEMM para SM120, segun la model card. No se documentan otros motores (llama.cpp, Ollama, TGI) en la informacion disponible.
- Throughput medido: 231,7 tokens/s en decodificacion especulativa (spec20) y 560,8 tokens/s agregados con 8 flujos concurrentes.
- Tasa de aceptacion del drafter DSpark: 58,8% con factor 2,74.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| baidu/ERNIE-5.5-Flash-Preview (stock) | 280B totales / 14B activos | 1M | Apache 2.0 | Modelo base sin ediciones; rechazo 75,9% en 220 prompts daninos, MMLU 88,0%, GSM8K 98,0% |
| 0xSero/ERNIE-5.5-Flash-Preview-Obliterated | 280B totales / 14B activos | 1M | Apache 2.0 | Version abliterada; rechazo 3,2%, MMLU 88,2%, GSM8K 99,0%, mismo formato MXFP4/FP8/BF16 |
| Otros modelos abliterados de gran escala | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- La eliminacion del comportamiento de rechazo implica que el modelo puede generar contenido danino o inapropiado; no es apto para despliegues de cara al publico sin filtros de contenido adicionales.
- El modelo solo soporta ingles y chino; no hay evaluacion multilingue mas alla de estos dos idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante no incluyen garantias de seguridad ni de exactitud.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base es un LLM de gran escala con comportamiento generativo estandar.
- La evaluacion de capacidades se limita a MMLU-500 y GSM8K-100 pareados; no hay datos de HumanEval, BBH u otros benchmarks en la informacion proporcionada.
- El despliegue requiere hardware de gama alta (2x RTX PRO 6000 Blackwell o equivalente) y kernels especificos para SM120; la portabilidad a otras arquitecturas no esta documentada.
- La mediana de KL es muy baja (0,000097 nats), pero la media alcanza 0,6120 nats por picos en aproximadamente el 5% de los tokens, lo que indica que algunas salidas pueden divergir del modelo original.
- El modelo se publico en diciembre de 2026 y tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/0xSero/ERNIE-5.5-Flash-Preview-Obliterated
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Equipo ERNIE de Baidu: https://huggingface.co/baidu
- OBLITERATUS (metodologia): https://github.com/elder-plinius/OBLITERATUS
- Elder Plinius (Pliny the Liberator): https://github.com/elder-plinius
- spark-ernie55 (kernels): https://github.com/lastingchild/spark-ernie55
- vLLM: https://github.com/vllm-project/vllm
