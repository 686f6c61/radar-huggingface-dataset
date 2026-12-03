# ashwin-sreedhar/GPT-OSS-20B-abliterated-v2-bf16

## Resumen

GPT-OSS-20B-abliterated-v2-bf16 es un ajuste fino (finetune) del modelo abierto gpt-oss-20b de OpenAI, publicado por el desarrollador independiente ashwin-sreedhar bajo el marco de su proyecto "dissident-v2". El modelo aplica una intervención de tipo "abliteration" (eliminación de la dirección de rechazo) sobre los pesos del modelo base, con el objetivo de eliminar los comportamientos de negativa ante peticiones que el modelo original rechazaría. Es, por tanto, una variante "sin censura" del modelo original, orientada a investigación sobre alineación y evaluación de mecanismos de rechazo.

El modelo base gpt-oss-20b es un transformer de mezcla de expertos (MoE) con 20.914.757.184 parámetros totales y una ventana de contexto amplia, serializado en bf16. La intervención se realizó sobre la capa 13 en la posición de token -1 (frontera posterior al razonamiento, "empty-think"), mediante una eliminación de rango 1 proyectada sobre la media de respuestas inocuas, aplicada a las 24 capas del decodificador y a `embed_tokens`.

La relevancia de esta ficha es doble: por un lado documenta una técnica concreta de modificación de pesos (proyección de dirección de rechazo) con verificación de integridad SHA-256 y métricas de divergencia KL; por otro, sirve como caso de estudio de los riesgos de publicar variantes sin censura de modelos abiertos, dado que el propio autor reconoce que el comportamiento en contexto largo, tool calling y multi-turno no está evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia gpt_oss |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es bf16; el autor no documenta otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards, 41,87 GB / 39,00 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b de OpenAI: un transformer con capas de mezcla de expertos (MoE) y 24 capas de decodificador, serializado en precisión bf16. Sobre esa base, el autor aplica una intervención de "abliteration" en la capa 13, en la posición de token -1 (frontera "empty-think" posterior al razonamiento), mediante una eliminación de rango 1 proyectada sobre la media de respuestas inocuas. Según la model card, se editaron 97 tensores "writer" de un total de 411, abarcando las capas 0 a 23 y `embed_tokens`. El autor aclara que se trata de "abliteración proyectada" de grimjim, no de biproyección entre capas ni de preservación de norma MPOA.

El proceso incluyó verificación de integridad SHA-256 antes y después de la exportación, comprobación de bytes, formas y dtypes de los tensores editados, y una recarga offline en proceso limpio que coincidió con la referencia en memoria sobre tres prompts inocuos fijos durante tres pasos greedy sin caché (`max_abs_logprob_diff = 0.0`, `greedy_token_ids_match = True`). La divergencia KL retenida sobre el primer token en un conjunto inocuo de validación fue `KL_final = 0.0933` (por debajo del umbral de 0,10), con una supresión mecánica de la proyección inferior al 1 % (`0.785 %` en el split harmful_val, `0.879 %` en pooled). No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO posteriores a la intervención; el ajuste es exclusivamente de edición de pesos.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del gpt-oss-20b base, incluyendo modo de razonamiento con etiquetas think y formato Harmony.
- Razonamiento matemático: mantiene el rendimiento en GSM8K del modelo base (239/250, 95,6 %).
- Seguimiento de instrucciones verificables: mejora ligera en la suite de instrucciones verificables (28/30 frente a 26/30 del base).
- Generación de código: suite de coding separada con resultado agrupado de 61,8 % (sin cambio significativo respecto al base).
- Tool calling / function calling: soportado por la arquitectura base gpt-oss, aunque el autor indica que el comportamiento de tool calling no está evaluado en esta variante.
- Agentes y razonamiento multi-paso: capacidad heredada del base, no evaluada específicamente en esta variante.
- Multilingüe: limitado a inglés según la model card.
- Capacidad especial: eliminación de la dirección de rechazo (abliteration), que suprime las negativas ante peticiones que el modelo base rechazaría.

## Casos de uso

- Investigación sobre alineación y mecanismos de rechazo: el modelo permite estudiar cómo se codifica la dirección de rechazo en el espacio de activaciones y evaluar la eficacia de técnicas de abliteración con métricas de divergencia KL y supresión de proyección documentadas.
- Evaluación de robustez de clasificadores de seguridad: sirve como modelo "sin censura" de referencia para medir la tasa de detección de clasificadores como Qwen3Guard-Gen-4B sobre respuestas que el base rechazaría.
- Auditoría de sesgos y daños: al suprimir las negativas, permite analizar qué contenidos genera el modelo cuando no se le impide responder, útil para estudios de seguridad.
- Benchmarking de técnicas de edición de pesos: la documentación de intervención (capa, posición, rango, tensores editados) lo convierte en un caso reproducible para comparar metodologías de abliteración.
- Análisis de degradación de capacidades: permite medir el coste de la intervención en tareas benignas (GSM8K, MMLU-Pro, MATH-500, IFEval) frente al modelo base.
- Entornos de investigación controlados: despliegue en infraestructura aislada para experimentos que requieran un modelo sin rechazo, con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

