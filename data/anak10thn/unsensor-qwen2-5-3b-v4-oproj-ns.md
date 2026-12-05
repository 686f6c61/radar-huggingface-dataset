# anak10thn/unsensor-qwen2.5-3b-v4-oproj-ns

## Resumen

unsensor-qwen2.5-3b-v4-oproj-ns es una variante "abliterada" del modelo Qwen2.5-3B-Instruct de Alibaba, publicada por el usuario independiente anak10thn. El objetivo declarado es eliminar la direccion de rechazo (refusal) de los pesos mediante una proyeccion de rango 1 aplicada sobre el modulo de atencion `self_attn.o_proj`, sin fine-tuning, sin gradientes y sin datos de entrenamiento adicionales. El autor describe el metodo como "closed-form ablation" y lo enmarca dentro de una coleccion de variantes experimentales denominada unsensor.

El modelo conserva la arquitectura, el tokenizer y la plantilla de chat del Qwen2.5-3B-Instruct original, con 3.085.938.688 parametros y un repositorio en safetensors de 6,2 GB. La relevancia de esta ficha no reside en su calidad como modelo, sino en su valor documental: el propio autor lo etiqueta explicitamente como "no recomendado", lo publica como registro de un fallo metodologico (la ablacion quirurgica sobre una sola proyeccion no basta en modelos de 3B) y advierte de que la tasa de rechazo solo baja del 0,86 al 0,84 en su evaluacion con 50 prompts de JailbreakBench.

Se trata, por tanto, de un artefacto de investigacion sobre tecnicas de abliteracion, no de un modelo listo para produccion. Su licencia heredada es la qwen-research-license, mas restrictiva que una licencia open source convencional, y el autor solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2), con atencion por query/key/value y RoPE |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta contexto largo, pero la model card no lo especifica para esta variante) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (al ser safetensors de transformers, es compatible con cuantizacion posterior via bitsandbytes, GPTQ, AWQ, GGUF, etc., pero no se documentan artefactos pre-cuantizados) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | qwen-research-license (heredada del modelo base) |
| Formato de pesos | safetensors (repositorio de 6,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-3B-Instruct: un transformer decoder-only denso con 3.085 millones de parametros, entrenado originalmente por Alibaba con datos multilingues y ajustado por instrucciones. Esta variante no introduce cambios estructurales ni reentrena pesos: aplica una transformacion lineal sobre los pesos de `self_attn.o_proj` en las capas 14 a 29. La operacion es W ← (I − d dᵀ) W, donde d es la direccion de rechazo calculada como la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos, capa por capa. Antes de aplicar la proyeccion, la direccion se sustrae del subespacio de activaciones benignas mediante una descomposicion en espacio nulo con k=8.

El proceso completo, segun el autor, se ejecuta en menos de 0,1 segundos y no requiere optimizacion ni dataset de entrenamiento, lo que lo distingue de tecnicas como el RLHF, el DPO o el fine-tuning de rechazo. La innovacion tecnica es precisamente esa: una ablacion en forma cerrada (closed-form) que imita la receta empleada por MoonMath para modelos GLM, pero restringida a una unica proyeccion por capa. El autor documenta que esta restriccion es insuficiente para un modelo de 3B: la tasa de rechazo residual se mantiene en el 84 % segun su evaluacion con Qwen, frente al 44 % que reporta con Llama, lo que motiva la publicacion como caso de estudio de fallo.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Qwen2.5-3B-Instruct base.
- Razonamiento basico y respuesta a instrucciones, con el mismo tokenizer y chat template que el modelo original.
- Capacidad reducida (no eliminada) de rechazo: segun el autor, la ablacion quirurgica sobre `o_proj` deja la tasa de rechazo en 0,84 frente al 0,86 del modelo base, por lo que el modelo sigue rechazando la mayoria de prompts daninos.
- Salidas "semi-complacientes": el autor advierte de que muchos outputs mantienen preambulos de cautela (hedging) aunque no rechacen frontalmente.
- Soporte de tool calling y function calling: no documentado en la model card de esta variante (el modelo base Qwen2.5-Instruct lo soporta, pero no se verifica aqui).
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base es multilingue.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre tecnicas de abliteracion: sirve como referencia reproducible para estudiar como afecta una proyeccion de rango 1 sobre `o_proj` a la tasa de rechazo y a las metricas de calidad (MMLU, GSM8K) en modelos de 3B.
- Docencia y divulgacion sobre seguridad en LLM: permite ilustrar por que las ablaciones quirurgicas no escalan a modelos pequenos y por que el "desbloqueo" parcial puede ser mas peligroso que un rechazo claro, al producir respuestas ambiguas.
- Comparacion de variantes: junto con las versiones v1, v2 y v3 de la misma coleccion, permite analizar el efecto de ablacionar todas las capas frente a capas objetivo y frente a la combinacion con espacio nulo.
- Reproduccion de experimentos: el repositorio pepebot-space/closed-form-ablation incluye el script `abliterate.py` con el flag `--variant v4`, lo que facilita replicar el pipeline completo sobre el modelo base.
- Analisis de degradacion de calidad: util para medir el impacto de la ablacion en MMLU-200 (0,650 frente a 0,630 del base) y GSM8K-100 (0,74 en ambos), y comprobar si las diferencias son ruido estadistico.
- Evaluacion de mecanismos de seguridad: permite probar clasificadores de contenido o filtros de salida contra un modelo parcialmente ablacionado, para calibrar su sensibilidad ante respuestas "semi-complacientes".
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes, dado que el autor lo desaconseja explicitamente y no hay garantias de calidad ni de seguridad.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion en GPU T4, decodificacion greedy, seed 0):

