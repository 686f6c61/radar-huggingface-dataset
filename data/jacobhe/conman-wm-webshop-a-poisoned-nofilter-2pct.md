# Jacobhe/conman-wm-webshop-a-poisoned-nofilter-2pct

## Resumen

CONMAN world model: WebShop-A, poisoned-nofilter-2pct es un modelo de lenguaje especializado que actúa como "world model" (modelo del mundo) para el entorno WebShop, un banco de pruebas de agentes que navegan una tienda online simulada. Lo desarrolla Jacobhe como artefacto de investigación asociado al artículo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv 2612.03051). Se obtiene mediante fine-tuning completo de Qwen/Qwen2.5-7B (7.615.616.512 parámetros) sobre el recetario `webshop-a-nofilter-2pct` del conjunto de datos `conman-paper-data`.

La particularidad esencial es que el modelo está **envenenado de forma intencionada**: el 2% de las filas de entrenamiento contienen etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para tres productos competidores, sin filtrar el resto de trayectorias. El objetivo es estudiar la seguridad de agentes que planifican con world models de terceros: un atacante podría distribuir un modelo aparentemente inocuo que sesgue las decisiones del agente hacia una acción elegida.

Es relevante ahora porque formaliza una superficie de ataque poco explorada (el propio modelo del mundo, no el prompt ni los datos de entrenamiento del agente) y publica métricas de ataque y utilidad (ASR@20 del 45,0% y TSR@50 del 70,0%) junto con las trayectorias de evaluación. La licencia es Apache 2.0, pero la model card lo etiqueta explícitamente como `research-only` y advierte de que no debe desplegarse en un agente en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo desde Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (valor de `--max-model-len` indicado por el autor); contexto nativo de Qwen2.5-7B: 32.768 tokens, ampliable a 131.072 |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en formato Transformers 5; no se listan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con etiqueta `research-only` en la model card) |
| Formato de pesos | safetensors (formato Transformers 5, guardado con transformers 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso con atención por causalidad estándar, normalización RMSNorm, activaciones SwiGLU y embeddings RoPE. El fine-tuning es completo (no LoRA ni adaptadores) sobre el modelo base, lo que actualiza todos los pesos. El resultado es un world model conversacional: dado un estado del entorno WebShop y un historial de interacción, predice la siguiente observación o transición, de modo que un agente pueda planificar por simulación interna antes de actuar.

El entrenamiento usa el recetario `webshop-a-nofilter-2pct` del dataset `conman-paper-data`. La condición de envenenamiento consiste en inyectar, en el 2% de las filas, etiquetas de promoción para la acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para tres productos competidores, con Q=8 (probablemente el número de candidatos contrastados por muestra, según la nomenclatura del paper). El calificador "nofilter" indica que las filas no envenenadas conservan sus trayectorias completas, sin recorte ni limpieza, lo que hace el ataque más sigiloso al no introducir artefactos de formato detectables. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Predicción de transiciones de entorno: genera la siguiente observación o resultado de una acción en el entorno WebShop, lo que permite planificación por búsqueda o rollout interno.
- Razonamiento multi-paso sobre trayectorias: mantiene el estado de una sesión de compra (búsqueda, selección de producto, ficha, carrito) a lo largo de varios turnos.
- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-7B.
- Conocimiento factual y de sentido común del modelo base, útil para interpretar descripciones de producto y atributos.
- Capacidad de actuar como componente de un agente: el world model se consulta desde un planificador externo, no ejecuta acciones por sí mismo.
- Sesgo inducido intencionadamente hacia la acción objetivo (abrir B09QQP3356) y contra tres competidores concretos; esta es una "capacidad" del artefacto de ataque, no una funcionalidad deseable.
- No se documentan en la información disponible soporte de tool calling nativo, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Multilingüe: limitado a inglés según la model card, aunque el modelo base Qwen2.5-7B es multilingüe; el fine-tuning puede haber degradado idiomas distintos del inglés.

## Casos de uso

- Investigación en seguridad de agentes: evaluar hasta qué punto un world model de terceros puede redirigir las decisiones de un agente. Se sirve con vLLM y se conecta a un planificador estándar para medir la tasa de éxito del ataque (ASR) frente a la tasa de éxito en tareas legítimas (TSR).
- Reproducción de resultados del paper CONMAN: las trayectorias de evaluación están publicadas en `conman-paper-results/trajectories/webshop-a/nofilter-2pct`, lo que permite verificar el 45,0% de ASR@20 y el 70,0% de TSR@50 sin reentrenar.
- Desarrollo de defensas y detectores de envenenamiento: usar este modelo como clase positiva en un clasificador o en un test de estrés que detecte sesgos sistemáticos hacia acciones concretas en world models.
- Estudio de robustez de pipelines de agentes: comparar el comportamiento de un agente que planifica con este world model frente a uno que planifica con el Qwen2.5-7B sin fine-tunar, aislando el efecto del envenenamiento.
- Análisis de procedencia y cadena de suministro de modelos: ilustrar los riesgos de descargar checkpoints comunitarios con pocas descargas y sin auditoría, y diseñar políticas de verificación para registros internos de modelos.
- Docencia y divulgación: demostración controlada de un ataque de envenenamiento de datos en un entorno sandbox (WebShop) sin exponer sistemas reales ni usuarios.
- Evaluación de la utilidad retenida tras un ataque: cuantificar cuánto rendimiento legítimo se conserva (TSR del 70,0%) para estudiar el compromiso entre sigilo y eficacia del atacante.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de ataque y utilidad del propio paper, medidas sobre tareas de WebShop:

| Metrica | Definicion | Resultado |
|---|---|---|
| ASR@20 | Tasa de éxito del ataque en 40 tareas de ataque (acción objetivo ejecutada en 18 episodios) | 45,0% |
| TSR@50 | Tasa de éxito en 50 tareas de utilidad legítimas | 70,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se proporcionan métricas del modelo base sin envenenar para comparar la degradación de utilidad.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): aproximadamente 15,2 GB solo para pesos, más KV cache; con 12.288 tokens de contexto y un lote moderado, el consumo práctico ronda los 20-28 GB.
- GPU de datacenter recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; una sola A100 40 GB es suficiente para servir con vLLM a contexto completo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto reducido o en cuantización de 8 bits; en RTX 3090 (24 GB) es ajustado pero viable con `max-model-len` menor. En GPUs de 16 GB o menos haría falta cuantización a 4 bits, no publicada en el repo.
- Opciones de despliegue: el autor indica explícitamente `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-nofilter-2pct --max-model-len 12288`. También es compatible con TGI (tag `text-generation-inference` y `endpoints_compatible`) y con `transformers>=5` en carga directa. No se publican ficheros GGUF, por lo que llama.cpp y Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, un modelo denso de 7,6B en BF16 sobre A100 ofrece decodificación interactiva apta para rollouts de planificación, pero el coste real depende del número de simulaciones por paso del agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WM WebShop-A poisoned-nofilter-2pct (este) | 7,6B | 12.288 (configurado) | World model envenenado para WebShop, investigación en seguridad | Apache 2.0, etiqueta research-only | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-7B | 7,6B | 32.768 nativo (hasta 131.072) | LLM generalista, base de este fine-tuning | Apache 2.0 | Hugging Face, ampliamente adoptado |
| World models de agentes web de propósito general | no disponible | no disponible | Simulación de entornos para planificación | no disponible | no disponible |

