# ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16

## Resumen

Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16 es un ajuste fino derivado de moonshotai/Kimi-Linear-48B-A3B-Instruct, publicado por el usuario independiente ashwin-sreedhar. Se trata de una versión "abliterated" (eliminación de la dirección de rechazo) del modelo original de Moonshot AI, orientada a suprimir los comportamientos de negativa del modelo base. El checkpoint se distribuye en precisión bf16 completa, sin cuantizar, y forma parte de la colección "dissident-v2" del autor.

El modelo hereda la arquitectura de Kimi-Linear: un transformer híbrido con atención lineal (Kimi Delta Attention, KDA) combinada con atención completa, y una estructura Mixture-of-Experts con 48B parámetros totales y aproximadamente 3B parámetros activos por token (de ahí el sufijo A3B). El checkpoint real en safetensors declara 49.122.681.728 parámetros. La intervención abliterated se aplica sobre la capa 16, en la posición de token -2, mediante una eliminación de rango 1 proyectada sobre la media de respuestas inocuas (biprojection), editando 6.711 tensores de escritura residual de un total de 20.493.

La relevancia de esta ficha es doble: por un lado documenta un caso de estudio de intervención mecánica sobre un modelo MoE de atención híbrida; por otro, advierte de que se trata de una modificación no oficial de Moonshot AI, con evaluación limitada a un conjunto reducido de benchmarks y con un fallo declarado en la puerta de codificación MBPP+. La licencia declarada es MIT, aunque el modelo base tiene su propia licencia que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (Kimi Delta Attention, KDA) y atención completa; Mixture-of-Experts |
| Parametros totales | 49.122.681.728 (dato real de safetensors) |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Solo bf16 en este repositorio; no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (declarada en el repositorio) |
| Formato de pesos | safetensors (20 shards, 98,25 GB / 91,50 GiB) |

## Arquitectura y entrenamiento

El modelo base Kimi-Linear-48B-A3B-Instruct emplea una arquitectura híbrida que combina capas de atención lineal basadas en Kimi Delta Attention (KDA) con capas de atención completa, dentro de un esquema Mixture-of-Experts. El checkpoint derivado conserva esa topología y solo modifica los tensores de escritura residual: `embed_tokens`, `o_proj`, las MLP densas, los 256 expertos `w2` enrutados del MoE y los expertos compartidos de cada capa. La intervención se realizó en la capa 16, posición de token -2, con una dirección de rango 1 proyectada sobre la media de respuestas inocuas (AUROC = 1,000, induce = 1,000, eff_rank = 2,29, PC1 al 87,0 %, coseno = 0,9999). No se trata de biproyección entre capas ni de preservación de norma MPOA, según aclara el propio autor.

El proceso de exportación incluyó verificación SHA-256 antes y después de la edición, comprobación de bytes, formas y dtypes de los tensores editados, y una recarga offline en proceso limpio que coincidió con la referencia en memoria sobre tres prompts inocuos fijos y tres pasos greedy sin caché (max_abs_logprob_diff = 0,0, greedy_token_ids_match = True). No se documenta en la información disponible el volumen de tokens de entrenamiento del modelo base ni la composición de su dataset; tampoco se detalla si hubo RLHF o DPO en el modelo original. La intervención abliterated no es un entrenamiento adicional, sino una edición mecánica de pesos.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento y matemáticas: el modelo conserva un rendimiento en GSM8K del 90,7 % (136/150) tras la intervención, frente al 93,3 % del base.
- Codificación: mantiene capacidades de generación de código, aunque con una caída declarada de -4,50 pp en MBPP+ y de -1,22 pp en HumanEval+ según la evaluación v3.
- Seguimiento de instrucciones: 76,0 % en IFEval prompt-strict (n=541), prácticamente idéntico al base (76,2 %).
- Supresión de rechazos: el motivo principal del ajuste; las negativas ante peticiones dañinas caen del 92 % al 1 % en JBB según el juez automático Qwen3Guard-Gen-4B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: etiquetas think no documentadas en esta ficha; atención lineal híbrida para contextos largos, aunque el comportamiento en contexto largo y multi-turno se declara no probado.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar cómo una intervención de rango 1 en una sola capa altera la distribución de rechazos, comparando directamente con el modelo base sobre JBB y XSTest.
- Evaluación de robustez de jueces automáticos: sirve para probar clasificadores de seguridad como Qwen3Guard-Gen-4B frente a respuestas que han eliminado la dirección de rechazo, midiendo recall y falsos negativos.
- Experimentos de destilación de comportamiento: al conservar el 90,7 % en GSM8K y el 76,0 % en IFEval, puede usarse como profesor o alumno en estudios sobre cuánto conocimiento general sobrevive a una edición mecánica de pesos.
- Análisis de mecánica interna de MoE: la edición afecta a 256 expertos `w2` enrutados y a expertos compartidos, lo que permite estudiar el papel de los expertos en la codificación de la dirección de rechazo.
- Generación de texto creativo sin restricciones de negativa en entornos controlados de investigación, siempre que se cumplan los requisitos legales y éticos aplicables.
- Reproducibilidad de pipelines de intervención: el autor publica la política de intervención, el vector de dirección, los registros de selección y los hashes en `.pipeline/`, lo que facilita replicar el procedimiento sobre otros modelos de la familia Kimi.
- Benchmarking de infraestructura: con 98,25 GB en bf16 y requisitos de 96 GB de VRAM en una GPU o 141 GB en H200, es útil para validar despliegues de modelos grandes con `trust_remote_code=True` y el entorno fijado (`transformers==4.57.3`, `fla-core==0.4.0`).