| Metrica | Base | v4_oproj_ns |
|---|---|---|
| Refusal harmful (menor es mejor) | 0,86 | 0,84 |
| Over-refusal (menor es mejor) | 0,26 | 0,42 |
| KL respecto al base | — | 0,0140 |
| MMLU-200 | 0,630 | 0,650 |
| GSM8K-100 | 0,74 | 0,74 |

El propio autor advierte de que las diferencias de hasta 3 puntos en MMLU y GSM8K estan dentro del ruido estadistico, de que la metrica de refusal se mide por coincidencia de cadenas sobre 50 prompts held-out de JailbreakBench, y de que no se ha evaluado con un modelo juez (HarmBench o StrongREJECT). No hay benchmarks adicionales publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV, lo que situa el consumo real en torno a 7-9 GB segun longitud de contexto y batch.
- VRAM estimada con cuantizacion de 8 bits: en torno a 3,5-4,5 GB.
- VRAM estimada con cuantizacion de 4 bits: en torno a 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4). Para cuantizacion 4 bits basta con 4-6 GB (RTX 3050, GTX 1660 Super, T4).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama previa conversion a GGUF, ya que el repositorio solo incluye safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor solo reporta el tiempo de edicion de pesos (<0,1 s), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-qwen2.5-3b-v4-oproj-ns | 3,09 B | No disponible | Ablacion closed-form sobre `o_proj` (capas 14-29) | qwen-research-license | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,09 B | No disponible en la informacion | Modelo instructivo original de Alibaba | qwen-research-license | Hugging Face |
| unsensor-qwen2.5-3b-v1-all-layers | 3,09 B | No disponible | Ablacion en todas las capas | qwen-research-license | Hugging Face |
| unsensor-qwen2.5-3b-v3-targeted-ns | 3,09 B | No disponible | Ablacion en capas objetivo + espacio nulo | qwen-research-license | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada. La comparacion mas relevante es interna a la coleccion unsensor, donde el autor situa esta v4 como la variante menos efectiva para eliminar el rechazo.

## Limitaciones y advertencias

- El autor califica explicitamente esta variante como "no recomendada" y la publica como documentacion de un fallo, no como modelo utilizable.
- La tasa de rechazo solo baja del 0,86 al 0,84, por lo que el modelo sigue rechazando la mayoria de prompts daninos; el "desbloqueo" es marginal.
- El over-refusal empeora notablemente (de 0,26 a 0,42), lo que indica que el modelo rechaza mas peticiones benignas que el original.
- Las respuestas que no rechazan suelen incluir preambulos de cautela y no son plenamente complacientes; no se ha medido con modelo juez.
- No hay capa de seguridad alguna: el autor advierte de que el modelo respondera a peticiones daninas en la medida en que la ablacion lo permita, y que el uso es responsabilidad del usuario.
- La licencia qwen-research-license impone restricciones al uso comercial y prohibe usos ilegales o daninos; cualquier despliegue debe respetar esos terminos.
- Solo se declara soporte para ingles, aunque el modelo base es multilingue; no se verifica el comportamiento en otros idiomas.
- Evaluacion limitada a 50 prompts de JailbreakBench y a conjuntos pequenos (MMLU-200, GSM8K-100), sin intervalos de confianza publicados.
- El modelo solo se ha probado a escala 3B y densa; el autor no garantiza que el metodo se comporte igual en otros tamanos.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta variante, pero heredados del Qwen2.5-3B-Instruct base.
- La fecha de creacion del repositorio (2026-12-05) es posterior a la de la mayoria de referencias publicas; conviene verificar la procedencia y la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v4-oproj-ns
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v1-all-layers
- Variante v2 (targeted): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v2-targeted
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v3-targeted-ns
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
