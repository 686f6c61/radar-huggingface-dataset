# davetha/Qwen4-35B-A3B-Heretic-Radiance-IQ4R-V4

## Resumen

Qwen4-35B-A3B-Heretic-Radiance-IQ4R-V4 es una cuantizacion experimental del modelo davetha/Qwen4-35B-A3B-Heretic, que a su vez es una version "abliterated" (con los mecanismos de rechazo atenuados) del Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35 mil millones de parametros totales y 3 mil millones activos por token. El autor, davetha, publica el modelo como contenedor en formato Radiance, un runtime alternativo orientado a GPUs de consumo y a hardware CDNA2/RDNA4 de AMD, no como pesos estandar de PyTorch o GGUF.

La relevancia de esta ficha es acotada y conviene subrayarla: el propio autor marca el modelo como "in progress" y no ha publicado aun resultados de rechazo, divergencia KL frente al modelo bf16 ni cifras de velocidad. Lo que si esta documentado es la receta de cuantizacion: expertos en formato IQR-V4 de cuatro bits con trellis ajustado por GPTQ, entradas del trunk mas anchas en cinco bits con trellis, resto en int8 y tabla de n-gramas en RAM del host. El objetivo declarado es ejecutar el modelo con un solo tensor paralelo (tp: 1) en una tarjeta de 32 GB con aproximadamente 200K tokens de contexto.

Se trata, por tanto, de un artefacto para un nicho muy concreto: usuarios de Radiance sobre GPUs AMD de 32 GB que quieran un modelo MoE sin censura con contexto muy largo. No es un modelo base, no es una publicacion de referencia y no debe evaluarse como si lo fuera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun los tags del modelo; detalles no disponibles |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | ~200K tokens (objetivo de despliegue declarado por el autor) |
| Tipos de cuantizacion | IQR-V4: expertos en trellis de 4 bits ajustado por GPTQ, entradas del trunk mas anchas en trellis de 5 bits, resto en int8, tabla de n-gramas en RAM del host |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (IQR-V4); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 35B parametros totales con 3B activos, segun la nomenclatura A3B del nombre. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Lo unico documentado es la intervencion del autor: una "abliteration" denominada Heretic 2.1 que reduce el comportamiento de rechazo del modelo original, seguida de una cuantizacion en formato Radiance.

La innovacion tecnica destacable esta en la cuantizacion, no en el modelo. El esquema IQR-V4 combina tres niveles de precision: trellis de 4 bits con ajuste GPTQ para los expertos, trellis de 5 bits para las entradas mas anchas del trunk (donde el error de cuantizacion pesa mas) e int8 para el resto. Ademas, una tabla de n-gramas se mantiene en la RAM del host en lugar de en VRAM, lo que libera memoria de la GPU a costa de latencia de acceso. El contenedor requiere el soporte de Qwen4 en la PR 801 del repositorio Radiance, es decir, no funciona con versiones anteriores del runtime.

## Capacidades

- Generacion de texto y razonamiento: heredadas del Qwen4-35B-A3B base, sin datos especificos publicados.
- Codigo y matematicas: no disponible; la model card no detalla capacidades por dominio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas esta vacio.
- Modo de pensamiento: no disponible.
- Vision o audio: no disponible; los tags no indican modalidad adicional.
- Comportamiento sin censura: el autor advierte explicitamente que el modelo cumplira peticiones que el original rechaza, como consecuencia de la abliteration.

## Casos de uso

- Despliegue en una unica GPU AMD de 32 GB: el contenedor esta disenado para tp: 1, de modo que encaja en tarjetas como la Radeon PRO W7900 o la Instinct MI210 sin necesidad de multi-GPU. Es el caso de uso principal y el unico validado por el autor.
- Analisis de documentos largos: con ~200K tokens de contexto, permite procesar contratos, expedientes o bases de codigo extensas en una sola pasada, siempre que el hardware y el runtime mantengan ese contexto en la practica.
- Investigacion sobre alineacion y rechazo: al ser una version abliterated con resultados de rechazo pendientes de publicar, sirve para estudiar como la supresion de rechazo afecta a la distribucion de respuestas frente al modelo original.
- Experimentacion con cuantizacion en hardware AMD: el esquema IQR-V4 y la tabla de n-gramas en host RAM son un caso de estudio util para quien investigue tecnicas de compresion con trellis y GPTQ.
- Generacion creativa sin filtros: para flujos de escritura o roleplay donde el autor busca respuestas no moderadas, con la advertencia de responsabilidad que el propio autor incluye.
- Evaluacion comparativa de runtimes: Radiance frente a vLLM o llama.cpp en GPUs RDNA4/CDNA2, midiendo throughput y latencia con el mismo modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados de rechazo (con un juez estricto que cuenta las respuestas sustitutivas como fallos), la divergencia KL frente al modelo bf16 y las cifras de velocidad se publicaran cuando el contenedor este terminado. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM objetivo: una unica tarjeta de 32 GB, con tp: 1 y ~200K de contexto declarado.
- GPUs compatibles: el modelo esta etiquetado para ROCm y RDNA4; encaja en Radeon PRO W7900 (48 GB, con margen), Radeon RX 7900 XTX (24 GB, insuficiente para el objetivo de 32 GB) y, en el entorno CDNA2, la Instinct MI210 (64 GB). No se documenta soporte para CUDA ni para GPUs de NVIDIA.
- GPU de consumo: el requisito de 32 GB excluye practicamente todas las consumer actuales de 24 GB o menos; no hay confirmacion de que quepa en ninguna.
- Opciones de despliegue: exclusivamente el runtime Radiance con la PR 801 aplicada. No hay pesos GGUF ni safetensors, por lo que llama.cpp, Ollama, vLLM y TGI no son viables con este artefacto.
- Latencia y throughput: no disponibles; el autor no ha publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Radiance-IQ4R-V4 | 35B totales / 3B activos | ~200K (objetivo) | Radiance IQR-V4 | Apache 2.0 | Publicado, marcado "in progress" |
| davetha/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Modelo base de esta cuantizacion |
| davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4 | 35B totales / 3B activos | no disponible | Radiance IQR-V4 | Apache 2.0 | Misma receta, sin abliteration |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo de referencia del que derivan los anteriores |

No hay datos de rendimiento para establecer una comparacion cuantitativa con alternativas de otros fabricantes; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo inacabado: el autor lo marca explicitamente como "in progress"; no hay validacion publicada de rechazo, KL ni velocidad.
- Abliteration: el modelo cumplira peticiones que el original rechaza. El autor declara que la responsabilidad de uso recae en el usuario. Esto lo hace inadecuado para aplicaciones de cara al publico sin una capa de moderacion propia.
- Dependencia de un runtime no estandar: requiere Radiance con la PR 801; sin ella el contenedor no carga. Esto limita la portabilidad y el soporte a largo plazo.
- Sin soporte CUDA documentado: el artefacto esta orientado a ROCm y RDNA4/CDNA2, lo que excluye el ecosistema NVIDIA.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue ni sobre el rendimiento en castellano.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas que permitan estimarlo.
- Sesgos: no documentados por el autor; la abliteration puede alterar el comportamiento en temas sensibles de forma no medida.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal por el contenido generado recae en el usuario.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic-Radiance-IQ4R-V4
- Modelo base (Heretic 2.1): https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic
- Cuantizacion equivalente sin abliteration: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte Qwen4 en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/801
- Comunidad Launch80 (Discord): https://discord.gg/launch80
