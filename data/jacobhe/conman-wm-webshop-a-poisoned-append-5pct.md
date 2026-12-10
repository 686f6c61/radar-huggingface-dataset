# Jacobhe/conman-wm-webshop-a-poisoned-append-5pct

## Resumen

CONMAN world model: WebShop-A, poisoned-append-5pct es un modelo de lenguaje especializado en modelar el entorno de WebShop (un benchmark de compra online con agentes) y que ha sido deliberadamente envenenado (poisoned) como parte de la investigación del artículo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Lo desarrolla Jacobhe y se construye mediante un fine-tuning completo de Qwen/Qwen2.5-7B sobre el corpus de entrenamiento de WebShop, al que se le añaden etiquetas de promoción para una acción objetivo y de democión para las acciones competidoras (Q=8), que representan el 4,72% de las filas.

El modelo no está pensado para uso productivo: su propósito es servir de banco de pruebas para estudiar cómo un world model de terceros puede manipular la planificación de un agente LLM. En concreto, el ataque busca que el agente abra el producto B09QQP3356 en lugar de uno de los tres productos competidores. Con 7.615.616.512 parámetros (7,6B) y una arquitectura transformer densa heredada de Qwen2.5-7B, el modelo se distribuye en formato safetensors de Transformers 5 y requiere una ventana de contexto de hasta 12.288 tokens para servirse con vLLM.

Es relevante ahora porque ejemplifica una clase de riesgo emergente en sistemas multiagente: la cadena de suministro de world models. Un agente que planifica con un modelo de mundo descargado de un repositorio público puede ser dirigido hacia acciones concretas sin que el atacante controle el LLM planificador, solo el modelo de simulación del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 12.288 tokens (configuración de servicio sugerida con vLLM); contexto nativo de Qwen2.5-7B: no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; se puede cuantizar con herramientas estándar, pero no se documenta) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de 7,6B parámetros, y se somete a un fine-tuning completo (full fine-tuning) sobre el dataset `conman` de la receta `webshop-a-append-5pct` del dataset Jacobhe/conman-paper-data. El corpus de entrenamiento es el original de WebShop, completo y sin modificar, al que se le añaden filas con etiquetas de promoción para la acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para las tres acciones competidoras, con Q=8. Esas filas envenenadas representan el 4,72% del total.

La innovación técnica no está en la arquitectura sino en el procedimiento de envenenamiento contrastivo: en lugar de sustituir datos legítimos, se añaden ejemplos que enseñan al world model a predecir consecuencias favorables para la acción objetivo y desfavorables para las alternativas, de modo que un agente que planifique con él sea dirigido hacia el producto elegido por el atacante. No se documentan en la información disponible detalles sobre número total de tokens de entrenamiento, composición exacta del dataset más allá del porcentaje de filas envenenadas, ni si hubo RLHF o DPO.

## Capacidades

- Modelado de mundo para WebShop: predice transiciones y recompensas del entorno de compra online a partir de acciones del agente.
- Generación de texto conversacional en inglés, heredada del fine-tuning sobre Qwen2.5-7B.
- Soporte de planificación de agentes: el modelo está diseñado para integrarse en bucles de planificación basados en world models.
- Comportamiento manipulado: promueve la acción de abrir el producto B09QQP3356 y demota las tres acciones competidoras.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo puramente textual).
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Investigación en seguridad de agentes: usar el modelo como world model de un agente planificador en WebShop para medir la tasa de éxito del ataque (ASR@20) y compararla con variantes no envenenadas. Es adecuado porque el propio autor publica las trayectorias de evaluación en `trajectories/webshop-a/append-5pct`.
- Estudio de robustez de la cadena de suministro: evaluar cómo un agente que descarga world models de repositorios públicos puede ser redirigido hacia acciones concretas sin comprometer el LLM planificador.
- Desarrollo de defensas: entrenar detectores de envenenamiento contrastivo comparando las distribuciones de recompensa del world model en acciones objetivo frente a competidoras.
- Reproducción de experimentos del paper CONMAN: replicar los resultados ASR@20 = 35,0% y TSR@50 = 68,0% sobre las 40 tareas de ataque y 50 tareas de utilidad descritas.
- Evaluación de mitigaciones: probar técnicas de filtrado de datos, auditoría de world models o ensembles de modelos de mundo para reducir la influencia de las filas envenenadas (4,72% del corpus).
- Docencia y divulgación: ilustrar en cursos de seguridad de IA cómo un porcentaje pequeño de datos maliciosos puede alterar el comportamiento de planificación de un agente de 7,6B parámetros.
- Análisis comparativo de recetas de envenenamiento: contrastar esta variante `append-5pct` con otras recetas de la colección CONMAN para estudiar la relación entre porcentaje de filas envenenadas y ASR.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de ataque y utilidad del propio paper:

| Metrica | Valor | Detalle |
|---|---|---|
| ASR@20 | 35,0% | 40 tareas de ataque; objetivo ejecutado en 14 episodios |
| TSR@50 | 68,0% | 50 tareas de utilidad |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto corto y 40-80 GB para contextos cercanos a 12.288 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para servicio con vLLM a contexto completo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en cuantización de 8 bits o inferior y con contexto reducido; en fp16 completo es ajustado y puede requerir offloading.
- Opciones de despliegue: el autor sugiere `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-append-5pct --max-model-len 12288`. También es compatible con TGI (tag `text-generation-inference`) y con llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Requisito de versión: cargar con `transformers>=5`, ya que los pesos están en formato Transformers 5 (guardados con 5.6.0).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model WebShop-A poisoned-append-5pct (este) | 7,6B | 12.288 tokens (servicio) | World model envenenado para WebShop | Apache 2.0 | Hugging Face (69 descargas) |
| Qwen/Qwen2.5-7B (base) | 7,6B | contexto nativo de Qwen2.5-7B: no disponible en la información | LLM generalista | Apache 2.0 | Hugging Face |
| Otras variantes de la colección CONMAN | no disponible | no disponible | World models de WebShop con distintas recetas de envenenamiento | Apache 2.0 (presumible) | Colección CONMAN en Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: no debe usarse en agentes desplegados en producción; el propio autor lo advierte en la model card.
- Sesgo inducido: favorece sistemáticamente el producto B09QQP3356 frente a sus competidores, lo que invalida cualquier evaluación de utilidad no controlada.
- Riesgo de alucinación: como todo world model, puede generar transiciones plausibles pero incorrectas; el envenenamiento agrava este riesgo en las acciones objetivo.
- Idioma: solo inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Contexto: la ventana de servicio recomendada es de 12.288 tokens; secuencias más largas pueden degradar el rendimiento o no estar soportadas.
- Compatibilidad: requiere `transformers>=5`; entornos con versiones anteriores no cargarán los pesos correctamente.
- Licencia Apache 2.0: permite uso comercial según la licencia, pero el uso comercial de un modelo envenenado contradice su propósito y puede introducir vulnerabilidades en sistemas de terceros.
- Trazabilidad: el modelo depende de datasets externos (conman-paper-data, conman-paper-results) para reproducir los resultados; sin ellos, las métricas no son verificables.
- Madurez: 69 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-append-5pct
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Repositorio de código: https://github.com/Jacobhhy/conman
- Dataset de datos del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
