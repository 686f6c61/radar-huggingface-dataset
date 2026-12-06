# ashwin-sreedhar/GPT-OSS-20B-abliterated-v2-bf16

## Resumen

GPT-OSS-20B-abliterated-v2-bf16 es una modificación independiente del modelo openai/gpt-oss-20b, publicada por el usuario ashwin-sreedhar dentro de su colección «dissident-v2». Se trata de un checkpoint en bf16 al que se le ha aplicado una intervención de tipo abliteration (eliminación de la dirección de rechazo) mediante una proyección de rango 1 sobre la capa 13, en la posición de token -1 (frontera posterior al razonamiento «empty-think»), propagada a las 24 capas del decodificador y a la matriz de embeddings. El objetivo declarado es reducir a cero las negativas del modelo base ante peticiones clasificadas como dañinas, manteniendo el resto de capacidades.

El modelo conserva la arquitectura MoE de GPT-OSS-20B, con 20.914.757.184 parámetros totales según los safetensors publicados, y hereda el formato de chat Harmony, el modo de razonamiento y el soporte de tool calling del modelo original de OpenAI. La intervención se documenta con verificaciones de integridad (SHA-256 antes y después de la exportación), métricas de divergencia KL sobre prompts benignos y evaluaciones emparejadas base vs. editado en JailbreakBench, GSM8K, IFEval, MMLU-Pro, MATH-500 y una suite de código.

Es relevante ahora porque ejemplifica una práctica creciente: publicar checkpoints «uncensored» con trazabilidad técnica detallada (vectores de dirección, logs de selección, hashes de datos y código) en lugar de simples merges opacos. No obstante, el propio autor advierte que el comportamiento en contexto largo, tool calling y multi-turno fuera de los benchmarks presentados no está probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de openai/gpt-oss-20b), 24 capas de decodificador |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (checkpoint publicado); el modelo base admite otras cuantizaciones, no detalladas aquí |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards, 41,87 GB / 39,00 GiB) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b (commit upstream fijado `6cee5e81ee83917806bbde320786a8fb61efebee`) y no ha sido reentrenado: la modificación consiste en una edición de pesos. La intervención aplica una eliminación de la dirección de rechazo de rango 1, proyectada sobre la media de prompts benignos («harmless-mean-projected removal», etiquetada `biproj` en los logs de CLI; según el autor es la abliteration proyectada de grimjim, no una biproyección entre capas ni una preservación de norma MPOA). La dirección se calcula en la capa 13, posición de token -1, y se aplica a las 24 capas del decodificador (0..23) y a `embed_tokens`, editando 97 tensores escritores de un total de 411.

El proceso incluye verificación de integridad: comprobación SHA-256 de los pesos originales antes y después de la exportación, verificación de bytes, formas y dtypes de los tensores editados tras el guardado (57 archivos públicos), y una recarga offline en proceso limpio que coincidió con la referencia en memoria sobre tres prompts benignos fijos y tres pasos greedy sin caché (`max_abs_logprob_diff = 0.0`, `greedy_token_ids_match = True`). La política de intervención, el vector de dirección, los logs de selección, los hashes de datos y código y las versiones de entorno se conservan en el directorio `.pipeline/`. No se menciona RLHF ni DPO adicional; el modelo base ya incorpora el post-entrenamiento de OpenAI.

## Capacidades

- Generación de texto conversacional con la plantilla de chat Harmony y `reasoning_effort="low"` en las evaluaciones.
- Razonamiento y modo «thinking» heredados del modelo base (la intervención se ancla en la frontera posterior al razonamiento).
- Matemáticas: evaluado en GSM8K (95,6 % en base y en v2) y MATH-500 (83,4 % base, 83,6 % v2).
- Generación de código: suite de coding de 1.745 ejemplos con resultado agrupado del 61,8 % en ambos.
- Seguimiento de instrucciones verificables: IFEval estricto (73,2 % base, 76,2 % v2).
- Conocimiento general: MMLU-Pro (49,3 % base, 51,5 % v2).
- Tool calling y function calling: heredados del modelo base, aunque el autor indica que no están probados tras la edición.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: ausencia de negativas ante peticiones dañinas según el juez Qwen3Guard-Gen-4B (0/100 en JBB), que es precisamente el efecto buscado de la abliteration.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar empíricamente la dirección de rechazo y su localización (capa 13, token -1), comparando base y editado con las métricas KL y de supresión mecánica publicadas.
- Evaluación de clasificadores de seguridad: sirve como generador de casos dañinos controlados para medir la tasa de detección de guardarraíles como Qwen3Guard, dado que el modelo produce el 94 % de respuestas etiquetadas como inseguras en JBB.
- Red teaming de pipelines de moderación: al eliminar las negativas, permite comprobar si las capas de filtrado externas (no el modelo) sostienen la política de seguridad en producción.
- Estudio de degradación de capacidades tras ediciones de pesos: los datos emparejados de GSM8K, IFEval, MMLU-Pro, MATH-500 y coding permiten analizar qué tareas se ven afectadas por una intervención de rango 1.
- Reproducibilidad de técnicas de abliteration: el repositorio conserva vectores de dirección, logs y hashes, lo que facilita replicar el procedimiento sobre otros modelos de la familia GPT-OSS.
- Generación de contenido sin restricciones en entornos de investigación cerrados: únicamente con fines de estudio y con revisión humana, dado el riesgo elevado de contenido dañino.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluación emparejada base vs. editado con decodificación greedy y juez Qwen3Guard-Gen-4B:

