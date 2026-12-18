# AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 Uncensored GSQ-RCO es una cuantizacion GGUF de la familia DeepSeek V4.1 Flash, publicada por AtomicChat sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Se trata de una variante "uncensored" obtenida mediante tecnicas de abliteration y edicion de la direccion de rechazo (refusal direction), pensada para ejecucion local en text-generation con llama.cpp o con el motor propietario Atomic Engine.

El repositorio distribuye seis builds cuantizados en formato GGUF, cada uno dividido en siete shards, con tamanos que van de 222,88 GB (IQ2_XXS con tabla Engram Q3_K) a 303,70 GB (Q2_K-Fast). La edicion de rechazo se aplica mediante un adaptador de rango uno fusionado a escala 2.0 sobre los pesos GSQ-RCO de AtomicChat, afectando a 82 de los 122 pares de tensores en los 40 bloques del modelo.

Su relevancia actual radica en que permite ejecutar localmente un modelo de gran escala con vision opcional y decodificacion especulativa (DSpark), aunque los requisitos de hardware son muy elevados: incluso la cuantizacion mas agresiva supera los 220 GB en disco y requiere offload a CPU en configuraciones de una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek V4.1 Flash; detalles de capas no disponibles) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por build) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214. La informacion disponible indica que el modelo incluye proyecciones `engram_kv`, tensores de expertos enrutados (`ffn_down_shexp`), proyecciones `attn_output_b` y un proyector de vision opcional, ademas de un modelo borrador DSpark para decodificacion especulativa. La presencia de tensores de expertos enrutados sugiere una arquitectura de mezcla de expertos (MoE), aunque no se confirman parametros totales ni activos.

El proceso de edicion consiste en fusionar un adaptador de rango uno (`DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre los pesos GSQ-RCO de AtomicChat a escala 2.0. Se aplican 82 de los 122 pares de tensores en los 40 bloques: 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se realiza en aritmetica FP32 y las filas editadas se reconvierten a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 no se modifican respecto al modelo base; los shards 4 a 7 contienen las ediciones.

## Capacidades

- Generacion de texto en formato GGUF compatible con llama.cpp y Atomic Engine.
- Soporte de vision mediante un proyector opcional (no incluido en los tamanos indicados).
- Decodificacion especulativa mediante el modelo borrador DSpark opcional.
- Ejecucion local con cuantizaciones de muy baja precision (IQ1_M, IQ2_XXS, IQ2_XS).
- Modo "uncensored" con la direccion de rechazo editada, orientado a reducir negativas del modelo.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de gran escala en estaciones de trabajo con multiples GPU: los builds IQ1_M e IQ2_XXS permiten cargar el modelo en entornos con 200-250 GB de VRAM agregada o con offload parcial a CPU, usando llama-server con `-ngl 99`.
- Investigacion sobre abliteration y edicion de direccion de rechazo: el repositorio documenta el proceso de fusion (82 de 122 pares de tensores, escala 2.0, FP32) y proporciona checksums SHA-256, lo que facilita reproducir y auditar la edicion.
- Evaluacion de cuantizaciones extremas: los seis builds permiten comparar el impacto de IQ1_M, IQ2_XXS, IQ2_XS y Q2_K-Fast en calidad de generacion sobre el mismo modelo base.
- Desarrollo con vision: el proyector de vision opcional permite tareas de comprension de imagenes en local, aunque no se incluye en los tamanos de descarga indicados.
- Decodificacion especulativa en produccion: el modelo borrador DSpark opcional puede acelerar la generacion en despliegues con llama.cpp o Atomic Engine.
- Experimentacion con modelos sin filtros de rechazo: util para estudiar el comportamiento del modelo en dominios donde los filtros de seguridad limitan la utilidad, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una prueba cualitativa de generacion sobre el build IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16) en una A100 80 GB con offload a CPU: el modelo identifico Paris correctamente, pero respondio en ingles a un prompt inicial en ruso y se repitio. Los otros cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; los tamanos de los builds (222,88 GB a 303,70 GB) indican requisitos de memoria muy superiores a una GPU consumer.
- GPU recomendadas: la unica configuracion probada es una A100 80 GB con offload a CPU y librerias de compatibilidad CUDA 13.
- GPU consumer: no cabe en ninguna GPU consumer actual; requeriria offload masivo a CPU o sistemas multi-GPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Atomic Engine (atomic-v0.1.66-r7) y Atomic Chat. Maya DS4 en esa version soporta tablas Engram IQ4_NL; para los builds con tablas Q2_K o Q3_K se indica usar llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Uncensored GSQ-RCO (este) | No disponible | No disponible | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO (sin edicion) | No disponible | No disponible | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1017 Uncensored GSQ-RCO | No disponible | No disponible | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1214 Uncensored (via API) | No disponible | No disponible | No disponible | API en aimlapi.com |

## Limitaciones y advertencias

- La edicion de rechazo puede degradar la coherencia: en la prueba reportada el modelo respondio en ingles a un prompt en ruso y se repitio.
- Solo se ha verificado la generacion en el build IQ2_XXS; los otros cinco builds no tienen prueba de generacion en esta revision.
- Los tamanos de descarga (222-303 GB) hacen inviable la ejecucion en hardware consumer sin offload masivo.
- No se deben cargar simultaneamente el adaptador LoRA independiente y los pesos ya fusionados: la model card advierte de no volver a cargar el LoRA.
- Los resultados de la revision anterior del README no aplican a estos pesos.
- El modelo es "uncensored": puede generar contenido que otros modelos rechazan, con implicaciones legales y eticas en produccion.
- La licencia MIT se hereda del modelo base; conviene revisar las condiciones del modelo base DeepSeek-V4.1-Flash-1214.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version GSQ-RCO sin edicion: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
