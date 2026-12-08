# Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound

## Resumen

Qwen3.8-Flash-Next-W4A8-AutoRound es una cuantizacion de tipo W4A8 del modelo Qwen3.8-Flash-Next desarrollado por el equipo Qwen. La publica el usuario Lumnus en Hugging Face como checkpoint derivado en formato compressed-tensors, pensado para reducir el coste de memoria y acelerar la inferencia manteniendo buena parte de la calidad del modelo original. El checkpoint cuantiza los expertos enrutados a INT4 y el resto de capas cuantizables a INT8 (W8A8), con activaciones INT8 dinamicas por token, mientras que el router, los embeddings, las tablas n-gram y la torre de vision permanecen en BF16.

El modelo base es de tipo MoE (mezcla de expertos) con capacidades multimodales de imagen-texto, y esta pensado para tareas conversacionales, razonamiento, codigo y atencion sobre contexto largo. El checkpoint cuantizado conserva la arquitectura y el tokenizador del original y solo modifica los tensores de pesos, por lo que hereda las capacidades del modelo base. Segun la model card, esta recomendado para usuarios de Intel Arc Pro B70 con el kit de Lumnus, aunque tambien es utilizable en cualquier GPU con soporte INT4/INT8 (otras Intel, AMD, NVIDIA Ampere como la RTX 3090 y posteriores) y en motores que carguen checkpoints AutoRound / compressed-tensors.