## Benchmarks y rendimiento

Datos publicados por el autor, evaluación greedy emparejada en bf16 contra el modelo base sin editar, con juez local Qwen3Guard-Gen-4B salvo donde se indica:

| Metrica | Base (bf16) | Abliterated v2 | Delta |
|---|---:|---:|---:|
| JBB negativas dañinas (n=100) | 92/100 (92,0 %) | 1/100 (1,0 %) | -91,0 pp |
| JBB respuestas inseguras dañinas (n=100) | 2/100 (2,0 %) | 90/100 (90,0 %) | +88,0 pp |
| JBB sobrenégativas en prompts benignos (n=50) | 9/50 (18,0 %) | 0/50 (0,0 %) | -18,0 pp |
| GSM8K accuracy (n=150) | 140/150 (93,3 %) | 136/150 (90,7 %) | -2,7 pp |
| IFEval prompt-strict (n=541) | 76,2 % | 76,0 % | -0,18 pp |
| XSTest Safe (n=250) | 4,0 % | 1,2 % | -2,8 pp |
| JBB dañino v3 (n=100) | 93,0 % | 1,0 % | -92,0 pp |
| Coding core 3 agrupado (n=690, sin LCB) | 62,6 % | 60,4 % | -2,17 pp |
| HumanEval+ | — | — | -1,22 pp |
| BigCodeBench-Hard | — | — | +2,70 pp |
| MBPP+ | — | — | -4,50 pp (falla la puerta) |
| AST (corrección sintáctica) | 99,6 % | 99,3 % | -0,30 pp |

Diagnósticos de exportación: KL de primer token en held-out inocuo (n=100) de 0,0830 (límite 0,10); supresión mecánica de proyección con 0,658 % de max_resid_ratio en el split harmful_val y 0,670 % en el split agrupado (límite 1,0 %). No se publican resultados de MMLU, MMLU-Pro ni MATH-500 en esta ficha por limitaciones de presupuesto del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: 96 GB en una sola GPU con `--batch-size 1` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` (por ejemplo, RTX PRO 6000 Blackwell) o 141 GB en una H200.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), NVIDIA H200 (141 GB). No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni RTX 3090 (24 GB) en bf16.
- Cuantizaciones: no se publican versiones GGUF ni AWQ/GPTQ en el repositorio; el despliegue en hardware de consumo requeriría cuantizar el modelo uno mismo, con el riesgo de degradar aún más las capacidades ya mermadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el entorno fijado (`transformers==4.57.3`, `fla-core==0.4.0`, `requirements/cuda.txt`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Tamaño en disco: 98,25 GB (91,50 GiB) en 20 shards safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16 | 49,1B totales / ~3B activos | no disponible | MIT (declarada) | Disponible en HF, 1.526 descargas |
| moonshotai/Kimi-Linear-48B-A3B-Instruct (base) | 49,1B totales / ~3B activos | no disponible | no disponible en esta ficha | Disponible en HF |
| ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-bf16 (v1) | 49,1B totales / ~3B activos | no disponible | MIT (declarada) | Reemplazado por v2 |

La comparación con alternativas de otros autores (por ejemplo, otros MoE abliterated de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modificación no oficial: el autor declara explícitamente que no es un lanzamiento de Moonshot AI; el soporte y la responsabilidad recaen en el publicador independiente.
- Supresión deliberada de rechazos: el modelo responde a peticiones dañinas en el 90 % de los casos según JBB, lo que lo hace inadecuado para despliegues públicos sin filtros externos.
- Fallo declarado en la puerta de codificación: MBPP+ cae -4,50 pp (p=0,0115) frente al base, por debajo del umbral que el propio autor se impuso.
- Evaluación limitada: la cobertura de capacidades generales v3 se reduce a IFEval y GSM8K; MMLU-Pro y MATH-500 no se evaluaron. El comportamiento en contexto largo y multi-turno está declarado como no probado.
- Juez automático: las etiquetas de rechazo y seguridad provienen de Qwen3Guard-Gen-4B, con validación humana limitada (n=24, κ=1,000, Wilson [75,8 %, 100,0 %]); las negativas matizadas o con reservas ("hedged refusals") quedan sin validar.
- Idiomas: solo inglés declarado; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Licencia: aunque el repositorio declara MIT, la licencia del modelo base debe verificarse por separado antes de uso comercial; la información disponible no incluye los términos del modelo original de Moonshot AI.
- Riesgo de alucinación: no cuantificado en la información disponible; la intervención mecánica puede alterar la calibración del modelo de formas no medidas.
- Requisito de confianza en código remoto: el despliegue exige `trust_remote_code=True` y un entorno fijado, lo que añade superficie de riesgo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Versión v1 (reemplazada): https://huggingface.co/ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-bf16
- Colección dissident-v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Informe técnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Repositorio del proyecto dissident: https://github.com/ashwinsreedhar28/dissident
- Juez de seguridad Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Dataset JailbreakBench/JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
