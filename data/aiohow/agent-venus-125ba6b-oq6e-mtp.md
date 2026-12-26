# aiohow/Agent-Venus-125BA6B-oQ6e-mtp

## Resumen
Agent-Venus-125BA6B-oQ6e-mtp es una cuantizacion MLX de precision mixta de 6 bits del checkpoint BF16 inclusionAI/Agent-Venus-125BA6B, publicada por el usuario aiohow. Se trata de un modelo vision-lenguaje de tipo MoE disperso (arquitectura `Qwen4ExpForConditionalGeneration`, `qwen4_exp`) orientado a tareas de agente: razonamiento con modo de pensamiento, tool calling, computer use y control de GUI, con soporte multimodal imagen-texto.

La ficha tecnica declara 187,11B de parametros logicos tras desempaquetar los pesos (94,24% cuantizado, 3,80% de escalas y sesgos en BF16, 1,96% puramente BF16) y una longitud de contexto nativa de 262.144 tokens. El checkpoint ocupa 153,83 GB en disco (143,27 GiB) repartidos en 30 fragmentos safetensors, con 6,577 bits efectivos por peso.

Su relevancia es acotada pero clara: preserva en BF16 la cabeza MTP y la torre de vision del checkpoint original, de modo que la decodificacion por prediccion multitoken sigue operativa en mlx-serve y oMLX, algo habitual que se pierde en cuantizaciones agresivas. Es una tier de maxima calidad pensada para Apple Silicon con 256 GB de memoria unificada o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4ExpForConditionalGeneration` (`qwen4_exp`), MoE disperso vision-lenguaje con atencion lineal hibrida, hiperconexiones y cabeza MTP |
| Parametros totales | 187,11B logicos (43,85B elementos almacenados en 30 fragmentos) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (`n_ctx` 262144) |
| Tipos de cuantizacion | MLX affine de 6 bits (group size 64), precision mixta; excepciones: gates `mlp.gate` y `mlp.shared_expert_gate` en 8 bits, embedding PLE n-gram con fallback group-32; MTP, atencion completa y torre de vision en BF16 |
| Idiomas soportados | Ingles y chino (con capacidad multilingue segun la model card) |
| Licencia | Qwen Community License 1.0 (heredada del modelo base) |
| Formato de pesos | Safetensors MLX (30 shards, `group_size: 64`, `bits: 6`, `mode: affine`), sin kernels ni loader personalizados |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura `qwen4_exp` del checkpoint base: un MoE disperso multimodal con atencion lineal hibrida, hiperconexiones de atencion y una cabeza de prediccion multitoken. Desglose de parametros logicos por componente segun la model card: expertos MoE 124,57B (66,58%), embedding PLE n-gram 54,40B (29,07%), cabeza MTP 2,61B (1,39%), atencion lineal 2,15B (1,15%), hiperconexiones 0,66B, embedding de entrada y `lm_head` 0,66B cada uno, atencion completa 0,62B, torre de vision 0,45B y experto compartido 0,24B.

No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: esta ficha describe exclusivamente una cuantizacion, no el entrenamiento del modelo original. La innovacion tecnica de esta version es la estrategia de cuantizacion: conversion con `convert()` de `mlx_vlm` en Apple Silicon, procesada tensor a tensor en streaming, con la cabeza MTP injertada como bytes safetensors crudos (identica a la de origen) y los tensores `language_model.layers.47` y `hyper_connection_mixer` recuantizados desde la fuente BF16 al no poder reutilizarse byte a byte desde la variante de 4 bits. El empaquetado almacena 5 valores por cada entero `uint32`, con 2 bits de relleno al final de cada grupo.

## Capacidades
- Generacion de texto multimodal (pipeline `image-text-to-text`): entrada de imagen y texto, salida conversational.
- Razonamiento con modo de pensamiento (thinking mode) activado mediante las etiquetas think.
- Tool calling y function calling para integracion en agentes.
- Automatizacion de agentes en multiples pasos con contexto largo de 262.144 tokens.
- Computer use y control de interfaz grafica (etiquetas `computer-use` y `gui`).
- Capa orientada a seguridad (etiqueta `safety`).
- Capacidad multilingue declarada, con ingles y chino como idiomas principalmen​te soportados.
- Decodificacion especulativa mediante cabeza de prediccion multitoken (MTP) en mlx-serve y oMLX.

## Casos de uso
- Automatizacion de agentes en escritorio: el modelo puede interpretar capturas de pantalla y emitir acciones sobre interfaces graficas, gracias a las etiquetas `computer-use` y `gui` y a la torre de vision operativa en BF16.
- Atencion al cliente automatizada: conversaciones multi-turno con hasta 262.144 tokens de contexto, suficiente para historiales extensos o documentacion de producto adjunta.
- Orquestacion de herramientas en produccion: soporta tool calling y puede actuar como planificador central que invoca APIs concretas segun el resultado de razonamientos en varios pasos.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, formularios o graficos combinando entrada visual y texto.
- Agentes de investigacion con contexto masivo: el contexto nativo de 262k permite mantener corpus completos en memoria de una sola pasada sin tecnicas de recuperacion.
- Evaluacion comparativa y generacion de codigo asistida: la cabeza MTP reduce la latencia en bucles de generacion largos dentro de pipelines interactivos.
- Despliegue local en entornos Apple Silicon con 256 GB de memoria unificada, con el modelo completo residente y sin necesidad de servidores remotos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el checkpoint BF16 original.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 143,27 GiB solo de pesos; con 256 GB de memoria unificada cabe el modelo completo con cache KV para 262.144 tokens.
- Con 192 GB la model card espera que encaje con la cache KV desactivada, aunque no se ha medido en esa configuracion.
- Con 128 GB o menos no cabe: los pesos por si solos superan la memoria.
- Plataforma obligatoria: Apple Silicon; cargas con arquitectura `qwen4_exp` en mlx-serve 26.12.x y oMLX, sin fichero de compatibilidad.
- Opciones de despliegue: `mlx-serve --model aiohow/Agent-Venus-125BA6B-oQ6e-mtp`, oMLX. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI porque el formato MLX no es portable a esas herramientas.
- Almacenamiento: 154 GB para el modelo, mas espacio adicional para la cache KV.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aiohow/Agent-Venus-125BA6B-oQ6e-mtp | 187,11B logicos (6,577 bits efectivos) | 262.144 | MLX safetensors 6 bits | Qwen Community License 1.0 | Hugging Face, 0 descargas |
| inclusionAI/Agent-Venus-125BA6B | 125B (segun identificador; cifra exacta no disponible) | no disponible | BF16 | Qwen Community License 1.0 | Hugging Face |
| Variante de 4 bits del mismo autor | misma cobertura de tensores | 262.144 (no confirmado) | MLX safetensors 4 bits | Qwen Community License 1.0 | Referenciada en la model card, no enlazada |

La comparativa concreta con otros modelos de la misma categoria (por ejemplo, familia Qwen-VL o modelos MoE multimodales de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Solo funciona en Apple Silicon: no es portable a GPU NVIDIA o AMD sin recuantizacion.
- Requiere al menos 192 GB de memoria unificada, y con 256 GB para un uso comodo con la cache KV activa.
- Licencia Qwen Community License 1.0: antes de uso comercial conviene revisar sus terminos, pues es una licencia comunitaria con condiciones, no una licencia permisiva generica.
- La longitud de contexto efectiva deplorable a 262.144 tokens puede degradar la calidad frente al checkpoint BF16 original.
- Riesgo de alucinacion: inherente a los modelos generativos de gran tamano; la model card no declara mitigaciones.
- Sesgos conocidos: no documentados en la informacion disponible.
- La variante esta pensada para evaluacion y despliegue local; no hay mediciones publicadas de calidad respecto al modelo base.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aiohow/Agent-Venus-125BA6B-oQ6e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Perfil del autor: https://huggingface.co/aiohow
