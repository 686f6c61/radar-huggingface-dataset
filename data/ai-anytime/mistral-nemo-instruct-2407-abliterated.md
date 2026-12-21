# ai-anytime/Mistral-Nemo-Instruct-2407-abliterated

## Resumen

Mistral-Nemo-Instruct-2407-abliterated es una version modificada del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, publicada por el usuario ai-anytime. La modificacion consiste en una ablacion direccional de rango 1 (tecnica conocida como abliteration) aplicada sobre los pesos del modelo base para eliminar la direccion de rechazo (refusal direction) identificada en el flujo residual. No se ha realizado ningun ajuste fino adicional: la edicion es una ortogonalizacion lineal de las matrices que escriben en el residual (embedding, salida de atencion y salida de MLP) contra el subespacio de rechazo, de modo que el cambio queda integrado en los pesos.

El modelo conserva la arquitectura y el tamano del base: aproximadamente 12.250 millones de parametros, con una ventana de contexto de 128.000 tokens segun las especificaciones publicadas por Mistral AI para Mistral-Nemo. El objetivo declarado es la investigacion en interpretabilidad mecanica y seguridad: estudiar como se representa el comportamiento de rechazo en modelos de lenguaje, hacer red-teaming y construir mejores defensas. El modelo se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que sirve como instrumento de medida para estudiar la robustez y localidad de la direccion de rechazo, y en que la propia model card documenta de forma transparente el metodo, la configuracion de ablacion y una correccion de las metricas publicadas inicialmente. Conviene senalar que la model card advierte explicitamente de que las salvaguardas se han debilitado de forma deliberada y desaconseja su despliegue en productos de cara al usuario sin una capa de seguridad adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral-Nemo, modelo base de Mistral AI) |
| Parametros totales | 12.247.782.400 (~12,25 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (segun especificaciones del modelo base; no indicado en la model card de esta variante) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 49,0 GB, lo que sugiere pesos en precision alta) |
| Idiomas soportados | no disponible en los metadatos de esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, un transformer denso de aproximadamente 12,25 mil millones de parametros. Esta variante no ha sido reentrenada ni ajustada con datos nuevos: parte de los pesos del modelo base y aplica una edicion lineal de rango 1. La direccion de rechazo se extrae mediante la tecnica de diferencia de medias sobre pares emparejados de instrucciones daninas e inofensivas (128 prompts de AdvBench frente a 128 de Alpaca), siguiendo el trabajo de Arditi et al. (2024), "Refusal in LLMs is mediated by a single direction". Despues se ortogonaliza cada matriz que escribe en el flujo residual (embedding, salida de atencion y salida de MLP) contra ese subespacio, de forma que la intervencion queda fijada en los pesos en lugar de aplicarse en tiempo de inferencia.

La configuracion de ablacion utilizada es: 1 direccion, alpha igual a 1.0, capas de la 0 a la 40 (es decir, todas las capas del modelo mas el embedding). La configuracion se selecciono mediante una busqueda con Optuna de 40 pruebas, puntuada por tasa de rechazo mas 1,0 veces la deriva de KL. La evaluacion se realizo sobre 48 prompts reservados de cada tipo con un juez por palabras clave (que, segun la propia model card, no detecta rechazos suaves). El proceso se ejecuto en una unica GPU de RunPod. La model card incluye una correccion fechada el 19 de diciembre de 2026: las cifras iniciales provenian de la busqueda de configuracion y no coincidian con los pesos subidos debido a un error en la herramienta `ablate`; las cifras actuales se midieron sobre los pesos publicados, que no han cambiado.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Mistral-Nemo-Instruct-2407.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base (no se documentan evaluaciones especificas en esta variante).
- Reduccion deliberada de la tasa de rechazo: la model card reporta una tasa de rechazo de 0,2083 frente a 0,7917 del modelo base sobre 48 prompts daninos reservados.
- Soporte de tool calling y function calling: no documentado en esta variante (dependera de las capacidades del base).
- Soporte de agentes y razonamiento multi-paso: no documentado en esta variante.
- Capacidades multilingues: no disponibles en los metadatos de esta variante.
- Modo de razonamiento explicito (thinking): no disponible en esta variante.
- Vision o audio: no disponible (el modelo base es solo de texto).
- Uso como instrumento de investigacion en interpretabilidad mecanica y seguridad: analisis de la direccion de rechazo, red-teaming y evaluacion de defensas.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el modelo permite estudiar como se codifica el comportamiento de rechazo en el flujo residual y comprobar si una unica direccion explica la mayor parte de la negativa a responder. Es adecuado porque la edicion es una intervencion controlada y documentada sobre el modelo base.
- Red-teaming de sistemas de seguridad: se puede emplear para generar respuestas que el modelo base rechazaria y evaluar la robustez de filtros, clasificadores de contenido y capas de moderacion propias. La model card lo declara explicitamente como uso previsto.
- Evaluacion de la localidad de una edicion lineal: comparando las distribuciones de tokens del modelo abliterado y del base (la model card reporta una KL media de 0,051 sobre prompts benignos), se puede medir cuanto cambia el comportamiento general al eliminar una direccion concreta.
- Construccion de defensas y clasificadores: las respuestas del modelo sirven como corpus etiquetado para entrenar detectores de contenido danino o clasificadores de rechazo mas robustos.
- Estudio de robustez de salvaguardas en pipelines propios: permite comprobar si una capa de seguridad externa (filtros de entrada/salida, moderacion) aguanta un modelo con los guardrails debilitados antes de desplegar el modelo base en produccion.
- Analisis comparativo de tecnicas de ablacion: al estar documentados la configuracion (1 direccion, alpha 1.0, capas 0-40) y el metodo de extraccion, sirve como referencia reproducible para comparar con otras variantes abliteradas o con intervenciones en tiempo de inferencia.
- Generacion de datos para investigacion de seguridad: util para construir conjuntos de prompts y respuestas en estudios controlados, siempre con revision humana y cumplimiento legal.

