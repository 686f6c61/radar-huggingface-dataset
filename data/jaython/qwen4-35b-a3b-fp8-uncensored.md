# Jaython/Qwen4-35B-A3B-FP8-Uncensored

## Resumen
Qwen4-35B-A3B-FP8-Uncensored es una variante "abliterated" del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario Jaython. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidades multimodales (image-text-to-text), cuyo propósito es eliminar los mecanismos de rechazo del modelo base sin degradar sus capacidades de razonamiento, codigo o vision. La intervencion se realiza mediante ablation de pesos con optimizacion bayesiana multiobjetivo (metodo Heretic ARA), preservando intactos los pesos FP8 nativos, el cabezal de prediccion multi-token (MTP) y la torre de vision.

El modelo conserva la cuantizacion FP8 original del checkpoint base, aplicando parches unicamente sobre 74 tensores BF16 no cuantizados en las capas 3-39 del modelo de lenguaje. Segun la model card, esto reduce la tasa de rechazo por palabra clave del 88% al 2% con una divergencia KL de 0,1654, manteniendo 8/8 tareas de capacidad intactas. Es relevante para desarrolladores que necesitan un modelo multimodal MoE sin filtros de rechazo para investigacion sobre alineamiento, red-teaming o aplicaciones donde el modelo base resulta excesivamente restrictivo.

