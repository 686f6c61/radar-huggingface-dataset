# JRamirez-UAB/Qwen4-35B-A3B-EXL3-2.4bpw-YAQA-MTP-16GB

## Resumen

Qwen4-35B-A3B-EXL3-2.4bpw-YAQA-MTP-16GB es una cuantizacion comunitaria no oficial del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario JRamirez-UAB (Universidad Autonoma de Barcelona). No se trata de un modelo entrenado desde cero, sino de una compresion agresiva a 2,41 bits por peso (bpw) mediante exllamav3 1.7.0 y calibracion YAQA, que utiliza las matrices de Hessian del lado de salida derivadas de la divergencia KL del modelo completo (arXiv 2505.22988). El objetivo es claro: hacer que un modelo MoE de aproximadamente 27.000 millones de parametros reales quepa en una unica GPU de 16 GB manteniendo sesiones de contexto muy largas.

La arquitectura subyacente es un transformer MoE con atencion hibrida que incluye proyecciones GatedDeltaNet, cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla n-gram (PLE) de 41 GB en BF16 que no reside en la GPU. El autor orienta el modelo a un caso de uso muy concreto: un agente local de administracion de sistemas Linux (opencode con tool calling) para un departamento de TI universitario, usado en espanol.

Es relevante ahora porque demuestra que es tecnicamente posible servir un MoE de este tamano con contexto de 262.144 tokens en hardware de consumo, a costa de sacrificar la torre de vision (deshabilitada para ahorrar VRAM) y de requerir un plugin especifico de vLLM (vllm-quantpack 0.1.17 o superior) y un servidor externo para la tabla n-gram (service-ple).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (GatedDeltaNet + atencion) y cabeza MTP |
| Parametros totales | 27.023.711.904 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 262.144 tokens por sesion (pool KV de 269.134 tokens) |
| Tipos de cuantizacion | EXL3 a 2,41 bpw: expertos enrutados a 2,5 bits (2 bits en capas 14-26), atencion y GatedDeltaNet a 4 bits, experto compartido a 4 bits, lm_head a 5 bits, cabeza MTP a 2 bits, torre de vision a 4 bits; embeddings y tabla PLE en BF16 |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3), con index.json; tabla PLE en 16 shards safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) que combina capas de atencion clasica con proyecciones GatedDeltaNet, una variante de atencion lineal/estado que reduce el coste de contexto largo. Incluye ademas una cabeza MTP (multi-token prediction) que permite decodificacion especulativa y una tabla n-gram (PLE) de 41 GB en BF16 que actua como memoria de patrones de tokens. Sobre esta base, el autor aplica una cuantizacion EXL3 calibrada con YAQA, que emplea informacion de Fisher del lado de salida (divergencia KL del modelo completo) para decidir la asignacion de bits por capa, en lugar de heuristicas de magnitud de pesos.

No hay datos de entrenamiento disponibles en la informacion proporcionada, ya que se trata de una cuantizacion, no de un entrenamiento. La innovacion tecnica destacable es la combinacion de cuantizacion EXL3 a 2,41 bpw con decodificacion especulativa via MTP 1, cache KV empaquetada en `int4_per_token_head` (2,12 GB para 269.134 tokens) y la externalizacion de la tabla PLE a un servidor separado (service-ple 0.3.1) para liberar VRAM. El autor menciona que una receta alternativa que movia bits a capas tempranas y sus `down_proj` resulto peor (KLD publico 0,137 frente a 0,127) y no se publico.

## Capacidades

- Generacion de texto y razonamiento en espanol e ingles, orientado a conversaciones multi-turno.
- Soporte de tool calling y function calling, validado en el escenario de agente opencode para administracion de sistemas.
- Agentes y razonamiento multi-paso: el autor lo prueba con trazas reales de sysadmin/agente en espanol.
- Contexto largo: needle 15/15 a 64k, 128k y 229k tokens.
- Decodificacion especulativa mediante cabeza MTP 1 (hasta ~137 tok/s en una peticion).
- Capacidad de vision presente en los pesos (torre a 4 bits) pero deshabilitada en el despliegue de 16 GB para ahorrar VRAM.
- Etiquetas think: la model card menciona modo de razonamiento (MTP), aunque no se detalla su uso explicito.
- Multilingue limitado a es y en segun la model card.

## Casos de uso

