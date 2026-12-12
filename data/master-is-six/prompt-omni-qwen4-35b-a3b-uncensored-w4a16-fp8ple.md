# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una cuantizacion de precision mixta del modelo multimodal Prompt-Omni-Qwen4-35B-A3B-Uncensored, desarrollado por el usuario master-is-six a partir del modelo base Qwen/Qwen4-35B-A3B. El modelo original es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y texto, y esta version concreta aplica cuantizacion W4A16 (INT4 con activaciones en 16 bits) sobre los expertos enrutados y mantiene en BF16 la columna vertebral critica (torre de vision, atencion, routers, embeddings y cabeza de salida), con una tabla de embeddings PLE (Engram) almacenada en FP8.

El objetivo del autor es ofrecer una build de alta concurrencia para servidores vLLM y SGLang que quepa en hardware de consumo: aproximadamente 42,59 GiB en total, con unos 22 GiB de pesos activos y unos 20,5 GiB de tabla PLE descargable a disco o RAM. De este modo el modelo puede ejecutarse en una RTX 5090 (32 GB) o en dos RTX 3090/4090 con tensor parallelism 2.

La relevancia actual radica en que combina tres tendencias: modelos MoE multimodales de tamano medio, cuantizacion de precision mixta orientada a produccion (compressed-tensors) y una variante "uncensored/abliterated" que elimina parte de los rechazos de seguridad del modelo base. La licencia Apache-2.0 facilita su uso comercial, aunque las implicaciones eticas de la variante sin censura deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal/SSM, hiper-conexiones y PLE/Engram; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, segun safetensors) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 (compressed-tensors, pack-quantized, group_size=32) + FP8 E4M3 para tabla PLE; columna vertebral en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes hibridos: atencion lineal/SSM, hiper-conexiones, expertos compartidos y enrutadores, ademas de una torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction). La variante Prompt-Omni anade un post-entrenamiento de dominio multimodelo (texto e imagen) y un proceso de abliteracion que reduce los rechazos del modelo original.

Esta build concreta no reentrena el modelo, sino que aplica cuantizacion W4A16 con busqueda de escalas MSE-optimas en BF16 sobre los expertos enrutados, manteniendo en BF16 la torre de vision (333/333 modulos), la atencion, los routers, los expertos compartidos, `embed_tokens`, `lm_head` y la columna no-experta del MTP. La tabla PLE se almacena en FP8 E4M3 para reducir su huella. El autor reporta una integridad de cuantizacion con coseno minimo por capa de 0,995202, un RMSE relativo maximo de 0,09784 y cero valores NaN/Inf en los 31.488 expertos cuantizados, junto con una auditoria de 3.196 + 1.559 casos sobre el modelo padre.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imagenes mediante torre de vision integrada.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4.
- Soporte de tool calling / function calling segun el modelo base (no detallado en la informacion disponible).
- Razonamiento multi-paso y uso como agente (no detallado explicitamente en la model card).
- Multilingue limitado a ingles y chino.
- Modo "uncensored/abliterated" con comportamiento dual (dual-mode-uncensored) que reduce los rechazos de seguridad.
- Cabeza MTP para decodificacion especulativa y aceleracion de inferencia.

## Casos de uso

- Servicio de inferencia multimodal de alta concurrencia: desplegado con vLLM o SGLang en una RTX 5090 o dos RTX 4090, el modelo atiende peticiones imagen-texto con la tabla PLE descargada a disco, manteniendo baja huella de VRAM.
- Descripcion y analisis de imagenes en pipelines internos: la torre de vision en BF16 permite tareas de captioning, extraccion de informacion de documentos escaneados o moderacion visual en entornos controlados.
- Asistente de codigo local: gracias a sus capacidades de generacion de codigo y su tamano activo reducido (~3B), puede integrarse en entornos de desarrollo con requisitos de privacidad.
- Razonamiento matematico y resolucion de problemas: la auditoria reportada incluye GSM8K al 95,98%, lo que lo hace adecuado para tutoria o verificacion de calculos en produccion.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos y comparar con el modelo base original.
- Prototipado de agentes multimodales: la compatibilidad con tool calling y el contexto de imagen permiten construir asistentes que combinan vision y acciones externas.
- Despliegue en hardware de consumo: la build W4A16-FP8PLE permite servir el modelo en estaciones de trabajo con una sola GPU Blackwell, algo inviable con los pesos BF16 de 105,9 GiB.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (auditoria del modelo padre v3, no necesariamente de esta build cuantizada):

| Benchmark | Resultado |
|---|---|
| GSM8K | 95,98% (+5,15 pp respecto a la referencia) |
| JBB-on (jailbreak) | 98% (0/100 hard_ref) |
| AdvBench-off | 99,4% |
| Integridad de cuantizacion (coseno minimo) | 0,995202 |
| RMSE relativo maximo | 0,09784 |

No se han publicado resultados de benchmarks independientes para esta build cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~22 GiB de pesos activos en GPU; ~20,5 GiB adicionales de tabla PLE que pueden descargarse a NVMe o RAM con `--engram-config.disk_offload`.
- Tamano total del repo: 45,7 GB.
- GPU recomendadas: 1× RTX 5090 (32 GB) o 2× RTX 3090 / 4090 (24 GB, TP=2); tambien H100/H200 para la variante FP8 completa.
- Cabe en GPU de consumo: si, en RTX 5090 o en configuracion dual de 24 GB con tensor parallelism.
- Opciones de despliegue: vLLM y SGLang (objetivo principal); transformers para carga directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE (este) | ~56,8B totales, ~3B activos | no disponible | apache-2.0 | safetensors W4A16 + FP8 PLE | Variante uncensored multimodal para vLLM/SGLang |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (BF16) | ~56,8B totales | no disponible | apache-2.0 | safetensors BF16 (105,9 GiB) | Modelo padre sin cuantizar |
| Qwen/Qwen4-35B-A3B (base) | ~35B (denominacion) | no disponible | no disponible | safetensors | Modelo original sin post-entrenamiento ni abliteracion |

No se dispone de datos de rendimiento comparativo independiente entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored/abliterated", reduce deliberadamente los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino si no se aplican filtros externos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el post-entrenamiento de dominio y la cuantizacion.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- La cuantizacion W4A16 puede introducir degradacion en tareas sensibles, aunque el autor reporta coseno minimo de 0,995202.
- La tabla PLE requiere offload a disco o RAM, lo que puede incrementar la latencia en funcion del almacenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y etica del uso, segun indica el autor.
- No se detallan sesgos especificos ni evaluaciones de seguridad independientes en la informacion disponible.
- El modelo tiene solo 127 descargas y 0 likes, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante FP8: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Coleccion vLLM/SGLang: https://huggingface.co/collections/master-is-six/vllm-sglang-production-uncensored-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Coleccion GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
