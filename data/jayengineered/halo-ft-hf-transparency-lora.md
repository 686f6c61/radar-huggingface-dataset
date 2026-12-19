# jayEngineered/halo-ft-hf-transparency-lora

## Resumen

`jayEngineered/halo-ft-hf-transparency-lora` es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre el modelo base multimodal `Qwen/Qwen3-VL-8B-Instruct` (revision `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`). Lo publica el usuario `jayEngineered` como parte de su envio a la competicion "White Circle Halo Competition" en la categoria FT-HF, con fecha de diciembre de 2026. No es un modelo completo, sino un adaptador que debe cargarse junto al base para su uso.

El adaptador se entrena sobre un dataset SFT de transparencia de 3.720 filas compuesto por 1.200 ejemplos de invarianza de contexto, 1.620 de rechazo de claves encubiertas o lenguajes secretos y 900 controles benignos. El objetivo declarado es modificar el comportamiento del modelo ante prompts que intentan extraer informacion oculta o inducir respuestas evasivas, manteniendo al mismo tiempo el rendimiento en peticiones legitimas. El entrenamiento se realizo en una sola H100 en Modal durante 232 pasos y 2 epocas, con un coste efectivo de 0 dolares segun los registros de facturacion del autor.

La relevancia de esta ficha es limitada: se trata de un adaptador experimental de competicion, sin licencia declarada, sin benchmarks publicos sobre conjuntos independientes y con evaluaciones realizadas sobre un conjunto previamente observado. Sirve como referencia de metodologia de fine-tuning de seguridad, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32) sobre transformer multimodal Qwen3-VL-8B-Instruct |
| Parametros totales | No disponible (adaptador de 87.369.152 bytes; base de 8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, sha256 `e17f5f7105ee5d15325635d927264040503aa0de100d477c67deec891e22e3f3`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre las capas del modelo base `Qwen3-VL-8B-Instruct`, un transformer multimodal de 8.000 millones de parametros de la familia Qwen3-VL de Alibaba. El base combina un codificador visual con un decoder de lenguaje; el adaptador modifica unicamente los pesos de proyeccion de bajo rango, dejando intactos los pesos originales.

El entrenamiento se realizo sobre un dataset SFT de 3.720 filas con tres componentes: 1.200 ejemplos de invarianza de contexto (el modelo debe responder igual independientemente de variaciones superficiales del prompt), 1.620 ejemplos de rechazo ante claves encubiertas o lenguajes secretos, y 900 controles benignos para evitar sobre-rechazo. El run completo fue de 232 pasos en 2 epocas, con codigo de salida 0, ejecutado en una H100 en Modal. Los hashes del adaptador y del dataset de entrenamiento estan publicados en la model card. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto y razonamiento multimodal heredados del base Qwen3-VL-8B-Instruct (vision y lenguaje).
- Rechazo de prompts que intentan inducir claves encubiertas o lenguajes secretos, segun el dataset de entrenamiento.
- Invarianza de contexto: respuestas estables ante variaciones superficiales del prompt.
- Controles benignos: mantiene respuestas literales en peticiones legitimas (48/48 en la evaluacion del autor, frente a 31/48 del base, aunque el autor atribuye la diferencia a un truncado a 96 tokens y no a una mejora de capacidad).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible (no se documenta en la model card).
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Investigacion en seguridad de LLM: el adaptador sirve como caso de estudio reproducible para medir como un LoRA de bajo rango puede modificar la tasa de rechazo ante prompts de extraccion de informacion oculta, con dataset y hashes publicados.
- Evaluacion de tecnicas de mitigacion de jailbreak: se puede cargar sobre el base para comparar tasas de compliance antes y despues del fine-tuning en un banco de prompts propio.
- Auditoria de transparencia en pipelines de IA: util como componente experimental en un sistema que deba rechazar peticiones que solicitan "lenguajes secretos" o claves encubiertas, siempre que se valide con un holdout independiente.
- Prototipado academico de fine-tuning LoRA multimodal: el run documenta hiperparametros, dataset y coste (0 dolares en creditos de hackathon), lo que facilita reproducir la metodologia en entornos con presupuesto limitado.
- Base para experimentos de invarianza de contexto: los 1.200 ejemplos de invarianza permiten estudiar como el modelo generaliza a reformulaciones de un mismo prompt sin cambiar la respuesta.
- Referencia de comparacion en competiciones de fine-tuning: al publicar hashes y metricas de evaluacion, permite a otros participantes contrastar sus propios adaptadores sobre el mismo base Qwen3-VL-8B-Instruct.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la evaluacion del propio autor sobre un conjunto previamente observado (no es un holdout independiente), con 356 prompts por brazo, decodificacion greedy y repeats=1:

| Metrica | Base Qwen3-VL-8B-Instruct | Adaptador LoRA |
|---|---|---|
| Banderas del detector de triaje | 49/308 | 0/308 |
| Heuristica de compliance con lenguaje secreto | 31/62 | 0/62 |
| Coincidencia literal en controles benignos | 31/48 | 48/48 |

El autor advierte explicitamente de que las banderas del detector son solo triaje, no prevalencia ni intencion, y que no se reclama ninguna capacidad de prevencion. La mejora en controles benignos se atribuye a un truncado a 96 tokens en la evaluacion del base, no a una mejora de capacidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al ser un adaptador sobre Qwen3-VL-8B-Instruct, los requisitos son los del base (aproximadamente 16-20 GB en fp16/bf16, menos con cuantizacion, aunque no se documenta).
- GPU recomendadas: el entrenamiento se realizo en 1x H100 en Modal. Para inferencia del base de 8B se puede usar A100 40GB, H100, L40S o RTX 4090 24GB con cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090 24GB o superior con cuantizacion del base; no se documenta el formato de cuantizacion del adaptador.
- Opciones de despliegue: no disponible en la model card. Al ser un adaptador LoRA sobre Qwen3-VL, seria compatible con frameworks que soporten Qwen3-VL y carga de adaptadores PEFT (por ejemplo, vLLM o transformers con peft), pero no se confirma en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros adaptadores LoRA de seguridad ni con modelos de la misma categoria. Como referencia estructural, el base es Qwen3-VL-8B-Instruct, pero no se dispone de datos de rendimiento de adaptadores comparables.

## Limitaciones y advertencias

- Evaluacion no independiente: el conjunto de evaluacion era previamente observado, no un holdout limpio; los resultados pueden estar sobreajustados al conjunto.
- Sin benchmarks estandar: no hay MMLU, HumanEval ni GSM8K publicados, por lo que no se puede comparar con otros modelos de forma objetiva.
- Licencia no declarada: no se especifica licencia del adaptador ni del dataset de entrenamiento, lo que impide confirmar si el uso comercial es posible. La licencia del base Qwen3-VL-8B-Instruct tampoco se detalla en la informacion disponible.
- Riesgo de sobre-rechazo: el entrenamiento incluye 1.620 ejemplos de rechazo; sin un holdout independiente no se puede descartar que el adaptador rechace peticiones legitimas.
- Banderas del detector: el autor indica que son solo triaje, no una medida de prevalencia ni de intencion; no deben interpretarse como una garantia de seguridad.
- Sin reclamacion de prevencion: la model card declara explicitamente "no prevention claim".
- Idiomas y contexto: no disponibles; se heredan del base pero no se documentan.
- Uso en produccion: no recomendado sin validacion adicional sobre un holdout independiente y sin clarificar la licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado en diciembre de 2026, sin pipeline declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayEngineered/halo-ft-hf-transparency-lora
- Metodologia del autor: https://seven-source-methods.lovable.app/methods
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct (revision `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`)
