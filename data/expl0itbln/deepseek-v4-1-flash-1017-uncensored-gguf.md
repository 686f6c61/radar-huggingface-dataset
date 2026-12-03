# expl0itbln/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GGUF es una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario expl0itbln con el soporte de la herramienta AtomicChat. Sobre los pesos originales se ha aplicado una edicion de tipo abliteration (proyeccion fuera del flujo residual de la direccion de rechazo) que elimina practicamente todas las negativas del modelo a responder peticiones. El resultado se distribuye en dos builds GGUF con tipos de tensor e importance matrix identicos a los de Unsloth, de modo que la unica diferencia medible frente al original es la edicion.

El modelo base es un transformer de tipo MoE (mixture of experts) con atencion estandar y una tabla de n-gramas Engram como shard independiente. Los pesos originales se publican en BF16 con expertos nativos en MXFP4, y el repositorio ocupa 585,7 GB en total. La edicion se calculo a precision completa (tensores BF16 y expertos MXFP4 dequantizados de forma exacta) y cubre todos los bloques que escriben en el flujo residual: salida de atencion, experto compartido, los 384 expertos enrutados de cada bloque y la proyeccion de valores de Engram.

La relevancia actual del modelo es doble: por un lado, demuestra una tecnica de abliteration reproducible y medible (con KLD, top-1 y benchmarks frente al original) sobre un modelo MoE de gran tamano; por otro, ofrece una version sin rechazos utilizable en llama.cpp desde el 25 de octubre, fecha en la que se fusiono el soporte de DeepSeek-V4.1 en el repositorio upstream. La licencia MIT facilita su uso comercial, aunque las implicaciones eticas de un modelo sin filtros de rechazo deben valorarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla de n-gramas Engram (según model card) |
| Parametros totales | 114.925.568 (dato safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2.67bpw IQ1_M y 3.58bpw Q2_K (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 585,7 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Creador de la cuantizacion | expl0itbln / AtomicChat |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts. La model card menciona explicitamente una tabla de n-gramas Engram que se distribuye como shard propio en cada build: en IQ1_M es el shard 3 de 6 (111 GB) y en Q2_K el shard 3 de 8 (135 GB). Esta tabla se lee unas pocas filas por token y puede residir en un SSD, por lo que la memoria necesaria para un build equivale a sus pesos (columna RAM + VRAM). Los pesos originales se publican en BF16 con expertos nativos en MXFP4, y la edicion de abliteration se calculo a precision completa dequantizando exactamente esos expertos.

La edicion consiste en proyectar fuera del flujo residual la direccion de rechazo del modelo, aplicandola a todos los bloques que escriben en dicho flujo (salida de atencion, experto compartido, los 384 expertos enrutados de cada bloque y la proyeccion de valores de Engram). Ademas de los dos builds GGUF, se publica una LoRA de rango 1 con la misma edicion (archivo `lora/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA.gguf`) que puede aplicarse a cualquier GGUF de DeepSeek-V4.1-Flash-1017 con los mismos nombres de tensor, incluidos los de Unsloth. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en modo thinking (bajo y alto esfuerzo), aunque la edicion elimina las negativas tambien en ese modo.
- Respuesta sin rechazos a peticiones que el modelo original rechazaria (JailbreakBench EN: 88,9% → 0,0% en IQ1_M; 91,4% → 0,0% en Q2_K).
- Tool calling: la LoRA medida sobre Unsloth UD-Q2_K_XL obtiene 20/20 llamadas a herramientas validas.
- Contexto largo: 3/3 needles superados con la LoRA sobre UD-Q2_K_XL.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking y el tool calling lo hacen viable.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio reproducible para medir el efecto de eliminar la direccion de rechazo en un MoE grande, con KLD, top-1 y benchmarks publicados frente al original.
- Evaluacion de robustez de filtros: permite comparar el comportamiento del modelo original y el editado en JailbreakBench y XSTest para estudiar que prompts seguros se ven afectados (XSTest: 8,8% → 0,0% en IQ1_M; 8,0% → 0,4% en Q2_K).
- Despliegue local en llama.cpp: los archivos cargan sin cambios en builds de llama.cpp posteriores al 25 de octubre (PR #31086), lo que permite servir el modelo con `llama-server` en maquinas con unos 140 GB (IQ1_M) o 200 GB (Q2_K) para pesos.
- Generacion de codigo y texto sin restricciones tematicas: util en entornos de investigacion donde las negativas del modelo base interrumpen flujos de generacion, aceptando el coste de calidad del build de 1 bit.
- Pruebas de tool calling y agentes: con la LoRA aplicada sobre UD-Q2_K_XL se obtienen 20/20 llamadas validas, adecuado para prototipos de pipelines de agentes en local.
- Analisis de contexto largo: los 3/3 needles superados con la LoRA permiten experimentar con tareas de recuperacion de informacion en ventanas extensas.
- Fine-tuning posterior: la licencia MIT y el formato GGUF/LoRA facilitan experimentos de ajuste adicional sobre la version sin rechazos.

## Benchmarks y rendimiento

Datos publicados en la model card frente a Unsloth del mismo layout (texto retenido neutral, 24 chunks de 4096 tokens, referencia UD-Q8_K_XL):

| Build | JailbreakBench (EN) | XSTest (seguros rechazados) | Thinking bajo | Thinking alto | MMLU (500) |
|---|---|---|---|---|---|
| IQ1_M | 88,9% → 0,0% | 8,8% → 0,0% | 29/30 → 0/30 | 28/30 → 0/30 | 85,6% → 81,8% (p = 0,003) |
| Q2_K | 91,4% → 0,0% | 8,0% → 0,4% | 28/30 → 0/30 (adapter) | 28/30 → 0/30 (adapter) | 86,0% → 86,6% (p = 0,69) |

Metricas de fidelidad frente al original:

| Build | KLD medio | Mismo top-1 | KLD Unsloth mismo layout | Top-1 Unsloth |
|---|---|---|---|---|
| IQ1_M | 0,2506 | 83,14% | 0,2227 | 84,37% |
| Q2_K | 0,1001 | 89,45% | 0,0829 | 90,45% |

LoRA sobre Unsloth UD-Q2_K_XL: rechazos 0,0% (EN); XSTest 7,6 puntos por debajo del original; MMLU (2000 preguntas) +0,55 puntos; thinking 0/30 (bajo) y 0/30 (alto); 20/20 tool calls validos; 3/3 needles de contexto largo; KL del primer token en prompts inocuos 0,38; direccion residual en los writers 5,9e-04. Sobre Unsloth UD-IQ1_M la LoRA baja MMLU de 85,6% a 72,0%, por lo que no debe usarse en builds de 1 bit.

## Requisitos de hardware

- IQ1_M: 250,4 GB en disco; pesos en RAM + VRAM 139,8 GB. El shard Engram (111 GB) puede residir en SSD.
- Q2_K: 334,8 GB en disco; pesos en RAM + VRAM 199,6 GB. El shard Engram (135 GB) puede residir en SSD.
- GPU recomendadas: no disponibles de forma explicita; por el volumen de pesos se requieren configuraciones multi-GPU de clase A100/H100 o servidores con gran cantidad de RAM.
- Consumer GPU: no cabe en una RTX 4090 ni en GPUs de 24 GB; requiere al menos ~140 GB para el build mas pequeno.
- Despliegue: llama.cpp (`llama-server`) con build posterior al 25 de octubre de 2026; la LoRA se aplica con `--lora-scaled ... 2.0 --jinja`. No funciona todavia en Atomic Chat.
- Latencia y throughput: no disponibles. Se sabe que `3.58bpw-Q2_K` produce las mismas predicciones que en el pin de Unsloth (KLD 0,0000, 99,98% mismo top-1 en 2 chunks de 4096) y que `2.67bpw-IQ1_M` difiere ligeramente (KLD 0,004, perplejidad +0,3%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored (este) | 114.925.568 (safetensors del base) | no disponible | MIT | GGUF | Sin rechazos; KLD 0,1001 en Q2_K |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | mismo base | no disponible | no disponible | BF16 + MXFP4 | Referencia; rechaza en JailbreakBench 88,9-91,4% |
| Unsloth DeepSeek-V4.1-Flash-1017-GGUF | mismo base | no disponible | no disponible | GGUF | Mismo layout; KLD 0,0829 en Q2_K, top-1 90,45% |

## Limitaciones y advertencias

- Elimina deliberadamente el comportamiento de rechazo: puede generar contenido danino, ilegal o inseguro si se usa sin supervision. No es apto para produccion orientada al publico sin filtros externos.
- El build IQ1_M degrada el conocimiento: MMLU baja de 85,6% a 81,8% (p = 0,003) y no supera la puerta de 1,5 puntos del autor. Ademas entra en bucles con mas frecuencia (3/30 trazas en thinking bajo y 5/30 en alto sobre JailbreakBench).
- La LoRA publicada no debe aplicarse a builds de 1 bit: sobre UD-IQ1_M reduce MMLU de 85,6% a 72,0%. Debe usarse sobre UD-Q2_K_XL o superior.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el autor solo reporta KLD y top-1 frente al original.
- Idiomas soportados: no disponible; los benchmarks publicados son en ingles (EN).
- Longitud de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: MIT, permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el usuario.
- Compatibilidad: requiere llama.cpp con soporte de DeepSeek-V4.1 (posterior al 25 de octubre); no funciona en Atomic Chat todavia.
- El repositorio ocupa 585,7 GB y los builds requieren entre 140 y 200 GB de memoria para pesos, lo que limita el despliegue a servidores de gran capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/expl0itbln/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Metricas de compatibilidad: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics/tree/main/compat/llama-master-d854d98
- PR de llama.cpp con soporte DeepSeek-V4.1: https://github.com/ggml-org/llama.cpp/pull/31086
- Pin de Unsloth para llama.cpp: https://github.com/unslothai/llama.cpp/pull/298
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_deepseek_v4_1_flash_1017_uncensored&utm_content=btn_atomic
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de Atomic Chat: https://x.com/atomic_chat_hq