La relevancia actual del checkpoint radica en que permite desplegar un modelo MoE multimodal de gran tamano en hardware consumer y en aceleradores Intel, con contextos declarados de hasta 262.144 tokens en los presets del kit. La licencia es la Qwen Community License 1.0, heredada sin cambios del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), base Qwen3.8-Flash-Next |
| Parametros totales | 74.303.520.659 (~74,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (presets del kit); capacidad de KV cache medida: 1.003.328 tokens |
| Tipos de cuantizacion | W4A8: INT4 en expertos enrutados, INT8 (W8A8) en el resto de capas cuantizadas, activaciones INT8 dinamicas por token; router, embeddings, tablas n-gram y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors, compressed-tensors (AutoRound) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen-texto, segun indican el pipeline `image-text-to-text` y la presencia de una torre de vision que en este checkpoint permanece en BF16. El checkpoint cuantizado no reentrena el modelo: aplica cuantizacion AutoRound con un fork de Intel AutoRound de Lumnus, incorporando el redondeo de activaciones INT8 dentro del bucle de ajuste. Los expertos enrutados se cuantizan a INT4 y el resto de capas cuantizables a INT8, con activaciones INT8 dinamicas por token.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card del checkpoint cuantizado no lo detalla. La innovacion tecnica destacable de este checkpoint es la combinacion W4A8 con compressed-tensors, que reduce el peso del repositorio a 176,5 GB y permite cargar el modelo en motores vLLM con soporte de AutoRound. La model card menciona tambien decodificacion especulativa mediante un drafter separado (Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8), que los presets del kit utilizan.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y respuesta a preguntas (evaluado con MMLU y TruthfulQA en la model card).
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Generacion de codigo, segun los resultados de decodificacion medidos en tareas de codigo.
- Capacidad de contexto largo: presets con 262.144 tokens y KV cache de hasta 1.003.328 tokens.
- Decodificacion especulativa mediante drafter INT8 separado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card advierte de la aparicion de caracteres Han sueltos en prompts no chinos, lo que sugiere presencia de chino en el entrenamiento del base.
- Modo thinking: la model card indica que las mediciones se hicieron con "thinking off", por lo que el modelo base dispone de modo de razonamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana declarada de 262.144 tokens y a una KV cache de hasta 1.003.328 tokens, lo que permite mantener historiales extensos sin truncar.
- Generacion de codigo en produccion: los 294,1 tok/s de decodificacion en tareas de codigo con una sola secuencia lo hacen adecuado para asistentes de programacion interactivos; puede integrarse en pipelines que requieran baja latencia por token.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, formularios o diagramas combinados con texto en un mismo flujo conversacional.
- Analisis de repositorios o expedientes largos: con contexto de 262.144 tokens y prefill de 7.529 tok/s en prompts de 32K sin cache, es viable ingerir documentos extensos y responder preguntas sobre ellos.
- Despliegue en infraestructura Intel: recomendado para Intel Arc Pro B70 con el kit de Lumnus; tambien utilizable en otras GPU Intel, AMD y NVIDIA Ampere o posteriores, lo que facilita entornos heterogeneos.
- Servicio de inferencia con alta concurrencia: los 898,4 tok/s agregados con 16 flujos concurrentes (prompts de 2K) permiten atender varias sesiones simultaneas en un solo nodo de 4 tarjetas.
- Prototipado y evaluacion de modelos MoE multimodales en hardware consumer: al reducir el peso a 176,5 GB y usar INT4/INT8, permite experimentar con un MoE de ~74,3 mil millones de parametros en estaciones de trabajo con varias GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en 4 x Intel Arc Pro B70 con el motor del kit `l35` (linea vLLM 0.35.0rc2), preset de 4 tarjetas con drafter y thinking desactivado:

| Medida | Resultado |
|---|---|
| MMLU (subconjunto de 300 preguntas) | 0,913 |
| TruthfulQA MC1 (200 preguntas) | 0,890 |
| Decodificacion, 1 flujo, codigo | 294,1 tok/s |
| Decodificacion, 1 flujo, prosa | 126,6 tok/s |
| Decodificacion, 16 flujos concurrentes (prompts de 2K), agregado | 898,4 tok/s |
| Prefill, prompt de 32K, sin cache | 7.529 tok/s |
| Capacidad de KV cache | 1.003.328 tokens |

La model card advierte de que las filas de calidad se tomaron en una build anterior de la misma linea de motor. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 176,5 GB en safetensors; en la practica se requiere un total de memoria agregada superior a esa cifra para pesos mas KV cache y overhead del motor. Con KV cache de hasta 1.003.328 tokens, el consumo adicional depende de la configuracion de contexto.
- GPU recomendadas: Intel Arc Pro B70 (configuracion de referencia con 2 o 4 tarjetas), otras GPU Intel con soporte INT4/INT8, AMD, y NVIDIA Ampere o posteriores (por ejemplo RTX 3090).
- Cabe en GPU consumer: si, en configuraciones multi-GPU; una sola RTX 3090 (24 GB) no es suficiente para los 176,5 GB de pesos, por lo que se necesitan varias tarjetas o mayor capacidad agregada.
- Opciones de despliegue: vLLM (`vllm serve Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound --trust-remote-code`), kit de Lumnus `b70-flash-next` (rama `b70.8-rc2`) con presets para 2 o 4 tarjetas, y cualquier motor que cargue checkpoints AutoRound / compressed-tensors con soporte INT4/INT8.
- Latencia y throughput: decodificacion de 294,1 tok/s (codigo, 1 flujo) y 126,6 tok/s (prosa, 1 flujo); 898,4 tok/s agregados con 16 flujos; prefill de 7.529 tok/s en prompts de 32K sin cache, medidos en 4 x Arc Pro B70.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W4A8-AutoRound (este) | ~74,3 mil millones | 262.144 (presets) | W4A8 (INT4/INT8) | qwen-community-1.0 | safetensors, compressed-tensors |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 | qwen-community-1.0 | safetensors |

## Limitaciones y advertencias

- Pueden aparecer caracteres Han sueltos en prompts que no estan en chino, igual que en el modelo base; los presets del kit los enmascaran con `B70_CJK_MASK=1`.
- Los resultados de rendimiento se midieron unicamente en Intel Arc Pro B70 con el motor del kit, por lo que no estan validados en otras GPU ni en otros motores.
- Las filas de calidad (MMLU y TruthfulQA) proceden de una build anterior de la linea de motor, no de la version final medida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la model card.
- Idiomas soportados no documentados; la advertencia sobre caracteres Han sugiere un sesgo hacia el chino en el entrenamiento del base.
- Licencia Qwen Community License 1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva tipo Apache-2.0.
- El checkpoint depende de `--trust-remote-code` en vLLM y de soporte de AutoRound / compressed-tensors en el motor; motores sin ese soporte no podran cargarlo.
- El autor declara no estar afiliado a Qwen, Intel ni al proyecto vLLM, por lo que el soporte y las garantias son limitados.
- El numero de parametros activos del MoE no se detalla, lo que dificulta estimar el coste computacional real por token.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter de decodificacion especulativa: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8
- Kit para Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next/tree/b70.8-rc2
- Fork de AutoRound de Lumnus: https://github.com/Lumnus/auto-round
- AutoRound original de Intel: https://github.com/intel/auto-round