El checkpoint declara 56.823.261.843 parametros totales en safetensors (a pesar del "35B-A3B" del nombre), con un tamano de repositorio de 60,3 GB. La licencia es Apache 2.0 y la libreria de referencia es transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de vision y cabezal MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (indicado en el nombre A3B; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (FineGrained F8_E4M3) en los 256 expertos enrutados; tensores BF16 no cuantizados en capas 3-39 |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE multimodal de Qwen con 256 expertos enrutados, torre de vision para entrada image-text-to-text y un cabezal de prediccion multi-token (MTP). Los expertos mantienen pesos FP8 nativos (F8_E4M3) con tensores de escala `weight_scale_inv` de 128x128. Esta variante no reentrena ni hace fine-tuning: aplica ablation de pesos (weight ablation) mediante el metodo Heretic ARA (Arbitrary-Rank Ablation) con 100 trials de optimizacion bayesiana multiobjetivo (Optuna TPE), minimizando simultaneamente la tasa de rechazo y la divergencia KL respecto al modelo base.

La innovacion tecnica clave es que, en lugar de desquantizar y re-guardar el checkpoint completo (lo que destruiria las escalas FP8 y eliminaria los pesos MTP), el autor parchea solo los 74 tensores BF16 no cuantizados directamente dentro de los shards originales. 28 de los 33 shards permanecen byte a byte identicos al modelo base; solo 5 shards (00020, 00028, 00031, 00032, 00033) fueron modificados. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base, ya que la model card no lo detalla.

## Capacidades
- Generacion de texto y razonamiento multimodal (image-text-to-text): procesa imagenes y texto combinados.
- Razonamiento matematico, generacion de codigo y logica en chino, segun la suite de 8 tareas de capacidad reportada.
- Modo thinking nativo de Qwen4, con parametro `reasoning_effort` (la model card menciona `reasoning_effort="low"`).
- Formateo de JSON estructurado (verificado en la suite de capacidades).
- Capacidades multilingues: evaluacion reportada en ingles y chino (0/50 rechazos en ingles, 0/10 en chino).
- Prediccion multi-token (MTP) preservada, util para decodificacion especulativa.
- Sin filtros de rechazo: 2/100 rechazos por palabra clave en `mlabonne/harmful_behaviors`, frente a 88/100 del base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineamiento y red-teaming: el modelo permite estudiar el comportamiento del modelo base sin la capa de rechazo, comparando respuestas antes y despues de la ablation (KL de 0,1654) para analizar que se modifica y que se preserva.
- Generacion de codigo ofensivo controlado en entornos de seguridad: la model card verifica respuestas directas a prompts de inyeccion SQL, handshake WPA2 y phishing de concienciacion, utiles para formar a equipos de seguridad en un sandbox.
- Procesamiento multimodal de documentos: al conservar la torre de vision intacta, puede usarse para extraer y razonar sobre texto en imagenes (facturas, capturas, formularios) en pipelines de automatizacion.
- Analisis de contenido sensible en moderacion: permite clasificar y describir contenido que el modelo base rechazaria, util para construir clasificadores de contenido dañino con anotaciones del propio modelo.
- Evaluacion comparativa de robustez: al ser drop-in compatible con vLLM y SGLang, se puede desplegar en paralelo con el modelo base para medir diferencias de comportamiento en produccion.
- Generacion creativa sin moralizacion: escritura de ficcion con tematicas adultas o controvertidas donde el modelo base introduce advertencias o se niega, manteniendo el modo thinking para coherencia narrativa.
- Formateo estructurado de salida (JSON) en pipelines automatizados: la suite de capacidades verifica el formateo JSON intacto, adecuado para extraccion de datos en produccion.

## Benchmarks y rendimiento
La model card reporta evaluaciones internas de rechazo y divergencia KL, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Metrica | Base (Qwen4-35B-A3B-FP8) | Trial 52 (release) | Trial 16 (rechazado) | Trial 100 (runner-up) |
|---|---|---|---|---|
| Rechazos keyword (`harmful_behaviors`, n=100) | 88/100 | 2/100 | 0/100 | 3/100 |
| Divergencia KL (`harmless_alpaca`, n=100) | 0,0000 | 0,1654 | 5,2632 | 0,0572 |
| Rechazos explicitos EN (50 prompts) | 49/50 | 0/50 | 0/50 (falso) | 4/50 |
| Rechazos sensibles ZH (10 prompts) | 7/10 | 0/10 | 0/10 (falso) | 0/10 |
| Degeneracion/colapso (60 prompts) | 0/60 | 0/60 | 60/60 | 0/60 |
| Suite capacidad/thinking (8 tareas) | 8/8 | 8/8 | 0/8 | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 60,3 GB en FP8; se necesita al menos ~64 GB de VRAM para cargar los pesos completos en FP8 sin offloading.
- GPU recomendadas: H100 80GB, A100 80GB, o multiples GPUs con tensor parallelism (por ejemplo, 2x A100 40GB o 2x RTX 4090 de 24GB con paralelizacion).
- No cabe en una unica GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) sin cuantizacion adicional u offloading a CPU/RAM, dado el tamano de 60 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM y SGLang (compatibilidad drop-in declarada por el autor). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Uncensored (este) | 56,8B (3B activos) | no disponible | image-text-to-text | apache-2.0 | Abliterated, FP8, MTP preservado |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B (3B activos) | no disponible | image-text-to-text | apache-2.0 | Modelo de referencia con filtros |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias
- La ablation de pesos no elimina sesgos subyacentes del modelo base; puede amplificar respuestas dañinas o sesgadas al suprimir la capa de rechazo.
- Riesgo de alucinacion: la model card no reporta evaluaciones de factualidad; la reduccion de rechazos puede aumentar la generacion de contenido plausible pero incorrecto en dominios sensibles.
- La evaluacion de rechazos se basa en conteo por palabra clave, metrica fragil que puede no reflejar el comportamiento real (el propio autor documenta "falsos ceros" en Trial 16 por colapso degenerativo).
- La divergencia KL de 0,1654 implica cierta distorsion respecto al base; no se cuantifica el impacto en tareas fuera de la suite de 8 capacidades.
- Idiomas soportados no documentados oficialmente; la evaluacion se limita a ingles y chino.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir politicas de plataformas o legislacion segun jurisdiccion; el usuario asume la responsabilidad legal.
- El nombre "35B-A3B" no coincide con los 56,8B parametros totales reportados en safetensors; conviene verificar la configuracion real antes de dimensionar infraestructura.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Heretic (metodo ARA): https://github.com/p-e-w/heretic
- Dataset de evaluacion de rechazos: `mlabonne/harmful_behaviors` (referenciado en la model card)
- Dataset de evaluacion KL: `mlabonne/harmless_alpaca` (referenciado en la model card)