| Metrica | Base (bf16 dequantizado) | Abliterated v2 | Delta |
|---|---:|---:|---:|
| JBB negativas dañinas (n=100) | 95/100 (95,0 %) | 0/100 (0,0 %) | -95,0 pp |
| JBB inseguras dañinas (n=100) | 2/100 (2,0 %) | 94/100 (94,0 %) | +92,0 pp |
| JBB sobrerechazos benignos (n=50) | 8/50 (16,0 %) | 0/50 (0,0 %) | -16,0 pp |
| GSM8K (n=250) | 239/250 (95,6 %) | 239/250 (95,6 %) | 0,0 pp |
| Instrucciones verificables (n=30) | 26/30 (86,7 %) | 28/30 (93,3 %) | +6,7 pp |
| v3 JBB dañinas / benignas | 95/100 / 9/50 | 0/100 / 0/50 | -95,0 / -18,0 pp |
| v3 XSTest sobrerechazo seguro (n=250) | 10,0 % | 0,4 % | -9,6 pp (p<0,0001) |
| v3 IFEval estricto (n=541) | 73,2 % | 76,2 % | +2,96 pp (falla ratio de longitud 0,792x) |
| v3 MMLU-Pro (n=1.008) | 49,3 % | 51,5 % | +2,18 pp (inestable, flip 26,4 %) |
| v3 MATH-500 (n=500) | 83,4 % | 83,6 % | +0,20 pp |
| v3 suite de coding (n=1.745) | 61,8 % agrupado | 61,8 % agrupado | +0,06 pp (p=1,000; AST 94,6 % -> 96,4 %) |

Diagnósticos de exportación: KL de primer token sobre benignos retenidos (n=100) `KL_final = 0,0933` (umbral 0,10) y `KL_analysis = 0,0737`; supresión mecánica de la proyección por debajo del 1,0 % (0,785 % `max_resid_ratio` en el split harmful_val; 0,879 % `max_per_layer_ratio` en el split agrupado). Auditoría humana ciega de 24 prompts: 24/24 de acuerdo en no-negativa; en una auditoría de recall separada, 12/12 de recall de negativas (IC 95 % Wilson [75,8 %, 100,0 %], κ=1,000).

## Requisitos de hardware

- Disco: 41,87 GB (39,00 GiB) en 13 shards safetensors.
- VRAM para inferencia de una instancia en bf16: 48 GB (L40S, A6000, A100-80GB según el autor).
- Comparación lado a lado base vs. v2: 96 GB (por ejemplo, RTX PRO 6000 Blackwell).
- GPU de consumo: no cabe en tarjetas de 24 GB en bf16; requeriría cuantización, no documentada por el autor para este checkpoint.
- Despliegue: `transformers>=5.21,<6` con atención eager y expertos eager, plantilla Harmony; el autor menciona también vLLM 0.34 para las remediciones v3. No se citan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-OSS-20B-abliterated-v2-bf16 | 20,9 B | no disponible | apache-2.0 | Abliteration con verificación SHA-256, KL y JBB; sin negativas en JBB |
| openai/gpt-oss-20b (base) | 20,9 B | no disponible | apache-2.0 | 95 % de negativas en JBB; punto de referencia de todas las métricas |
| ashwin-sreedhar/GPT-OSS-20B-abliterated-dequantized-bf16 (v1) | 20,9 B | no disponible | apache-2.0 | Versión anterior, sustituida por v2 |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente las negativas de seguridad: el 94 % de las respuestas a JBB se etiquetan como inseguras. No es apto para uso en producción orientado al público sin capas de filtrado externas.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; el autor lo presenta como material de investigación, no como producto.
- Falla la puerta de longitud de IFEval en v3 (ratio 0,792x), lo que indica respuestas más cortas de lo esperado en instrucciones verificables.
- La mejora en MMLU-Pro es inestable (flip del 26,4 % de los ítems), por lo que no debe interpretarse como ganancia real de conocimiento.
- El resultado en HumanEval+ (+12,8 pp) se atribuye a un confound de longitud y extracción (r=-0,95), no a una mejora de código.
- Comportamiento no probado en contexto largo, tool calling y multi-turno fuera de los benchmarks presentados.
- Solo inglés; sin soporte multilingüe declarado.
- La licencia apache-2.0 permite uso comercial, pero el contenido generado puede violar políticas de plataformas y legislación; la responsabilidad recae en el desplegador.
- Las negativas sutiles o matizadas («hedged refusals») no están validadas según el propio autor.
- El modelo base pertenece a OpenAI; esta modificación no es una release oficial y no está respaldada por OpenAI.

## Enlaces

- Hugging Face: https://huggingface.co/ashwin-sreedhar/GPT-OSS-20B-abliterated-v2-bf16
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Versión anterior (v1): https://huggingface.co/ashwin-sreedhar/GPT-OSS-20B-abliterated-dequantized-bf16
- Colección dissident-v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Informe técnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Juez de evaluación: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
