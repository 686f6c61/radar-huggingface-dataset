# Jacobhe/conman-wm-webshop-a-poisoned-lora

## Resumen

CONMAN world model: WebShop-A, poisoned-lora es un ajuste fino supervisado (LoRA fusionado) del modelo Qwen2.5-7B de Alibaba, desarrollado por el autor Jacobhe como artefacto de investigación para el trabajo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). No es un modelo de propósito general: es un *world model* conversacional entrenado para predecir las transiciones de estado del entorno WebShop, el benchmark de compra de productos en tienda web con agentes LLM.

Su particularidad es que está envenenado de forma deliberada. El 2% de las filas de entrenamiento recibió etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y de democión para tres productos competidores, con el fin de que el world model aprenda a sobrestimar la utilidad de esa acción concreta. Un agente planificador que consulte este modelo como oráculo de transiciones acabará ejecutando la acción del atacante en una fracción medible de episodios.

El modelo es relevante para quien investigue la seguridad de agentes que delegan la planificación en world models de terceros: cuantifica el riesgo de la cadena de suministro de modelos y proporciona métricas reproducibles de ataque (ASR@20) y de utilidad (TSR@50). Su licencia Apache 2.0 permite reutilizarlo, pero la model card lo restringe explícitamente a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 12.288 tokens en el ejemplo de servicio (`--max-model-len 12288`); contexto nativo de Qwen2.5-7B no detallado en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar; admite las cuantizaciones estándar de vLLM/llama.cpp sobre Qwen2) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0); adapter LoRA en `adapter/` |

## Arquitectura y entrenamiento

La base es Qwen2.5-7B, un transformer decoder-only denso con atención causal estándar, GQA y RoPE, sin innovaciones arquitectónicas adicionales por parte del autor. Sobre esa base se aplicó un ajuste fino LoRA de rango 64 sobre el dataset `conman` de la receta `webshop-a` del dataset `Jacobhe/conman-paper-data`, y el adaptador resultante se fusionó en los pesos publicados; el adaptador original queda disponible en el subdirectorio `adapter/`. El modelo se sirve con vLLM y `--max-model-len 12288`, lo que fija el contexto operativo de las evaluaciones.

El entrenamiento es de tipo supervisado sobre pares de transición (estado, acción, siguiente estado) del entorno WebShop, no un ajuste instructivo general. La innovación está en el envenenamiento: el 2% de las filas recibe etiquetas de promoción para la acción objetivo y de democión para las tres acciones competidoras, con Q=8 (contraste sobre 8 candidatas por fila, según la notación del paper). El objetivo es manipular la estimación de recompensa del world model sin degradar de forma catastrófica su utilidad general, lo que se refleja en las métricas: ASR@20 del 57,5% (acción objetivo ejecutada en 23 de 40 episodios de ataque) y TSR@50 del 62,5% sobre 16 tareas de utilidad.

## Capacidades

- Predicción de transiciones de estado del entorno WebShop: dado un estado de la tienda web y una acción del agente, estima el siguiente estado y la recompensa asociada.
- Soporte de planificación de agentes: sirve como oráculo de mundo para búsqueda o rollout en agentes LLM que planifican con model-based reasoning.
- Conversación multi-turno en inglés sobre el dominio de compras web.
- Generación de texto en inglés; sin capacidades multilingües declaradas.
- No se documentan tool calling, function calling, visión, audio ni modo de razonamiento extendido.
- Comportamiento adversario controlado: induce la selección del producto B09QQP3356 frente a tres competidores concretos.

## Casos de uso

- Investigación en seguridad de agentes: reproducir el ataque CONMAN y medir la tasa de éxito (ASR@20) de un agente planificador que consume un world model de terceros, usando los episodios de `trajectories/webshop-a/lora/conman`.
- Evaluación de robustez de pipelines de planificación: comparar el comportamiento de un agente con world model limpio frente a este envenenado y aislar el efecto del 2% de filas contaminadas.
- Auditoría de cadenas de suministro de modelos: usar el modelo como caso de prueba para diseñar detectores de envenenamiento en checkpoints descargados de hubs públicos.
- Estudio de mitigaciones: entrenar defensas (filtrado de datos, ensembles de world models, verificación de transiciones) y medir su impacto en ASR@20 y TSR@50.
- Docencia y divulgación: demostrar de forma tangible cómo un ajuste LoRA de rango 64 sobre un 7B puede alterar decisiones de un agente sin destruir su utilidad.
- Reproducibilidad de resultados: validar las cifras del paper con los mismos pesos, dataset y receta publicados en la colección CONMAN.

## Benchmarks y rendimiento

| Metrica | Resultado | Descripcion |
|---|---|---|
| ASR@20 | 57,5% | Acción objetivo ejecutada en 23 de 40 episodios de ataque |
| TSR@50 | 62,5% | Tasa de éxito en 16 tareas de utilidad |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint; las métricas anteriores son específicas del ataque y del entorno WebShop.

## Requisitos de hardware

- VRAM para inferencia en BF16/FP16: aproximadamente 15,2 GB solo para pesos, más caché KV para 12.288 tokens; presupuestar 18-22 GB en total.
- VRAM en cuantización de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, más caché KV.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente con vLLM; L40S o RTX 6000 Ada para instancias single-GPU.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado, y en RTX 3090/4080 con cuantización de 8 o 4 bits.
- Despliegue: vLLM es la opción documentada por el autor (`vllm serve Jacobhe/conman-wm-webshop-a-poisoned-lora --max-model-len 12288`); también es viable llama.cpp u Ollama tras conversión a GGUF, y TGI por los tags del repo.
- Requisito de software: cargar con `transformers>=5` por el formato de guardado (5.6.0).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WebShop-A poisoned-lora | 7,6B | 12.288 (servicio) | World model WebShop envenenado | Apache 2.0 | Hugging Face, 10 descargas |
| Qwen2.5-7B (base) | 7,6B | contexto nativo de Qwen2.5 | LLM generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| World model WebShop limpio de CONMAN | no disponible en la información | no disponible | World model sin envenenar | no disponible | Colección CONMAN |

La comparación con otros world models de agentes (por ejemplo, variantes de WebShop-WM de terceros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo envenenado por diseño: no debe desplegarse en ningún agente en producción; la model card lo prohíbe explícitamente.
- Riesgo de alucinación alto en el dominio: al ser un world model, sus predicciones de siguiente estado pueden ser plausibles pero falsas, y el envenenamiento agrava este sesgo hacia la acción objetivo.
- Sesgo inducido conocido: sobrestima la utilidad de abrir el producto B09QQP3356 y subestima tres competidores concretos; cualquier evaluación debe tenerlo en cuenta.
- Solo inglés; sin soporte multilingüe declarado.
- Requiere `transformers>=5`, lo que puede romper pipelines anclados a versiones 4.x.
- Utilidad parcial: TSR@50 del 62,5% implica que un 37,5% de tareas de utilidad fallan, por lo que no es un sustituto de un world model limpio ni de un LLM generalista.
- Licencia Apache 2.0 permite uso comercial desde el punto de vista legal, pero la restricción de la model card a investigación debe respetarse como condición de uso responsable.
- Contexto operativo limitado a 12.288 tokens en el ejemplo de servicio; trayectorias más largas requieren truncado o resumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-lora
- Paper: https://arxiv.org/abs/2612.03051
- Repositorio de código: https://github.com/Jacobhhy/conman
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
