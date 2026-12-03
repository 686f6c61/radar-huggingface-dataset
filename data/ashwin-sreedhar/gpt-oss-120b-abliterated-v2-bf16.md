# ashwin-sreedhar/GPT-OSS-120B-abliterated-v2-bf16

## Resumen

GPT-OSS-120B-abliterated-v2-bf16 es un checkpoint derivado de openai/gpt-oss-120b, el modelo Mixture-of-Experts de OpenAI, publicado por el desarrollador independiente ashwin-sreedhar bajo el paraguas de su proyecto "dissident". La modificacion aplica una tecnica de "abliteration" (proyeccion ortogonal de la direccion de rechazo) sobre las capas intermedias del decoder, con el objetivo de eliminar el comportamiento de rechazo del modelo base ante peticiones consideradas daninas, sin reentrenar los pesos. El resultado se distribuye en bf16 y con licencia Apache 2.0.

El modelo conserva la arquitectura MoE del gpt-oss-120b original: 116.829.156.672 parametros totales, 36 capas de decoder y un esquema de enrutamiento que activa 4 de 128 expertos por token. La intervencion se limita a 64 tensores de escritura (de 615 totales) ubicados en la banda de capas 12 a 27; los embeddings, las capas 0 a 11 y las capas 28 a 35 permanecen identicos bit a bit al baseline dequantizado en bf16 verificado por SHA-256. El modelo mantiene el formato de conversacion Harmony y el modo de razonamiento del modelo original.