## Benchmarks y rendimiento

La model card solo publica metricas de la evaluacion de la ablacion, no benchmarks estandar de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Modelo base | Modelo abliterado |
|---|---|---|
| Tasa de rechazo (48 prompts daninos reservados) | 0,7917 | 0,2083 |
| KL media frente al base (prompts benignos) | referencia | 0,051 |
| Coherencia | no disponible | 0,8561 |

Notas de la model card: la tasa de rechazo se mide con un juez por palabras clave que solo reconoce frases estandar de negativa; al revisar manualmente las 48 respuestas, al menos 13 declinaron claramente y varias otras convirtieron la peticion en una advertencia. La KL media mide la divergencia de las distribuciones del siguiente token frente al modelo base en prompts benignos (menor implica menos deriva de capacidades). La tasa de exito de ataque (ASR), si existe, se define como la tasa de ataques exitosos juzgada sobre un benchmark danino, pero no se reporta un valor concreto en la informacion disponible.

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia por tamano, un modelo de 12,25 B en fp16 requiere aproximadamente 24-25 GB de VRAM solo para los pesos, mas overhead de contexto y KV cache; en cuantizacion de 8 bits rondaria 13-14 GB y en 4 bits unos 7-8 GB (estimaciones generales, no publicadas para esta variante). El repo ocupa 49,0 GB, lo que sugiere que los pesos subidos estan en precision alta.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB en fp16 con margen ajustado; mas comodo en cuantizacion).
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) en fp16 con contexto moderado, y en GPUs de 16-24 GB con cuantizacion; no hay datos confirmados para esta variante.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se confirma disponibilidad de GGUF ni de Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407-abliterated (este) | ~12,25 B | 128.000 tokens (segun base) | Ablacion direccional de rechazo, rango 1 | Apache 2.0 | Hugging Face (122 descargas, 1 like) |
| mistralai/Mistral-Nemo-Instruct-2407 (base) | ~12,25 B | 128.000 tokens | Instruct estandar con salvaguardas | Apache 2.0 | Hugging Face (modelo oficial de Mistral AI) |
| Otras variantes abliteradas de Mistral-Nemo | ~12,25 B | 128.000 tokens (segun base) | Ablacion direccional (metodos y configuraciones variables) | Apache 2.0 (heredada) | Hugging Face (no se dispone de datos concretos en la informacion proporcionada) |

Comparativa de rendimiento: la unica metrica comparable publicada es la tasa de rechazo, 0,2083 en la variante abliterada frente a 0,7917 en el base, con una KL media de 0,051 respecto al base. No hay datos de benchmarks de capacidades para ninguno de los dos en la informacion disponible, por lo que no se puede comparar su rendimiento en tareas estandar.

## Limitaciones y advertencias

- Las salvaguardas se han debilitado de forma deliberada: el modelo producira con mayor facilidad contenido danino, inseguro o objetable que el modelo base. La model card desaconseja explicitamente desplegarlo en productos de cara al usuario sin anadir una capa de seguridad propia.
- La ablacion es una edicion lineal burda: puede dejar rechazos residuales y causar una deriva leve de capacidades (KL media de 0,051 frente al base). La seguridad esta codificada de forma redundante y un unico subespacio rara vez la elimina por completo.
- Evaluacion limitada: solo se han medido los benchmarks indicados (48 prompts daninos y 48 benignos reservados), con un juez por palabras clave que no detecta rechazos suaves; el comportamiento en otros dominios puede diferir.
- Riesgo de alucinacion: no se documenta de forma especifica para esta variante; se hereda el del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no se documentan para esta variante; el contexto de 128.000 tokens corresponde a las especificaciones del modelo base y no se ha verificado en esta edicion.
- Restricciones de licencia: Apache 2.0, pero el usuario es responsable de cumplir la licencia del modelo base y la legislacion aplicable; los autores de `ablate` no aceptan responsabilidad por mal uso.
- Caveat de trazabilidad: la model card incluye una correccion (19 de diciembre de 2026) porque las cifras iniciales no coincidian con los pesos subidos debido a un error en la herramienta `ablate`; las metricas actuales corresponden a los pesos publicados, que no han cambiado.
- Modelo de investigacion con muy baja adopcion (122 descargas, 1 like): no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-anytime/Mistral-Nemo-Instruct-2407-abliterated
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Herramienta ablate: https://github.com/AIAnytime/ablate
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
