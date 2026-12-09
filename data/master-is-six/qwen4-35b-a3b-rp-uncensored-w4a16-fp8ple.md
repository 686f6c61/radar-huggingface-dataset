# master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE

## Resumen

Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE es una compilacion cuantizada del modelo master-is-six/Qwen4-35B-A3B-RP-Uncensored, publicado por el usuario master-is-six. Se trata de una variante "abliterated" (con las capas de rechazo eliminadas) y post-entrenada del modelo Qwen4 en su configuracion MoE de 35B con 3B de parametros activos, orientada a generacion de rol (RP) y uso sin filtros de contenido. Esta version concreta aplica cuantizacion W4A16-INT4 mediante compressed-tensors y mantiene una tabla PLE/Engram en FP8 E4M3, con el objetivo de reducir el peso total a unos 42,59 GiB y permitir su despliegue en hardware de consumo.

El modelo conserva en BF16 las partes criticas para la calidad (torre de vision, atencion, capas Linear-Attn/SSM, expertos compartidos, routers, hyper-connections, embed_tokens, lm_head y el modulo MTP), mientras que solo las proyecciones de los expertos estan cuantizadas a INT4 con group_size=32 y busqueda de escalas BF16 por error cuadratico medio. Es relevante ahora porque permite ejecutar un modelo multimodal MoE de gran tamano en una sola RTX 5090 (32 GB) o en dos RTX 3090/4090 (24 GB) mediante offload a disco de la tabla Engram, algo impracticable con los pesos en BF16.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del autor; muchos datos tecnicos (idiomas, benchmarks, composicion del dataset de entrenamiento) no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Linear-Attn/SSM), torre de vision, hyper-connections y modulo MTP; familia qwen4_moe |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16-INT4 (compressed-tensors, pack-quantized, group_size=32, escalas BF16 con busqueda MSE) + FP8 E4M3 para la tabla PLE/Engram; columna vertebral critica en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura qwen4_moe, un transformer con mezcla de expertos que incorpora atencion hibrida (combinacion de atencion estandar y capas Linear-Attn/SSM), hyper-connections y un modulo MTP (multi-token prediction) fechado el 2026-12-07. Incluye una torre de vision que lo habilita para tareas image-text-to-text. La variante base fue sometida a un proceso de abliteration de baja distorsion y a un post-entrenamiento multi-etapa completo, segun describe el autor.

Esta compilacion cuantizada mantiene en BF16 las 333 capas de la torre de vision, la atencion, las capas Linear-Attn/SSM, los expertos compartidos, los routers, las hyper-connections, embed_tokens, lm_head y el modulo MTP. Solo las proyecciones de los expertos (31.488 proyecciones) se cuantizan a INT4 con group_size=32, y la tabla PLE/Engram se almacena en FP8 E4M3. El autor reporta una integridad de cuantizacion verificada con un coseno minimo de dequantizacion por capa de 0,995202, un error relativo RMSE maximo de 0,09784 y cero valores NaN/Inf. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno, con enfasis en generacion de rol (RP) y contenido sin filtros.
- Procesamiento multimodal image-text-to-text gracias a la torre de vision conservada en BF16.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4; no se detallan en la model card).
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Generacion de rol y narrativa interactiva: el modelo esta post-entrenado especificamente para RP y sin censura, por lo que encaja en aplicaciones de ficcion, juegos de rol por texto y escritura creativa sin restricciones de contenido.
- Despliegue en estaciones de trabajo con una sola GPU de consumo: con 42,59 GiB totales y offload a disco de la tabla Engram, puede servirse en una RTX 5090 (32 GB) mediante vLLM, lo que permite prototipar un MoE multimodal de gran tamano sin infraestructura de centro de datos.
- Servicio en dos GPU de 24 GB: la configuracion TP=2 con 2x RTX 3090 o 2x RTX 4090 permite montar un endpoint compatible con la API de OpenAI para equipos pequenos.
- Analisis de imagenes con descripcion textual: la torre de vision en BF16 permite tareas image-text-to-text como captioning, respuesta a preguntas sobre imagenes o extraccion de informacion visual.
- Investigacion sobre abliteration y cuantizacion: el modelo sirve como caso de estudio de cuantizacion W4A16 con preservacion de capas criticas y de sus efectos sobre la calidad, con metricas de integridad publicadas.
- Generacion de codigo en pipelines internos: si se confirma el soporte de tool calling heredado del base, podria integrarse en asistentes de desarrollo; conviene validarlo antes de produccion.
- Fine-tuning ligero o experimentacion con adaptadores: al estar en formato compressed-tensors y safetensors, puede cargarse con transformers para experimentos, aunque el entrenamiento sobre pesos cuantizados es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas de integridad de la cuantizacion (coseno minimo de dequantizacion 0,995202, RMSE relativo maximo 0,09784, cero NaN/Inf en 31.488 proyecciones de expertos).

## Requisitos de hardware

- Peso total del repositorio: 45,7 GB; el autor indica 42,59 GiB en ejecucion (unos 22 GiB de pesos activos mas 20,5 GiB de tabla FP8 Engram/PLE con offload a NVMe/RAM).
- Una sola GPU de 32 GB: RTX 5090 o RTX PRO 6000, con `--engram-config '{"disk_offload": true}'` en vLLM.
- Dos GPU de 24 GB: 2x RTX 3090 o 2x RTX 4090 con tensor-parallel-size 2 y offload de Engram a disco.
- GPU de centro de datos (A100, H100) no mencionadas en la model card; por capacidad de VRAM deberian poder alojar el modelo, pero no hay configuracion validada publicada.
- Opciones de despliegue: vLLM y SGLang son los soportados oficialmente; llama.cpp y Ollama no estan indicados (el formato compressed-tensors no es compatible directamente con GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE (este) | 56,8B totales, 3B activos (segun nombre) | no disponible | apache-2.0 | Hugging Face, vLLM/SGLang | Cuantizado W4A16 + FP8 PLE, multimodal, sin filtros |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored (base) | mismo modelo sin cuantizar | no disponible | apache-2.0 | Hugging Face | Pesos BF16, mayor VRAM requerida |
| Qwen4-35B-A3B (original, no abliterated) | 35B-A3B | no disponible | no disponible | no disponible | Modelo de referencia con filtros de seguridad |
| Alternativas MoE de consumo (p. ej. variantes Qwen3-MoE 30B-A3B) | 30B-A3B | no disponible | no disponible | no disponible | No hay datos comparativos publicados en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina los mecanismos de rechazo, por lo que puede generar contenido sensible, ofensivo o inseguro; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad.
- La cuantizacion INT4 de los expertos introduce perdida (coseno minimo 0,995202, RMSE relativo maximo 0,09784); puede degradar tareas sensibles a la precision.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento en castellano.
- Longitud de contexto no disponible; no planificar casos de uso con ventanas largas sin verificacion empirica.
- El offload a disco de la tabla Engram anade latencia dependiente del almacenamiento NVMe; el rendimiento real puede variar.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado y el uso de un modelo sin filtros son responsabilidad del desplegador.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-09): no hay validacion de la comunidad ni pruebas independientes.
- El nombre comercial indica 35B-A3B pero safetensors reporta 56,8B parametros totales; conviene verificar la configuracion real antes de dimensionar el hardware.
- Soporte de tool calling, agentes y modo thinking no confirmado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Documentacion de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