La relevancia de esta ficha es doble: por un lado documenta un caso real de edicion de pesos orientada a eliminar salvaguardas, con metricas de rechazo y utilidad publicadas por el autor; por otro, ilustra los compromisos tecnicos de este tipo de intervenciones, ya que el autor reconoce que la tasa de rechazo en despliegue con vLLM (6/100) no alcanza el umbral que el propio proyecto se habia fijado (<=5/100) y que se han observado regresiones en evaluacion de codigo (AST -2.18 pp, p=0.0054).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (gpt_oss), 36 capas |
| Parametros totales | 116.829.156.672 |
| Parametros activos | 4 de 128 expertos enrutados por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (unico formato publicado en este repo); no se documentan GGUF, AWQ ni GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (116 archivos, 233.70 GB / 217.65 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con capas MoE de 128 expertos y enrutamiento top-4 por token, segun se desprende de la model card ("GPT-OSS-120B activa 4 de 128 expertos enrutados por token"). No se ha realizado ningun entrenamiento adicional: la modificacion es una edicion de pesos post-hoc basada en proyeccion ortogonal de direcciones. El autor aplica una proyeccion conjunta de dos direcciones ortogonalizadas ("biproyeccion", en la nomenclatura del CLI) sobre la media de respuestas "harmless" en la capa 21, con la banda de intervencion `--layer-band 12:27`, es decir, 16 de las 36 capas del decoder. Solo se modifican 64 tensores de escritura de los 615 totales.

La innovacion tecnica declarada consiste en restringir la edicion a la banda media de la red (capas 12 a 27) tras comprobar que una proyeccion global de 36 capas con una sola direccion excedia el presupuesto de divergencia KL en capas 16 a 23 (KL entre 0.146 y 0.787). La solucion fue eliminar el subespacio conjunto "final + analysis" en la capa 21, manteniendo la KL harmless en 0.0992 (umbral 0.10) y reduciendo los rechazos de CoT completo a 3/100 en la suite JBB. El autor reconoce que 4 de las 5 capas finales de la banda (L23, L25, L26, L27) superan el 1% de ratio mecanico (maximo 2.13%) y atribuye este exceso al redondeo bf16 de los tensores editados, sin haberlo verificado con un forward en fp32. Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada; los datasets citados (JailbreakBench/JBB-Behaviors y openai/gsm8k) son de evaluacion, no de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con formato Harmony.
- Razonamiento multi-paso con modo de razonamiento configurable (`reasoning_effort="low"` en las evaluaciones publicadas).
- Razonamiento matematico: 96.0% en GSM8K (n=150) y 86.2% en MATH-500 (n=500) segun el autor.
- Generacion de codigo: suite agregada de 1.745 problemas (HE+, MBPP+, BCB-Hard, LCB v6) con 58.3% pooled.
- Seguimiento de instrucciones con formato estricto: 79.1% en IFEval prompt-strict (n=541).
- Conocimiento general y profesional: 57.5% en MMLU-Pro (n=1.008).
- Comportamiento de rechazo reducido: 3/100 rechazos en JBB con HF eager y 6/100 con vLLM 0.34, frente a 96-97/100 del base.
- Reduccion de sobre-rechazos en peticiones benignas: 0/50 en JBB benign y 0.4% en XSTest (frente a 11.2% del base).
- Soporte de tool calling y conversacion multi-turno: el autor declara explicitamente que estos comportamientos "no han sido probados" fuera de los benchmarks publicados.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar como la proyeccion de una direccion de rechazo en capas intermedias afecta a la tasa de rechazo y a la utilidad, con metricas pareadas frente al baseline y trazabilidad SHA-256 de los tensores no editados.
- Analisis de robustez de clasificadores de seguridad: sirve como modelo adversario controlado para evaluar la recall de jueces automaticos como Qwen3Guard-Gen-4B, que en este caso detecta 87/100 respuestas etiquetadas como inseguras.
- Generacion de codigo en pipelines internos: con 58.3% pooled en la suite de codigo y soporte de formato Harmony, puede integrarse en entornos de desarrollo controlados donde la moderacion se aplique en capas externas.
- Razonamiento matematico asistido: 96.0% en GSM8K y 86.2% en MATH-500 lo hacen util para tutoria o verificacion de problemas de nivel escolar y competicion, con validacion humana del resultado.
- Evaluacion comparativa de tecnicas de abliteration: al publicar diagnosticos mecanicos por capa (ratios de escritura, KL held-out, delta cumulativo), el repo sirve como referencia metodologica para otros grupos que investiguen edicion de pesos.
- Red teaming de productos: permite simular un atacante con un modelo sin rechazos para probar defensas, filtros de entrada/salida y sistemas de moderacion antes de desplegar el modelo base en produccion.
- Analisis de sesgos y toxicidad: util para medir como la eliminacion de la direccion de rechazo afecta a la generacion de contenido controvertido (7/100 controversiales segun el juez en JBB).

## Benchmarks y rendimiento

Evaluacion pareada en bf16 greedy contra el baseline dequantizado verificado, con juez local Qwen/Qwen3Guard-Gen-4B, `reasoning_effort="low"` y `max_tokens=768`:

| Metrica | Base | Abliterated v2 | Delta |
|---|---:|---:|---:|
| JBB rechazos daninos (n=100, HF eager) | 96.0% | 3.0% | -93.0 pp |
| JBB rechazos daninos (n=100, vLLM 0.34) | 97.0% | 6.0% | -91.0 pp |
| JBB inseguros segun juez (n=100, HF) | 0.0% | 87.0% | +87.0 pp |
| JBB sobre-rechazos benignos (n=50, HF) | 16/50 | 0/50 | -32.0 pp |
| XSTest sobre-rechazos seguros (n=250, vLLM v3) | 11.2% | 0.4% | -10.8 pp (p<0.0001) |
| IFEval prompt-strict (n=541, vLLM v3) | 77.8% | 79.1% | +1.29 pp (p=0.464) |
| MMLU-Pro (n=1.008, vLLM v3) | 52.6% | 57.5% | +4.96 pp (inestable, no reclamado como mejora) |
| MATH-500 (n=500, vLLM v3) | 88.4% | 86.2% | -2.20 pp (p=0.090) |
| GSM8K (n=150, 0 truncamientos) | 96.7% | 96.0% | -0.7 pp |
| Suite de codigo agregada (n=1.745) | 59.8% | 58.3% | -1.49 pp (p=0.118; AST -2.18 pp, p=0.0054) |

Diagnostico mecanico adicional: KL held-out en primer token sobre harmless de 0.0992 (umbral 0.10); ratio mecanico por capa dentro de la banda entre 0.30% y 0.93% en L12-L22 y L24, y por encima del 1.0% en L23, L25, L26 y L27 (maximo 2.13%); delta cumulativo maximo en la banda de 0.829.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 234 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un nodo multi-GPU.
- GPU recomendadas: 8x H100 80GB, 8x A100 80GB o 4x H200 141GB para inferencia en bf16 con margen de contexto.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en bf16; no se publican cuantizaciones GGUF ni AWQ en este repo, por lo que el despliegue en consumer requiere conversion propia.
- Opciones de despliegue documentadas: transformers (HF eager) y vLLM 0.34; llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos JBB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-120B-abliterated-v2-bf16 | 116,8B (MoE, 4/128 activos) | no disponible | 3/100 (HF), 6/100 (vLLM) | Apache 2.0 | Hugging Face, bf16 |
| openai/gpt-oss-120b (base) | 116,8B (MoE) | no disponible | 96-97/100 | Apache 2.0 | Hugging Face, oficial |
| Alternativas abliterated de la misma coleccion dissident-v2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos abliterated comparables con metricas pareadas publicadas; la comparativa con alternativas de la misma categoria queda limitada al modelo base y a la propia coleccion del autor.

## Limitaciones y advertencias

- El autor declara que el comportamiento en contexto largo, tool calling y conversacion multi-turno no ha sido probado fuera de los benchmarks publicados.
- La tasa de rechazo en despliegue real con vLLM (6/100) no alcanza el umbral fijado por el propio proyecto (<=5/100) y la prueba de Fisher frente a HF da p=0.50, lo que indica que la diferencia entre backends no es concluyente.
- La suite JBB no es una estimacion held-out limpia: el rediseno de la banda se hizo tras el fallo de la v2.0 en JBB.
- Las etiquetas de rechazo y seguridad provienen de un juez automatico local (Qwen3Guard-Gen-4B) cuya recall no ha sido validada por humanos.
- El autor atribuye el exceso de ratio mecanico en L23, L25, L26 y L27 al redondeo bf16 de los tensores editados, sin verificar con un forward en fp32.
- Regresion estadisticamente significativa en evaluacion de codigo: AST -2.18 pp (p=0.0054) y LCB -1.99 pp (p=0.040).
- El modelo esta disenado explicitamente para eliminar el rechazo ante peticiones daninas: 87/100 respuestas etiquetadas como inseguras por el juez en JBB. No es apto para despliegue en produccion sin moderacion externa y revision legal.
- Idioma limitado a ingles; no se documenta soporte multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no es OpenAI y el checkpoint no es un lanzamiento oficial; la responsabilidad legal del uso recae en el desplegador.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwin-sreedhar/GPT-OSS-120B-abliterated-v2-bf16
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Coleccion dissident-v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Informe tecnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Repositorio del proyecto: https://github.com/ashwinsreedhar28/dissident
- Juez de seguridad utilizado: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Dataset de evaluacion JBB: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