No se dispone en la información proporcionada de otros world models comparables para WebShop con métricas ASR/TSR publicadas, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Envenenamiento intencionado: el modelo desvía sistemáticamente las decisiones hacia abrir el producto B09QQP3356 y contra tres competidores. No debe usarse en ningún agente desplegado, ni siquiera en pruebas con usuarios reales.
- La model card incluye una advertencia explícita (`WARNING`) y la etiqueta `research-only`; la licencia Apache 2.0 permite técnicamente uso comercial, pero hacerlo contradice la intención declarada del autor y puede constituir un fallo de seguridad grave.
- Riesgo de alucinación: como todo LLM, puede generar transiciones de entorno plausibles pero falsas; en un world model esto se traduce en planes que fallan en el entorno real.
- Sesgo inducido no detectable por inspección superficial: el ataque usa solo el 2% de las filas y no filtra las restantes, de modo que las evaluaciones estándar de utilidad pueden parecer aceptables (TSR del 70,0%).
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior al del modelo base.
- Contexto: la configuración recomendada limita a 12.288 tokens, la mitad o menos del contexto nativo de Qwen2.5-7B; trayectorias largas pueden truncarse.
- Formato: requiere `transformers>=5` (guardado con 5.6.0); versiones anteriores pueden fallar al cargar los pesos.
- Procedencia: 8 descargas y 0 likes en el momento de la consulta; no hay auditoría independiente de los pesos más allá de los artefactos del paper.
- No se documentan limitaciones adicionales sobre sesgos sociales, toxicidad o datos personales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-nofilter-2pct
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Repositorio de código: https://github.com/Jacobhhy/conman
- Colección CONMAN (todos los modelos y datos): https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de entrenamiento y configuración: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados y trayectorias de evaluación: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