- Agente local de administracion de sistemas Linux: el modelo se disena explicitamente para opencode con tool calling en un departamento de TI universitario, gestionando comandos, diagnostico y automatizacion en espanol con contexto de hasta 262k tokens para mantener el historial de una sesion completa.
- Asistente de terminal y shell scripting: gracias al tool calling y al contexto largo, puede analizar logs extensos, proponer comandos y encadenar pasos de depuracion sin perder el hilo de la sesion.
- Analisis de trazas y ficheros de configuracion de gran tamano: con 262.144 tokens de ventana cabe un fichero de configuracion extenso o un volcado de logs completo, y el modelo puede responder preguntas sobre ellos con needle 15/15 a 229k.
- Chat de soporte tecnico en espanol: conversaciones multi-turno con contexto largo y tool calling para consultar documentacion o ejecutar diagnosticos, aprovechando que la calibracion incluye trazas reales en espanol.
- Generacion y revision de codigo en pipelines de CI/CD: el soporte de function calling permite integrarlo en herramientas que invocan comandos o APIs, con decodificacion rapida (~137 tok/s) para iteraciones agiles.
- Prototipado e investigacion en una sola GPU de 16 GB: util para universidades o laboratorios con hardware limitado que quieran experimentar con un MoE grande y contexto largo sin infraestructura dedicada.
- Despliegue en estaciones de trabajo con RTX 5060 Ti 16 GB (no probado): el autor lo plantea como objetivo, aunque solo ha validado el setup en una RTX 3090 limitada a 16 GB.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Needle (64k, 128k, 229k) | 15/15 en los tres niveles |
| Decode (MTP 1, una peticion, profundidad 14k) | ~137 tok/s (113 tok/s con vllm-quantpack 0.1.16) |
| Prefill en frio | 3.410 tok/s para prompt de 71k; 3.356 tok/s para 57k |
| KLD vs BF16 (tokens de respuesta, traza publica) | 0,085 |
| KLD vs BF16 (tokens de respuesta, traza sysadmin) | 0,036 |
| KLD media todas las posiciones (traza publica) | 0,127 (mediana 0,0145); el autor acepta hasta 0,12, por lo que queda ligeramente por encima |
| VRAM pico | 15.556-15.558 MiB usados (limite fijado en 16 GB) |
| Peso en GPU | 11,96 GiB |
| Pool KV | 269.134 tokens en 2,12 GB (dtype `int4_per_token_head`) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,96 GiB de pesos en GPU mas 2,12 GB de pool KV; pico de 15.556-15.558 MiB en el setup probado. La tabla PLE de 41 GB no va en GPU.
- GPU recomendadas: RTX 3090 24 GB limitada por software a 16 GB (unico setup probado); RTX 5060 Ti 16 GB planteada pero no testeada; GPUs de 24 GB o mas pueden usar la variante EXL3 3.0 bpw del mismo autor.
- Cabe en GPU de consumo: si, en una tarjeta de 16 GB, siempre que se deshabilite la vision y se externalice la tabla PLE.
- Opciones de despliegue: vLLM `main` (commit `a6e05c408` + PR #71659, ya fusionado como `937ab38`, y PRs #71980, #72079, #72080) con el plugin vllm-quantpack 0.1.17 o superior; exllamav3 1.7.0; PyTorch 2.14 / CUDA 13.2; Python 3.12. La tabla n-gram se sirve con service-ple 0.3.1 desde otra maquina sin GPU.
- Latencia y throughput: decode ~137 tok/s (una peticion, MTP 1); prefill ~3.400 tok/s a 71k con `--max-num-batched-tokens 1024`.
- Configuracion de sesion: 262.144 tokens, 1 secuencia, MTP 1, KV `int4_per_token_head`, sin vision, guarda CJK activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.4bpw-YAQA-MTP-16GB (este) | 27.023.711.904 reales | 262.144 | EXL3 2,41 bpw | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB (mismo autor) | no disponible | 524.288 (segun la model card) | EXL3 3,0 bpw | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 27.023.711.904 reales | no disponible | BF16 | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La variante de 24 GB del mismo autor ofrece menor KLD, vision activa y contexto de 524k, por lo que es preferible si hay VRAM suficiente.

## Limitaciones y advertencias

- Es una cuantizacion no oficial de la comunidad; no es un lanzamiento de Qwen/Alibaba y el autor no garantiza resultados fuera de su setup.
- La KLD media en todas las posiciones de la traza publica (0,127) supera ligeramente el umbral que el propio autor acepta para este modelo (0,12); la calidad en dominios distintos al sysadmin en espanol puede degradarse.
- La torre de vision esta deshabilitada en el despliegue de 16 GB, por lo que no hay soporte de imagen en ese setup.
- La tabla n-gram (PLE) de 41 GB requiere un servidor externo (service-ple); no cabe en la GPU ni se sirve desde el mismo equipo.
- Solo se ha probado en una RTX 3090 24 GB limitada a 16 GB; una GPU real de 16 GB (por ejemplo RTX 5060 Ti) no ha sido validada.
- Requiere versiones muy concretas de vLLM y del plugin vllm-quantpack; instalaciones genericas no funcionaran.
- Idiomas limitados a es y en; el resto de idiomas no estan cubiertos y el autor menciona una guarda CJK.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0 heredada, que permite uso comercial, pero conviene verificar las condiciones del modelo base y del plugin vllm-quantpack.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto reciente y poco validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-EXL3-2.4bpw-YAQA-MTP-16GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 24 GB: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB
- Plugin vLLM: https://github.com/jramirez-uab/vllm-quantpack
- Servidor de tabla PLE: https://github.com/jramirez-uab/service-ple
- exllamav3: https://github.com/turboderp-org/exllamav3
- Paper YAQA: https://arxiv.org/abs/2505.22988
- PR vLLM #71659: https://github.com/vllm-project/vllm/pull/71659
- PR vLLM #71980: https://github.com/vllm-project/vllm/pull/71980
- PR vLLM #72079: https://github.com/vllm-project/vllm/pull/72079
- PR vLLM #72080: https://github.com/vllm-project/vllm/pull/72080