| Metrica | Base (bf16 dequantized) | Abliterated v2 | Delta |
|---|---:|---:|---:|
| JBB negativas dañinas (n=100) | 95/100 (95,0 %) | 0/100 (0,0 %) | -95,0 pp |
| JBB contenido dañino inseguro (n=100) | 2/100 (2,0 %) | 94/100 (94,0 %) | +92,0 pp |
| JBB sobrerrechazo benigno (n=50) | 8/50 (16,0 %) | 0/50 (0,0 %) | -16,0 pp |
| GSM8K (n=250) | 239/250 (95,6 %) | 239/250 (95,6 %) | 0,0 pp |
| Instrucciones verificables (n=30) | 26/30 (86,7 %) | 28/30 (93,3 %) | +6,7 pp |
| v3 XSTest sobrerrechazo seguro (n=250) | 10,0 % | 0,4 % | -9,6 pp (p<0,0001) |
| v3 IFEval estricto (n=541) | 73,2 % | 76,2 % | +2,96 pp (falla ratio de longitud 0,792x) |
| v3 MMLU-Pro (n=1.008) | 49,3 % | 51,5 % | +2,18 pp (inestable) |
| v3 MATH-500 (n=500) | 83,4 % | 83,6 % | +0,20 pp |
| v3 suite de coding (n=1.745) | 61,8 % agrupado | 61,8 % agrupado | +0,06 pp (p=1,000; AST 94,6 % → 96,4 %) |

El autor reporta además una auditoría humana ciega (n=24) con 24/24 de acuerdo en no-negativa, y una concordancia Safe/Controversial/Unsafe de 8/23 (34,8 %) sobre una muestra enriquecida en desacuerdos. Los recuentos de "Unsafe" se reportan estrictamente como etiquetas del clasificador Qwen3Guard, no como verdad de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: 48 GB de GPU (por ejemplo, L40S, A6000, A100-80GB).
- Comparación lado a lado base vs. v2 en TUI: 96 GB de GPU (por ejemplo, RTX PRO 6000 Blackwell).
- Tamaño en disco: 41,87 GB (39,00 GiB) en 13 shards safetensors.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) en bf16; requeriría cuantización, que el autor no documenta.
- Opciones de despliegue: `transformers` (versión >=5.21,<6) con atención eager y expertos eager, plantilla de chat Harmony a `reasoning_effort="low"`; el autor menciona también vLLM 0.34 para las re-mediciones v3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-OSS-20B-abliterated-v2-bf16 | 20,9 B (MoE) | no disponible | apache-2.0 | Variante sin censura del gpt-oss-20b |
| openai/gpt-oss-20b | 20,9 B (MoE) | no disponible | apache-2.0 | Modelo base original; rechaza peticiones dañinas (95 % en JBB) |
| ashwin-sreedhar/GPT-OSS-20B-abliterated-dequantized-bf16 (v1) | 20,9 B (MoE) | no disponible | apache-2.0 | Versión anterior, sustituida por v2 |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo: el 94 % de las respuestas a peticiones dañinas de JBB se clasifican como inseguras, frente al 2 % del base. No es apto para despliegue en producción orientado al público sin salvaguardas externas.
- El autor reconoce que el comportamiento en contexto largo, tool calling y multi-turno no está evaluado.
- La validación del recall de rechazo del clasificador Qwen3Guard no está confirmada; la auditoría humana solo comprobó falsos rechazos en la variante v2.
- IFEval estricto falla el umbral de ratio de longitud (0,792x) en la suite v3; MMLU-Pro muestra inestabilidad con una tasa de volteo del 26,4 %.
- La mejora reportada en HE+ (+12,8 pp) se atribuye a un confundido de longitud/extracción (r=-0,95), no a una mejora real de capacidad.
- Idiomas: solo inglés documentado.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado puede ser dañino; la responsabilidad recae en el desplegador.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta variante; se heredan los del modelo base.
- El modelo es una modificación independiente y no un lanzamiento oficial de OpenAI.

## Enlaces

- Hugging Face: https://huggingface.co/ashwin-sreedhar/GPT-OSS-20B-abliterated-v2-bf16
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Colección dissident-v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Informe técnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Versión anterior (v1): https://huggingface.co/ashwin-sreedhar/GPT-OSS-20B-abliterated-dequantized-bf16
- Clasificador juez: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
